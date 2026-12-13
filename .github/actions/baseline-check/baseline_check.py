#!/usr/bin/env python3
"""Report where a repo's baseline files drift from Standards' baseline.

    baseline_check.py [--baseline DIR] [--deviations FILE]

Run from the repo root. Prints a Markdown summary for $GITHUB_STEP_SUMMARY and
exits 1 when a baseline rule drifts without a Deviation or a Deviation is
invalid, 2 when an input can't be read. A Deviation file that doesn't exist
means no Deviations.
"""

import argparse
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

SUMMARY_HEADING = "## Baseline"
DEVIATIONS_FILE = ".github/baseline-deviations.toml"
DEFAULT_BASELINE = Path(__file__).resolve().parent / "baseline"
DRIFT_COLUMNS = ("| File | Rule | Baseline | Repo |", "|---|---|---|---|")
DEVIATION_COLUMNS = ("| File | Rule | Baseline | Repo | Reason |", "|---|---|---|---|---|")
PRESENT = "present"


@dataclass(frozen=True)
class Drift:
    """A baseline rule the repo's file doesn't state with the baseline's value.

    A ``rule`` of ``None`` is the whole file, which the repo doesn't have; a
    ``repo`` value of ``None`` is a rule the repo's file doesn't state.
    """

    file: str
    rule: str | None
    baseline: str | None
    repo: str | None

    @property
    def is_whole_file(self):
        """Whether the drift is the whole file, which the repo doesn't have."""
        return self.rule is None

    def row(self, *extra_cells):
        """The drift as a row of the summary's table, followed by ``extra_cells``."""
        rule = "whole file" if self.is_whole_file else f"`{self.rule}`"
        baseline = PRESENT if self.is_whole_file else f"`{self.baseline}`"
        repo = "missing" if self.repo is None else f"`{self.repo}`"
        return "| " + " | ".join([f"`{self.file}`", rule, baseline, repo, *extra_cells]) + " |"


@dataclass(frozen=True)
class Deviation:
    """A drift the repo declares intentional: one rule of a baseline file, or the whole file when ``rule`` is ``None``."""

    file: str
    rule: str | None
    reason: str

    @property
    def is_whole_file(self):
        """Whether the Deviation covers the whole file rather than one rule."""
        return self.rule is None

    @property
    def label(self):
        """The file and rule the Deviation names, as Markdown."""
        return f"`{self.file}`" if self.is_whole_file else f"`{self.file}` `{self.rule}`"

    def problems(self, baseline_rules):
        """Yield a sentence for each rule the Deviation breaks: a baseline rule to name, and a reason.

        Args:
            baseline_rules: Mapping of each baseline file to its rules.
        """
        if not self.is_whole_file and self.rule not in baseline_rules[self.file]:
            yield f"{self.label} names no baseline rule."
        if not self.reason:
            yield f"{self.label} has no `reason`."

    def covers(self, drift):
        """Whether the Deviation declares ``drift`` intentional."""
        return self.file == drift.file and (self.is_whole_file or self.rule == drift.rule)


def evaluate(baseline_files, repo_files, deviations):
    """Decide whether the repo's baseline files state every baseline rule, or declare a Deviation from it.

    A repo's file may add rules of its own; only the baseline's rules are
    compared. An ``.editorconfig`` rule is a section and key, a
    ``.gitattributes`` rule a pattern and attribute, and a ``dependabot.yml``
    rule an ``updates`` entry's ecosystem and directory.

    Args:
        baseline_files: Mapping of each baseline file's path to Standards' text of it.
        repo_files: Mapping of each baseline file's path to the repo's text of
            it, or ``None`` when the repo doesn't have it.
        deviations: The repo's Deviation file, decoded by ``tomllib``; empty
            when absent. An entry naming no baseline file is the pipeline
            check's, and is skipped.

    Returns:
        A ``(summary, exit_code)`` pair: the Markdown summary, and 1 when a rule
        drifts without a valid Deviation or a Deviation is invalid, otherwise 0.
    """
    baseline_rules = {name: RULE_READERS[name](text) for name, text in baseline_files.items()}
    declared = [
        Deviation(entry.get("file", ""), entry.get("rule"), entry.get("reason", ""))
        for entry in deviations.get("deviations", [])
        if entry.get("file", "") in baseline_rules
    ]
    problems_by_deviation = {deviation: list(deviation.problems(baseline_rules)) for deviation in declared}
    problems = [f"- {problem}" for found in problems_by_deviation.values() for problem in found]
    valid = [deviation for deviation, found in problems_by_deviation.items() if not found]
    drifts = [
        drift
        for name, rules in baseline_rules.items()
        for drift in _drifts(name, rules, repo_files.get(name))
    ]
    in_force = {
        drift: deviation.reason
        for drift in drifts
        for deviation in valid
        if deviation.covers(drift)
    }
    undeclared = [drift for drift in drifts if drift not in in_force]
    missing_files = {drift.file for drift in drifts if drift.is_whole_file}
    unneeded = [
        deviation
        for deviation in valid
        if deviation.file not in missing_files and not any(deviation.covers(drift) for drift in drifts)
    ]

    lines = [SUMMARY_HEADING, ""]
    if problems:
        lines += [f"**{_count(problems, 'invalid Deviation')}:**", "", *problems, ""]
    if undeclared:
        verb = "drifts" if len(undeclared) == 1 else "drift"
        lines += [f"**{_count(undeclared, 'rule')} {verb} from the baseline.**", "", *DRIFT_COLUMNS]
        lines += [drift.row() for drift in undeclared]
        lines.append("")
    elif not in_force:
        lines += ["Every baseline file matches the baseline.", ""]
    if in_force:
        lines += [f"{_count(in_force, 'Deviation')} in force:", "", *DEVIATION_COLUMNS]
        lines += [drift.row(reason) for drift, reason in in_force.items()]
        lines.append("")
    if unneeded:
        pronoun = "it" if len(unneeded) == 1 else "them"
        lines += [f"{_count(unneeded, 'Deviation')} the repo no longer needs; remove {pronoun}:", ""]
        lines += [f"- {deviation.label}" for deviation in unneeded]
        lines.append("")
    return "\n".join(lines), 1 if problems or undeclared else 0


def _drifts(name, baseline_rules, repo_text):
    if repo_text is None:
        yield Drift(name, None, None, None)
        return
    repo_rules = RULE_READERS[name](repo_text)
    for rule, value in baseline_rules.items():
        if repo_rules.get(rule) != value:
            yield Drift(name, rule, value, repo_rules.get(rule))


def _editorconfig_rules(text):
    rules = {}
    section = ""
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line
            continue
        key, _, value = line.partition("=")
        rule = f"{section} {key.strip().lower()}" if section else key.strip().lower()
        rules[rule] = value.strip().lower()
    return rules


def _gitattributes_rules(text):
    rules = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        pattern, *attributes = line.split()
        for attribute in attributes:
            name = attribute.lstrip("-!").partition("=")[0]
            rules[f"{pattern} {name}"] = attribute
    return rules


def _dependabot_rules(text):
    rules = {}
    for entry in _dependabot_update_entries(text):
        entry_rule = f"updates {entry.pop('package-ecosystem', '')} {entry.pop('directory', '')}"
        rules[entry_rule] = PRESENT
        for key, value in entry.items():
            rules[f"{entry_rule} {key}"] = value or PRESENT
    return rules


def _dependabot_update_entries(text):
    """Read the flat keys of each entry in the top-level ``updates`` list; nested keys are skipped."""
    entries = []
    in_updates = False
    key_indent = None
    for raw in text.splitlines():
        line = raw.rstrip()
        stripped = line.lstrip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(stripped)
        if indent == 0 and not stripped.startswith("- "):
            in_updates = stripped.partition(":")[0].strip() == "updates"
            continue
        if not in_updates:
            continue
        if stripped.startswith("- ") and (key_indent is None or indent < key_indent):
            stripped = stripped[2:].lstrip()
            key_indent = len(line) - len(stripped)
            entries.append({})
        elif indent != key_indent:
            continue
        key, _, value = stripped.partition(":")
        entries[-1][key.strip()] = _yaml_scalar(value)
    return entries


def _yaml_scalar(value):
    value = value.strip()
    if value[:1] in ("'", '"'):
        return value[1:value.rindex(value[0])] if value.count(value[0]) > 1 else value[1:]
    return value.partition(" #")[0].strip()


RULE_READERS = {
    ".editorconfig": _editorconfig_rules,
    ".gitattributes": _gitattributes_rules,
    ".github/dependabot.yml": _dependabot_rules,
}


def _count(items, noun):
    return f"{len(items)} {noun}{'' if len(items) == 1 else 's'}"


def _read_if_present(path):
    file = Path(path)
    return file.read_text() if file.is_file() else None


def main(argv=None):
    parser = argparse.ArgumentParser(description="Report where the repo's baseline files drift from Standards' baseline.")
    parser.add_argument("--baseline", default=DEFAULT_BASELINE, type=Path, help="Standards' baseline directory")
    parser.add_argument("--deviations", default=DEVIATIONS_FILE, help=f"the repo's Deviation file (default: {DEVIATIONS_FILE})")
    args = parser.parse_args(argv)

    try:
        baseline_files = {name: (args.baseline / name).read_text() for name in RULE_READERS}
        repo_files = {name: _read_if_present(name) for name in RULE_READERS}
        deviations = tomllib.loads(_read_if_present(args.deviations) or "")
    except OSError as error:
        print(f"Couldn't read the baseline check's inputs: {error}", file=sys.stderr)
        return 2
    except tomllib.TOMLDecodeError as error:
        print(f"Couldn't parse {args.deviations}: {error}", file=sys.stderr)
        return 2

    summary, exit_code = evaluate(baseline_files, repo_files, deviations)
    print(summary)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())

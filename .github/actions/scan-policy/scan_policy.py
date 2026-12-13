#!/usr/bin/env python3
"""Apply the Scan's policy to osv-scanner's results and the repo's Exceptions.

    scan_policy.py --results FILE [--osv-config FILE] [--trivy-ignore FILE]

Prints a Markdown summary for $GITHUB_STEP_SUMMARY and exits 1 when a finding
fails the Scan or an Exception is invalid, 2 when an input can't be read. An
Exception file that doesn't exist means no Exceptions.
"""

import argparse
import datetime
import json
import os
import re
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

SUMMARY_HEADING = "## Scan: dependencies"
CVSS_THRESHOLDS = (("CRITICAL", 9.0), ("HIGH", 7.0), ("MEDIUM", 4.0), ("LOW", 0.0))
UNKNOWN_SEVERITY = "UNKNOWN (counted as HIGH)"
FAILING_SEVERITIES = ("CRITICAL", "HIGH", UNKNOWN_SEVERITY)
ADVISORY_SEVERITIES = {"CRITICAL": "CRITICAL", "HIGH": "HIGH", "MODERATE": "MEDIUM", "MEDIUM": "MEDIUM", "LOW": "LOW"}
SEVERITY_ORDER = ("CRITICAL", "HIGH", "MEDIUM", "LOW")
MALICIOUS = "MALICIOUS"
MALICIOUS_ID_PREFIX = "MAL-"
EXCEPTION_COLUMNS = ("| File | ID | Until | Reason |", "|---|---|---|---|")
FINDING_COLUMNS = ("| Package | Version | ID | Severity | Fixed in | Lockfile |", "|---|---|---|---|---|---|")
TRIVY_SECRETS_SECTION = "secrets"
PACKAGE_NAME_SEPARATORS = re.compile(r"[-_.]+")


@dataclass(frozen=True)
class ExceptionFile:
    """A tool's Exception file and the keys its entries name their reason and expiry by."""

    name: str
    reason_key: str
    expiry_key: str


OSV_CONFIG = ExceptionFile("osv-scanner.toml", reason_key="reason", expiry_key="ignoreUntil")
TRIVY_IGNORE = ExceptionFile(".trivyignore.yaml", reason_key="statement", expiry_key="expired_at")


@dataclass(frozen=True)
class Finding:
    """One group of aliased osv records reported against one package in one lockfile."""

    package: str
    version: str
    ids: tuple[str, ...]
    severity: str
    fixed_versions: tuple[str, ...]
    lockfile: str

    @property
    def fails(self):
        """Whether the finding is a known malicious package, or CRITICAL or HIGH with a fixed version."""
        return self.severity == MALICIOUS or (self.severity in FAILING_SEVERITIES and bool(self.fixed_versions))


class ExpiringException:
    """An Exception that applies until its ``expiry``, which a subclass provides."""

    expiry: object

    def in_force(self, today):
        """Whether the Exception still applies on ``today``: its expiry is a date after it."""
        expiry = _as_date(self.expiry)
        return expiry is not None and expiry > today


@dataclass(frozen=True)
class ExceptionEntry(ExpiringException):
    """One Exception as its file states it: the expiry is a date only once it parses as one."""

    file: ExceptionFile
    id: str
    reason: str
    expiry: object

    def problems(self):
        """Yield a sentence for each rule the Exception breaks: a reason, an expiry date, and no malicious package."""
        if self.id.startswith(MALICIOUS_ID_PREFIX):
            yield f"`{self.id}` is a known malicious package, which can never be an Exception; remove the package."
        if not self.reason:
            yield f"`{self.id}` has no `{self.file.reason_key}`."
        if not self.expiry:
            yield f"`{self.id}` has no `{self.file.expiry_key}`."
        elif _as_date(self.expiry) is None:
            yield f"`{self.id}` has an `{self.file.expiry_key}` that isn't a date: `{self.expiry}`."


@dataclass(frozen=True)
class PackageOverrideException(ExpiringException):
    """An ``osv-scanner.toml`` package override that hides every finding of a package, which is never valid.

    It has no expiry, so it is never in force.
    """

    package: str
    file: ExceptionFile = OSV_CONFIG
    expiry: None = None

    def problems(self):
        """Yield the one problem such an override always has."""
        yield (
            f"the `PackageOverrides` entry for `{self.package}` ignores the package's findings outright; "
            "give each finding its own `IgnoredVulns` Exception instead."
        )


def evaluate(results, osv_config, trivy_ignore, today, root=""):
    """Decide whether the Scan's dependency findings and Exceptions pass.

    A finding fails when it is a known malicious package (a ``MAL-`` id or
    alias), or CRITICAL or HIGH with a fixed version; a finding without any
    severity counts as HIGH. Every other finding is listed without failing.
    Severity comes from osv-scanner's highest CVSS score in the group, else the
    advisory's own rating. Every Exception needs a reason and an expiry, and a
    known malicious package can't be one.

    Args:
        results: osv-scanner's ``--format json --all-packages`` output,
            decoded, which lists every lockfile scanned, clean ones included.
        osv_config: ``osv-scanner.toml``, decoded by ``tomllib``; empty when absent.
        trivy_ignore: Text of ``.trivyignore.yaml``; empty when absent.
        today: The date Exceptions' expiries are compared against.
        root: Directory the summary shows lockfile paths relative to.

    Returns:
        A ``(summary, exit_code)`` pair: the Markdown summary, and 1 when a
        finding fails or an Exception is invalid, otherwise 0.

    Raises:
        ValueError: ``.trivyignore.yaml`` uses YAML this reader doesn't support.
    """
    sources = results["results"]
    findings = list(_findings(sources, root))
    failing = [finding for finding in findings if finding.fails]
    listed = [finding for finding in findings if not finding.fails]
    exceptions = [*_osv_exceptions(osv_config), *_trivy_secret_exceptions(trivy_ignore)]
    problems = [f"- `{entry.file.name}`: {problem}" for entry in exceptions for problem in entry.problems()]
    in_force = [entry for entry in exceptions if entry.in_force(today)]

    lines = [SUMMARY_HEADING, ""]
    if problems:
        lines += [f"**{_count(problems, 'invalid Exception')}:**", "", *problems, ""]
    if not sources:
        lines += ["No lockfiles found, so nothing was scanned.", ""]
    elif not findings:
        lines += [f"Scanned {_count(sources, 'lockfile')}; no vulnerabilities found.", ""]
    if failing:
        verb = "fails" if len(failing) == 1 else "fail"
        lines += _findings_table(f"**{_count(failing, 'finding')} {verb} the Scan.**", failing)
    if listed:
        lines += _findings_table(f"{_count(listed, 'finding')} listed without failing:", listed)
    if in_force:
        lines += [f"{_count(in_force, 'Exception')} in force:", "", *EXCEPTION_COLUMNS]
        lines += [f"| `{e.file.name}` | {e.id} | {_as_date(e.expiry)} | {e.reason} |" for e in in_force]
        lines.append("")
    return "\n".join(lines), 1 if failing or problems else 0


def _osv_exceptions(osv_config):
    for entry in osv_config.get("IgnoredVulns", []):
        yield _exception_entry(OSV_CONFIG, entry)
    for override in osv_config.get("PackageOverrides", []):
        if override.get("ignore") or override.get("vulnerability", {}).get("ignore"):
            yield PackageOverrideException(override.get("name", ""))


def _trivy_secret_exceptions(trivy_ignore):
    for entry in _yaml_section_entries(trivy_ignore, TRIVY_SECRETS_SECTION):
        yield _exception_entry(TRIVY_IGNORE, entry)


def _exception_entry(file, entry):
    return ExceptionEntry(file, entry.get("id", ""), entry.get(file.reason_key, ""), entry.get(file.expiry_key))


def _yaml_section_entries(text, section):
    """Read the block-style list of flat mappings under a top-level key of a YAML file.

    Supports what ``.trivyignore.yaml`` needs: ``- key: value`` items with
    scalar values, whose nested lists (such as ``paths``) are skipped.

    Raises:
        ValueError: The section uses flow style or another unsupported construct.
    """
    entries = []
    in_section = False
    key_indent = None
    for number, indent, content in _yaml_content_lines(text):
        if indent == 0 and not content.startswith("- "):
            in_section = _opens_block_section(number, content, section)
        elif in_section:
            key_indent = _read_entry_line(entries, number, indent, content, key_indent, section)
    return entries


def _yaml_content_lines(text):
    """Yield each line that isn't blank or a comment as its 1-based number, its indent and its stripped content."""
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.rstrip()
        content = line.lstrip()
        if content and not content.startswith("#"):
            yield number, len(line) - len(content), content


def _opens_block_section(number, content, section):
    """Whether a top-level key line opens ``section``.

    Raises:
        ValueError: It opens ``section`` with a value on the same line other than ``[]``.
    """
    key, _, value = content.partition(":")
    if key.strip() != section:
        return False
    if _scalar(value) not in ("", "[]"):
        raise ValueError(f"line {number}: write `{section}` as a block list")
    return True


def _read_entry_line(entries, number, indent, content, key_indent, section):
    """Add one line of ``section`` to ``entries``: a ``- key: value`` starts an entry, a ``key: value`` at its keys' indent extends it.

    Lines indented deeper than the entry's keys, such as a nested ``paths`` list, are skipped.

    Returns:
        The indent of the current entry's keys.

    Raises:
        ValueError: The line is neither a ``key: value`` nor the start of an entry, or uses flow style.
    """
    if content.startswith("- ") and (key_indent is None or indent < key_indent):
        item = content[2:].lstrip()
        key_indent = indent + len(content) - len(item)
        content = item
        entries.append({})
    elif indent != key_indent:
        return key_indent
    key, separator, value = content.partition(":")
    if not separator or not entries or key.startswith(("{", "[")):
        raise ValueError(f"line {number}: unsupported YAML in `{section}`: {content}")
    entries[-1][key.strip()] = _scalar(value)
    return key_indent


def _scalar(value):
    value = value.strip()
    if value[:1] in ("'", '"'):
        return value[1:value.rindex(value[0])] if value.count(value[0]) > 1 else value[1:]
    return value.partition(" #")[0].strip()


def _as_date(value):
    if value is None:
        return None
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    try:
        return datetime.date.fromisoformat(str(value))
    except ValueError:
        return None


def _findings(sources, root):
    for source in sources:
        for scanned in source["packages"]:
            package = scanned["package"]
            vulns_by_id = {vuln["id"]: vuln for vuln in scanned.get("vulnerabilities", [])}
            for group in scanned.get("groups", []):
                vulns = [vulns_by_id[id_] for id_ in group["ids"]]
                yield Finding(
                    package=package["name"],
                    version=package["version"],
                    ids=tuple(group["ids"]),
                    severity=_severity(group, vulns),
                    fixed_versions=_fixed_versions(vulns, package),
                    lockfile=os.path.relpath(source["source"]["path"], root) if root else source["source"]["path"],
                )


def _severity(group, vulns):
    if any(alias.startswith(MALICIOUS_ID_PREFIX) for alias in group["aliases"]):
        return MALICIOUS
    max_cvss_score = group["max_severity"]
    if max_cvss_score:
        return next(name for name, threshold in CVSS_THRESHOLDS if float(max_cvss_score) >= threshold)
    advisory_severities = {
        ADVISORY_SEVERITIES.get(str(vuln.get("database_specific", {}).get("severity", "")).upper())
        for vuln in vulns
    }
    return next((name for name in SEVERITY_ORDER if name in advisory_severities), UNKNOWN_SEVERITY)


def _fixed_versions(vulns, package):
    fixed = {
        event["fixed"]
        for vuln in vulns
        for affected in vuln.get("affected", [])
        if _same_package_name(affected["package"]["name"], package["name"])
        for range_ in affected.get("ranges", [])
        for event in range_.get("events", [])
        if "fixed" in event
    }
    return tuple(sorted(fixed))


def _same_package_name(advisory_name, lockfile_name):
    return _normalised(advisory_name) == _normalised(lockfile_name)


def _normalised(package_name):
    return PACKAGE_NAME_SEPARATORS.sub("-", package_name).lower()


def _count(items, noun):
    return f"{len(items)} {noun}{'' if len(items) == 1 else 's'}"


def _findings_table(caption, findings):
    return [caption, "", *FINDING_COLUMNS, *(_finding_row(finding) for finding in findings), ""]


def _finding_row(finding):
    return (
        f"| {finding.package} | {finding.version} | {', '.join(finding.ids)} | {finding.severity} "
        f"| {', '.join(finding.fixed_versions) or 'none'} | `{finding.lockfile}` |"
    )


def _read_if_present(path):
    file = Path(path)
    return file.read_text() if file.is_file() else ""


def main(argv=None):
    parser = argparse.ArgumentParser(description="Apply the Scan's policy to osv-scanner's results and the repo's Exceptions.")
    parser.add_argument("--results", required=True, help="osv-scanner's JSON results")
    parser.add_argument("--osv-config", default=OSV_CONFIG.name, help=f"osv-scanner's Exception file (default: {OSV_CONFIG.name})")
    parser.add_argument("--trivy-ignore", default=TRIVY_IGNORE.name, help=f"Trivy's Exception file (default: {TRIVY_IGNORE.name})")
    args = parser.parse_args(argv)

    try:
        results = json.loads(Path(args.results).read_text())
        osv_config = tomllib.loads(_read_if_present(args.osv_config))
        summary, exit_code = evaluate(results, osv_config, _read_if_present(args.trivy_ignore), datetime.date.today(), root=os.getcwd())
    except OSError as error:
        print(f"Couldn't read the Scan's inputs: {error}", file=sys.stderr)
        return 2
    except (tomllib.TOMLDecodeError, json.JSONDecodeError) as error:
        print(f"Couldn't parse the Scan's inputs: {error}", file=sys.stderr)
        return 2
    except ValueError as error:
        print(f"Couldn't read {TRIVY_IGNORE.name}: {error}", file=sys.stderr)
        return 2
    except KeyError as error:
        print(f"osv-scanner's results have an unexpected shape: {error!r}", file=sys.stderr)
        return 2

    print(summary)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())

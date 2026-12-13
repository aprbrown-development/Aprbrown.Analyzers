#!/usr/bin/env python3
"""Report where a repo's pipeline departs from the Pipeline workflow's shape.

    pipeline_check.py [--deviations FILE]

Run from the repo root. Reads every workflow in .github/workflows/, every
action.yml and action.yaml under .github/actions/, and the repo's scripts/lint
and scripts/format, prints a Markdown summary for
$GITHUB_STEP_SUMMARY and exits 1 when a rule finds something without a
Deviation or a Deviation is invalid, 2 when an input can't be read. A
Deviation file that doesn't exist means no Deviations. Needs PyYAML.
"""

import argparse
import re
import sys
import tomllib
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from functools import cached_property
from fnmatch import fnmatchcase
from pathlib import Path

import yaml

STANDARDS_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(STANDARDS_ROOT / ".github/actions/baseline-check"))

import baseline_check  # noqa: E402

SUMMARY_HEADING = "## Pipeline"
DEVIATIONS_FILE = baseline_check.DEVIATIONS_FILE
BASELINE_FILES = tuple(baseline_check.RULE_READERS)
WORKFLOWS_DIRECTORY = ".github/workflows"
WORKFLOW_SUFFIXES = (".yml", ".yaml")
ACTIONS_DIRECTORY = ".github/actions"
ACTION_FILES = ("action.yml", "action.yaml")
SCRIPTS = ("scripts/lint", "scripts/format")
EXECUTABLE_BITS = 0o111
BUILD = "build"
LINT = "lint"
GIT_DIFF = "git diff --exit-code"
RUNS_SCRIPTS_LINT = re.compile(r"(?<![\w./-])(\./)?scripts/lint(?![\w./-])")
MAIN = "main"
SCHEDULED_RUN_CRON = "17 3 * * 1"
MARKDOWN_PATHS = "**/*.md"
MARKDOWN_FILTERED_EVENTS = ("push", "pull_request")
PIPELINE_CONCURRENCY = {
    "group": "${{ github.workflow }}-${{ github.event_name }}-${{ github.event.pull_request.number || github.ref }}",
    "cancel-in-progress": "${{ github.event_name == 'pull_request' }}",
}
SHARED_WORKFLOW = re.compile(r"aprbrown-development/Standards/\.github/workflows/(?P<name>[^@]+)@.+")
SONAR_ACTION = re.compile(r"aprbrown-development/Standards/\.github/actions/(?P<name>sonar-begin|sonar-end)@.+")
COMMIT_SHA = re.compile(r"[0-9a-f]{40}")
STANDARDS_REFERENCE = re.compile(r"aprbrown-development/Standards[/@]", re.IGNORECASE)
VERSION_COMMENT = re.compile(r"[\s,}\]]*\s#\s*v\d+\.\d+\.\d+\s*")
BLOCK_SCALAR_STYLES = ("|", ">")
LOCAL_PREFIX = "./"
DOCKER_PREFIX = "docker://"
EXACT_TAG = re.compile(r"v(?P<major>\d+)\.(?P<minor>\d+)\.(?P<patch>\d+)(?:-rc\.(?P<candidate>\d+))?")
DOCKER_DIGEST = re.compile(r"@sha256:[0-9a-f]{64}$")
FINDING_COLUMNS = ("| File | Rule | Finding |", "|---|---|---|")
DEVIATION_COLUMNS = ("| File | Rule | Finding | Reason |", "|---|---|---|---|")
PIPELINE_SCOPE = "the Pipeline workflow"
WORKFLOW_SCOPE = "any workflow"
PINNED_SCOPE = "any workflow or action"
PIPELINE_WORKFLOW_RULE = "pipeline workflow"
BUILD_AND_SCAN_RULE = "build and scan"
WAITS_ON_BUILD_AND_SCAN_RULE = "waits on build and scan"
TEST_COVERAGE_RULE = "test-coverage"
SONAR_RULE = "sonar"
LINT_RULE = "lint"
COMPARE_RULE = "compare"
CONCURRENCY_RULE = "concurrency"
SCHEDULED_RUN_RULE = "scheduled run"
MARKDOWN_PATHS_IGNORE_RULE = "markdown paths-ignore"
CLEANUP_RULE = "cleanup"
HAND_WRITTEN_SONAR_RULE = "hand-written sonar"
THIRD_PARTY_PIN_RULE = "third-party pin"
DOCKER_PIN_RULE = "docker pin"
STANDARDS_TAG_RULE = "standards tag"


@dataclass(frozen=True)
class Stage:
    """A stage of the pipeline: the Shared workflow a calling repo's job calls, and the id a mirroring repo's job has."""

    shared_workflow: str
    job_id: str


SCAN = Stage("scan.yml", "scan")
TEST_COVERAGE = Stage("test-coverage.yml", "test-coverage")
SONAR = Stage("sonar.yml", "sonarqube")
COMPARE = Stage("sonar-pr-compare.yml", "compare")
CLEANUP = Stage("sonar-pr-cleanup.yml", "delete-pr-project")
BASELINE = Stage("baseline-check.yml", "baseline")


@dataclass(frozen=True)
class Workflow:
    """A workflow file: its path from the repo root, its raw text, and that text parsed by PyYAML."""

    path: str
    text: str
    data: dict

    @classmethod
    def parse(cls, path, text):
        """Parse ``text``, the workflow at ``path``, raising ``yaml.YAMLError`` when it isn't YAML."""
        data = yaml.safe_load(text)
        return cls(path, text, data if isinstance(data, dict) else {})

    @property
    def triggers(self):
        """Mapping of each event the workflow runs on to its configuration, ``None`` when it has none.

        YAML 1.1 reads an unquoted ``on`` key as ``True``, so both keys are read.
        """
        on = self.data.get(True, self.data.get("on"))
        if isinstance(on, str):
            return {on: None}
        if isinstance(on, list):
            return {str(event): None for event in on}
        return on if isinstance(on, dict) else {}

    @property
    def jobs(self):
        """Mapping of each job's id to its definition; a job that isn't a mapping reads as empty."""
        jobs = self.data.get("jobs")
        if not isinstance(jobs, dict):
            return {}
        return {job_id: job if isinstance(job, dict) else {} for job_id, job in jobs.items()}

    def jobs_calling(self, shared_workflow):
        """The ids of the jobs calling Standards' ``shared_workflow``, such as ``scan.yml``, at any ref."""
        return [job_id for job_id, job in self.jobs.items() if _called_shared_workflow(job) == shared_workflow]

    def needs(self, job_id):
        """The ids the job's ``needs:`` names directly."""
        needs = self.jobs.get(job_id, {}).get("needs") or []
        return [needs] if isinstance(needs, str) else [str(need) for need in needs]

    def steps(self, job_id):
        """The job's steps; a step that isn't a mapping reads as empty."""
        steps = self.jobs.get(job_id, {}).get("steps")
        return [step if isinstance(step, dict) else {} for step in steps] if isinstance(steps, list) else []

    @cached_property
    def references(self):
        """Every ``uses:`` in the workflow, a job's or a step's, as a ``Reference``."""
        jobs = _mapping_value(yaml.compose(self.text), "jobs")
        return _references(self, [
            node
            for job in _mapping_values(jobs)
            for node in (_mapping_value(job, "uses"), *_step_uses(_mapping_value(job, "steps")))
        ])

    def waits_on(self, job_id):
        """The ids of every job the job's ``needs:`` chain reaches, directly or transitively."""
        reached = set()
        pending = self.needs(job_id)
        while pending:
            need = pending.pop()
            if need not in reached:
                reached.add(need)
                pending += self.needs(need)
        return reached


@dataclass(frozen=True)
class Action:
    """An action file under the repo's own ``.github/actions/``: its path from the repo root and its raw text."""

    path: str
    text: str

    @classmethod
    def parse(cls, path, text):
        """Read ``text``, the action at ``path``, raising ``yaml.YAMLError`` when it isn't YAML."""
        yaml.compose(text)
        return cls(path, text)

    @cached_property
    def references(self):
        """Every ``uses:`` among the action's steps, and a Docker action's ``image``, as a ``Reference``."""
        runs = _mapping_value(yaml.compose(self.text), "runs")
        image = _mapping_value(runs, "image")
        docker_image = [image] if isinstance(image, yaml.ScalarNode) and image.value.startswith(DOCKER_PREFIX) else []
        return _references(self, [*_step_uses(_mapping_value(runs, "steps")), *docker_image])


@dataclass(frozen=True)
class Reference:
    """A ``uses:`` value: the file and 1-based line it's on, what it names, and the rest of its line after it."""

    file: str
    line: int
    target: str
    trailing: str

    @property
    def label(self):
        """Where the reference is and what it names, as the start of a Markdown sentence."""
        return f"Line {self.line} uses `{self.target}`"

    @property
    def ref(self):
        """The tag, branch or SHA after the target's last ``@``; the whole target when it has none."""
        return self.target.rpartition("@")[2]


@dataclass(frozen=True)
class Repo:
    """What the pipeline check reads from a repo.

    ``scripts`` maps each script's path to ``True`` when it is executable,
    ``False`` when it isn't, and ``None`` when the repo doesn't have it.
    ``actions`` holds the action files under the repo's own ``.github/actions/``.
    """

    workflows: tuple
    scripts: dict
    actions: tuple = ()

    @property
    def workflow_paths(self):
        """The path of each workflow the check reads."""
        return {workflow.path for workflow in self.workflows}

    @property
    def action_paths(self):
        """The path of each action file the check reads."""
        return {action.path for action in self.actions}


@dataclass(frozen=True)
class Recognition:
    """How the check recognises a stage's job: by the Shared workflow it calls, or by its id in a mirroring repo.

    A mirroring repo writes the Shared workflows out in its own Pipeline workflow,
    because it can't call them, and declares a Deviation from the ``pipeline workflow`` rule.
    """

    mirroring: bool

    @classmethod
    def of(cls, repo, deviations):
        """The recognition for ``repo``: mirroring when one of ``deviations`` switches it on and no workflow calls ``scan.yml``."""
        switched_on = any(deviation.is_mirroring_switch for deviation in deviations)
        return MIRRORING if switched_on and not CALLING.workflows_with(repo, SCAN) else CALLING

    def jobs(self, workflow, stage):
        """The ids of the ``workflow``'s jobs for ``stage``."""
        if self.mirroring:
            return [stage.job_id] if stage.job_id in workflow.jobs else []
        return workflow.jobs_calling(stage.shared_workflow)

    def workflows_with(self, repo, stage):
        """The ``repo``'s workflows holding a job for ``stage``."""
        return [workflow for workflow in repo.workflows if self.jobs(workflow, stage)]

    def no_job(self, stage):
        """The sentence for a Pipeline workflow with no job for ``stage``."""
        return f"No job is named `{stage.job_id}`." if self.mirroring else f"No job calls `{stage.shared_workflow}`."

    def no_workflow(self, stage):
        """The sentence for a repo with no workflow holding a job for ``stage``."""
        if self.mirroring:
            return f"No workflow has a job named `{stage.job_id}`."
        return f"No workflow calls `{stage.shared_workflow}`."

    def several_workflows(self, stage, workflows):
        """The sentence for a repo with more than one workflow holding a job for ``stage``, naming ``workflows``."""
        named = ", ".join(f"`{workflow.path}`" for workflow in workflows)
        if self.mirroring:
            return f"More than one workflow has a job named `{stage.job_id}`: {named}."
        return f"More than one workflow calls `{stage.shared_workflow}`: {named}."


CALLING = Recognition(mirroring=False)
MIRRORING = Recognition(mirroring=True)


@dataclass(frozen=True)
class Finding:
    """Something a rule found: the file it's in, the rule's id, and a sentence saying what."""

    file: str
    rule: str
    message: str

    def row(self, *extra_cells):
        """The finding as a row of the summary's table, followed by ``extra_cells``."""
        return "| " + " | ".join([f"`{self.file}`", f"`{self.rule}`", self.message, *extra_cells]) + " |"


@dataclass(frozen=True)
class Rule:
    """A pipeline rule: its id as the summary prints it, where it reports, and the check yielding its findings.

    A rule scoped to ``PIPELINE_SCOPE`` checks the Pipeline workflow, and runs
    only when the repo has exactly one; ``check`` then takes that ``Workflow``.
    Any other rule's ``check`` takes the ``Repo``, and its scope is
    ``WORKFLOW_SCOPE``, for findings in any workflow, ``PINNED_SCOPE``, for
    findings in any workflow or action, or the one path it reports on. Every
    ``check`` also takes the repo's ``Recognition``, to find a stage's job. A
    ``repo_wide`` rule also reports on ``.github/workflows``, for a finding spanning files.
    """

    id: str
    scope: str
    check: Callable[[Repo | Workflow, Recognition], Iterable[Finding]]
    repo_wide: bool = False

    def findings(self, repo, pipeline, recognition):
        """Yield the rule's findings in ``repo``, whose Pipeline workflow is ``pipeline`` or ``None``.

        Args:
            repo: The ``Repo`` to check.
            pipeline: The repo's Pipeline workflow, or ``None`` when it has no single one.
            recognition: The ``Recognition`` that finds each stage's job in the repo.
        """
        if self.scope != PIPELINE_SCOPE:
            yield from self.check(repo, recognition)
        elif pipeline is not None:
            yield from self.check(pipeline, recognition)

    def reports_on(self, file, repo, pipeline):
        """Whether a finding of the rule can be in ``file``, when ``repo``'s Pipeline workflow is ``pipeline`` or ``None``.

        With no single Pipeline workflow, a Pipeline workflow rule can report on any workflow.
        """
        if self.repo_wide and file == WORKFLOWS_DIRECTORY:
            return True
        if self.scope == PIPELINE_SCOPE and pipeline is not None:
            return file == pipeline.path
        if self.scope == PINNED_SCOPE:
            return file in repo.workflow_paths | repo.action_paths
        if self.scope in (PIPELINE_SCOPE, WORKFLOW_SCOPE):
            return file in repo.workflow_paths
        return file == self.scope


@dataclass(frozen=True)
class Deviation:
    """A finding the repo declares intentional: one rule in a file, or every rule of a script when ``rule`` is ``None``."""

    file: str
    rule: str | None
    reason: str

    @property
    def is_whole_file(self):
        """Whether the Deviation covers every rule of its file rather than one."""
        return self.rule is None

    @property
    def label(self):
        """The file and rule the Deviation names, as Markdown."""
        return f"`{self.file}`" if self.is_whole_file else f"`{self.file}` `{self.rule}`"

    @property
    def is_mirroring_switch(self):
        """Whether the Deviation, from the ``pipeline workflow`` rule with a reason, makes its repo a mirroring repo."""
        return self.file == WORKFLOWS_DIRECTORY and self.rule == PIPELINE_WORKFLOW_RULE and bool(self.reason)

    def problems(self, repo, pipeline, recognition):
        """Yield a sentence for each rule the Deviation breaks: a file and rule the check reads, and a reason.

        A mirroring repo's switch also breaks one when the repo has no single
        workflow with a ``scan`` job, so the rules on the Pipeline workflow can't run.

        Args:
            repo: The ``Repo`` the Deviation is declared in.
            pipeline: The repo's Pipeline workflow, or ``None`` when it has no single one.
            recognition: The ``Recognition`` that found ``pipeline``.
        """
        if recognition.mirroring and self.is_mirroring_switch and pipeline is None:
            yield self._scan_job_problem(repo)
        if not any(rule.reports_on(self.file, repo, pipeline) for rule in RULES):
            yield f"{self.label} names no file the pipeline or baseline check reads."
        elif self.is_whole_file and self.file not in SCRIPTS:
            yield f"{self.label} names no `rule`, which a workflow's or action's Deviation must."
        elif not self.is_whole_file and self.rule not in RULES_BY_ID:
            yield f"{self.label} names no pipeline rule."
        elif not self.is_whole_file and not RULES_BY_ID[self.rule].reports_on(self.file, repo, pipeline):
            yield f"{self.label} names no pipeline rule of that file."
        if not self.reason:
            yield f"{self.label} has no `reason`."

    def covers(self, finding):
        """Whether the Deviation declares ``finding`` intentional."""
        return self.file == finding.file and (self.is_whole_file or self.rule == finding.rule)

    def _scan_job_problem(self, repo):
        candidates = MIRRORING.workflows_with(repo, SCAN)
        why = MIRRORING.several_workflows(SCAN, candidates) if candidates else MIRRORING.no_workflow(SCAN)
        return f"{self.label} makes the repo a mirroring repo, but: {why}"


def evaluate(repo, deviations):
    """Decide whether the repo's pipeline has the Pipeline workflow's shape, or declares a Deviation from it.

    A Deviation naming a Baseline file is the baseline check's, and is skipped.
    A Deviation from the ``pipeline workflow`` rule, when no workflow calls
    ``scan.yml``, makes the repo a mirroring repo, whose stages are found by job id.

    Args:
        repo: The ``Repo`` to check.
        deviations: The repo's Deviation file, decoded by ``tomllib``; empty when absent.

    Returns:
        A ``(summary, exit_code)`` pair: the Markdown summary, and 1 when a rule
        finds something without a valid Deviation or a Deviation is invalid, otherwise 0.
    """
    declared = [
        Deviation(entry.get("file", ""), entry.get("rule"), entry.get("reason", ""))
        for entry in deviations.get("deviations", [])
        if entry.get("file", "") not in BASELINE_FILES
    ]
    recognition = Recognition.of(repo, declared)
    pipeline = _pipeline_workflow(repo, recognition)
    problems_by_deviation = {deviation: list(deviation.problems(repo, pipeline, recognition)) for deviation in declared}
    problems = [f"- {problem}" for found in problems_by_deviation.values() for problem in found]
    valid = [deviation for deviation, found in problems_by_deviation.items() if not found]
    findings = [finding for rule in RULES for finding in rule.findings(repo, pipeline, recognition)]
    in_force = {
        finding: deviation.reason
        for finding in findings
        for deviation in valid
        if deviation.covers(finding)
    }
    undeclared = [finding for finding in findings if finding not in in_force]
    unneeded = [
        deviation
        for deviation in valid
        if not any(deviation.covers(finding) for finding in findings)
        and not (pipeline is None and _scope_of(deviation) == PIPELINE_SCOPE)
    ]

    lines = [SUMMARY_HEADING, ""]
    if problems:
        lines += [f"**{_count(problems, 'invalid Deviation')}:**", "", *problems, ""]
    if undeclared:
        lines += [f"**{_count(undeclared, 'finding')} without a Deviation.**", "", *FINDING_COLUMNS]
        lines += [finding.row() for finding in undeclared]
        lines.append("")
    elif not in_force:
        lines += ["The pipeline has every rule's shape.", ""]
    if in_force:
        lines += [f"{_count(in_force, 'Deviation')} in force:", "", *DEVIATION_COLUMNS]
        lines += [finding.row(reason) for finding, reason in in_force.items()]
        lines.append("")
    if unneeded:
        pronoun = "it" if len(unneeded) == 1 else "them"
        lines += [f"{_count(unneeded, 'Deviation')} the repo no longer needs; remove {pronoun}:", ""]
        lines += [f"- {deviation.label}" for deviation in unneeded]
        lines.append("")
    return "\n".join(lines), 1 if problems or undeclared else 0


def _scope_of(deviation):
    rule = RULES_BY_ID.get(deviation.rule)
    return rule and rule.scope


def _pipeline_workflow(repo, recognition):
    candidates = recognition.workflows_with(repo, SCAN)
    return candidates[0] if len(candidates) == 1 else None


def _pipeline_workflow_findings(repo, _recognition):
    """Yield a finding unless exactly one workflow calls ``scan.yml``, in a mirroring repo too, whose Deviation covers it."""
    candidates = CALLING.workflows_with(repo, SCAN)
    if not candidates:
        yield Finding(WORKFLOWS_DIRECTORY, PIPELINE_WORKFLOW_RULE, CALLING.no_workflow(SCAN))
    elif len(candidates) > 1:
        yield Finding(WORKFLOWS_DIRECTORY, PIPELINE_WORKFLOW_RULE, CALLING.several_workflows(SCAN, candidates))


def _build_and_scan_findings(pipeline, recognition):
    scan = _scan_job(pipeline, recognition)
    if BUILD not in pipeline.jobs:
        yield Finding(pipeline.path, BUILD_AND_SCAN_RULE, f"No job is named `{BUILD}`.")
        return
    if scan in pipeline.waits_on(BUILD):
        yield Finding(pipeline.path, BUILD_AND_SCAN_RULE, f"`{BUILD}` needs the Scan job, `{scan}`.")
    if BUILD in pipeline.waits_on(scan):
        yield Finding(pipeline.path, BUILD_AND_SCAN_RULE, f"The Scan job, `{scan}`, needs `{BUILD}`.")


def _waits_on_build_and_scan_findings(pipeline, recognition):
    first_stage = [job_id for job_id in (BUILD, _scan_job(pipeline, recognition)) if job_id in pipeline.jobs]
    exempt = {
        *first_stage,
        *(need for job_id in first_stage for need in pipeline.waits_on(job_id)),
        *recognition.jobs(pipeline, BASELINE),
        *recognition.jobs(pipeline, CLEANUP),
    }
    for job_id in pipeline.jobs:
        if job_id in exempt:
            continue
        missing = [stage for stage in first_stage if stage not in pipeline.waits_on(job_id)]
        if missing:
            yield Finding(pipeline.path, WAITS_ON_BUILD_AND_SCAN_RULE, f"`{job_id}` doesn't wait on {_either(missing)}.")


def _test_coverage_findings(pipeline, recognition):
    if not recognition.jobs(pipeline, TEST_COVERAGE):
        yield Finding(pipeline.path, TEST_COVERAGE_RULE, recognition.no_job(TEST_COVERAGE))


def _sonar_findings(pipeline, recognition):
    sonar_jobs = recognition.jobs(pipeline, SONAR)
    if not sonar_jobs:
        yield Finding(pipeline.path, SONAR_RULE, recognition.no_job(SONAR))
    required = [BUILD, _scan_job(pipeline, recognition), *recognition.jobs(pipeline, TEST_COVERAGE)]
    for job_id in sonar_jobs:
        missing = [need for need in required if need not in pipeline.needs(job_id)]
        if missing:
            yield Finding(pipeline.path, SONAR_RULE, f"`{job_id}` doesn't need {_either(missing)} directly.")


def _lint_findings(pipeline, recognition):
    if LINT not in pipeline.jobs:
        yield Finding(pipeline.path, LINT_RULE, f"No job is named `{LINT}`.")
        return
    missing = [need for need in (BUILD, _scan_job(pipeline, recognition)) if need not in pipeline.needs(LINT)]
    if missing:
        yield Finding(pipeline.path, LINT_RULE, f"`{LINT}` doesn't need {_either(missing)} directly.")
    runs = [str(step.get("run", "")) for step in pipeline.steps(LINT)]
    if not any(RUNS_SCRIPTS_LINT.search(run) for run in runs):
        yield Finding(pipeline.path, LINT_RULE, f"No step of `{LINT}` runs `scripts/lint`.")
    if not runs or runs[-1].strip() != GIT_DIFF:
        yield Finding(pipeline.path, LINT_RULE, f"The last step of `{LINT}` doesn't run `{GIT_DIFF}`.")


def _compare_findings(pipeline, recognition):
    compare_jobs = recognition.jobs(pipeline, COMPARE)
    if not compare_jobs:
        yield Finding(pipeline.path, COMPARE_RULE, recognition.no_job(COMPARE))
    sonar_jobs = recognition.jobs(pipeline, SONAR)
    for job_id in compare_jobs:
        if sonar_jobs and not set(sonar_jobs) & set(pipeline.needs(job_id)):
            yield Finding(pipeline.path, COMPARE_RULE, f"`{job_id}` doesn't need the Sonar job, `{sonar_jobs[0]}`.")


def _concurrency_findings(pipeline, _recognition):
    concurrency = pipeline.data.get("concurrency")
    block = {key: _normalised(concurrency.get(key)) for key in PIPELINE_CONCURRENCY} if isinstance(concurrency, dict) else None
    if block != PIPELINE_CONCURRENCY:
        yield Finding(pipeline.path, CONCURRENCY_RULE, "The workflow's `concurrency:` isn't the Pipeline workflow's block.")


def _scheduled_run_findings(pipeline, _recognition):
    if not _runs_on_push_to_main(pipeline):
        yield Finding(pipeline.path, SCHEDULED_RUN_RULE, f"The workflow doesn't run on push to `{MAIN}`.")
    schedule = pipeline.triggers.get("schedule")
    entries = schedule if isinstance(schedule, list) else []
    if SCHEDULED_RUN_CRON not in (_normalised(entry.get("cron")) for entry in entries if isinstance(entry, dict)):
        yield Finding(pipeline.path, SCHEDULED_RUN_RULE, f"The workflow has no `schedule` with `cron: '{SCHEDULED_RUN_CRON}'`.")


def _markdown_paths_ignore_findings(pipeline, _recognition):
    for event in MARKDOWN_FILTERED_EVENTS:
        if event not in pipeline.triggers:
            continue
        filters = pipeline.triggers[event]
        paths_ignore = filters.get("paths-ignore") if isinstance(filters, dict) else None
        if MARKDOWN_PATHS not in _patterns(paths_ignore):
            yield Finding(pipeline.path, MARKDOWN_PATHS_IGNORE_RULE, f"The `{event}` trigger has no `paths-ignore: ['{MARKDOWN_PATHS}']`.")


def _cleanup_findings(repo, recognition):
    if not recognition.workflows_with(repo, CLEANUP):
        yield Finding(WORKFLOWS_DIRECTORY, CLEANUP_RULE, recognition.no_workflow(CLEANUP))


def _hand_written_sonar_findings(repo, _recognition):
    for workflow in repo.workflows:
        for job_id in workflow.jobs:
            for step in workflow.steps(job_id):
                match = SONAR_ACTION.fullmatch(str(step.get("uses", "")))
                if match:
                    message = f"`{job_id}` uses `{match.group('name')}`; use `sonar.yml`."
                    yield Finding(workflow.path, HAND_WRITTEN_SONAR_RULE, message)


def _third_party_pin_findings(repo, _recognition):
    for reference in _references_in(repo):
        if not _is_third_party(reference.target):
            continue
        if not COMMIT_SHA.fullmatch(reference.ref):
            yield Finding(reference.file, THIRD_PARTY_PIN_RULE, f"{reference.label}, not pinned by full commit SHA.")
        elif not VERSION_COMMENT.fullmatch(reference.trailing):
            yield Finding(reference.file, THIRD_PARTY_PIN_RULE, f"{reference.label} without a `# vX.Y.Z` comment.")


def _docker_pin_findings(repo, _recognition):
    for reference in _references_in(repo):
        if reference.target.startswith(DOCKER_PREFIX) and not DOCKER_DIGEST.search(reference.target):
            yield Finding(reference.file, DOCKER_PIN_RULE, f"{reference.label}, not pinned by `@sha256:` digest.")


def _standards_tag_findings(repo, _recognition):
    tags = set()
    for reference in _references_in(repo):
        if not STANDARDS_REFERENCE.match(reference.target):
            continue
        if EXACT_TAG.fullmatch(reference.ref):
            tags.add(reference.ref)
        else:
            yield Finding(reference.file, STANDARDS_TAG_RULE, f"{reference.label}, not an exact `@vX.Y.Z` or `@vX.Y.Z-rc.N` tag.")
    if len(tags) > 1:
        named = ", ".join(f"`{tag}`" for tag in sorted(tags, key=_version))
        yield Finding(WORKFLOWS_DIRECTORY, STANDARDS_TAG_RULE, f"Standards references name more than one tag: {named}.")


def _version(tag):
    match = EXACT_TAG.fullmatch(tag)
    release = tuple(int(match[name]) for name in ("major", "minor", "patch"))
    candidate = match["candidate"]
    is_release = candidate is None
    return (*release, is_release, int(candidate or 0))


def _references_in(repo):
    return [reference for file in (*repo.workflows, *repo.actions) for reference in file.references]


def _is_third_party(target):
    return not target.startswith((LOCAL_PREFIX, DOCKER_PREFIX)) and not STANDARDS_REFERENCE.match(target)


def _script_findings(script):
    def findings(repo, _recognition):
        if repo.scripts.get(script) is None:
            yield Finding(script, script, f"The repo has no `{script}`.")
        elif not repo.scripts[script]:
            yield Finding(script, script, f"`{script}` isn't executable.")

    return findings


def _references(file, nodes):
    lines = file.text.splitlines()
    return [
        Reference(file.path, node.start_mark.line + 1, node.value, _rest_of_line(lines, node))
        for node in nodes
        if isinstance(node, yaml.ScalarNode)
    ]


def _rest_of_line(lines, node):
    if node.style in BLOCK_SCALAR_STYLES:
        return ""
    return lines[node.end_mark.line][node.end_mark.column:]


def _mapping_value(node, key):
    if not isinstance(node, yaml.MappingNode):
        return None
    return next((value for name, value in node.value if isinstance(name, yaml.ScalarNode) and name.value == key), None)


def _mapping_values(node):
    return [value for _, value in node.value] if isinstance(node, yaml.MappingNode) else []


def _step_uses(steps):
    items = steps.value if isinstance(steps, yaml.SequenceNode) else []
    return [_mapping_value(item, "uses") for item in items]


def _runs_on_push_to_main(workflow):
    if "push" not in workflow.triggers:
        return False
    push = workflow.triggers["push"]
    filters = push if isinstance(push, dict) else {}
    if "branches" in filters:
        return _branch_patterns_match_main(filters["branches"])
    if "branches-ignore" in filters:
        return not any(fnmatchcase(MAIN, pattern) for pattern in _patterns(filters["branches-ignore"]))
    return "tags" not in filters and "tags-ignore" not in filters


def _branch_patterns_match_main(patterns):
    """Apply GitHub's ``branches`` filter to main: a later pattern wins, and a ``!`` pattern excludes."""
    matches = False
    for pattern in _patterns(patterns):
        if pattern.startswith("!"):
            matches = matches and not fnmatchcase(MAIN, pattern[1:])
        elif fnmatchcase(MAIN, pattern):
            matches = True
    return matches


def _patterns(value):
    return [value] if isinstance(value, str) else [str(pattern) for pattern in value or []]


def _normalised(value):
    return " ".join(str(value).split()) if value is not None else None


def _either(job_ids):
    return " or ".join(f"`{job_id}`" for job_id in job_ids)


def _scan_job(pipeline, recognition):
    return recognition.jobs(pipeline, SCAN)[0]


def _called_shared_workflow(job):
    match = SHARED_WORKFLOW.fullmatch(str(job.get("uses", "")))
    return match and match.group("name")


def _count(items, noun):
    return f"{len(items)} {noun}{'' if len(items) == 1 else 's'}"


RULES = (
    Rule(PIPELINE_WORKFLOW_RULE, WORKFLOWS_DIRECTORY, _pipeline_workflow_findings),
    Rule(BUILD_AND_SCAN_RULE, PIPELINE_SCOPE, _build_and_scan_findings),
    Rule(WAITS_ON_BUILD_AND_SCAN_RULE, PIPELINE_SCOPE, _waits_on_build_and_scan_findings),
    Rule(TEST_COVERAGE_RULE, PIPELINE_SCOPE, _test_coverage_findings),
    Rule(SONAR_RULE, PIPELINE_SCOPE, _sonar_findings),
    Rule(LINT_RULE, PIPELINE_SCOPE, _lint_findings),
    Rule(COMPARE_RULE, PIPELINE_SCOPE, _compare_findings),
    Rule(CONCURRENCY_RULE, PIPELINE_SCOPE, _concurrency_findings),
    Rule(SCHEDULED_RUN_RULE, PIPELINE_SCOPE, _scheduled_run_findings),
    Rule(MARKDOWN_PATHS_IGNORE_RULE, PIPELINE_SCOPE, _markdown_paths_ignore_findings),
    Rule(CLEANUP_RULE, WORKFLOWS_DIRECTORY, _cleanup_findings),
    Rule(HAND_WRITTEN_SONAR_RULE, WORKFLOW_SCOPE, _hand_written_sonar_findings),
    Rule(THIRD_PARTY_PIN_RULE, PINNED_SCOPE, _third_party_pin_findings),
    Rule(DOCKER_PIN_RULE, PINNED_SCOPE, _docker_pin_findings),
    Rule(STANDARDS_TAG_RULE, PINNED_SCOPE, _standards_tag_findings, repo_wide=True),
    *(Rule(script, script, _script_findings(script)) for script in SCRIPTS),
)
RULES_BY_ID = {rule.id: rule for rule in RULES}


def read_repo(root):
    """Read the workflows, actions and scripts the pipeline check reads from the repo checked out at ``root``.

    Returns:
        A ``Repo`` of every workflow in ``.github/workflows/``, every ``action.yml`` and ``action.yaml`` under
        ``.github/actions/``, and whether ``scripts/lint`` and ``scripts/format`` exist and are executable,
        each file named by its path from ``root``.

    Raises:
        OSError: A file can't be read.
        yaml.YAMLError: A workflow or action isn't YAML.
    """
    return Repo(_read_workflows(root), {script: _script_state(root / script) for script in SCRIPTS}, _read_actions(root))


def _read_workflows(root):
    directory = root / WORKFLOWS_DIRECTORY
    paths = sorted(path for path in directory.glob("*") if path.suffix in WORKFLOW_SUFFIXES and path.is_file())
    return tuple(Workflow.parse(_path_from(root, path), path.read_text()) for path in paths)


def _read_actions(root):
    paths = sorted(path for path in (root / ACTIONS_DIRECTORY).rglob("*") if path.name in ACTION_FILES and path.is_file())
    return tuple(Action.parse(_path_from(root, path), path.read_text()) for path in paths)


def _path_from(root, path):
    return path.relative_to(root).as_posix()


def _script_state(file):
    return bool(file.stat().st_mode & EXECUTABLE_BITS) if file.is_file() else None


def _read_if_present(path):
    file = Path(path)
    return file.read_text() if file.is_file() else None


def main(argv=None):
    parser = argparse.ArgumentParser(description="Report where the repo's pipeline departs from the Pipeline workflow's shape.")
    parser.add_argument("--deviations", default=DEVIATIONS_FILE, help=f"the repo's Deviation file (default: {DEVIATIONS_FILE})")
    args = parser.parse_args(argv)

    try:
        repo = read_repo(Path("."))
        deviations = tomllib.loads(_read_if_present(args.deviations) or "")
    except OSError as error:
        print(f"Couldn't read the pipeline check's inputs: {error}", file=sys.stderr)
        return 2
    except yaml.YAMLError as error:
        print(f"Couldn't parse a workflow or action: {error}", file=sys.stderr)
        return 2
    except tomllib.TOMLDecodeError as error:
        print(f"Couldn't parse {args.deviations}: {error}", file=sys.stderr)
        return 2

    summary, exit_code = evaluate(repo, deviations)
    print(summary)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())

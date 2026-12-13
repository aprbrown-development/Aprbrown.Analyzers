import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path

from pipeline_check import STANDARDS_ROOT, Repo, Workflow, evaluate, main

CI = ".github/workflows/ci.yml"
PIPELINE = """\
name: ci
on:
  push:
    branches: [main]
    paths-ignore: ['**/*.md']
  pull_request:
    types: [opened, synchronize, reopened, closed]
    paths-ignore: ['**/*.md']
  schedule:
    - cron: '17 3 * * 1'
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name }}-${{ github.event.pull_request.number || github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - run: make
  scan:
    uses: aprbrown-development/Standards/.github/workflows/scan.yml@v1.4.0
  baseline:
    uses: aprbrown-development/Standards/.github/workflows/baseline-check.yml@v1.4.0
  lint:
    needs: [build, scan]
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      - run: scripts/lint
      - run: git diff --exit-code
  test-coverage:
    needs: [build, scan]
    uses: aprbrown-development/Standards/.github/workflows/test-coverage.yml@v1.4.0
  sonarqube:
    needs: [build, scan, test-coverage]
    uses: aprbrown-development/Standards/.github/workflows/sonar.yml@v1.4.0
  compare:
    needs: sonarqube
    uses: aprbrown-development/Standards/.github/workflows/sonar-pr-compare.yml@v1.4.0
  delete-pr-project:
    uses: aprbrown-development/Standards/.github/workflows/sonar-pr-cleanup.yml@v1.4.0
"""
EXECUTABLE_SCRIPTS = {"scripts/lint": True, "scripts/format": True}
MIRRORED_STARTER_CI = Path(__file__).parent / "starter-ci.yml"
STANDARDS_STARTER_CI = STANDARDS_ROOT / "starter/ci.yml"


def starter_ci():
    """The starter Pipeline workflow: a mirroring repo's copy beside these tests, else Standards' own."""
    return MIRRORED_STARTER_CI if MIRRORED_STARTER_CI.is_file() else STANDARDS_STARTER_CI


def run(workflows, scripts=None, deviations=None):
    repo = Repo(tuple(Workflow.parse(path, text) for path, text in workflows.items()), scripts or EXECUTABLE_SCRIPTS)
    return evaluate(repo, deviations or {})


def write_script(repo, name, mode=0o755):
    script = repo / name
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text("#!/usr/bin/env bash\n")
    script.chmod(mode)


class StarterTests(unittest.TestCase):
    def test_starter_ci_with_executable_scripts_has_no_findings(self):
        repo = Path(self.enterContext(tempfile.TemporaryDirectory()))
        (repo / ".github/workflows").mkdir(parents=True)
        (repo / ".github/workflows/ci.yml").write_text(starter_ci().read_text())
        write_script(repo, "scripts/lint")
        write_script(repo, "scripts/format")
        output = io.StringIO()

        with contextlib.chdir(repo), contextlib.redirect_stdout(output):
            exit_code = main([])

        self.assertEqual(exit_code, 0, output.getvalue())
        self.assertIn("The pipeline has every rule's shape.", output.getvalue())


class PipelineWorkflowTests(unittest.TestCase):
    def test_pipeline_with_every_rules_shape_passes(self):
        summary, exit_code = run({CI: PIPELINE})

        self.assertEqual(exit_code, 0, summary)

    def test_no_workflow_calling_scan_fails(self):
        without_scan = PIPELINE.replace("scan.yml", "osv.yml")

        summary, exit_code = run({CI: without_scan})

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 finding without a Deviation.**", summary)
        self.assertIn("| `.github/workflows` | `pipeline workflow` | No workflow calls `scan.yml`. |", summary)

    def test_two_workflows_calling_scan_fail_naming_both(self):
        summary, exit_code = run({CI: PIPELINE, ".github/workflows/nightly.yml": PIPELINE})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows` | `pipeline workflow` | More than one workflow calls `scan.yml`: "
            "`.github/workflows/ci.yml`, `.github/workflows/nightly.yml`. |",
            summary,
        )


class BuildAndScanTests(unittest.TestCase):
    def test_no_build_job_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("  build:\n", "  compile:\n")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `build and scan` | No job is named `build`. |", summary)

    def test_build_needing_the_scan_job_fails(self):
        build_after_scan = PIPELINE.replace("  build:\n", "  build:\n    needs: scan\n")

        summary, exit_code = run({CI: build_after_scan})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `build and scan` | `build` needs the Scan job, `scan`. |", summary)

    def test_scan_job_needing_build_fails(self):
        scan_after_build = PIPELINE.replace("  scan:\n", "  scan:\n    needs: build\n")

        summary, exit_code = run({CI: scan_after_build})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `build and scan` | The Scan job, `scan`, needs `build`. |", summary)


class WaitsOnBuildAndScanTests(unittest.TestCase):
    def test_job_needing_only_build_fails_naming_the_scan_job(self):
        docs = "  docs:\n    needs: build\n    runs-on: ubuntu-latest\n    steps:\n      - run: make docs\n"

        summary, exit_code = run({CI: PIPELINE + docs})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `waits on build and scan` | `docs` doesn't wait on `scan`. |", summary)

    def test_job_needing_neither_fails_naming_both(self):
        docs = "  docs:\n    runs-on: ubuntu-latest\n    steps:\n      - run: make docs\n"

        summary, _ = run({CI: PIPELINE + docs})

        self.assertIn("`docs` doesn't wait on `build` or `scan`.", summary)

    def test_job_waiting_through_another_job_passes(self):
        docs = "  docs:\n    needs: lint\n    runs-on: ubuntu-latest\n    steps:\n      - run: make docs\n"

        summary, exit_code = run({CI: PIPELINE + docs})

        self.assertEqual(exit_code, 0, summary)

    def test_path_filter_job_that_build_needs_passes(self):
        changes = "  changes:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo filter\n"
        filtered = PIPELINE.replace("  build:\n", "  build:\n    needs: changes\n") + changes

        summary, exit_code = run({CI: filtered})

        self.assertEqual(exit_code, 0, summary)

    def test_baseline_check_job_beside_build_and_scan_passes(self):
        self.assertIn("baseline-check.yml", PIPELINE)

        summary, exit_code = run({CI: PIPELINE})

        self.assertEqual(exit_code, 0, summary)

    def test_cleanup_job_with_no_needs_passes(self):
        self.assertIn("  delete-pr-project:\n    uses:", PIPELINE)

        summary, exit_code = run({CI: PIPELINE})

        self.assertEqual(exit_code, 0, summary)


class TestCoverageTests(unittest.TestCase):
    def test_no_job_calling_test_coverage_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("test-coverage.yml", "tests.yml")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `test-coverage` | No job calls `test-coverage.yml`. |", summary)


class SonarTests(unittest.TestCase):
    def test_no_job_calling_sonar_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("sonar.yml", "analyse.yml")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `sonar` | No job calls `sonar.yml`. |", summary)

    def test_sonar_job_waiting_on_build_and_scan_only_through_test_coverage_fails(self):
        through_tests = PIPELINE.replace("needs: [build, scan, test-coverage]", "needs: test-coverage")

        summary, exit_code = run({CI: through_tests})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `sonar` | `sonarqube` doesn't need `build` or `scan` directly. |", summary)

    def test_sonar_job_not_needing_test_coverage_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("needs: [build, scan, test-coverage]", "needs: [build, scan]")})

        self.assertEqual(exit_code, 1)
        self.assertIn("`sonarqube` doesn't need `test-coverage` directly.", summary)


class LintTests(unittest.TestCase):
    def test_no_job_named_lint_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("  lint:\n", "  style:\n")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `lint` | No job is named `lint`. |", summary)

    def test_lint_waiting_on_scan_only_transitively_fails(self):
        lint_after_tests = PIPELINE.replace("  lint:\n    needs: [build, scan]", "  lint:\n    needs: [build, test-coverage]")

        summary, exit_code = run({CI: lint_after_tests})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `lint` | `lint` doesn't need `scan` directly. |", summary)

    def test_lint_not_running_scripts_lint_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("- run: scripts/lint", "- run: npm run lint")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `lint` | No step of `lint` runs `scripts/lint`. |", summary)

    def test_lint_running_scripts_lint_by_a_relative_path_among_other_commands_passes(self):
        relative = PIPELINE.replace("- run: scripts/lint", "- run: |\n          npm ci\n          ./scripts/lint --all")

        summary, exit_code = run({CI: relative})

        self.assertEqual(exit_code, 0, summary)

    def test_lint_not_ending_with_git_diff_fails(self):
        without_diff = PIPELINE.replace("      - run: git diff --exit-code\n", "")

        summary, exit_code = run({CI: without_diff})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows/ci.yml` | `lint` | The last step of `lint` doesn't run `git diff --exit-code`. |",
            summary,
        )


class CompareTests(unittest.TestCase):
    def test_no_job_calling_sonar_pr_compare_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("sonar-pr-compare.yml", "compare.yml")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `compare` | No job calls `sonar-pr-compare.yml`. |", summary)

    def test_compare_not_needing_the_sonar_job_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("needs: sonarqube", "needs: [build, scan]")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows/ci.yml` | `compare` | `compare` doesn't need the Sonar job, `sonarqube`. |", summary)


class ConcurrencyTests(unittest.TestCase):
    def test_no_concurrency_block_fails(self):
        without = PIPELINE.replace(PIPELINE_CONCURRENCY, "")

        summary, exit_code = run({CI: without})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows/ci.yml` | `concurrency` | The workflow's `concurrency:` isn't the Pipeline workflow's block. |",
            summary,
        )

    def test_block_cancelling_on_every_event_fails(self):
        always = PIPELINE.replace("cancel-in-progress: ${{ github.event_name == 'pull_request' }}", "cancel-in-progress: true")

        _, exit_code = run({CI: always})

        self.assertEqual(exit_code, 1)

    def test_block_differing_only_in_whitespace_passes(self):
        spaced = PIPELINE.replace("group: ${{ github.workflow }}-", "group: >-\n    ${{  github.workflow }}-")

        summary, exit_code = run({CI: spaced})

        self.assertEqual(exit_code, 0, summary)


PIPELINE_TRIGGERS = """\
on:
  push:
    branches: [main]
    paths-ignore: ['**/*.md']
  pull_request:
    types: [opened, synchronize, reopened, closed]
    paths-ignore: ['**/*.md']
  schedule:
    - cron: '17 3 * * 1'
"""
PIPELINE_CONCURRENCY = """\
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name }}-${{ github.event.pull_request.number || github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
"""
NOT_ON_PUSH = "The workflow doesn't run on push to `main`."
NO_SCHEDULE = "The workflow has no `schedule` with `cron: '17 3 * * 1'`."
MARKDOWN_FILTER = "    paths-ignore: ['**/*.md']\n"


def with_triggers(triggers):
    return PIPELINE.replace(PIPELINE_TRIGGERS, triggers)


def push_branches(filters):
    return with_triggers(f"on:\n  push:\n{filters}{MARKDOWN_FILTER}  schedule:\n    - cron: '17 3 * * 1'\n")


class ScheduledRunTests(unittest.TestCase):
    def test_no_schedule_fails(self):
        summary, exit_code = run({CI: with_triggers("on:\n  push:\n    branches: [main]\n  pull_request:\n")})

        self.assertEqual(exit_code, 1)
        self.assertIn(f"| `.github/workflows/ci.yml` | `scheduled run` | {NO_SCHEDULE} |", summary)
        self.assertNotIn(NOT_ON_PUSH, summary)

    def test_another_cron_fails(self):
        summary, _ = run({CI: PIPELINE.replace("'17 3 * * 1'", "'0 4 * * *'")})

        self.assertIn(NO_SCHEDULE, summary)

    def test_pipeline_not_on_push_to_main_fails(self):
        summary, exit_code = run({CI: with_triggers("on:\n  pull_request:\n  schedule:\n    - cron: '17 3 * * 1'\n")})

        self.assertEqual(exit_code, 1)
        self.assertIn(f"| `.github/workflows/ci.yml` | `scheduled run` | {NOT_ON_PUSH} |", summary)

    def test_on_as_a_single_event_runs_on_push_to_main(self):
        summary, _ = run({CI: with_triggers("on: push\n")})

        self.assertNotIn(NOT_ON_PUSH, summary)
        self.assertIn(NO_SCHEDULE, summary)

    def test_on_as_a_list_of_events_runs_on_push_to_main(self):
        summary, _ = run({CI: with_triggers("on: [push, pull_request]\n")})

        self.assertNotIn(NOT_ON_PUSH, summary)

    def test_quoted_on_key_is_read_as_well_as_the_boolean_yaml_11_makes_of_it(self):
        summary, exit_code = run({CI: PIPELINE.replace("\non:\n", '\n"on":\n')})

        self.assertEqual(exit_code, 0, summary)

    def test_push_without_branches_runs_on_main(self):
        summary, exit_code = run({CI: push_branches("")})

        self.assertEqual(exit_code, 0, summary)

    def test_push_with_only_tags_doesnt_run_on_main(self):
        summary, _ = run({CI: push_branches("    tags: ['v*']\n")})

        self.assertIn(NOT_ON_PUSH, summary)

    def test_branch_glob_matching_main_runs_on_main(self):
        summary, exit_code = run({CI: push_branches("    branches: ['ma*', 'release/**']\n")})

        self.assertEqual(exit_code, 0, summary)

    def test_branches_naming_only_other_branches_dont_run_on_main(self):
        summary, _ = run({CI: push_branches("    branches: [develop]\n")})

        self.assertIn(NOT_ON_PUSH, summary)

    def test_branches_negating_main_after_a_match_dont_run_on_main(self):
        summary, _ = run({CI: push_branches("    branches: ['**', '!main']\n")})

        self.assertIn(NOT_ON_PUSH, summary)

    def test_branches_ignore_not_matching_main_runs_on_main(self):
        summary, exit_code = run({CI: push_branches("    branches-ignore: ['release/**']\n")})

        self.assertEqual(exit_code, 0, summary)

    def test_branches_ignore_matching_main_doesnt_run_on_main(self):
        summary, _ = run({CI: push_branches("    branches-ignore: [main]\n")})

        self.assertIn(NOT_ON_PUSH, summary)

    def test_deploy_workflow_on_push_to_main_without_a_schedule_passes(self):
        deploy = "on:\n  push:\n    branches: [main]\njobs:\n  deploy:\n    runs-on: ubuntu-latest\n    steps:\n      - run: make deploy\n"

        summary, exit_code = run({CI: PIPELINE, ".github/workflows/deploy.yml": deploy})

        self.assertEqual(exit_code, 0, summary)


class MarkdownPathsIgnoreTests(unittest.TestCase):
    def test_push_without_the_markdown_filter_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace("    branches: [main]\n" + MARKDOWN_FILTER, "    branches: [main]\n")})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows/ci.yml` | `markdown paths-ignore` | The `push` trigger has no `paths-ignore: ['**/*.md']`. |",
            summary,
        )

    def test_pull_request_without_the_markdown_filter_fails(self):
        unfiltered = PIPELINE.replace("    types: [opened, synchronize, reopened, closed]\n" + MARKDOWN_FILTER, "    types: [opened, synchronize, reopened, closed]\n")

        summary, exit_code = run({CI: unfiltered})

        self.assertEqual(exit_code, 1)
        self.assertIn("The `pull_request` trigger has no `paths-ignore: ['**/*.md']`.", summary)
        self.assertNotIn("The `push` trigger", summary)

    def test_markdown_filter_among_other_patterns_passes(self):
        summary, exit_code = run({CI: PIPELINE.replace("['**/*.md']", "['**/*.md', 'LICENSE']")})

        self.assertEqual(exit_code, 0, summary)

    def test_events_listed_without_filters_fail_for_push_and_pull_request(self):
        summary, _ = run({CI: with_triggers("on: [push, pull_request, schedule]\n")})

        self.assertIn("The `push` trigger has no `paths-ignore: ['**/*.md']`.", summary)
        self.assertIn("The `pull_request` trigger has no `paths-ignore: ['**/*.md']`.", summary)

    def test_workflow_without_a_pull_request_trigger_reports_only_push(self):
        summary, _ = run({CI: with_triggers("on:\n  push:\n    branches: [main]\n  schedule:\n    - cron: '17 3 * * 1'\n")})

        self.assertIn("The `push` trigger has no", summary)
        self.assertNotIn("The `pull_request` trigger", summary)

    def test_deviation_silences_the_missing_markdown_filter(self):
        docs_site = PIPELINE.replace(MARKDOWN_FILTER, "")
        deviation = {"file": CI, "rule": "markdown paths-ignore", "reason": "The docs site builds from Markdown."}

        summary, exit_code = run({CI: docs_site}, deviations={"deviations": [deviation]})

        self.assertEqual(exit_code, 0, summary)
        self.assertIn("The docs site builds from Markdown.", summary)


CLEANUP_JOB = """\
  delete-pr-project:
    uses: aprbrown-development/Standards/.github/workflows/sonar-pr-cleanup.yml@v1.4.0
"""


class CleanupTests(unittest.TestCase):
    def test_no_workflow_calling_sonar_pr_cleanup_fails(self):
        summary, exit_code = run({CI: PIPELINE.replace(CLEANUP_JOB, "")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows` | `cleanup` | No workflow calls `sonar-pr-cleanup.yml`. |", summary)

    def test_cleanup_job_in_a_workflow_of_its_own_passes(self):
        cleanup = "on:\n  pull_request:\n    types: [closed]\njobs:\n" + CLEANUP_JOB

        summary, exit_code = run({CI: PIPELINE.replace(CLEANUP_JOB, ""), ".github/workflows/sonar-cleanup.yml": cleanup})

        self.assertEqual(exit_code, 0, summary)


class HandWrittenSonarTests(unittest.TestCase):
    def test_job_using_sonar_begin_directly_fails_in_any_workflow(self):
        nightly = (
            "on: workflow_dispatch\njobs:\n  analyse:\n    runs-on: ubuntu-latest\n    steps:\n"
            "      - uses: aprbrown-development/Standards/.github/actions/sonar-begin@v1.4.0\n"
            "      - run: dotnet build\n"
            "      - uses: aprbrown-development/Standards/.github/actions/sonar-end@v1.4.0\n"
        )

        summary, exit_code = run({CI: PIPELINE, ".github/workflows/nightly.yml": nightly})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows/nightly.yml` | `hand-written sonar` | `analyse` uses `sonar-begin`; use `sonar.yml`. |",
            summary,
        )
        self.assertIn("`analyse` uses `sonar-end`; use `sonar.yml`.", summary)


CHECKOUT_PIN = "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1"


def with_checkout(pin):
    return PIPELINE.replace(CHECKOUT_PIN, pin)


class ThirdPartyPinTests(unittest.TestCase):
    def test_tag_pinned_action_fails(self):
        summary, exit_code = run({CI: with_checkout("actions/checkout@v7")})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows/ci.yml` | `third-party pin` | Line 27 uses `actions/checkout@v7`, "
            "not pinned by full commit SHA. |",
            summary,
        )

    def test_sha_pin_without_its_version_comment_fails(self):
        summary, exit_code = run({CI: with_checkout("actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1")})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows/ci.yml` | `third-party pin` | Line 27 uses "
            "`actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1` without a `# vX.Y.Z` comment. |",
            summary,
        )

    def test_sha_pin_with_a_comment_that_isnt_an_exact_version_fails(self):
        summary, _ = run({CI: with_checkout("actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7")})

        self.assertIn("without a `# vX.Y.Z` comment.", summary)

    def test_short_sha_fails(self):
        summary, exit_code = run({CI: with_checkout("actions/checkout@3d3c42e # v7.0.1")})

        self.assertEqual(exit_code, 1)
        self.assertIn("Line 27 uses `actions/checkout@3d3c42e`, not pinned by full commit SHA.", summary)

    def test_full_sha_with_its_version_comment_passes(self):
        self.assertIn(CHECKOUT_PIN, PIPELINE)

        summary, exit_code = run({CI: PIPELINE})

        self.assertEqual(exit_code, 0, summary)

    def test_quoted_sha_pin_with_its_version_comment_passes(self):
        quoted = with_checkout('"actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1" # v7.0.1')

        summary, exit_code = run({CI: quoted})

        self.assertEqual(exit_code, 0, summary)

    def test_third_party_reusable_workflow_pinned_by_tag_fails(self):
        release = "  release:\n    needs: [build, scan]\n    uses: octo-org/workflows/.github/workflows/release.yml@v2\n"

        summary, exit_code = run({CI: PIPELINE + release})

        self.assertEqual(exit_code, 1)
        self.assertIn("uses `octo-org/workflows/.github/workflows/release.yml@v2`, not pinned by full commit SHA.", summary)

    def test_sha_pin_in_a_flow_mapping_with_its_version_comment_passes(self):
        flow = PIPELINE.replace(f"      - uses: {CHECKOUT_PIN}\n", "      - {uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1} # v7.0.1\n")

        summary, exit_code = run({CI: flow})

        self.assertEqual(exit_code, 0, summary)

    def test_block_scalar_sha_pin_followed_by_a_comment_line_fails(self):
        block = PIPELINE.replace(
            f"      - uses: {CHECKOUT_PIN}\n",
            "      - uses: >-\n          actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1\n        # v7.0.1\n",
        )

        summary, exit_code = run({CI: block})

        self.assertEqual(exit_code, 1)
        self.assertIn("without a `# vX.Y.Z` comment.", summary)

    def test_local_action_is_exempt(self):
        local = PIPELINE.replace("      - run: scripts/lint\n", "      - uses: ./.github/actions/setup\n      - run: scripts/lint\n")

        summary, exit_code = run({CI: local})

        self.assertEqual(exit_code, 0, summary)


COMPOSITE_ACTION = """\
name: Setup
runs:
  using: composite
  steps:
    - uses: actions/setup-node@v4
"""


def write_repo(repo, files):
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    write_script(repo, "scripts/lint")
    write_script(repo, "scripts/format")


def run_from_disk(test, files):
    repo = Path(test.enterContext(tempfile.TemporaryDirectory()))
    write_repo(repo, files)
    output = io.StringIO()
    with contextlib.chdir(repo), contextlib.redirect_stdout(output):
        exit_code = main([])
    return output.getvalue(), exit_code


class RepoActionPinTests(unittest.TestCase):
    def test_composite_action_with_a_tag_pin_fails(self):
        for name in ("action.yml", "action.yaml"):
            with self.subTest(name=name):
                summary, exit_code = run_from_disk(self, {CI: PIPELINE, f".github/actions/setup/{name}": COMPOSITE_ACTION})

                self.assertEqual(exit_code, 1)
                self.assertIn(
                    f"| `.github/actions/setup/{name}` | `third-party pin` | Line 5 uses `actions/setup-node@v4`, "
                    "not pinned by full commit SHA. |",
                    summary,
                )

    def test_docker_action_whose_image_is_tag_pinned_fails(self):
        action = ".github/actions/lint/action.yml"
        docker_action = "name: Lint\nruns:\n  using: docker\n  image: docker://alpine:3.22\n"

        summary, exit_code = run_from_disk(self, {CI: PIPELINE, action: docker_action})

        self.assertEqual(exit_code, 1)
        self.assertIn(f"| `{action}` | `docker pin` | Line 4 uses `docker://alpine:3.22`, not pinned by `@sha256:` digest. |", summary)

    def test_docker_action_built_from_its_dockerfile_passes(self):
        docker_action = "name: Lint\nruns:\n  using: docker\n  image: Dockerfile\n"

        summary, exit_code = run_from_disk(self, {CI: PIPELINE, ".github/actions/lint/action.yml": docker_action})

        self.assertEqual(exit_code, 0, summary)

    def test_deviation_on_a_composite_action_silences_its_pin_finding(self):
        action = ".github/actions/setup/action.yml"
        deviation = f'[[deviations]]\nfile = "{action}"\nrule = "third-party pin"\nreason = "Mirrors upstream."\n'

        summary, exit_code = run_from_disk(self, {CI: PIPELINE, action: COMPOSITE_ACTION, ".github/baseline-deviations.toml": deviation})

        self.assertEqual(exit_code, 0, summary)
        self.assertIn("1 Deviation in force:", summary)


DIGEST = "sha256:" + "a" * 64


def with_docker_step(image):
    return PIPELINE.replace("      - run: scripts/lint\n", f"      - uses: {image}\n      - run: scripts/lint\n")


class DockerPinTests(unittest.TestCase):
    def test_tag_pinned_image_fails(self):
        summary, exit_code = run({CI: with_docker_step("docker://alpine:3.22")})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows/ci.yml` | `docker pin` | Line 28 uses `docker://alpine:3.22`, not pinned by `@sha256:` digest. |",
            summary,
        )

    def test_unpinned_image_fails(self):
        summary, _ = run({CI: with_docker_step("docker://alpine")})

        self.assertIn("Line 28 uses `docker://alpine`, not pinned by `@sha256:` digest.", summary)

    def test_digest_pinned_image_passes(self):
        summary, exit_code = run({CI: with_docker_step(f"docker://alpine:3.22@{DIGEST}")})

        self.assertEqual(exit_code, 0, summary)


SCAN_PIN = "aprbrown-development/Standards/.github/workflows/scan.yml@v1.4.0"


class StandardsTagTests(unittest.TestCase):
    def test_reference_at_a_ref_other_than_an_exact_tag_fails(self):
        for ref in ("main", "v1", "v2.0.0-rc", "v2.0.0-beta.1", "3d3c42e5aac5ba805825da76410c181273ba90b1"):
            with self.subTest(ref=ref):
                summary, exit_code = run({CI: PIPELINE.replace(SCAN_PIN, SCAN_PIN.replace("v1.4.0", ref))})

                self.assertEqual(exit_code, 1)
                self.assertIn(
                    f"| `.github/workflows/ci.yml` | `standards tag` | Line 20 uses "
                    f"`aprbrown-development/Standards/.github/workflows/scan.yml@{ref}`, not an exact `@vX.Y.Z` or `@vX.Y.Z-rc.N` tag. |",
                    summary,
                )

    def test_references_all_naming_one_release_candidate_pass(self):
        summary, exit_code = run({CI: PIPELINE.replace("@v1.4.0", "@v2.0.0-rc.1")})

        self.assertEqual(exit_code, 0, summary)

    def test_reference_naming_standards_in_another_case_is_a_standards_reference(self):
        lower = PIPELINE.replace(SCAN_PIN, "aprbrown-development/standards/.github/workflows/scan.yml@main")

        summary, _ = run({CI: lower})

        self.assertIn("| `.github/workflows/ci.yml` | `standards tag` | Line 20 uses", summary)
        self.assertNotIn("`third-party pin`", summary)

    def test_references_naming_two_exact_tags_fail_repo_wide(self):
        summary, exit_code = run({CI: PIPELINE.replace(SCAN_PIN, SCAN_PIN.replace("v1.4.0", "v1.5.0"))})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "| `.github/workflows` | `standards tag` | Standards references name more than one tag: `v1.4.0`, `v1.5.0`. |",
            summary,
        )

    def test_mixed_tags_across_workflows_fail(self):
        nightly = "on: workflow_dispatch\njobs:\n  tests:\n    uses: aprbrown-development/Standards/.github/workflows/test-coverage.yml@v1.3.0\n"

        summary, _ = run({CI: PIPELINE, ".github/workflows/nightly.yml": nightly})

        self.assertIn("Standards references name more than one tag: `v1.3.0`, `v1.4.0`.", summary)

    def test_release_candidate_beside_its_release_fails_listing_the_candidate_first(self):
        nightly = "on: workflow_dispatch\njobs:\n  tests:\n    uses: aprbrown-development/Standards/.github/workflows/test-coverage.yml@v2.0.0-rc.10\n"
        pipeline = PIPELINE.replace("@v1.4.0", "@v2.0.0")
        candidates = pipeline.replace(SCAN_PIN.replace("v1.4.0", "v2.0.0"), SCAN_PIN.replace("v1.4.0", "v2.0.0-rc.2"))

        summary, exit_code = run({CI: candidates, ".github/workflows/nightly.yml": nightly})

        self.assertEqual(exit_code, 1)
        self.assertIn("Standards references name more than one tag: `v2.0.0-rc.2`, `v2.0.0-rc.10`, `v2.0.0`.", summary)


class PinDeviationTests(unittest.TestCase):
    def test_deviation_silences_only_the_pin_finding_it_names(self):
        both = with_docker_step("docker://alpine:3.22").replace(CHECKOUT_PIN, "actions/checkout@v7")
        deviation = {"file": CI, "rule": "third-party pin", "reason": "Checkout tracks its major."}

        summary, exit_code = run({CI: both}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 finding without a Deviation.**", summary)
        self.assertIn("| `.github/workflows/ci.yml` | `docker pin` |", summary)
        self.assertIn("| `.github/workflows/ci.yml` | `third-party pin` | Line 27 uses `actions/checkout@v7`, "
                      "not pinned by full commit SHA. | Checkout tracks its major. |", summary)

    def test_repo_wide_deviation_silences_mixed_standards_tags(self):
        deviation = {"file": ".github/workflows", "rule": "standards tag", "reason": "Mid-upgrade."}

        summary, exit_code = run({CI: PIPELINE.replace(SCAN_PIN, SCAN_PIN.replace("v1.4.0", "v1.5.0"))}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 0, summary)

    def test_whole_file_deviation_on_an_action_is_invalid(self):
        action = ".github/actions/setup/action.yml"
        deviation = f'[[deviations]]\nfile = "{action}"\nreason = "Mirrors upstream."\n'

        summary, exit_code = run_from_disk(self, {CI: PIPELINE, action: COMPOSITE_ACTION, ".github/baseline-deviations.toml": deviation})

        self.assertEqual(exit_code, 1)
        self.assertIn(f"- `{action}` names no `rule`, which a workflow's or action's Deviation must.", summary)


WITHOUT_CONCURRENCY = PIPELINE.replace(PIPELINE_CONCURRENCY, "")
CONCURRENCY_DEVIATION = {"file": CI, "rule": "concurrency", "reason": "Deploys must never overlap."}


def deviating(*entries):
    return {"deviations": list(entries)}


class DeviationTests(unittest.TestCase):
    def test_deviation_silences_its_finding_listing_its_reason(self):
        summary, exit_code = run({CI: WITHOUT_CONCURRENCY}, deviations=deviating(CONCURRENCY_DEVIATION))

        self.assertEqual(exit_code, 0, summary)
        self.assertIn("1 Deviation in force:", summary)
        self.assertIn(
            "| `.github/workflows/ci.yml` | `concurrency` | The workflow's `concurrency:` isn't the Pipeline workflow's block. "
            "| Deploys must never overlap. |",
            summary,
        )

    def test_deviation_silences_only_the_finding_it_names(self):
        no_schedule = WITHOUT_CONCURRENCY.replace("  schedule:\n    - cron: '17 3 * * 1'\n", "")

        summary, exit_code = run({CI: no_schedule}, deviations=deviating(CONCURRENCY_DEVIATION))

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 finding without a Deviation.**", summary)
        self.assertIn("| `.github/workflows/ci.yml` | `scheduled run` |", summary)

    def test_repo_wide_deviation_silences_a_missing_cleanup(self):
        deviation = {"file": ".github/workflows", "rule": "cleanup", "reason": "The repo has no pull requests."}

        summary, exit_code = run({CI: PIPELINE.replace(CLEANUP_JOB, "")}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 0, summary)

    def test_deviation_without_a_rule_covers_a_script(self):
        deviation = {"file": "scripts/format", "reason": "Nothing in the repo has a fixer."}

        summary, exit_code = run({CI: PIPELINE}, scripts={"scripts/lint": True, "scripts/format": None}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 0, summary)

    def test_deviation_without_a_reason_is_invalid(self):
        deviation = {"file": CI, "rule": "concurrency"}

        summary, exit_code = run({CI: WITHOUT_CONCURRENCY}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 invalid Deviation:**", summary)
        self.assertIn("- `.github/workflows/ci.yml` `concurrency` has no `reason`.", summary)

    def test_deviation_naming_an_unknown_rule_is_invalid(self):
        deviation = {"file": CI, "rule": "nightly", "reason": "Runs nightly instead."}

        summary, exit_code = run({CI: PIPELINE}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 1)
        self.assertIn("- `.github/workflows/ci.yml` `nightly` names no pipeline rule.", summary)

    def test_deviation_naming_a_rule_of_another_file_is_invalid(self):
        deviation = {"file": "scripts/lint", "rule": "concurrency", "reason": "Misplaced."}

        summary, exit_code = run({CI: PIPELINE}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 1)
        self.assertIn("- `scripts/lint` `concurrency` names no pipeline rule of that file.", summary)

    def test_pipeline_rule_deviation_on_another_workflow_is_invalid(self):
        deploy = "on:\n  push:\n    branches: [main]\njobs:\n  deploy:\n    runs-on: ubuntu-latest\n    steps:\n      - run: make deploy\n"
        deviation = {"file": ".github/workflows/deploy.yml", "rule": "lint", "reason": "Deploys aren't linted."}

        summary, exit_code = run({CI: PIPELINE, ".github/workflows/deploy.yml": deploy}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 1)
        self.assertIn("- `.github/workflows/deploy.yml` `lint` names no pipeline rule of that file.", summary)

    def test_deviation_naming_a_file_neither_check_reads_is_invalid(self):
        deviation = {"file": ".github/workflow/ci.yml", "rule": "concurrency", "reason": "A typo."}

        summary, exit_code = run({CI: PIPELINE}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 1)
        self.assertIn("- `.github/workflow/ci.yml` `concurrency` names no file the pipeline or baseline check reads.", summary)

    def test_whole_file_deviation_on_a_workflow_is_invalid(self):
        deviation = {"file": CI, "reason": "Our own pipeline."}

        summary, exit_code = run({CI: WITHOUT_CONCURRENCY}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 1)
        self.assertIn("- `.github/workflows/ci.yml` names no `rule`, which a workflow's or action's Deviation must.", summary)

    def test_deviation_the_repo_no_longer_needs_is_listed_without_failing(self):
        summary, exit_code = run({CI: PIPELINE}, deviations=deviating(CONCURRENCY_DEVIATION))

        self.assertEqual(exit_code, 0, summary)
        self.assertIn("1 Deviation the repo no longer needs; remove it:", summary)
        self.assertIn("- `.github/workflows/ci.yml` `concurrency`", summary)

    def test_pipeline_rule_deviation_is_not_listed_for_removal_when_there_is_no_pipeline_workflow(self):
        without_scan = WITHOUT_CONCURRENCY.replace("scan.yml", "osv.yml")
        deviation = {"file": ".github/workflows", "rule": "pipeline workflow", "reason": "The repo has no dependencies."}

        summary, _ = run({CI: without_scan}, deviations=deviating(deviation, CONCURRENCY_DEVIATION))

        self.assertNotIn("no longer needs", summary)

    def test_baseline_file_deviation_is_left_to_the_baseline_check(self):
        deviation = {"file": ".editorconfig", "rule": "[*] indent_size", "reason": "The Go module indents with tabs."}

        summary, exit_code = run({CI: PIPELINE}, deviations=deviating(deviation))

        self.assertEqual(exit_code, 0, summary)
        self.assertNotIn(".editorconfig", summary)


MIRRORED = """\
name: ci
on:
  push:
    branches: [main]
    paths-ignore: ['**/*.md']
  pull_request:
    types: [opened, synchronize, reopened, closed]
    paths-ignore: ['**/*.md']
  schedule:
    - cron: '17 3 * * 1'
concurrency:
  group: ${{ github.workflow }}-${{ github.event_name }}-${{ github.event.pull_request.number || github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - run: make
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: ./.github/actions/scan
  baseline:
    runs-on: ubuntu-latest
    steps:
      - run: scripts/baseline-check
  lint:
    needs: [build, scan]
    runs-on: ubuntu-latest
    steps:
      - run: scripts/lint
      - run: git diff --exit-code
  test-coverage:
    needs: [build, scan]
    runs-on: ubuntu-latest
    steps:
      - run: make coverage
  sonarqube:
    needs: [build, scan, test-coverage]
    runs-on: ubuntu-latest
    steps:
      - run: make sonar
  compare:
    needs: sonarqube
    runs-on: ubuntu-latest
    steps:
      - run: make compare
  delete-pr-project:
    runs-on: ubuntu-latest
    steps:
      - run: make delete-pr-project
"""
MIRRORING_DEVIATION = {"file": ".github/workflows", "rule": "pipeline workflow", "reason": "Public repo; mirrors Standards v3.0.0."}


def run_mirrored(workflows):
    return run(workflows, deviations=deviating(MIRRORING_DEVIATION))


class MirroringRepoTests(unittest.TestCase):
    def test_mirrored_pipeline_with_every_rules_shape_passes_with_only_the_switch_in_force(self):
        summary, exit_code = run_mirrored({CI: MIRRORED})

        self.assertEqual(exit_code, 0, summary)
        self.assertIn("1 Deviation in force:", summary)
        self.assertIn(
            "| `.github/workflows` | `pipeline workflow` | No workflow calls `scan.yml`. | Public repo; mirrors Standards v3.0.0. |",
            summary,
        )
        self.assertNotIn("no longer needs", summary)

    def test_each_broken_shape_is_reported_against_the_mirrored_pipeline_workflow(self):
        docs = "  docs:\n    runs-on: ubuntu-latest\n    steps:\n      - run: make docs\n"
        broken_shapes = [
            ("build and scan", MIRRORED.replace("  build:\n", "  compile:\n"), "No job is named `build`."),
            ("waits on build and scan", MIRRORED + docs, "`docs` doesn't wait on `build` or `scan`."),
            ("test-coverage", MIRRORED.replace("  test-coverage:\n", "  coverage:\n"), "No job is named `test-coverage`."),
            ("sonar", MIRRORED.replace("  sonarqube:\n", "  analyse:\n"), "No job is named `sonarqube`."),
            (
                "sonar",
                MIRRORED.replace("needs: [build, scan, test-coverage]", "needs: [build, scan]"),
                "`sonarqube` doesn't need `test-coverage` directly.",
            ),
            (
                "lint",
                MIRRORED.replace("      - run: git diff --exit-code\n", ""),
                "The last step of `lint` doesn't run `git diff --exit-code`.",
            ),
            ("lint", MIRRORED.replace("  lint:\n    needs: [build, scan]", "  lint:\n    needs: build"), "`lint` doesn't need `scan` directly."),
            ("compare", MIRRORED.replace("  compare:\n", "  diff:\n"), "No job is named `compare`."),
            ("compare", MIRRORED.replace("needs: sonarqube", "needs: [build, scan]"), "`compare` doesn't need the Sonar job, `sonarqube`."),
            ("concurrency", MIRRORED.replace(PIPELINE_CONCURRENCY, ""), "The workflow's `concurrency:` isn't the Pipeline workflow's block."),
            ("scheduled run", MIRRORED.replace("  schedule:\n    - cron: '17 3 * * 1'\n", ""), NO_SCHEDULE),
            (
                "markdown paths-ignore",
                MIRRORED.replace("    branches: [main]\n" + MARKDOWN_FILTER, "    branches: [main]\n"),
                "The `push` trigger has no `paths-ignore: ['**/*.md']`.",
            ),
        ]
        for rule, broken, message in broken_shapes:
            with self.subTest(rule=rule, message=message):
                summary, exit_code = run_mirrored({CI: broken})

                self.assertEqual(exit_code, 1)
                self.assertIn(f"| `.github/workflows/ci.yml` | `{rule}` | {message} |", summary)

    def test_baseline_job_is_exempt_from_waiting_on_build_and_scan_by_its_id(self):
        summary, _ = run_mirrored({CI: MIRRORED.replace("  baseline:\n", "  baseline-check:\n")})

        self.assertIn("`baseline-check` doesn't wait on `build` or `scan`.", summary)

    def test_no_job_named_delete_pr_project_fails_cleanup(self):
        summary, exit_code = run_mirrored({CI: MIRRORED.replace("  delete-pr-project:\n", "  cleanup:\n")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/workflows` | `cleanup` | No workflow has a job named `delete-pr-project`. |", summary)

    def test_delete_pr_project_job_in_a_workflow_of_its_own_passes_cleanup(self):
        cleanup_job = "  delete-pr-project:\n    runs-on: ubuntu-latest\n    steps:\n      - run: make delete-pr-project\n"
        cleanup = "on:\n  pull_request:\n    types: [closed]\njobs:\n" + cleanup_job

        summary, exit_code = run_mirrored({CI: MIRRORED.replace(cleanup_job, ""), ".github/workflows/sonar-cleanup.yml": cleanup})

        self.assertEqual(exit_code, 0, summary)

    def test_mirrored_pipeline_without_the_switch_reports_only_pipeline_workflow_and_cleanup(self):
        summary, exit_code = run({CI: MIRRORED})

        self.assertEqual(exit_code, 1)
        self.assertIn("**2 findings without a Deviation.**", summary)
        self.assertIn("| `.github/workflows` | `pipeline workflow` | No workflow calls `scan.yml`. |", summary)
        self.assertIn("| `.github/workflows` | `cleanup` | No workflow calls `sonar-pr-cleanup.yml`. |", summary)

    def test_switch_without_a_workflow_holding_a_scan_job_is_invalid(self):
        summary, exit_code = run_mirrored({CI: MIRRORED.replace("  scan:\n", "  osv:\n")})

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 invalid Deviation:**", summary)
        self.assertIn(
            "- `.github/workflows` `pipeline workflow` makes the repo a mirroring repo, but: No workflow has a job named `scan`.",
            summary,
        )

    def test_switch_with_two_workflows_holding_a_scan_job_is_invalid_naming_both(self):
        summary, exit_code = run_mirrored({CI: MIRRORED, ".github/workflows/nightly.yml": MIRRORED})

        self.assertEqual(exit_code, 1)
        self.assertIn(
            "- `.github/workflows` `pipeline workflow` makes the repo a mirroring repo, but: More than one workflow has a job named "
            "`scan`: `.github/workflows/ci.yml`, `.github/workflows/nightly.yml`.",
            summary,
        )

    def test_calling_repo_with_the_switch_still_finds_stages_by_the_shared_workflow_they_call(self):
        renamed = PIPELINE.replace("  test-coverage:\n", "  tests:\n").replace("test-coverage]", "tests]")

        summary, exit_code = run_mirrored({CI: renamed})

        self.assertEqual(exit_code, 0, summary)
        self.assertIn("1 Deviation the repo no longer needs; remove it:", summary)


class ScriptTests(unittest.TestCase):
    def test_missing_scripts_fail(self):
        summary, exit_code = run({CI: PIPELINE}, scripts={"scripts/lint": None, "scripts/format": None})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `scripts/lint` | `scripts/lint` | The repo has no `scripts/lint`. |", summary)
        self.assertIn("| `scripts/format` | `scripts/format` | The repo has no `scripts/format`. |", summary)

    def test_script_that_isnt_executable_fails(self):
        summary, exit_code = run({CI: PIPELINE}, scripts={"scripts/lint": True, "scripts/format": False})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `scripts/format` | `scripts/format` | `scripts/format` isn't executable. |", summary)

    def test_script_read_from_disk_without_its_executable_bit_fails(self):
        repo = Path(self.enterContext(tempfile.TemporaryDirectory()))
        (repo / ".github/workflows").mkdir(parents=True)
        (repo / ".github/workflows/ci.yml").write_text(PIPELINE)
        write_script(repo, "scripts/lint")
        write_script(repo, "scripts/format", mode=0o644)
        output = io.StringIO()

        with contextlib.chdir(repo), contextlib.redirect_stdout(output):
            exit_code = main([])

        self.assertEqual(exit_code, 1)
        self.assertIn("`scripts/format` isn't executable.", output.getvalue())


if __name__ == "__main__":
    unittest.main()

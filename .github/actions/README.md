# Copies of Standards

This repository is public, so it can't call the private `aprbrown-development/Standards`
workflows and actions. It carries its own copy of each one it needs instead. Every copy mirrors
**Standards v4.0.0**. When Standards releases again, diff each copy against the new tag, bring it
across, and update the release named here.

| Copy | Mirrors | Differs by |
|---|---|---|
| `baseline-check/` | `.github/actions/baseline-check/` | `baseline/` sits beside the script, holding a copy of Standards' `baseline/`, and `DEFAULT_BASELINE` points there. |
| `pipeline-check/` | `.github/actions/pipeline-check/` | `tests/starter-ci.yml` sits beside the tests, holding a copy of Standards' `starter/ci.yml`, which the starter test reads in place of Standards' own. |
| `scan/` | `.github/workflows/scan.yml` | A composite action rather than a reusable workflow, so `release.yml` can run the Scan without `workflow_call`. Its steps are the `scan` job's, after the checkout. |
| `scan-policy/` | `.github/actions/scan-policy/` | Nothing. |
| `setup-editorconfig-checker/` | `.github/actions/setup-editorconfig-checker/` | Nothing. |
| `sonar-begin/`, `sonar-end/`, `sonar-scanner/` | the same paths | Nothing. |
| `sonar-pr-compare/` | `.github/actions/sonar-pr-compare/` | Nothing. |

The Pipeline workflow, `.github/workflows/ci.yml`, writes out the jobs of Standards'
`test-coverage.yml`, `sonar.yml`, `sonar-pr-compare.yml` and `sonar-pr-cleanup.yml` in place of
calling them. It differs from them, and from the conditions `starter/ci.yml` calls them under, in
these ways:

- `test-coverage`, `sonarqube`, `compare` and `delete-pr-project` run on the repository's own
  `homelab-public` runner (`docs/adr/0006`). Coverage paths are absolute, so the coverage run and
  the analysis share one runner's work directory.
- `test-coverage`, `sonarqube` and `delete-pr-project` skip fork pull requests, and `test-coverage`
  also skips Dependabot's (`docs/adr/0012`). Standards skips only Dependabot's, in its Sonar and
  cleanup jobs.
- Outside pull requests, `test-coverage` and `sonarqube` run only on `main`, so a manual run on
  another branch skips them.
- `sonarqube` runs SonarScanner's end step only when its begin step succeeded.

The pipeline check runs after the baseline check in the `baseline` job. A `pipeline workflow`
Deviation in `.github/baseline-deviations.toml` makes this a mirroring repo, so the check finds the
Pipeline workflow as the one workflow with a `scan` job and each stage by its job id. That is why
`release.yml`'s Scan job is `release-scan`.

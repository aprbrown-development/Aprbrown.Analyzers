# Copies of Standards

This repository is public, so it can't call the private `aprbrown-development/Standards`
workflows and actions. It carries its own copy of each one it needs instead. Every copy mirrors
**Standards v3.0.0**. When Standards releases again, diff each copy against the new tag, bring it
across, and update the release named here.

| Copy | Mirrors | Differs by |
|---|---|---|
| `baseline-check/` | `.github/actions/baseline-check/` | `baseline/` sits beside the script, holding a copy of Standards' `baseline/`, and `DEFAULT_BASELINE` points there. |
| `scan/` | `.github/workflows/scan.yml` | A composite action rather than a reusable workflow, so `release.yml` can run the Scan without `workflow_call`. Its steps are the `scan` job's, after the checkout. |
| `scan-policy/` | `.github/actions/scan-policy/` | Nothing. |
| `setup-editorconfig-checker/` | `.github/actions/setup-editorconfig-checker/` | Nothing. |
| `sonar-begin/`, `sonar-end/`, `sonar-scanner/` | the same paths | Nothing. |
| `sonar-pr-compare/` | `.github/actions/sonar-pr-compare/` | Nothing. |

The Pipeline workflow, `.github/workflows/ci.yml`, writes out the jobs of Standards'
`test-coverage.yml`, `sonar.yml`, `sonar-pr-compare.yml` and `sonar-pr-cleanup.yml` in place of
calling them. It differs from them in two ways:

- Coverage comes from Microsoft.Testing.Platform's `--coverage` as Visual Studio XML, not from
  coverlet's opencover on VSTest.
- `test-coverage`, `sonarqube`, `compare` and `delete-pr-project` run on the repository's own
  `homelab-public` runner (`docs/adr/0006`). Coverage paths are absolute, so the coverage run and
  the analysis share one runner's work directory.

Standards' pipeline check isn't copied. It finds the Pipeline workflow by its call to Standards'
`scan.yml`, so it can't see this repository's own copy.

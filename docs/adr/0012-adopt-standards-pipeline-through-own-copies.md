# ADR-0012: Adopt Standards' Pipeline workflow through copies of its own

- **Status:** Accepted
- **Date:** 2026-12-13
- **Ticket:** [Adopt Standards v3.0.0 (own copies)](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/114)
- **Amends:** [ADR-0010](0010-analyse-same-repository-pull-requests-with-a-scoped-sonarqube-token.md)
  decision 4 (where the compare runs)

## Amendments

1. **Coverage is Cobertura, and the coverage tool no longer differs from Standards** (2026-12-22,
   decision 2, [#135](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/135)).
   Standards v4.0.0 moved its .NET tests to Microsoft.Testing.Platform with Microsoft code coverage,
   which ends the difference the context describes. The `test-coverage` job now writes Cobertura
   with the options Standards uses, in place of Visual Studio XML, from which SonarQube imported
   line coverage but no branch coverage. The rest of decision 2 stands: the job still runs on the
   `homelab-public` runner. The text below is left as first written.
2. **Standards guards two jobs against Dependabot, not one** (2026-12-22, decision 5). Its starter
   workflow skips Dependabot's pull requests in the PR project's cleanup as well as in the Sonar job.
   The decision to skip fork and Dependabot pull requests here stands.
3. **Dependabot also ignores `Microsoft.CodeAnalysis.Analyzers`** (2026-12-22, decision 6). It is
   pinned to the same exact version as the other two Roslyn packages and moves with them
   ([ADR-0013](0013-raise-the-roslyn-pin-to-5-9-and-test-both-sdk-bands.md)), so an update to it
   alone is never wanted. The rest of decision 6 stands.

## Context

Standards v3 gives every repository of the organisation one Pipeline workflow. A Build job and
a Scan job run in parallel, and Lint, a test-coverage job, the Sonar job, its PR compare and the
PR project's cleanup all wait on both. Its workflows and actions are private, so this public
repository can't call them. Standards' own choices also don't all fit here:

- Its .NET coverage is coverlet's opencover on VSTest, and every leg runs on the org's homelab
  runners, which are closed to public repositories. This repository's tests run on
  Microsoft.Testing.Platform.
- Its concurrency block puts every push to `main` in one group. A third quick push replaces the
  pending run, so the commit between two merges can go without a verdict.
- Its pipeline check finds the Pipeline workflow by the call to Standards' `scan.yml`, unless a
  `pipeline workflow` Deviation makes the repository a mirroring repo (v3.1.0). Then it finds the
  workflow as the one with a `scan` job, and each stage by its job id.
- Its Pipeline workflow skips Markdown-only changes, but Markdown is a build input here.

## Decision

1. **Carry a copy of each Standards workflow and action this repository needs**, each naming the
   release it mirrors in `.github/actions/README.md`. The Scan is a composite action, not a
   reusable workflow, so `release.yml` runs it beside its build without `workflow_call`.
2. **Keep Microsoft.Testing.Platform's coverage**, as Visual Studio XML, and run the coverage job
   on the repository's `homelab-public` runner beside the Sonar job. Their absolute source paths
   then match. The Build job still runs the tests on a GitHub-hosted runner, so the gate doesn't
   depend on the homelab (ADR-0006). The suite runs twice per pipeline.
3. **Adopt Standards' concurrency block unchanged.** A run on `main` is never cancelled once it
   starts. A pending one is replaced by a newer push, whose run covers the newer commit.
4. **Run the PR compare as its own job after the Sonar job**, in Standards' shape, rather than as
   the Sonar job's last step. Both queue on the one runner.
5. **Copy the pipeline check and run it as a mirroring repo.** A `pipeline workflow` Deviation in
   `.github/baseline-deviations.toml` makes it find the Pipeline workflow's stages by job id, and
   the `baseline` job runs it after the baseline check. `release.yml`'s Scan job is
   `release-scan`, so `ci.yml` is the only workflow with a `scan` job. The other intended drift is
   declared there too: the Pipeline workflow runs on Markdown-only changes. `test-coverage` also
   skips fork and Dependabot pull requests, which can't use the `homelab-public` runner. Standards
   guards only its Sonar job, against Dependabot alone.
6. **Let Dependabot propose any NuGet update except Roslyn's.** An `allow` list also limits
   security updates, so the list of three packages would leave a fixable CVE that the Scan fails on
   without a proposed fix. `Microsoft.CodeAnalysis.CSharp` and `.Workspaces` stay ignored, because
   raising them raises the host floor (ADR-0007).
7. **Keep the MSBuild files' 2-space indent and relax editorconfig-checker's indent size.** A
   `[*.{csproj,props,targets}]` section states the 2-space indent after the Baseline's 4-space one.
   Reindenting would break the aligned continuation lines of the MSBuild files and the Markdown
   lists. So `.editorconfig-checker.json` turns off `IndentSize`, as Standards' own does, and the
   other checks still run on every tracked file.

## Considered options

- **Moving to coverlet on VSTest**, to match Standards' .NET leg. It changes the test platform for
  no gain, and the job would still have to run on the homelab runner for its paths to match.
- **Keeping a concurrency group per push to `main`** with a declared Baseline Deviation. It keeps a
  verdict for every commit, at the cost of running every queued push in full.
- **Not copying the pipeline check**, keeping the Pipeline workflow's shape by hand. Before v3.1.0
  the check couldn't recognise a copy of `scan.yml`; now it can, so leaving it out would mean
  nothing in CI checks the shape.

## Consequences

- The copies drift from Standards until they are updated by hand, release by release.
- Fork and Dependabot pull requests get no coverage run, as they get no SonarQube analysis
  (ADR-0010).
- Two quick merges to `main` can leave the first one's run cancelled while pending. A release cut
  from that commit relies on the next run's verdict.
- No rule compares the copies with Standards' workflows and actions, so drift in what a copy does
  is caught only when it is diffed against a new release.

# ADR-0003: Publish from tags via trusted publishing, and gate everything at PR time

- **Status:** Accepted
- **Date:** 2026-07-23
- **Ticket:** [Decide the publish and CI story](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/7)
- **Map:** [Map: a portable house ruleset for .NET](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/1)
- **Supersedes nothing. Depends on:** [ADR-0001](0001-distribution-via-public-nuget-org.md) (public nuget.org distribution)

> ADR-0002 is reserved for the ruleset architecture warranted by
> [Audit the Mixologist ruleset against the universality test](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/4)
> and is not yet written. This ADR is numbered 0003 to avoid claiming that slot.
> **That slot is now filled:** [ADR-0002](0002-sealed-allowlist-ruleset-architecture.md).

## Amendments

The first two were made while writing the consumption spec
([#8](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/8)), and the third in an
architecture review ([#50](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/50)),
the fourth once the package was published
([#70](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/70)), and the fifth when two
pull requests had each opened a changelog section for the same unreleased version.
The decisions below stand; four statements in them did not, and the fifth amendment adds to them.

1. **There is no `AnalysisMode` tier** (decision 5's assertion table). #4 assumed the SDK's 27
   default-on `CA` rules could be restored past the blanket by an `AnalysisMode` tier, and left
   proving it to #8. Measured on SDK `10.0.110`: `AnalysisMode` and `AnalysisLevel` cannot reach past
   the blanket at **any** value, including `All` and `latest-all`. The `CA` rules are enumerated by
   diagnostic ID like every other tier — see [ADR-0002](0002-sealed-allowlist-ruleset-architecture.md)
   decision 4. The assertion row is corrected in place below, and the smoke test gains a row proving
   default-off rules stayed off.
2. **The environment open point (decision 3) is closed: the approval gate is adopted.**
   `release.yml`'s publish job declares `environment: release` with the repository owner as required
   reviewer and **`Prevent self-review` left off** — GitHub's default, verified, so a sole maintainer
   can approve their own deployment. (The prohibition on self-approval applies to pull request
   reviews, not to environment protection rules.) The push is unrevocable and a mistyped tag spends a
   version number permanently; one click is cheap insurance. The trusted publishing policy is scoped
   to the same environment.
3. **The smoke test inspects the package it is handed; it does not pack its own** (decision 5,
   [#50](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/50)). As first built,
   `scripts/verify-package.sh` packed a private `0.0.1-smoke` copy and asserted against that, while
   `release.yml` packed a *second* package at the tag version and pushed it. The one unrevocable
   artifact was never inspected, and decisions 4 and 5 were true only of a sibling. The script now
   takes the path of a `.nupkg` as its single required argument and reads the version from the
   package's own `.nuspec`. `release.yml` packs once at the tag version, gates that file and pushes
   that same file. `ci.yml` packs a smoke version and gates it. The fixture carries no default
   version, so the smoke version string lives only with whichever caller packs.
   The trade accepted is dev-machine ergonomics: running the gate locally is now two commands, pack
   then verify, rather than one. Folding packing back into the script would restore the one-command
   run and reopen the gap. This amendment exists so that nobody does that as a simplification.
4. **The analyzer project is no longer exempt from the `APB` rules** (decision 6,
   [#70](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/70)). Decision 6 called the
   hole inherent, because a project cannot be its own analyzer. Once a release exists on nuget.org,
   the analyzer project can reference *that* instead. It is held to the last published release, one
   release behind the source, and Dependabot raises the pin after each release. The paragraph is
   corrected in place below. A released rule whose false positive fires on the analyzer project's
   own code would otherwise deadlock the build and the fix. That case is answered by a temporary
   deviation in the local `.editorconfig`, scoped to the analyzer project's path, never by rolling
   the pin back (spec §7).
5. **The changelog collects changes under `## Unreleased`, and a tag is refused while that section
   exists** (decisions 8 and 9). Pull requests used to name the version they expected to ship in. A
   later change can demand a higher bump, so that number was a guess, and `scripts/deploy.sh` would
   have tagged it. The version is now chosen once, when the release is prepared, from everything that
   collected. `verify-release.sh` asserts the section is gone, as it does for `Unshipped.md`'s rows.
   The number is still judged rather than computed from the headings: a raised toolchain floor
   (major) and a new rule (minor) share one.

## Context

ADR-0001 settled distribution: `Aprbrown.Analyzers` ships as a public package on nuget.org. It
left the publish *path* open — how a version gets built, gated, versioned, and pushed.

The repository has **no CI of any kind** today (no `.github/` directory). Across the six-repo
fleet only `EveIndustryTools` has workflows, and those are project-management rather than
build/test. Its two self-hosted homelab runners (`homelab-eit-1/2`) exist because heavy iteration
was exhausting the GitHub Actions allowance, and are scoped to that repo. This repository is on the
`aprbrown-development` org (free plan) and is **private at the time of writing**.

[Choose a licence for the package](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/6)
resolved in parallel with this ticket and **decided the repository goes public** (MIT), with an ordering
constraint aimed squarely at this ADR: *review repository contents → flip public → then push*, because
ADR-0001's first push is unrevocable and a private `RepositoryUrl` would ship a permanent 404. The
decisions below were reached under the private assumption; where the flip changes them, that is called
out inline.

### The property that drives every decision below

**nuget.org versions are immutable and unrevocable.** A published `1.0.0` cannot be replaced; it can
only be delisted, which removes it from search and version resolution but leaves it downloadable
forever by exact version. ADR-0001 accepted this for *contents*. The consequence for *process* is
sharper: a version number is spent the moment it is pushed, and a gate that first fires at tag time
has already cost one.

This inverts the usual CI economics, in which release-time checks are a reasonable last line of
defence. Here, release-time is too late by construction.

### Credentials

ADR-0001 rejected private feeds partly because **Linux cannot encrypt NuGet credentials**
(`Password encryption is not supported on .NET Core for this platform`, verified on this machine), so
any long-lived token would sit in cleartext. A hand-run `dotnet nuget push` reintroduces exactly that
failure mode one layer up, in `~/.nuget/NuGet/NuGet.Config`.

nuget.org has offered **Trusted Publishing** since September 2025. A GitHub Actions job with
`permissions: id-token: write` calls `NuGet/login@v1`, which exchanges GitHub's signed OIDC token for
a **single-use API key valid for one hour**. No long-lived secret is created, stored, or rotated.

## Decision

### 1. Publishing is tag-triggered and keyless

A `v*` tag push runs `release.yml`, which builds, tests, packs, and pushes to nuget.org using an
OIDC-issued ephemeral key. No `NUGET_API_KEY` secret exists in this repository.

### 2. The git tag is the sole source of the version number

No `<Version>` property in `Directory.Build.props` or anywhere else. `release.yml` packs with
`-p:Version=${GITHUB_REF_NAME#v}`.

Rejected: **MinVer**. It would make every untagged build mint a height-based prerelease
(`0.0.0-alpha.0.7`), which forces a second decision — whether CI ever pushes prereleases, and where —
that this project does not need. Given the first push is unrevocable, the repository should contain
**no mechanism that mints publishable version numbers on its own**. A version exists only when one is
typed into `git tag`.

Rejected: a hand-edited `<Version>` property, which makes a release a three-part ritual (edit props,
edit `AnalyzerReleases.Shipped.md`, tag) in which two parts can silently disagree with the third.

### 3. Two workflows; `release.yml` is the only privileged one

`ci.yml` runs on pull requests and pushes to `main`. `release.yml` runs on `v*` tags and is the only
file that ever holds `id-token: write`. The trusted publishing policy names `release.yml`.

**Open point — environment scoping. → Closed by amendment 2: the gate is adopted.** A trusted publishing policy can optionally be scoped to a GitHub
Actions environment, which is how a required-reviewer approval gate is placed in front of the
unrevocable push. That was **unavailable** when this decision was taken — *"Users with GitHub Free plans
can only configure environments for public repositories"* — but #6's decision to go public makes it free.
Whether `release.yml`'s publish job gains `environment: release` is left open here; it is a one-field
policy edit on nuget.org plus two lines of YAML at implementation time, not a design fork, and the
decisions below hold either way.

The file that can mint a nuget.org key and push something unrevocable should be short enough to read
in one screen and boring enough that it almost never changes. A single workflow with a conditional
publish job means every future edit to PR CI happens inside the file holding publish rights.

**`release.yml` must not delegate its build to a reusable workflow** (`workflow_call`). OIDC workflow
claims are subtle across that boundary and the failure would surface at the push. If the build steps
grow enough to warrant sharing, use a **local composite action** (`.github/actions/…`), which runs
inside the calling job and leaves the OIDC claim untouched. Until then, duplicating a few setup lines
across the two files is the cheaper trade.

Runners are GitHub-hosted `ubuntu-latest`. The homelab runners are offline, scoped to another repo,
and — per ADR-0001's reasoning against a self-hosted feed — the fleet's ruleset should not depend on
the homelab being up. If the Actions allowance ever becomes a constraint here as it did for
`EveIndustryTools`, self-hosted runners remain available **without redesigning the publish story**:
OIDC token issuance works identically on self-hosted runners.

### 4. Every gate runs at PR time; `release.yml` re-runs the same set and discovers nothing new

Because a version number is spent on push, `release.yml` is a re-run, never a first look.

### 5. A pack-consume smoke test is a first-class gate, not a nicety

Unit tests over `DiagnosticAnalyzer` classes test the *analyzer*. They cannot test the *package*. The
delivery research
([#2](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/2)) produced a package that
built clean and **enforced nothing**, because `<None Include="build\**" Pack="true" />` silently omits
dotfiles. Nothing in an analyzer unit test suite catches that.

`scripts/verify-package.sh` ~~packs to~~ **takes an already-packed package and places it in** a
temporary folder feed (amendment 3), restores a fixture consumer project
against it, builds, and asserts the exact diagnostic ID set. The fixture covers one case per failure
class the design can produce:

| Assertion | Proves |
|---|---|
| An `APB` violation fires | The analyzer assembly is packed and loads |
| A `CA` violation fires | The ~~27~~ **29** enumerated `CA` IDs survive the blanket `none` ~~The `AnalysisMode` tier survives~~ — see amendment 1, and spec §10 correction 8 for the count |
| A `CA1707`-triggering name does **not** fire | The seal holds: ~~default-off rules stayed off~~ no category re-enable admitted it (added by #8; `CA1707` is default-on at `Hidden`, so `CA2007` is the default-off half — spec §10 correction 9) |
| A `Meziantou` violation fires with the package installed | Config-without-assembly binds when the assembly arrives |
| An IDE naming violation fires | Enumeration-by-ID works (#4 verified these are silently unenforced otherwise) |
| `MA0004` does **not** fire | The sole deliberate exclusion stays excluded |
| `TreatWarningsAsErrors` / `EnforceCodeStyleInBuild` arrive | Hazard H1 in #2 is a *silent* failure |

A shell script rather than an xunit test shelling out to `dotnet build`: the check's precondition is a
packed artifact and a temp feed, which is a shell job by nature, and a script runs identically on a dev
machine — the gate is not something only CI can execute.

This fixture doubles as the **executable form of the onboarding snippet**, so the consumption spec can
point at something provably working rather than describing it.

### 6. The repository is held to its own ruleset, by consuming the shipped file in place

The repository's projects reference **the same physical config file the packaging project packs**, via
a `GlobalAnalyzerConfigFiles` item — not a copy. One file, no drift, and every build exercises the
artifact being shipped. The repository takes the same pinned `Meziantou.Analyzer` and
`StyleCop.Analyzers` `PackageReference`s the spec prescribes, making it the **reference implementation
of the onboarding snippet**.

**A project cannot be its own analyzer.** `src/Aprbrown.Analyzers` cannot have the current `APB` rules
enforced against it; there is no build ordering that allows it short of committing a bootstrap DLL,
which is rejected. The `APB` rules therefore gate `Aprbrown.Analyzers.CodeFixes`, the packaging project,
and the tests from source via `ProjectReference` + `OutputItemType="Analyzer"`. The analyzer project is
held to the **last published** release instead, through a `PackageReference` to `Aprbrown.Analyzers`
under its own `PackageId` of `Aprbrown.Analyzers.Source`: one release behind, with Dependabot raising
the pin after each release. A released rule whose false positive fires on the analyzer project's own
code is answered by a temporary path-scoped deviation, removed when the pin reaches the fix (spec §7).

When a house rule trips on this repository's own code, **the fix is a local `.editorconfig` deviation,
not a change to the shipped config** — the same escape hatch every consumer gets. The analyzer projects
target `netstandard2.0` and will hit rules the `net10.0` fleet never does. This repository is a
consumer; if the deviation mechanism is uncomfortable here, that is signal about the mechanism.

### 7. The sealed blanket suppresses this repository's own safety net, and the local config restores it

`Microsoft.CodeAnalysis.Analyzers` ships the RS-series that keeps analyzer authors honest — RS1001
("Missing diagnostic analyzer attribute", category `MicrosoftCodeAnalysisCorrectness`, default-on
warning) through the RS2000-series that keeps `AnalyzerReleases.Shipped.md` / `.Unshipped.md`
truthful, including RS2008 "Enable analyzer release tracking".

The shipped config **opens with `dotnet_analyzer_diagnostic.severity = none`** and enumerates only what
is on. The RS-series is not in that allowlist. Combined with decision 6, dogfooding therefore
**silently switches off the entire analyzer-authoring ruleset in the one repository in the fleet where
it matters** — release tracking included, leaving `Unshipped.md` free to rot with nothing complaining.

**This repository's local `.editorconfig` re-enables the RS categories** —
`MicrosoftCodeAnalysisCorrectness`, `MicrosoftCodeAnalysisDesign`, `MicrosoftCodeAnalysisReleaseTracking`,
`MicrosoftCodeAnalysisPerformance` — at **category** level, one line each, so RS rules added in future
package versions are covered automatically. Precedence supports this: an `.editorconfig` entry beats a
global AnalyzerConfig outright, and a category severity beats the blanket
([configuration files](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/configuration-files#precedence)).

**Not** in the shipped config. The tempting counter-argument is the `MA0115` precedent from #4 — an
inert rule ships on, "covering the day a repo adopts it". But map Note 10 already ruled per-repo local
analyzer projects a **non-feature**, so there is no day to cover; shipping the RS-series would quietly
contradict it.

### 8. Release tracking is gated by the build, plus one release-time assertion

Given decision 7, release tracking is enforced by `dotnet build` + `TreatWarningsAsErrors` — no bespoke
CI step. `release.yml` adds one assertion of its own: **`AnalyzerReleases.Unshipped.md` must contain no
rule rows**.

The two are independent and catch different mistakes: the build check catches rules that were never
*recorded at all*; the release check catches rules recorded but never promoted to *shipped*. The
release check is deliberately version-agnostic rather than "the tag matches a `## Release X.Y` header",
which would wrongly fail every patch release, since a detection-fix patch adds no section.

### 9. `AnalyzerReleases.Shipped.md` is not the changelog

`Shipped.md` records rule *table* changes — IDs added, removed, severities changed — and is
machine-enforced, so it cannot rot. But map Note 11 defines a third release class: **patch for detection
fixes**. A patch where an existing rule starts catching a case it previously missed adds *nothing* to
`Shipped.md`, because the rule table is unchanged. Under `TreatWarningsAsErrors` that is precisely the
release that turns a consumer's green build red. **The most dangerous class of change is the one
`Shipped.md` is structurally blind to.**

A `CHANGELOG.md` therefore answers one question per version: **can this fail a build that was green on
the previous version?**

- **New rule or raised severity** — yes, by design. Opted into by upgrading.
- **Improved detection** — yes, *silently*. Same rule, more hits. Named out loud or it ambushes people.
- **Fixer added, false positive removed, docs** — no. Safe bump.

`release.yml` cuts a GitHub Release whose body is that version's CHANGELOG section, so there is exactly
one authored source and the release page cannot disagree with the repository.

Rejected: release notes auto-generated from commit messages. Commits describe what the implementer did;
this changelog must answer what happens to the consumer's build, and no commit convention reliably
encodes "this now catches more".

### 10. Package metadata is an explicit, reviewed allowlist

- **No `.snupkg`, no `.pdb` in the package** for v1. ADR-0001 names a `.pdb` embedding local paths as an
  unrevocable leak, and debugging an analyzer from a consumer machine is a non-scenario — the place to
  debug it is this repository's test project. Shipping symbols later is purely additive.
- **`ContinuousIntegrationBuild=true` in CI** regardless: it normalises embedded paths and costs nothing.
- **A package-specific README** (`PackageReadmeFile`), not the repository README. Different audiences, and
  the repository README is where an internal URL would plausibly wander in. It carries the onboarding
  snippet, so the nuget.org page *is* the install instructions.
- **`PackageProjectUrl`, `RepositoryUrl` and `HelpLinkUri` point at their public repository locations.**
  Taken under the private assumption this was a hedge — correct the day the repository went public, a
  cosmetic 404 until then. #6 has since decided the flip happens **before** the first push, so they are
  simply correct. Omitting `HelpLinkUri` would buy nothing regardless — the IDE's fallback for an unknown
  `APB0001` is a web search that finds nothing either.

### 11. The first tag is `v1.0.0-preview.1`, and it is expected to be thrown away

Several things can only be tested against production nuget.org: the trusted publishing policy actually
matching (owner, repository and workflow filename must all line up), the rendered package contents, and
a real consumer restoring from the real feed.

A fourth applied under the private assumption: the **7-day pending-activation window**. A policy created
against a *private* repo is only temporarily active until a successful publish stamps the GitHub
repository and owner IDs into it, guarding against resurrection attacks; without a publish inside 7 days
it goes inactive (restartable at any time). Under #6's flip-before-push ordering this may not apply at
all — but it is a reason the preview is *more* valuable if the flip is ever deferred, never a reason it
is less.

A disposable preview costs nothing — nobody references it, and burning a preview version number is what
preview version numbers are for. It moves every first-run failure onto a version *designed* to be
disposable, and it stamps the policy permanently active before the release that matters. `Mixologist`,
already chosen under map Note 9 as the onboarding canary because it should light up at zero, then
consumes the preview from real nuget.org as the final validation. Only then is `v1.0.0` tagged.

## Consequences

### What this forces

- **Implementation prerequisites, in order.** #6 fixes the first two steps: **review repository contents,
  then flip public** — `CLAUDE.md`, `docs/agents/` and `.claude/` become readable, as does this map's
  issue history. Only then: a nuget.org account; a trusted publishing policy naming owner
  `aprbrown-development`, repository `Aprbrown.Analyzers`, workflow file `release.yml`; the nuget.org
  **profile name** (not email) available to `NuGet/login@v1`, stored as a repository secret; and finally
  the `v1.0.0-preview.1` rehearsal. The policy is still best created close to the first publish rather
  than in advance.
- **`.github/workflows/ci.yml`, `.github/workflows/release.yml`, `scripts/verify-package.sh`, a fixture
  consumer project, `CHANGELOG.md`, and a package README** all become deliverables of the consumption
  spec.
- **The repository's own `.editorconfig` becomes load-bearing**, holding both the RS-category re-enables
  and any `netstandard2.0`-driven deviations.

### Accepted costs

- **The first release is a two-step ritual** (preview, validate against `Mixologist`, then release) rather
  than one tag.
- **A few duplicated setup lines** between `ci.yml` and `release.yml`, accepted deliberately over a
  reusable-workflow indirection that could confuse the OIDC claim.
- **The PR-time gates and the preview rehearsal are the primary protection on the unrevocable push**,
  by design — they run whether or not an approval gate exists. An approval gate was unavailable when this
  decision was taken (*"Users with GitHub Free plans can only configure environments for public
  repositories"*), which is one of the two arguments this ticket fed into
  [#6](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/6); #6's decision to go public
  makes it available at zero cost, and it is left as the open point under decision 3.
- **Going public also removes the Actions allowance as a constraint here** (unlimited minutes on public
  repositories versus 2,000/month), so the self-hosted-runner escape hatch that `EveIndustryTools` needed
  is unlikely ever to be reached by this repository.

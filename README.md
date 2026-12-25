# Aprbrown.Analyzers

One .NET coding standard, delivered as a NuGet package.

It ships six custom [Roslyn](https://learn.microsoft.com/dotnet/csharp/roslyn-sdk/) analyzers
(`APB0001`–`APB0006`, three with a code fix) and — the larger half — a configuration that decides which
**392 rules** from `Meziantou.Analyzer`, `StyleCop.Analyzers` and the .NET SDK's own `CA` and `IDE`
analyzers are switched on. There is a single universal ruleset: no profiles, no presets, nothing to
configure. Anything you disagree with, you override in your own `.editorconfig`, which always wins.

C# only, and it needs a toolchain hosting Roslyn 5.9 or newer (.NET SDK 10.0.400+, Visual Studio 2026
18.9+).

## Installing

**→ [`docs/consuming.md`](docs/consuming.md) is the install guide**, and is also the package's
nuget.org page. In short: reference the package from your `Directory.Build.props`, then add the
`.editorconfig` entries that a package cannot carry for you.

```xml
<PackageReference Include="Aprbrown.Analyzers" Version="4.0.0" PrivateAssets="all" />
```

The package carries `Meziantou.Analyzer` and `StyleCop.Analyzers`, so a repository needs no reference to
either: upgrading this package is how a new vendor version arrives. Adopting it switches
`TreatWarningsAsErrors` on by default, so it will fail builds that currently pass — read the install
guide before starting.

## The custom rules

- **`APB0001`** — no primary constructors on classes or structs. Injected dependencies belong in an
  explicit constructor assigning readonly fields. Records are exempt.
- **`APB0002`** — no default value on a `CancellationToken` parameter. A defaulted token lets a caller
  drop cancellation invisibly at the call site.
- **`APB0003`** — an interface implementation's parameter names must match the interface's. `CA1725`,
  also on, covers base-class overrides; it reports some interface implementations too, and the
  package suppresses those (`APBS0001`) so `APB0003` is the single, stricter report. Ships with a
  code fix.
- **`APB0004`** — a wrapped expression body's `=>` ends the declaration line rather than starting the
  next one. Lambdas and switch-expression arms are not covered. Ships with a code fix.
- **`APB0005`** — a comment goes on its own line above the code it describes, never trailing it.
  Block comments, documentation, preprocessor lines and tool directives are exempt. Ships with a code
  fix that hoists the comment above the line it trailed.
- **`APB0006`** — conditional expressions are not nested. A conditional inside a lambda, anonymous
  method or local function is in a scope of its own; `?.`, `??`, `??=` and switch expressions are not
  conditionals.

Full detail, including the other 386 rules and everything deliberately left off, is in
[`docs/consuming.md`](docs/consuming.md#the-rules).

## Documentation

| Document | Who it is for |
|---|---|
| [`docs/consuming.md`](docs/consuming.md) | **Consumers.** Install, configure, override, troubleshoot. Packed as the package README, so it is also the nuget.org page. |
| [`docs/analyzer-rules/`](docs/analyzer-rules/README.md) | **Whoever chooses the ruleset.** Every rule that could be enforced, on or off, with an example broken and fixed. |
| [`CHANGELOG.md`](CHANGELOG.md) | **Upgraders.** What each version does to a consumer's build, grouped by build impact. Each GitHub Release body is cut from it. |
| [`docs/spec.md`](docs/spec.md) | **Contributors.** The implementation spec: what v1 ships, how the configuration is derived, the six analyzers specified by behaviour, packaging. |
| [`GLOSSARY.md`](GLOSSARY.md) | Vocabulary used across the other documents. |
| [`docs/adr/`](docs/adr/) | The decisions behind all of the above, and why. |

## Repository status

The six analyzers, the `APBS0001` suppressor and the `APB0003` and `APB0004` code fixes are proven
end to end from a packed `.nupkg` by `scripts/verify-package.sh`, and the shipped configuration is
complete at 392 enumerated rules. This repository is held to that ruleset itself, and CI gates every pull request against it.

The release pipeline is in place: a `v*` tag builds, tests, runs the same pack-consume gate, waits for
an approval click, and publishes to nuget.org with a keyless one-hour credential.

**`1.0.0` is published on [nuget.org](https://www.nuget.org/packages/Aprbrown.Analyzers).**
Onboarding the rest of the fleet is tracked in the
[issue backlog](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues).

## Development

### Layout

| Path | Purpose |
|---|---|
| `src/Aprbrown.Analyzers/` | The analyzers themselves (`DiagnosticAnalyzer` implementations), `netstandard2.0` |
| `src/Aprbrown.Analyzers.CodeFixes/` | Matching `CodeFixProvider`s, `netstandard2.0`. Needs `Microsoft.CodeAnalysis.CSharp.Workspaces` — a fix that renames a symbol returns a changed solution, not a changed document |
| `src/Aprbrown.Analyzers.Package/` | Packaging project. Ships the two assemblies, the MSBuild props and the shipped configuration; builds no code of its own |
| `tools/RuleReference/` | Keeps `docs/analyzer-rules/` in step with the analyzers and the shipped configuration. Run it with `scripts/rule-reference` |
| `tests/Aprbrown.Analyzers.Tests/` | Unit tests using `Microsoft.CodeAnalysis.Testing` verifiers |
| `tests/Fixture.Consumer/` | Consumer fixture for the pack-consume smoke test. Deliberately outside the solution |

The analyzers target `netstandard2.0` and pin Roslyn to `5.9.0`, so they load in every host (MSBuild,
Visual Studio, Rider, `dotnet build`) running Roslyn 5.9 or newer: .NET SDK 10.0.400+ or Visual Studio
2026 18.9+. An analyzer built against an older Roslyn loads in a newer host, never the reverse, and a
host older than the pin fails the build with `CS9057`. Raising the pin is a major
release ([ADR-0013](docs/adr/0013-raise-the-roslyn-pin-to-5-9-and-test-both-sdk-bands.md)). `global.json`
builds everything on the oldest supported SDK band, 10.0.4xx, and CI repeats the pack-consume smoke
test on the newest .NET SDK. Test and packaging projects target .NET 10.

### Building and testing

```bash
dotnet build Aprbrown.Analyzers.slnx
dotnet test --solution Aprbrown.Analyzers.slnx
```

Unit tests test the analyzers; they cannot test the *package*. The pack-consume smoke test does — it
takes a packed package, restores `tests/Fixture.Consumer` against it from a temp feed, builds, and
asserts an exact diagnostic set. It never packs one itself, so the package a release pushes is the
one it gated ([ADR-0003](docs/adr/0003-tag-triggered-trusted-publishing-with-pr-time-gates.md)
amendment 3). Run it on any dev machine by packing a smoke version first:

```bash
dotnet pack src/Aprbrown.Analyzers.Package/Aprbrown.Analyzers.Package.csproj -c Release \
  -o artifacts -p:Version=0.0.1-smoke
./scripts/verify-package.sh artifacts/Aprbrown.Analyzers.0.0.1-smoke.nupkg
```

Run the same script from `tests/newest-sdk` to consume the package with the .NET 11 SDK, which the
`global.json` there selects.

`./scripts/tests/verify-package-tests.sh` checks, in seconds and without the SDK, that the gate
refuses deliberately broken packages, `./scripts/tests/ruleset-diff-tests.sh` that its comparison
with the expected ruleset names every line that differs, and `./scripts/tests/diagnostic-diff-tests.sh`
that its comparison of a fixture build against the fixture's expectation markers does the same.

`tests/Fixture.Consumer` is outside the solution because it only builds once the package has been
packed, so the pack-consume smoke test drives it rather than `dotnet build`. Each line in it that should raise a
diagnostic says so in a trailing `// expect: <ID> <severity>` comment, at the severity the rule ships
at; any line without one must stay silent. A new fixture case is the violating line and its marker.

### Triaging SonarQube rules

`./scripts/sonar-untriaged.sh` lists the SonarQube C# rules firing in the fleet that have no row in
the [`docs/spec.md`](docs/spec.md) §2.5 verdict table, and exits non-zero while any does; it also
lists covered rules that still have open issues, which are detection gaps rather than newcomers
([ADR-0008](docs/adr/0008-cover-sonarqube-findings-with-the-house-ruleset-not-sonaranalyzer.md)).
It needs a machine that can reach the server, so it runs on demand rather than in CI:

```bash
SONAR_HOST_URL=https://sonarqube.example SONAR_TOKEN=<user token> ./scripts/sonar-untriaged.sh
```

`./scripts/tests/sonar-untriaged-tests.sh` checks its table parsing and comparison against canned
API responses, without network access.

### Adding an analyzer

1. Add the `DiagnosticAnalyzer` under `src/Aprbrown.Analyzers/`, with a unique diagnostic ID and a
   `DiagnosticDescriptor` in `Descriptors.cs`.
2. Add a matching `CodeFixProvider` under `src/Aprbrown.Analyzers.CodeFixes/` if the diagnostic is
   mechanically fixable.
3. Add tests under `tests/` covering both the triggering case and at least one near-miss that must
   *not* report.
4. Specify the rule in [`docs/spec.md`](docs/spec.md) §3 — ID, category, default severity, rationale,
   what it must *not* flag, and the required test cases — and add it to `AnalyzerReleases.Unshipped.md`.
5. Add it to the shipped configuration by ID. A rule absent from that allowlist is off, however the
   analyzer is written. Add the same line to [`tests/expected-ruleset.txt`](tests/expected-ruleset.txt),
   the expected ruleset the shipped config is compared against line for line; any change to the
   house ruleset is made in both files, followed by `./scripts/rule-reference`, which flags the rule
   in [`docs/analyzer-rules/`](docs/analyzer-rules/README.md).
6. Document it in [`docs/consuming.md`](docs/consuming.md) — that document is where a consumer learns
   what a rule does, and every diagnostic's IDE help link points at it. The descriptor contract test
   (`tests/Aprbrown.Analyzers.Tests/DescriptorContractTests.cs`) picks the new rule up unedited and
   fails `dotnet test` unless its help link lands on a heading there and its default severity is the
   one step 5 shipped.
7. Record it in [`CHANGELOG.md`](CHANGELOG.md) under `## Unreleased`, adding that section at the top
   if the last release left none, and classify it by build impact. Leave the version number to the
   release: where `docs/spec.md` has to say when the change arrived, write `(Unreleased)`. A new rule
   can fail a build that was green on the previous version, and the changelog is the only place that
   says so — release tracking covers the rule table, not the consequence.

### Releasing

**The git tag is the only source of a version number.** No `<Version>` property exists anywhere in this
repository and nothing in it mints a publishable version on its own; a version exists only when one is
typed into `git tag`. nuget.org versions are immutable and unrevocable, so a version number is spent the
moment it is pushed.

Every gate therefore runs at pull request time, and
[`release.yml`](.github/workflows/release.yml) re-runs the same set expecting to discover nothing new.
It adds only the three checks that cannot pass before a release is prepared, all in
`scripts/verify-release.sh` and all runnable locally:

```bash
./scripts/verify-release.sh 1.0.0        # the three release-time gates
./scripts/changelog-section.sh 1.0.0     # the release body, exactly as the workflow cuts it
```

1. `AnalyzerReleases.Unshipped.md` holds no rule rows — the build already catches rules that were never
   *recorded*; this catches rules recorded but never promoted to *shipped*.
2. `CHANGELOG.md` has no `## Unreleased` section, so no change ships without a version accounting for it.
3. `CHANGELOG.md` has a non-empty section for the version, because the GitHub Release body is cut from
   it. A prerelease tag reads the section of the version it prefixes: `v1.0.0-preview.1` is a rehearsal
   for `1.0.0` and carries that version's build impact.

To cut a release:

1. In a pull request, promote `AnalyzerReleases.Unshipped.md`'s rows into `AnalyzerReleases.Shipped.md`
   under a `## Release X.Y` heading, choose the version from the highest build impact under
   `## Unreleased` (see the table at the head of the changelog), and rename that heading and every
   `(Unreleased)` in `docs/spec.md` to it. `/write-changelog` in Claude Code does all of this.
2. Merge it.
3. Run `scripts/deploy.sh` (or `/deploy` in Claude Code) from any checkout. It releases the version the
   changelog's top section names: runs `verify-release.sh`, pushes the annotated tag, follows
   `release.yml`, then confirms the version is listed on nuget.org and the GitHub Release exists. A
   rerun resumes a tag it already pushed.

Publishing pauses on the `release` environment for an approval click before anything reaches nuget.org,
and uses a single-use OIDC-issued key valid for one hour — there is no long-lived nuget.org credential
in this repository.

The one repository secret involved is **`NUGET_USER`**, holding the nuget.org *profile name* — not the
email address. It is what the trusted publishing policy is matched against; there is no `NUGET_API_KEY`,
and nothing to rotate.

### Repository tooling

Agent skills come from the globally installed `mattpocock-skills` plugin, with one exception:
`/write-changelog` (`.claude/skills/write-changelog/`) prepares a release's `CHANGELOG.md` section,
version number and release tracking from the commits since the last tag. `docs/agents/` configures
the plugin's skills for this repository: the issue tracker, the triage labels and the domain docs.
None of it is part of the shipped package.

## Licence

[MIT](LICENSE) — `Copyright (c) 2026 Andrew P R Brown`.

The package declares this as an SPDX expression
(`<PackageLicenseExpression>MIT</PackageLicenseExpression>`) rather than shipping a licence file, so
`LICENSE` above is not packed into the `.nupkg`.

# Aprbrown.Analyzers

A Roslyn analyzer package that carries one .NET coding standard to every repository in a small
personal fleet. The package ships six custom analyzers and — more importantly — the configuration
that decides which of the 217 rules from several analyzer vendors are switched on.

## Language

**House ruleset**:
The single, universal set of rules this package enforces, spanning custom, third-party and SDK
analyzers. There is exactly one; it is not parameterised per project.
_Avoid_: profile, preset, style guide, standard

**Shipped config**:
The global AnalyzerConfig file packed inside the package (`Aprbrown.Analyzers.globalconfig`) that
sets a severity for every rule in the house ruleset.
_Avoid_: globalconfig, editorconfig, ruleset file, .ruleset

**Expected ruleset**:
The independent, checked-in record of every setting the shipped config must contain, against which
the shipped config is compared exactly, as a consumer receives it. Deliberately a second copy: a change to the house ruleset is
made in both, and any line where they disagree is named.
_Avoid_: oracle, golden file, snapshot, baseline

**Sealed allowlist**:
The shape of the shipped config: a blanket `none` followed by an explicit enumeration of every rule
that is on. Sealed because a rule not named in it is off, including rules that do not exist yet.
_Avoid_: whitelist, opt-in list

**The blanket**:
The single `dotnet_analyzer_diagnostic.severity = none` line that opens the shipped config and
switches off every analyzer diagnostic before any rule is enumerated back on.
_Avoid_: catch-all, default off, global none

**Universality test**:
The admission test a rule must pass to enter the house ruleset: it is excluded only if its rationale
is *false* in some kind of .NET project. A rule that is merely silent elsewhere is admitted.
_Avoid_: project-independence test, generality test

**Deviation**:
A rule severity a consuming repository overrides in its own local `.editorconfig`, which outranks
the shipped config. The supported escape hatch from the house ruleset.
_Avoid_: override, exception, suppression, opt-out

**Carve-out**:
A deviation scoped to a path glob, such as relaxing a rule under `tests/`. Distinct from a plain
deviation because path scoping *cannot* travel in a global config and is therefore always local.
_Avoid_: exclusion, path exception, ignore rule

**Baseline Deviation**:
An intentional drift of this repository's own pipeline or Baseline files from `Standards`, declared
with a reason in `.github/baseline-deviations.toml`. `Standards` calls it a Deviation; it has nothing
to do with the house ruleset.
_Avoid_: deviation (unqualified), exception

**The fleet**:
The owner's .NET repositories that adopt the package. Membership is not enumerated: a repository joins
by onboarding, and each is responsible for meeting the standard this package defines.
_Avoid_: the repos, consumers, downstream projects

**Vendor analyzer**:
A third-party analyzer package the house ruleset draws rules from (`Meziantou.Analyzer`,
`StyleCop.Analyzers`), carried by this package: `StyleCop.Analyzers` at one exact version,
`Meziantou.Analyzer` at a minimum. A consuming repository normally references neither directly;
upgrading this package is how it receives a new vendor version. It may reference
`Meziantou.Analyzer` to take a newer version sooner.
_Avoid_: third-party dependency, upstream package, bundled analyzer

**Onboarding**:
The one-off work of adopting the package in a consuming repository: adding the package reference,
adding the carve-out template, and fixing every violation in one pass.
_Avoid_: migration, rollout, adoption ramp

**Detection fix**:
A change that makes an existing rule catch a case it previously missed. The rule table is unchanged,
so it is invisible to release tracking, yet it can turn a consumer's green build red.
_Avoid_: bug fix, improvement

**Sonar verdict**:
The decision recorded for a SonarQube rule that fires in the fleet: *covered*, when a rule in the
house ruleset enforces it in the build; *signal*, when the house ruleset agrees with it but leaves
it to SonarQube; or *rejected*, when it fails the universality test and SonarQube stops reporting it.
_Avoid_: triage outcome, Sonar status, mapping

**Detection gap**:
A finding SonarQube reports under a covered rule on code the build passed: evidence that the house
rule covering it misses a case, and the usual origin of a detection fix.
_Avoid_: false negative, miss, leak

**Toolchain floor**:
The oldest .NET SDK and IDE that can load the analyzers, set by the Roslyn version they are built
against. A host older than the floor fails the build with `CS9057`, so raising it is a major release.
_Avoid_: minimum SDK, supported versions

**Pack-consume smoke test**:
The gate that proves an already-built package delivers the house ruleset intact to a consumer. It
inspects the package it is handed and never makes its own.
_Avoid_: package verification, smoke script, pack test

**Consumer fixture**:
The stand-in consuming project the pack-consume smoke test restores against the package. Every
diagnostic it raises is declared in its own source, by expectation markers.
_Avoid_: test project, sample consumer, fixture app

**Expectation marker**:
A comment on its own line in a consumer fixture, naming each diagnostic, at its shipped severity,
that the line directly below must raise. A line or file without one must raise nothing, so silence is
asserted as exactly as firing.
_Avoid_: annotation, expect comment, assertion

**Descriptor contract test**:
The test that holds every rule the package defines to what a consumer is told about it: its help
link lands on a heading of the consumer documentation, and its default severity is the one the
shipped config sets. A rule added later is covered without the test being edited.
_Avoid_: descriptor test, metadata test, help-link check

**Documentation**:
The XML doc on a member, written for its caller: complete enough that an editor's tooltip explains
the member without its body being read. Welcome wherever it is complete.
_Avoid_: doc comments, comments, XML comments

**Comment**:
Any note in source code that is not documentation. Rare by design: justified only where the code
cannot explain itself, and then it explains the code, never the decision, ticket or document behind
it.
_Avoid_: remark, note, inline documentation

**Trailing comment**:
A comment that shares its line with code before it, rather than sitting on its own line above the
code it describes.
_Avoid_: inline comment, end-of-line comment, same-line comment

**Diagnostic contract**:
What a rule's diagnostic promises its code fix: where it is reported and the conclusion it carries,
so the fix acts on the analyzer's finding rather than re-deriving it.
_Avoid_: property bag, payload, diagnostic properties

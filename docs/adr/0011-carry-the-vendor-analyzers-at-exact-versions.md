# ADR-0011: Carry the vendor analyzers at exact versions

- **Status:** Accepted; the exact versions in decisions 1 and 2 superseded by
  [ADR-0014](0014-carry-the-vendor-analyzers-at-minimum-versions.md)
- **Date:** 2026-12-13
- **Ticket:** [Carry the vendor analyzers at exact versions](https://github.com/aprbrown-development/Aprbrown.Analyzers/issues/116)
- **Supersedes:** [ADR-0002](0002-sealed-allowlist-ruleset-architecture.md) decision 1 only; decisions 2–5 stand

## Context

ADR-0002 shipped the configuration but not the third-party assemblies, so that each consuming
repository pinned its own `Meziantou.Analyzer` and `StyleCop.Analyzers`. Its reason was to avoid a
version fight at adoption: `EveIndustryTools` pinned a different Meziantou version.

In practice, that left Dependabot raising vendor bumps in every repository of the fleet, and they
went red. The seal held: no rule outside the shipped config fired anywhere. Every analyzer failure
was a detection change in a rule the house ruleset enables. StyleCop 1.2.0-beta.556 → 1.3.180
extended `SA1202`–`SA1204` to records. A repository therefore met vendor changes at whatever moment
Dependabot chose, often bundled with unrelated packages whose own failures (`CS1705`, `NU1004`) hid
the cause.

## Decision

1. **The package takes NuGet dependencies on the vendor analyzers, at exact versions** (`[x]` in
   `Directory.Packages.props`, which pack carries into the nuspec unchanged). A consuming repository
   references only `Aprbrown.Analyzers`, and upgrading it is the one step at which vendor changes
   arrive and are fixed. Dependabot never raises version updates for transitive NuGet packages, so
   the fleet stops receiving vendor PRs.
2. **A direct vendor reference in a consumer is an error, not an override.** Above the pin, restore
   reports `NU1608`, which `TreatWarningsAsErrors` makes an error. Below it, restore reports `NU1605`,
   an error by default. The version fight ADR-0002 avoided becomes a deliberate per-repository
   migration.
3. **A shipped target fails the build when a vendor analyzer assembly is missing.** NuGet's new
   resolver silently removes an exact-pinned dependency when central transitive pinning sets a higher
   version, which leaves a green build that enforces nothing.
4. **The shipped config names `SA0001` as `none`.** It escapes the blanket but obeys its ID in a global
   config. Once the package carries StyleCop, it owns that way past the seal too.
5. **Any vendor version change is a minor release.** It can fail a green build through detection
   changes no one wrote or can enumerate. The package's own detection fixes stay patch.

## Considered options

- **Embedding the vendor DLLs in the package's `analyzers/` folder.** When a consumer also references
  the vendor package, the SDK keeps whichever DLL has the higher assembly version, with no warning;
  at equal versions both load and every diagnostic is reported twice. Redistribution also carries the
  MIT and third-party notices.
- **A minimum range (`>= x`).** A consumer's own reference, or another package needing more, lifts
  the vendor version without a warning. The package version would no longer decide.
- **Keeping ADR-0002 decision 1 and grouping or ignoring vendor bumps in each repository's Dependabot
  configuration.** That leaves every repository choosing its own vendor versions, the drift this
  change exists to remove.

## Consequences

- A stable package cannot cleanly depend on a prerelease (`NU5104`), so StyleCop moves to the
  stable 1.3.180 and must stay on stable releases.
- Vendor analyzers reach a project further down the reference chain if a repository omits
  `PrivateAssets="all"` on its `Aprbrown.Analyzers` reference, and arrive there without the shipped
  config. Vendor defaults then fire unsealed: loud, not silent.
- `src/Aprbrown.Analyzers`, which builds against the published package one release behind, takes its
  vendor analyzers from that package. Every other project here references them directly at the pinned
  versions. Until that pin reaches the first release carrying them, the analyzer project runs no vendor
  rules.

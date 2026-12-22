# ADR-0014: Carry the vendor analyzers at minimum versions

- **Status:** Accepted
- **Date:** 2026-12-22
- **Supersedes:** the exact versions in
  [ADR-0011](0011-carry-the-vendor-analyzers-at-exact-versions.md) decisions 1 and 2; the package
  still carries both vendor analyzers, and decisions 3-5 stand

## Context

ADR-0011 carried both vendor analyzers at exact versions, so that a consuming repository's vendor
version was always the one the package named. An exact range means a repository that wants a newer
vendor version must wait for a release of this package. `Meziantou.Analyzer` in particular releases
often, sometimes several times a week.

## Decision

1. **The package depends on `Meziantou.Analyzer` and `StyleCop.Analyzers` at minimum versions** (`x`,
   not `[x]`, in `Directory.Packages.props`). Each minimum is the version this package is built and
   tested with.
2. **A consuming repository may reference a vendor analyzer directly to raise it.** Below the minimum,
   restore still fails with `NU1605`.

## Consequences

- A repository with no reference of its own sees no difference: NuGet resolves a dependency to the
  lowest version that satisfies it, which is the minimum. Upgrading this package is still how the
  vendor versions move.
- A repository that references a vendor directly, raises it by central transitive pinning, or takes it
  through another package that needs a newer one, runs a version this package was not tested with, and
  restore says nothing. The sealed allowlist keeps new rules off, but rules already on can catch more.
  ADR-0011 rejected a minimum range for this reason; that cost is now accepted.
- Central transitive pinning to a higher version no longer drops the vendor analyzer, the case that
  prompted ADR-0011 decision 3. The guard stays, since excluded assets can still leave one out.
- Raising a minimum is still a minor release, as ADR-0011 decision 5 sets out.

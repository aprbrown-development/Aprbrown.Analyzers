# ADR-0014: Carry Meziantou.Analyzer at a minimum version

- **Status:** Accepted
- **Date:** 2026-12-22
- **Supersedes:** [ADR-0011](0011-carry-the-vendor-analyzers-at-exact-versions.md) decisions 1 and 2,
  for `Meziantou.Analyzer` only; they stand for `StyleCop.Analyzers`, and decisions 3-5 stand for both

## Context

ADR-0011 carried both vendor analyzers at exact versions, so that a consuming repository's vendor
version was always the one the package named. `Meziantou.Analyzer` releases often, sometimes several
times a week, and an exact range means a repository that wants a newer version must wait for a release
of this package.

## Decision

1. **The package depends on `Meziantou.Analyzer` at a minimum version** (`x`, not `[x]`, in
   `Directory.Packages.props`). The minimum is the version this package is built and tested with.
2. **A consuming repository may reference `Meziantou.Analyzer` directly to raise it.** Below the
   minimum, restore still fails with `NU1605`.
3. **`StyleCop.Analyzers` stays at an exact version.**

## Consequences

- A repository with no reference of its own sees no difference: NuGet resolves a dependency to the
  lowest version that satisfies it, which is the minimum. Upgrading this package is still how the
  vendor version moves.
- A repository that references `Meziantou.Analyzer` directly, or takes it through another package that
  needs a newer one, runs a version this package was not tested with, and restore says nothing. The
  sealed allowlist keeps new rules off, but rules already on can catch more. ADR-0011 rejected a
  minimum range for this reason; that cost is now accepted.
- Raising the minimum is still a minor release, as ADR-0011 decision 5 sets out.
- `scripts/verify-package.sh` checks the two vendors' ranges separately.

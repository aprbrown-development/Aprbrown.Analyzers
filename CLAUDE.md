# CLAUDE.md

Guidance for Claude Code when working in this repository.

Aprbrown.Analyzers is a Roslyn analyzer + code fix package for .NET. See `README.md`
for the planned layout and build commands.

Run `scripts/check` before a PR: it runs `scripts/lint` (editorconfig-checker and
`dotnet format --verify-no-changes`), restores, builds with warnings as errors, and runs the
tests, as CI does. `scripts/format` fixes what `dotnet format` reports.

Every project restores with a `packages.lock.json`, and CI restores in locked mode: commit the
lockfile a package change rewrites.

Run tests alone with `dotnet test --solution Aprbrown.Analyzers.slnx -c Release` (the .NET 10
SDK rejects a positional solution).

Run `scripts/rule-reference` after changing the shipped config or updating an analyzer package or the
.NET SDK. It updates `docs/analyzer-rules`, and names each new rule whose examples you then write by
hand. For a vendor package, also read its release notes and add a `### Since <version>` section, with
new examples, to each rule that now reports different code. `docs/analyzer-rules/README.md` has the
format.

Tests assert with Shouldly, except where the Roslyn analyzer and code fix verifiers do it.

## Agent skills

### Issue tracker

Issues and specs live as GitHub issues in `aprbrown-development/Aprbrown.Analyzers`,
managed with the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

The five canonical triage roles, each label string equal to its name. See
`docs/agents/triage-labels.md`.

### Domain docs

Single-context — `GLOSSARY.md` and `docs/adr/` at the repo root. See
`docs/agents/domain.md`.

# Analyzer rules

Every rule that could be enforced through this package, whether or not it is: what it reports, code
that breaks it, the same code fixed, and whether `dotnet format` can do the fixing. The documents are
for choosing which rules to enforce next. [`docs/consuming.md`](../consuming.md#the-rules) describes
the ones already on.

<!-- overview:start -->
| Document | Rules | Enabled | Cannot be enabled | Not enabled | Not enabled, fixed by `dotnet format` |
|---|---|---|---|---|---|
| [`APB.md`](APB.md) | 6 | 6 | 0 | 0 | 0 |
| [`IDE.md`](IDE.md) | 123 | 102 | 4 | 17 | 13 |
| [`CA.md`](CA.md) | 318 | 121 | 0 | 197 | 30 |
| [`SA.md`](SA.md) | 202 | 35 | 4 | 163 | 111 |
| [`MA.md`](MA.md) | 245 | 129 | 0 | 116 | 69 |
| [`ASPNET.md`](ASPNET.md) | 48 | 0 | 0 | 48 | 4 |
| [`SYSLIB.md`](SYSLIB.md) | 13 | 0 | 0 | 13 | 5 |
| [`xUnit.md`](xUnit.md) | 115 | 0 | 0 | 115 | 57 |
| [`EF.md`](EF.md) | 4 | 0 | 0 | 4 | 2 |
<!-- overview:end -->

A rule marked ✅ **Enabled** is on in the shipped config at `warning` or `error`. To enable another,
follow the README's steps for [a change to the ruleset](../../README.md#adding-an-analyzer) from
step 5, then run `scripts/rule-reference` to move the flag.

A rule marked ⛔ **Cannot be enabled** contradicts one that is. To adopt it, turn the enabled rule off
first, or change the option that makes the two disagree.

## Reading an entry

- **Fixed by `dotnet format`** means it applies a fix for the rule across a solution. It acts only on
  a severity it finds in an `.editorconfig`, never on one from this package, so add
  `dotnet_diagnostic.<ID>.severity = warning` to yours first. Then run `dotnet format style` for an
  `IDE` rule, or `dotnet format analyzers` for any other, with `--severity warn --diagnostics <ID>`.
  Review the diff: some fixes are partial, and a fixer may skip a case it cannot handle. Where the
  fixer's result was poor, the example shows a better fix instead.
- **Vendor default** is the severity the rule has without this package. `suggestion` and `silent`
  never fail a build.
- **Mutually exclusive with** links a rule that contradicts this one: some ordinary code cannot
  satisfy both, so enable at most one. This is judged under the options the shipped config sets. A
  pair that one unset option can reconcile is not listed, such as `IDE0160` and `IDE0161`, where the
  option picks which of the two reports.
- **Examples** were compiled against the analyzer when written: it reports the first block and not
  the second. An entry says so where that could not be done. The `IDE` rules that no build reports
  were checked with `dotnet format` instead.

## Rule sets without a document

The blanket switches these off too, but none reaches an ordinary project of the fleet:

| Rules | Where they come from | Why there is no document |
|---|---|---|
| `IL2xxx`, `IL3xxx` | The .NET SDK | Only run in a project that is trimmed or published as Native AOT |
| `RSxxxx` | `Microsoft.CodeAnalysis.Analyzers` | For analyzer authors; this repository's `.editorconfig` turns them on for itself |
| `Sxxxx` | `SonarAnalyzer.CSharp` | [ADR-0008](../adr/0008-cover-sonarqube-findings-with-the-house-ruleset-not-sonaranalyzer.md) leaves them to SonarQube |
| `RCSxxxx` | `Roslynator.Analyzers` | A separate package that nothing here references |
| `VSTHRDxxx` | `Microsoft.VisualStudio.Threading.Analyzers` | A separate package that nothing here references |

`CSxxxx` diagnostics are the compiler's own. The blanket does not touch them.

## Keeping them up to date

```bash
./scripts/rule-reference            # update the documents
./scripts/rule-reference --check    # change nothing, and fail if an update would
```

The script reads the analyzers this repository builds with and the shipped config. It owns each
document's index and each entry's heading, flag and bullet points; everything below those is written by
hand. After an analyzer package or the .NET SDK is updated it:

- adds an entry for each new rule, naming the version that added it, and fails until its examples
  are written in place of the placeholder;
- adds a `### Since <version>` section to a rule whose title, vendor default or fix has changed,
  saying what it was and what it is now;
- marks a rule the vendor dropped with `### Removed in <version>`.

Mutually exclusive rules are listed by hand, once per pair, in
[`RuleConflicts.cs`](../../tools/RuleReference/RuleConflicts.cs). The script writes the link on both
entries and the ⛔ flag, and fails if both rules of a pair are enabled. Add a pair when a new rule
contradicts another, and review the list when an option in the shipped config changes.

It cannot see a rule that starts to report different code. The vendor's release notes can: add a
`### Since <version>` section by hand, with new examples, and leave the originals above it.

`scripts/check` and CI run the check, so a pull request that bumps an analyzer package fails until
the documents follow. CI takes the newest patch of the .NET SDK, so there the rules that come with the
SDK are held only to the SDK version their document names. Run the script after updating the SDK.

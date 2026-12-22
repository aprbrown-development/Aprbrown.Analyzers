# ADR-0013: Raise the Roslyn pin to 5.9.0, and test the package on both SDKs it serves

- **Status:** Accepted
- **Date:** 2026-12-22
- **Prompted by:** [Bump Microsoft.CodeAnalysis.Analyzers and 2 others](https://github.com/aprbrown-development/Aprbrown.Analyzers/pull/126)
- **Supersedes:** [ADR-0007](0007-pin-roslyn-to-5-0-and-treat-a-raised-floor-as-major.md)'s
  `5.0.0` pin and its two reasons for moving the pin; a raised toolchain floor stays a major bump

## Amendments

1. **`Microsoft.CodeAnalysis.Analyzers` joins the pin and Dependabot's ignore list** (2026-12-22,
   decision 1 and the consequence about the ignore list). It is pinned to `[5.9.0]` with
   `Microsoft.CodeAnalysis.CSharp` and `.Workspaces`, and all three move together. Dependabot had
   raised `Microsoft.CodeAnalysis.CSharp` alongside it although that package was ignored
   ([#126](https://github.com/aprbrown-development/Aprbrown.Analyzers/pull/126)), so it is now
   ignored too. The text below is left as first written.

## Context

ADR-0007 pinned Roslyn to `5.0.0` so that every .NET 10 SDK could load the analyzers, and allowed the
pin to move only when toolchains left support or a rule needed a newer API. Consuming repositories on
an old SDK band can update it, so protecting those bands is not worth holding the pin back. Most of
the fleet is on .NET 10, and will move to .NET 11 over time.

Each host ships one Roslyn and refuses an analyzer built against a newer one with `CS9057`. Measured
from the compiler in each SDK:

| .NET SDK | Roslyn |
|---|---|
| 10.0.116 | 5.0.0 |
| 10.0.405 | 5.9.0 |
| 11.0.101 | 5.12.0 |

NuGet runs ahead of the SDKs. On 2026-12-22 it offered Roslyn `5.13.0`, which none of these SDKs
could load, so a Dependabot pull request that raised the pin to it failed its own build.

CI had also stopped testing .NET 10. With no `sdk` section in `global.json`, `dotnet` ran the newest
SDK on the runner image, 11.0.101, although the workflow installed `10.0.x`.

## Decision

1. **Roslyn is pinned to `[5.9.0]`**, for `Microsoft.CodeAnalysis.CSharp` and `.Workspaces` together.
   The toolchain floor becomes .NET SDK 10.0.400 or Visual Studio 2026 18.9.
2. **The pin follows the SDKs the fleet uses, never the latest NuGet version.** It may rise to the
   Roslyn of the oldest SDK band the fleet is willing to require. Each raise is still a major bump.
3. **One package serves .NET 10 and .NET 11.** An analyzer built against `5.9.0` loads in the .NET 11
   SDK, so no second build is needed.
4. **`global.json` pins the build to the 10.0.4xx band**, and CI repeats the pack-consume smoke test
   on the .NET 11 SDK through `tests/newest-sdk/global.json`.

## Considered options

- **Pinning to `5.12.0`.** Every consuming repository would need the .NET 11 SDK.
- **Two builds in one package**, under `analyzers/dotnet/roslyn5.9/cs` and `roslyn5.12/cs`, from which
  the SDK picks the newest it can load. A prototype passed the smoke test on SDKs 10.0.405 and
  11.0.101. Both builds would hold the same code today, at the cost of building with the .NET 11 SDK
  and testing twice. On an SDK older than both, neither folder is chosen and the `APB` rules vanish
  without a `CS9057`, so the package's guard target would have to catch that. This is the route to
  take when a rule needs an API newer than `5.9.0`.
- **Two packages or release lines**, one per Roslyn version. Every rule change would be released
  twice, for what the two folders above do in one package.

## Consequences

- This ships as `4.0.0`, together with the rules drafted for `3.1.0`.
- Repositories on a 10.0.1xx SDK, such as `FPL_Helper` and `EveIndustryTools`, move to 10.0.4xx or
  newer before taking `4.0.0`.
- `Microsoft.CodeAnalysis.CSharp` and `.Workspaces` stay on Dependabot's ignore list, although the
  list did not stop it raising the first alongside `Microsoft.CodeAnalysis.Analyzers`.
- The `CA` rules the .NET 11 SDK adds stay off under the blanket until each is considered for the
  house ruleset.
- When the fleet leaves .NET 10, both `global.json` files and the pin move together.

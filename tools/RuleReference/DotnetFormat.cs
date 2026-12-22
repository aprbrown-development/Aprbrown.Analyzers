namespace Aprbrown.Analyzers.RuleReference;

/// <summary>Where <c>dotnet format</c> does more, or less, than a rule's code fix suggests.</summary>
internal static class DotnetFormat
{
    private static readonly Dictionary<string, bool> Exceptions = new(StringComparer.Ordinal)
    {
        // Removed by a formatter of its own, not by a code fix.
        ["IDE0005"] = true,

        // Fixed by code fixes from the IDE, which `dotnet format` carries and the compiler does not.
        ["IDE0210"] = true,
        ["IDE0211"] = true,

        // Each has a code fix that `dotnet format` runs to no effect.
        ["CA1018"] = false,
        ["CA2215"] = false,
        ["IDE0035"] = false,
        ["IDE0079"] = false,
        ["IDE0130"] = false,
        ["IDE0320"] = false,
        ["SA1600"] = false,
        ["SA1616"] = false,

        // Reports only file-based programs, which `dotnet format` cannot open.
        ["CA2266"] = false,
    };

    /// <summary>Whether <c>dotnet format</c> fixes a rule.</summary>
    /// <param name="id">The diagnostic ID.</param>
    /// <param name="hasFixAll">Whether a code fix for it can fix a whole solution at once.</param>
    public static bool Fixes(string id, bool hasFixAll) => Exceptions.GetValueOrDefault(id, hasFixAll);
}

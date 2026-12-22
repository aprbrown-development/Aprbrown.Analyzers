using System.Text.RegularExpressions;

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>The rules one document covers.</summary>
/// <param name="FileName">The document, under <c>docs/analyzer-rules</c>.</param>
/// <param name="PackageId">The package that delivers the rules, or null when the .NET SDK does.</param>
/// <param name="Prefixes">The letters its diagnostic IDs start with.</param>
internal sealed partial record RuleSet(string FileName, string? PackageId, IReadOnlyList<string> Prefixes)
{
    /// <summary>Every rule set with a document, in the order the overview lists them.</summary>
    public static IReadOnlyList<RuleSet> All { get; } =
    [
        new("APB.md", "Aprbrown.Analyzers", ["APB"]),
        new("IDE.md", PackageId: null, ["IDE"]),
        new("CA.md", PackageId: null, ["CA"]),
        new("SA.md", "StyleCop.Analyzers", ["SA", "SX"]),
        new("MA.md", "Meziantou.Analyzer", ["MA"]),
        new("ASPNET.md", PackageId: null, ["API", "ASP", "BL", "MVC"]),
        new("SYSLIB.md", PackageId: null, ["SYSLIB"]),
        new("xUnit.md", "xunit.analyzers", ["xUnit"]),
        new("EF.md", "Microsoft.EntityFrameworkCore.Analyzers", ["EF"]),
    ];

    /// <summary>Whether a diagnostic ID belongs to this rule set. Helper IDs such as <c>IDE0005_gen</c> do not.</summary>
    public bool Contains(string id)
    {
        var match = RuleId().Match(id);
        return match.Success && Prefixes.Contains(match.Groups["prefix"].Value, StringComparer.Ordinal);
    }

    [GeneratedRegex(@"^(?<prefix>[A-Za-z]+)[0-9]+S?$", RegexOptions.ExplicitCapture, matchTimeoutMilliseconds: 1000)]
    private static partial Regex RuleId();
}

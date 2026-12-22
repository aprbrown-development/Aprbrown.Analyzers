using System.Text.RegularExpressions;

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>Reads the severities out of the shipped config.</summary>
internal static partial class ShippedConfig
{
    /// <summary>The severity the config sets for each diagnostic ID it names.</summary>
    public static IReadOnlyDictionary<string, string> Severities(string config) =>
        SeverityLine().Matches(config).ToDictionary(m => m.Groups["id"].Value, m => m.Groups["severity"].Value, StringComparer.Ordinal);

    [GeneratedRegex(@"^dotnet_diagnostic\.(?<id>\w+)\.severity[ \t]*=[ \t]*(?<severity>[a-z]+)", RegexOptions.ExplicitCapture | RegexOptions.Multiline, matchTimeoutMilliseconds: 1000)]
    private static partial Regex SeverityLine();
}

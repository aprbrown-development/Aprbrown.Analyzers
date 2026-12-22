using System.Text.RegularExpressions;

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>Reads the severities out of the shipped config.</summary>
internal static partial class ShippedConfig
{
    /// <summary>
    /// The severity the config sets for each rule it names. A diagnostic whose ID holds no number, such as
    /// <c>EnableGenerateDocumentationFile</c>, is a build message rather than a rule and is left out.
    /// </summary>
    public static IReadOnlyDictionary<string, string> Severities(string config) =>
        SeverityLine().Matches(config).ToDictionary(m => m.Groups["id"].Value, m => m.Groups["severity"].Value, StringComparer.Ordinal);

    [GeneratedRegex(@"^dotnet_diagnostic\.(?<id>[A-Za-z]+\d\w*)\.severity[ \t]*=[ \t]*(?<severity>[a-z]+)", RegexOptions.ExplicitCapture | RegexOptions.Multiline, matchTimeoutMilliseconds: 1000)]
    private static partial Regex SeverityLine();
}

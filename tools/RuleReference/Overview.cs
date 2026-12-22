namespace Aprbrown.Analyzers.RuleReference;

/// <summary>The table in <c>docs/analyzer-rules/README.md</c> that counts each document's rules.</summary>
internal static class Overview
{
    /// <summary>Rebuilds the table inside the overview's Markdown.</summary>
    public static string Refresh(string markdown, IEnumerable<(string FileName, RuleDocument Document)> documents)
    {
        string[] header =
        [
            "| Document | Rules | Enabled | Cannot be enabled | Not enabled | Not enabled, fixed by `dotnet format` |",
            "|---|---|---|---|---|---|",
        ];
        return Markdown.ReplaceBetweenMarkers(markdown, "overview", string.Join('\n', header.Concat(documents.Select(d => Row(d.FileName, d.Document)))));
    }

    private static string Row(string fileName, RuleDocument document)
    {
        var blocked = document.Sections.Count(s => s.EnabledAt is null && !s.IsRemoved && s.BlockedBy.Any());
        var candidates = document.Sections.Where(s => s.EnabledAt is null && !s.IsRemoved && !s.BlockedBy.Any()).ToList();
        var enabled = document.Sections.Count(s => s.EnabledAt is not null);
        return $"| [`{fileName}`]({fileName}) | {document.Sections.Count} | {enabled} | {blocked} | {candidates.Count} | {candidates.Count(s => s.Rule.Fixable)} |";
    }
}

using System.Text;

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>One rule set's document: an introduction, an index of its rules, then an entry per rule.</summary>
internal sealed record RuleDocument(string Introduction, IReadOnlyList<RuleSection> Sections)
{
    /// <summary>Reads a document back from its Markdown.</summary>
    public static RuleDocument Parse(string markdown)
    {
        var parts = Markdown.SplitAtHeadings(markdown);
        return new RuleDocument(parts[0], [.. parts.Skip(1).Select(RuleSection.Parse)]);
    }

    /// <summary>Whether the document was last brought up to date with this source.</summary>
    public bool Describes(string source) => Introduction.Contains(SourceLine(source), StringComparison.Ordinal);

    /// <summary>
    /// Brings every entry in line with the vendor's current rules: adds the new ones, notes on the
    /// others what changed, and marks those the vendor dropped.
    /// </summary>
    public RuleDocument WithRules(IEnumerable<Rule> rules, string source)
    {
        var current = rules.ToDictionary(rule => rule.Id, StringComparer.Ordinal);
        var known = Sections.Select(section => section.Rule.Id).ToHashSet(StringComparer.Ordinal);
        var sections = Sections
            .Select(section => current.TryGetValue(section.Rule.Id, out var rule) ? section.Update(rule, source) : section.Remove(source))
            .Concat(current.Values.Where(rule => !known.Contains(rule.Id)).Select(rule => RuleSection.Create(rule, source)))
            .OrderBy(section => section.Rule.Id, StringComparer.Ordinal)
            .ToList();
        return new RuleDocument(Markdown.ReplaceBetweenMarkers(Introduction, "source", SourceLine(source)), sections);
    }

    /// <summary>Flags the rules the shipped config enables, and no others.</summary>
    /// <param name="severities">The shipped config's severity for each diagnostic ID it names.</param>
    public RuleDocument WithEnabled(IReadOnlyDictionary<string, string> severities) =>
        this with
        {
            Sections =
            [
                .. Sections.Select(section => section with
                {
                    EnabledAt = severities.TryGetValue(section.Rule.Id, out var severity) && severity is "warning" or "error" ? severity : null,
                }),
            ],
        };

    /// <summary>The document as Markdown, its index rebuilt from its entries.</summary>
    public string Render()
    {
        var text = new StringBuilder(Markdown.ReplaceBetweenMarkers(Introduction, "index", Index()));
        foreach (var section in Sections)
        {
            text.Append("\n\n").Append(section.Render());
        }

        return text.Append('\n').ToString();
    }

    private static string SourceLine(string source) => $"Describes **{source}**.";

    private static string IndexRow(RuleSection section)
    {
        var rule = section.Rule;
        var title = Markdown.Escape(rule.Title);
        var removed = section.IsRemoved ? " (removed)" : string.Empty;
        return $"| [{rule.Id}]({section.Anchor}) | {title}{removed} | {Flag(section)} | {(rule.Fixable ? "yes" : string.Empty)} | `{rule.VendorDefault}` |";
    }

    private static string Flag(RuleSection section)
    {
        if (section.EnabledAt is not null)
        {
            return $"✅ `{section.EnabledAt}`";
        }

        return section.BlockedBy.Any()
            ? $"{RuleSection.BlockedFlag} by {string.Join(", ", section.BlockedBy.Select(rule => rule.ShortLink))}"
            : string.Empty;
    }

    private string Index()
    {
        string[] header =
        [
            $"{Sections.Count(s => s.EnabledAt is not null)} of {Sections.Count} rules are enabled.",
            string.Empty,
            "| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |",
            "|---|---|---|---|---|",
        ];
        return string.Join('\n', header.Concat(Sections.Select(IndexRow)));
    }
}

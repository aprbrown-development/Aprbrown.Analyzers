using System.Globalization;
using System.Text;
using System.Text.RegularExpressions;

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>
/// One rule's entry in a document: a heading and facts this tool writes, then a body people write.
/// </summary>
internal sealed partial record RuleSection(Rule Rule, string? EnabledAt, string? AddedIn, string Body)
{
    /// <summary>Stands in for the examples of a rule nobody has written up yet.</summary>
    public const string Placeholder = "_Examples to be written._";

    /// <summary>Marks a rule that an enabled one rules out.</summary>
    public const string BlockedFlag = "⛔";

    private const string RemovedHeading = "### Removed in ";

    /// <summary>
    /// The rules this one is mutually exclusive with. <see cref="Parse"/> leaves it empty, since
    /// <see cref="RuleConflicts.Link"/> works it out afresh each time.
    /// </summary>
    public IReadOnlyList<ConflictLink> Conflicts { get; init; } = [];

    /// <summary>The enabled rules that stop this one from being enabled.</summary>
    public IEnumerable<ConflictLink> BlockedBy => Conflicts.Where(conflict => conflict.IsEnabled);

    /// <summary>The anchor of this entry in its document.</summary>
    public string Anchor => $"#{Markdown.Slug($"{Rule.Id}: {Rule.Title}")}";

    /// <summary>Whether the examples are still to be written.</summary>
    public bool IsUnwritten => Body.Contains(Placeholder, StringComparison.Ordinal);

    /// <summary>Whether the vendor has dropped the rule.</summary>
    public bool IsRemoved => Body.Contains(RemovedHeading, StringComparison.Ordinal);

    /// <summary>Starts the entry of a rule the document does not have yet.</summary>
    public static RuleSection Create(Rule rule, string source) => new(rule, EnabledAt: null, source, Placeholder);

    /// <summary>Reads an entry back from the text <see cref="Render"/> wrote.</summary>
    /// <exception cref="FormatException">The heading or facts are not in the form this tool writes.</exception>
    public static RuleSection Parse(string text)
    {
        var match = Entry().Match(text);
        if (!match.Success)
        {
            throw new FormatException($"Not a rule entry this tool wrote: {text.Split('\n')[0]}");
        }

        var rule = new Rule(
            match.Groups["id"].Value,
            Markdown.Unescape(match.Groups["title"].Value),
            match.Groups["default"].Value,
            string.Equals(match.Groups["fixable"].Value, "yes", StringComparison.Ordinal),
            match.Groups["link"].Value,
            ReportedByBuild: !match.Groups["editor"].Success);
        return new RuleSection(rule, ValueOrNull(match.Groups["enabled"]), ValueOrNull(match.Groups["added"]), match.Groups["body"].Value.Trim('\n'));
    }

    /// <summary>
    /// Takes on what the vendor now says, noting under the examples anything that differs from what
    /// the entry said before.
    /// </summary>
    public RuleSection Update(Rule current, string source)
    {
        var changes = Changes(current).ToList();
        var body = changes.Count == 0 ? Body : $"{Body}\n\n### Since {source}\n\n{string.Join('\n', changes)}";
        return this with { Rule = current, Body = body };
    }

    /// <summary>Notes that the vendor no longer ships the rule.</summary>
    public RuleSection Remove(string source) =>
        IsRemoved ? this : this with { Body = $"{Body}\n\n{RemovedHeading}{source}" };

    /// <summary>The entry as Markdown, without a trailing newline.</summary>
    public string Render()
    {
        var text = new StringBuilder($"## {Rule.Id}: {Markdown.Escape(Rule.Title)}\n\n");
        if (EnabledAt is not null)
        {
            text.Append(CultureInfo.InvariantCulture, $"✅ **Enabled** at `{EnabledAt}`\n\n");
        }
        else if (BlockedBy.Any())
        {
            text.Append(CultureInfo.InvariantCulture, $"{BlockedFlag} **Cannot be enabled** alongside {string.Join(" and ", BlockedBy.Select(rule => rule.ShortLink))}\n\n");
        }

        text.Append(CultureInfo.InvariantCulture, $"- **Fixed by `dotnet format`:** {YesNo(Rule.Fixable)}\n");
        text.Append(CultureInfo.InvariantCulture, $"- **Vendor default:** `{Rule.VendorDefault}`\n");
        if (!Rule.ReportedByBuild)
        {
            text.Append("- **Reported by a build:** no, only by an IDE\n");
        }

        foreach (var conflict in Conflicts)
        {
            text.Append(CultureInfo.InvariantCulture, $"- **Mutually exclusive with:** {conflict.FullLink}, because {conflict.Reason}\n");
        }

        if (AddedIn is not null)
        {
            text.Append(CultureInfo.InvariantCulture, $"- **Added in:** {AddedIn}\n");
        }

        if (Rule.HelpLink.Length > 0)
        {
            text.Append(CultureInfo.InvariantCulture, $"- [Vendor documentation]({Rule.HelpLink})\n");
        }

        return text.Append('\n').Append(Body).ToString();
    }

    private static string YesNo(bool value) => value ? "yes" : "no";

    private static string? ValueOrNull(Group group) => group.Success ? group.Value : null;

    [GeneratedRegex(
        """
        \A\#\#\ (?<id>\w+):\ (?<title>[^\n]+)\n\n
        (✅\ \*\*Enabled\*\*\ at\ `(?<enabled>[a-z]+)`\n\n)?
        (⛔\ \*\*Cannot\ be\ enabled\*\*[^\n]*\n\n)?
        -\ \*\*Fixed\ by\ `dotnet\ format`:\*\*\ (?<fixable>yes|no)\n
        -\ \*\*Vendor\ default:\*\*\ `(?<default>[a-z]+)`\n
        (?<editor>-\ \*\*Reported\ by\ a\ build:\*\*\ no[^\n]*\n)?
        (-\ \*\*Mutually\ exclusive\ with:\*\*[^\n]*\n)*
        (-\ \*\*Added\ in:\*\*\ (?<added>[^\n]+)\n)?
        (-\ \[Vendor\ documentation\]\((?<link>[^\n]*)\)\n)?
        \n(?<body>.*)\z
        """,
        RegexOptions.ExplicitCapture | RegexOptions.IgnorePatternWhitespace | RegexOptions.Singleline,
        matchTimeoutMilliseconds: 1000)]
    private static partial Regex Entry();

    private IEnumerable<string> Changes(Rule current)
    {
        if (!string.Equals(Rule.Title, current.Title, StringComparison.Ordinal))
        {
            yield return $"- **Title:** was “{Markdown.Escape(Rule.Title)}”, now “{Markdown.Escape(current.Title)}”";
        }

        if (!string.Equals(Rule.VendorDefault, current.VendorDefault, StringComparison.Ordinal))
        {
            yield return $"- **Vendor default:** was `{Rule.VendorDefault}`, now `{current.VendorDefault}`";
        }

        if (Rule.Fixable != current.Fixable)
        {
            yield return $"- **Fixed by `dotnet format`:** was {YesNo(Rule.Fixable)}, now {YesNo(current.Fixable)}";
        }
    }
}

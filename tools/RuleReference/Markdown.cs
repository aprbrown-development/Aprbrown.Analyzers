using System.Text;
using System.Text.RegularExpressions;

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>The Markdown details the documents depend on.</summary>
internal static partial class Markdown
{
    /// <summary>Escapes the characters a rule title uses that Markdown would act on.</summary>
    public static string Escape(string text) => Special().Replace(text, @"\$0");

    /// <summary>Undoes <see cref="Escape"/>.</summary>
    public static string Unescape(string text) => Escaped().Replace(text, "${char}");

    /// <summary>The anchor GitHub gives a heading whose rendered text is <paramref name="heading"/>.</summary>
    public static string Slug(string heading)
    {
        var slug = new StringBuilder(heading.Length);
        foreach (var c in heading.ToLowerInvariant())
        {
            if (char.IsLetterOrDigit(c) || c is '_' or '-')
            {
                slug.Append(c);
            }
            else if (c == ' ')
            {
                slug.Append('-');
            }
        }

        return slug.ToString();
    }

    /// <summary>
    /// Cuts a document at each <c>## </c> heading, ignoring any inside a fenced block. The first part
    /// is whatever comes before the first heading.
    /// </summary>
    public static IReadOnlyList<string> SplitAtHeadings(string markdown)
    {
        var parts = new List<StringBuilder> { new() };
        string? openFence = null;
        foreach (var line in markdown.Split('\n'))
        {
            var fence = Fence().Match(line).Value;
            if (openFence is null && fence.Length > 0)
            {
                openFence = fence;
            }
            else if (string.Equals(line, openFence, StringComparison.Ordinal))
            {
                openFence = null;
            }
            else if (openFence is null && line.StartsWith("## ", StringComparison.Ordinal))
            {
                parts.Add(new StringBuilder());
            }

            parts[^1].Append(line).Append('\n');
        }

        return [.. parts.Select(part => part.ToString().TrimEnd('\n'))];
    }

    /// <summary>Replaces what lies between a named pair of marker comments.</summary>
    /// <exception cref="FormatException">The document does not have the markers.</exception>
    public static string ReplaceBetweenMarkers(string markdown, string name, string content)
    {
        var start = $"<!-- {name}:start -->\n";
        var end = $"<!-- {name}:end -->";
        var from = markdown.IndexOf(start, StringComparison.Ordinal);
        var to = markdown.IndexOf(end, StringComparison.Ordinal);
        if (from < 0 || to < from)
        {
            throw new FormatException($"The document has no {name} markers.");
        }

        return $"{markdown[..(from + start.Length)]}{content}\n{markdown[to..]}";
    }

    [GeneratedRegex(@"[\\<>*_`|\[\]]", RegexOptions.None, matchTimeoutMilliseconds: 1000)]
    private static partial Regex Special();

    [GeneratedRegex(@"\\(?<char>[\\<>*_`|\[\]])", RegexOptions.ExplicitCapture, matchTimeoutMilliseconds: 1000)]
    private static partial Regex Escaped();

    [GeneratedRegex("^`{3,}", RegexOptions.None, matchTimeoutMilliseconds: 1000)]
    private static partial Regex Fence();
}

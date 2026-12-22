namespace Aprbrown.Analyzers.RuleReference;

/// <summary>A rule that another entry is mutually exclusive with, as that entry refers to it.</summary>
/// <param name="Id">The diagnostic ID.</param>
/// <param name="Title">The vendor's title.</param>
/// <param name="Address">Where its entry is, relative to <c>docs/analyzer-rules</c>.</param>
/// <param name="Reason">Why the two cannot both be enabled.</param>
/// <param name="IsEnabled">Whether the shipped config enables it, which rules out the entry that refers to it.</param>
internal sealed record ConflictLink(string Id, string Title, string Address, string Reason, bool IsEnabled)
{
    /// <summary>The rule's ID, linked to its entry.</summary>
    public string ShortLink => $"[{Id}]({Address})";

    /// <summary>The rule's ID and title, linked to its entry.</summary>
    public string FullLink => $"[{Id}: {Markdown.Escape(Title)}]({Address})";
}

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>Two rules that cannot both be enabled, because no code satisfies both.</summary>
/// <param name="First">One rule's diagnostic ID.</param>
/// <param name="Second">The other rule's diagnostic ID.</param>
/// <param name="Reason">What each of them asks for, as a phrase that reads the same from either rule.</param>
internal sealed record RuleConflict(string First, string Second, string Reason)
{
    /// <summary>Whether a rule is one of the two.</summary>
    public bool Involves(string id) =>
        string.Equals(First, id, StringComparison.Ordinal) || string.Equals(Second, id, StringComparison.Ordinal);

    /// <summary>The diagnostic ID of the rule on the other side from <paramref name="id"/>.</summary>
    public string Opposite(string id) => string.Equals(First, id, StringComparison.Ordinal) ? Second : First;
}

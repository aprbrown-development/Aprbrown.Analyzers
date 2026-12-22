namespace Aprbrown.Analyzers.RuleReference;

/// <summary>The rules that contradict each other, and what that means for each one's entry.</summary>
internal static class RuleConflicts
{
    /// <summary>
    /// Every known conflict. Two rules conflict when some ordinary code cannot satisfy both under the
    /// options the shipped config sets, whatever is chosen for the options it leaves unset.
    /// </summary>
    public static IReadOnlyList<RuleConflict> All { get; } =
    [
        new("APB0001", "IDE0290", "one forbids the primary constructors the other asks for"),
        new("APB0004", "IDE2006", "one requires a wrapped expression body's `=>` to end the declaration line and the other rejects it there"),
        new("APB0006", "IDE0045", "one forbids the nested conditional expression the other asks for when a branch already holds one"),
        new("APB0006", "IDE0046", "one forbids the nested conditional expression the other asks for when a branch already holds one"),
        new("CA1515", "xUnit1027", "in a test project that builds an executable, one wants a collection definition class internal and the other wants it public"),
        new("IDE0003", "SA1101", "one removes the `this.` the other requires, under the `dotnet_style_qualification_for_*` options this package sets"),
        new("IDE1006", "SA1306", "the naming rules this package sets want a private static field in `PascalCase`, not `camelCase`"),
        new("IDE1006", "SA1309", "the naming rules this package sets want a private instance field to start with an underscore"),
        new("IDE1006", "SX1309S", "the naming rules this package sets want a private static field in `PascalCase`, without an underscore"),
        new("MA0156", "MA0157", "one requires the `Async` suffix the other forbids"),
        new("MA0174", "MA0175", "one requires the `class` keyword the other forbids"),
        new("MA0177", "MA0211", "one wants a short `<summary>` on a single line and the other wants it on several"),
        new("MA0214", "MA0215", "one wants a returned task awaited and the other wants it returned as it is"),
        new("SA1101", "SX1101", "one requires the `this.` the other forbids"),
        new("SA1309", "SX1309", "one forbids the leading underscore the other requires"),
        new("SA1309", "SX1309S", "one forbids the leading underscore the other requires on static fields"),
        new("SA1412", "SX1412", "one requires the byte order mark the other forbids"),
    ];

    /// <summary>Gives every entry a link to each rule it is mutually exclusive with, in both directions.</summary>
    public static IEnumerable<(string FileName, RuleDocument Document)> Link(
        IReadOnlyList<RuleConflict> conflicts,
        IReadOnlyList<(string FileName, RuleDocument Document)> documents)
    {
        var entries = Entries(documents);
        return documents.Select(d => (d.FileName, d.Document with { Sections = [.. d.Document.Sections.Select(s => Link(s, d.FileName, conflicts, entries))] }));
    }

    /// <summary>What is wrong with the conflicts: a rule with no entry, or two enabled rules that contradict each other.</summary>
    public static IEnumerable<string> Problems(
        IReadOnlyList<RuleConflict> conflicts,
        IReadOnlyList<(string FileName, RuleDocument Document)> documents)
    {
        var entries = Entries(documents);
        foreach (var conflict in conflicts)
        {
            string[] ids = [conflict.First, conflict.Second];
            var missing = ids.Where(id => !entries.ContainsKey(id)).ToList();
            foreach (var id in missing)
            {
                yield return $"{nameof(RuleConflicts)}: {id} is in no document";
            }

            if (missing.Count == 0 && ids.All(id => entries[id].Section.EnabledAt is not null))
            {
                yield return $"{conflict.First} and {conflict.Second} are both enabled but mutually exclusive: {conflict.Reason}";
            }
        }
    }

    private static Dictionary<string, (string FileName, RuleSection Section)> Entries(IEnumerable<(string FileName, RuleDocument Document)> documents) =>
        documents
            .SelectMany(d => d.Document.Sections.Select(section => (d.FileName, Section: section)))
            .ToDictionary(entry => entry.Section.Rule.Id, StringComparer.Ordinal);

    private static RuleSection Link(
        RuleSection section,
        string fileName,
        IReadOnlyList<RuleConflict> conflicts,
        Dictionary<string, (string FileName, RuleSection Section)> entries) =>
        section with
        {
            Conflicts =
            [
                .. conflicts
                    .Where(conflict => conflict.Involves(section.Rule.Id) && entries.ContainsKey(conflict.Opposite(section.Rule.Id)))
                    .Select(conflict => Describe(entries[conflict.Opposite(section.Rule.Id)], fileName, conflict.Reason)),
            ],
        };

    private static ConflictLink Describe((string FileName, RuleSection Section) opposite, string fromFile, string reason)
    {
        var (fileName, section) = opposite;
        var file = string.Equals(fileName, fromFile, StringComparison.Ordinal) ? string.Empty : fileName;
        return new ConflictLink(section.Rule.Id, section.Rule.Title, file + section.Anchor, reason, section.EnabledAt is not null);
    }
}

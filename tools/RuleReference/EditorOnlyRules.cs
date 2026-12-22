namespace Aprbrown.Analyzers.RuleReference;

/// <summary>
/// The IDE rules that live in the IDE's own assemblies, which the compiler is never handed.
/// <c>dotnet format</c> is, so it fixes them although no build reports them.
/// </summary>
internal static class EditorOnlyRules
{
    /// <summary>The editor-only rules that have an entry in <c>IDE.md</c>.</summary>
    public static IReadOnlyList<Rule> All { get; } =
    [
        Create("IDE0001", "Simplify name", "ide0001"),
        Create("IDE0002", "Simplify member access", "ide0002"),
        Create("IDE0003", "Remove 'this' qualification", "ide0003-ide0009"),
        Create("IDE0049", "Use language keywords instead of framework type names for type references", "ide0049"),
    ];

    /// <summary>Whether a build stays silent on a rule even though the compiler is handed its analyzer.</summary>
    public static bool Contains(string id) => id is "IDE0035" or "IDE0079" or "IDE0320";

    private static Rule Create(string id, string title, string page) =>
        new(
            id,
            title,
            "silent",
            Fixable: true,
            $"https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/{page}",
            ReportedByBuild: false);
}

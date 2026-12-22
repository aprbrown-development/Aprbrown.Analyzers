using Aprbrown.Analyzers.RuleReference;

namespace Aprbrown.Analyzers.Tests;

public sealed class RuleConflictsTests
{
    private const string Empty =
        """
        # Rules

        <!-- source:start -->
        <!-- source:end -->

        <!-- index:start -->
        <!-- index:end -->
        """;

    private static readonly RuleConflict Conflict = new("XX0001", "YY0001", "one forbids what the other requires");

    [Fact]
    public void Each_rule_of_a_pair_links_to_the_other()
    {
        var (first, second) = Linked(enabled: []);

        first.Render().ShouldContain("- **Mutually exclusive with:** [YY0001: Require Task\\<T\\>](YY.md#yy0001-require-taskt), because one forbids what the other requires\n");
        second.Render().ShouldContain("- **Mutually exclusive with:** [XX0001: Forbid it](XX.md#xx0001-forbid-it), because");
    }

    [Fact]
    public void A_link_within_one_document_names_no_file()
    {
        var document = Document("XX0001", "Forbid it").WithRules([Rule("XX0001", "Forbid it"), Rule("YY0001", "Require it")], "Vendor 1.0");

        var linked = RuleConflicts.Link([Conflict], [("XX.md", document)]).Single().Document;

        linked.Sections[0].Conflicts.Single().Address.ShouldBe("#yy0001-require-it");
    }

    [Fact]
    public void An_enabled_rule_blocks_only_the_other_one()
    {
        var (first, second) = Linked(enabled: ["XX0001"]);

        first.Render().ShouldNotContain("Cannot be enabled");
        second.Render().ShouldContain("⛔ **Cannot be enabled** alongside [XX0001](XX.md#xx0001-forbid-it)\n\n");
    }

    [Fact]
    public void Neither_rule_is_blocked_while_both_are_off()
    {
        var (first, second) = Linked(enabled: []);

        first.BlockedBy.ShouldBeEmpty();
        second.BlockedBy.ShouldBeEmpty();
    }

    [Fact]
    public void A_blocked_rule_is_flagged_in_the_index_and_reads_back_unchanged()
    {
        var documents = Documents(enabled: ["XX0001"]);
        var text = RuleConflicts.Link([Conflict], documents).Last().Document.Render();

        text.ShouldContain("| ⛔ by [XX0001](XX.md#xx0001-forbid-it) |");
        var reread = RuleDocument.Parse(text).WithEnabled(Severities(["XX0001"]));
        RuleConflicts.Link([Conflict], [documents[0], ("YY.md", reread)]).Last().Document.Render().ShouldBe(text);
    }

    [Fact]
    public void Enabling_both_rules_of_a_pair_is_a_problem()
    {
        RuleConflicts.Problems([Conflict], Documents(enabled: ["XX0001"])).ShouldBeEmpty();
        RuleConflicts.Problems([Conflict], Documents(enabled: ["XX0001", "YY0001"])).Single().ShouldStartWith("XX0001 and YY0001 are both enabled");
    }

    [Fact]
    public void A_pair_that_names_an_undocumented_rule_is_a_problem() =>
        RuleConflicts.Problems([Conflict with { Second = "ZZ0001" }], Documents(enabled: [])).Single().ShouldBe("RuleConflicts: ZZ0001 is in no document");

    private static (RuleSection First, RuleSection Second) Linked(string[] enabled)
    {
        var linked = RuleConflicts.Link([Conflict], Documents(enabled)).ToList();
        return (linked[0].Document.Sections.Single(), linked[1].Document.Sections.Single());
    }

    private static IReadOnlyList<(string FileName, RuleDocument Document)> Documents(string[] enabled) =>
    [
        ("XX.md", Document("XX0001", "Forbid it").WithEnabled(Severities(enabled))),
        ("YY.md", Document("YY0001", "Require Task<T>").WithEnabled(Severities(enabled))),
    ];

    private static RuleDocument Document(string id, string title) =>
        RuleDocument.Parse(Empty).WithRules([Rule(id, title)], "Vendor 1.0");

    private static Rule Rule(string id, string title) => new(id, title, "suggestion", Fixable: false, string.Empty);

    private static Dictionary<string, string> Severities(string[] enabled) =>
        enabled.ToDictionary(id => id, _ => "warning", StringComparer.Ordinal);
}

using Aprbrown.Analyzers.RuleReference;

namespace Aprbrown.Analyzers.Tests;

public sealed class RuleDocumentTests
{
    private const string Examples =
        """
        Why it matters.

        ```csharp
        ## not a heading
        ```
        """;

    private const string Empty =
        """
        # XX rules

        <!-- source:start -->
        <!-- source:end -->

        <!-- index:start -->
        <!-- index:end -->
        """;

    private static readonly Rule Original = new("XX0002", "Use Task<T>", "suggestion", Fixable: false, "https://example.com/XX0002");

    [Fact]
    public void A_rendered_document_reads_back_unchanged()
    {
        var text = Written(Original).WithEnabled(Severities("warning")).Render();

        RuleDocument.Parse(text).Render().ShouldBe(text);
    }

    [Fact]
    public void A_new_rule_is_added_in_order_and_named_as_unwritten()
    {
        var added = Original with { Id = "XX0001" };

        var document = Written(Original).WithRules([Original, added], "Vendor 2.0");

        document.Sections.Select(s => s.Rule.Id).ShouldBe(["XX0001", "XX0002"]);
        document.Sections.Single(s => s.IsUnwritten).AddedIn.ShouldBe("Vendor 2.0");
    }

    [Fact]
    public void A_changed_rule_keeps_its_examples_and_gains_a_since_section()
    {
        var changed = Original with { Title = "Use ValueTask<T>", VendorDefault = "warning", Fixable = true };

        var section = Written(Original).WithRules([changed], "Vendor 2.0").Sections.Single();

        section.Rule.ShouldBe(changed);
        section.Body.ShouldBe(
            Examples + "\n\n" +
            """
            ### Since Vendor 2.0

            - **Title:** was “Use Task\<T\>”, now “Use ValueTask\<T\>”
            - **Vendor default:** was `suggestion`, now `warning`
            - **Fixed by `dotnet format`:** was no, now yes
            """);
    }

    [Fact]
    public void An_unchanged_rule_gains_nothing_from_a_new_version() =>
        Written(Original).WithRules([Original], "Vendor 2.0").Sections.Single().Body.ShouldBe(Examples);

    [Fact]
    public void A_dropped_rule_is_marked_once_and_kept()
    {
        var document = Written(Original).WithRules([], "Vendor 2.0").WithRules([], "Vendor 3.0");

        document.Sections.Single().Body.ShouldBe(Examples + "\n\n### Removed in Vendor 2.0");
    }

    [Theory]
    [InlineData("warning", "warning")]
    [InlineData("error", "error")]
    [InlineData("none", null)]
    [InlineData("suggestion", null)]
    public void Only_a_severity_that_gates_a_build_is_flagged(string severity, string? flagged) =>
        Written(Original).WithEnabled(Severities(severity)).Sections.Single().EnabledAt.ShouldBe(flagged);

    [Fact]
    public void A_rule_the_shipped_config_stops_naming_loses_its_flag()
    {
        var enabled = Written(Original).WithEnabled(Severities("warning"));

        enabled.WithEnabled(ShippedConfig.Severities(string.Empty)).Sections.Single().EnabledAt.ShouldBeNull();
    }

    [Theory]
    [InlineData("https://github.com/o/r/blob/0123456789abcdef0123456789abcdef01234567/docs/consuming.md#apb", "../consuming.md#apb")]
    [InlineData("https://github.com/o/r/blob/main/docs/Rules/MA0001.md", "https://github.com/o/r/blob/main/docs/Rules/MA0001.md")]
    public void A_help_link_never_names_the_commit_built(string helpLink, string expected) =>
        RuleCatalogue.StableLink(helpLink).ShouldBe(expected);

    [Fact]
    public void A_build_message_without_a_rule_number_is_not_read_as_a_rule() =>
        ShippedConfig.Severities("dotnet_diagnostic.EnableGenerateDocumentationFile.severity = none\n").ShouldBeEmpty();

    private static RuleDocument Written(Rule rule)
    {
        var document = RuleDocument.Parse(Empty).WithRules([rule], "Vendor 1.0");
        return document with { Sections = [document.Sections[0] with { AddedIn = null, Body = Examples }] };
    }

    private static IReadOnlyDictionary<string, string> Severities(string severity) =>
        ShippedConfig.Severities($"dotnet_diagnostic.XX0002.severity = {severity}\n");
}

using Shouldly;
using Xunit;

namespace Aprbrown.Analyzers.Tests;

/// <summary>
/// The slugs the descriptor contract test matches help-link fragments against. Expected values are
/// the anchors GitHub renders for these headings, not a recomputation of the slug rules.
/// </summary>
public sealed class MarkdownHeadingsTests
{
    [Fact]
    public void Heading_becomes_its_lowercase_hyphenated_slug() =>
        MarkdownHeadings.Slugs("### The three custom rules\n").ShouldBe(["the-three-custom-rules"]);

    [Fact]
    public void Punctuation_is_dropped_but_hyphens_and_underscores_survive()
    {
        const string markdown = """
            ### ReSharper offers the primary constructor `APB0001` forbids
            ### 1. Reference three packages
            ## snake_case and kebab-case
            """;

        MarkdownHeadings.Slugs(markdown).ShouldBe(
        [
            "resharper-offers-the-primary-constructor-apb0001-forbids",
            "1-reference-three-packages",
            "snake_case-and-kebab-case",
        ]);
    }

    [Fact]
    public void Comment_lines_in_a_fenced_block_are_not_headings()
    {
        // consuming.md is largely .editorconfig samples, whose comments begin with '#'. Admitted as
        // headings, they would be extra slugs for a broken fragment to match by accident.
        const string markdown = """
            ## Before
            ```ini
            # Required if you have tests
            ```
            ~~~
            # Also not a heading
            ~~~
            ## After
            """;

        MarkdownHeadings.Slugs(markdown).ShouldBe(["before", "after"]);
    }

    [Fact]
    public void A_fence_line_carrying_an_info_string_does_not_close_the_block()
    {
        // A closing fence is bare; "```ini" inside an open block is content, so the block runs on.
        const string markdown = """
            ```
            ```ini
            # Still inside the block
            ```
            ## After
            """;

        MarkdownHeadings.Slugs(markdown).ShouldBe(["after"]);
    }

    [Fact]
    public void A_repeated_heading_takes_a_numbered_suffix()
    {
        const string markdown = """
            ## Examples
            ## Examples
            ## Examples
            """;

        MarkdownHeadings.Slugs(markdown).ShouldBe(["examples", "examples-1", "examples-2"]);
    }

    [Fact]
    public void Closing_hashes_trailing_space_and_carriage_returns_are_not_part_of_the_slug() =>
        MarkdownHeadings.Slugs("## Versioning ##\r\n## Links   \r\n").ShouldBe(["versioning", "links"]);
}

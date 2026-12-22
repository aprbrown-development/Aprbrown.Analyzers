using Aprbrown.Analyzers.RuleReference;

namespace Aprbrown.Analyzers.Tests;

public sealed class ReferenceUpdateTests : IDisposable
{
    private const string EmptyDocument =
        """
        # Rules

        <!-- source:start -->
        <!-- source:end -->

        <!-- index:start -->
        <!-- index:end -->
        """;

    private const string EmptyOverview =
        """
        # Overview

        <!-- overview:start -->
        <!-- overview:end -->
        """;

    private static readonly AnalyzerManifest Manifest = new("10.0.100", []);

    private static readonly IReadOnlyList<Rule> Rules =
    [
        .. EditorOnlyRules.All,
        .. RuleConflicts.All
            .SelectMany(conflict => new[] { conflict.First, conflict.Second })
            .Distinct(StringComparer.Ordinal)
            .Except(EditorOnlyRules.All.Select(rule => rule.Id), StringComparer.Ordinal)
            .Select(id => new Rule(id, $"Title of {id}", "suggestion", Fixable: true, string.Empty)),
    ];

    private readonly TemporaryDirectory _directory = new();
    private readonly StringWriter _output = new();
    private readonly StringWriter _error = new();

    public ReferenceUpdateTests()
    {
        foreach (var ruleSet in RuleSet.All)
        {
            Write(ruleSet.FileName, EmptyDocument);
        }

        Write("README.md", EmptyOverview);
        Write("shipped.globalconfig", "dotnet_diagnostic.MA0156.severity = warning\n");
    }

    public void Dispose()
    {
        _directory.Dispose();
        _output.Dispose();
        _error.Dispose();
    }

    [Fact]
    public async Task A_new_rule_is_written_and_reported_until_it_has_examples()
    {
        (await RunAsync(Manifest, check: false)).ShouldBe(1);

        Read("MA.md").ShouldContain("## MA0156: Title of MA0156");
        _output.ToString().ShouldContain($"updated {_directory.PathOf("MA.md")}");
        _error.ToString().ShouldContain($"{_directory.PathOf("MA.md")}: MA0156 has no examples");
    }

    [Fact]
    public async Task A_check_passes_once_the_documents_are_up_to_date()
    {
        await WriteUpAsync();

        (await RunAsync(Manifest, check: true)).ShouldBe(0);

        _output.ToString().ShouldBeEmpty();
        _error.ToString().ShouldBeEmpty();
    }

    [Fact]
    public async Task A_check_reports_an_out_of_date_document_without_writing_it()
    {
        await WriteUpAsync();
        var before = Read("MA.md");
        Write("shipped.globalconfig", string.Empty);

        (await RunAsync(Manifest, check: true)).ShouldBe(1);

        _error.ToString().ShouldContain($"{_directory.PathOf("MA.md")}: out of date; run scripts/rule-reference");
        Read("MA.md").ShouldBe(before);
    }

    [Fact]
    public async Task A_check_on_another_sdk_leaves_its_rules_alone()
    {
        await WriteUpAsync();

        (await RunAsync(new AnalyzerManifest("10.0.101", []), check: true)).ShouldBe(0);

        _output.ToString().ShouldContain($"note: {_directory.PathOf("CA.md")} describes another .NET SDK than this one, 10.0.101");
        _output.ToString().ShouldNotContain(_directory.PathOf("MA.md"));
    }

    [Fact]
    public async Task A_configured_rule_that_no_document_covers_is_a_problem()
    {
        await WriteUpAsync();
        Write("shipped.globalconfig", "dotnet_diagnostic.MA0156.severity = warning\ndotnet_diagnostic.MA9999.severity = none\n");

        (await RunAsync(Manifest, check: true)).ShouldBe(1);

        _error.ToString().Trim().ShouldBe($"{_directory.PathOf("shipped.globalconfig")}: MA9999 is in no document");
    }

    [Fact]
    public async Task The_overview_counts_enabled_blocked_and_fixable_rules()
    {
        await RunAsync(Manifest, check: false);

        Read("README.md").ShouldContain("| [`MA.md`](MA.md) | 8 | 1 | 1 | 6 | 6 |");
    }

    private async Task WriteUpAsync()
    {
        await RunAsync(Manifest, check: false);
        foreach (var ruleSet in RuleSet.All)
        {
            Write(ruleSet.FileName, Read(ruleSet.FileName).Replace(RuleSection.Placeholder, "Examples.", StringComparison.Ordinal));
        }

        _output.GetStringBuilder().Clear();
        _error.GetStringBuilder().Clear();
    }

    private Task<int> RunAsync(AnalyzerManifest manifest, bool check) =>
        new ReferenceUpdate(_directory.PathOf("shipped.globalconfig"), _directory.PathOf(string.Empty), _output, _error).RunAsync(manifest, Rules, check);

    private string Read(string fileName) => File.ReadAllText(_directory.PathOf(fileName));

    private void Write(string fileName, string content) => File.WriteAllText(_directory.PathOf(fileName), content);
}

using Aprbrown.Analyzers.RuleReference;

namespace Aprbrown.Analyzers.Tests;

public sealed class AnalyzerManifestTests
{
    private static readonly AnalyzerManifest Manifest = AnalyzerManifest.Parse(
        ["10.0.100", "/sdk/Style.dll||", "/packages/Meziantou.Analyzer.dll|meziantou.analyzer|3.0.1"]);

    [Fact]
    public void Every_line_after_the_sdk_version_is_an_assembly()
    {
        Manifest.SdkVersion.ShouldBe("10.0.100");
        Manifest.Assemblies.ShouldBe(
        [
            new AnalyzerAssembly("/sdk/Style.dll", string.Empty, string.Empty),
            new AnalyzerAssembly("/packages/Meziantou.Analyzer.dll", "meziantou.analyzer", "3.0.1"),
        ]);
    }

    [Theory]
    [InlineData("CA0001", ".NET SDK 10.0.100")]
    [InlineData("MA0001", "Meziantou.Analyzer 3.0.1")]
    [InlineData("APB0001", "Aprbrown.Analyzers (Unreleased)")]
    public void A_rule_set_is_labelled_with_what_delivers_it(string id, string expected) =>
        Manifest.SourceLabel(RuleSet.All.Single(ruleSet => ruleSet.Contains(id))).ShouldBe(expected);

    [Theory]
    [InlineData("IDE0005_gen")]
    [InlineData("CS1591")]
    public void An_id_that_is_no_documented_rule_is_in_no_set(string id) =>
        RuleSet.All.ShouldNotContain(ruleSet => ruleSet.Contains(id));
}

using Aprbrown.Analyzers.RuleReference;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CSharp;

namespace Aprbrown.Analyzers.Tests;

public sealed class RuleCatalogueTests : IDisposable
{
    private const string EditorSource = "public class EditorService { }";

    private const string HelperSource = "public static class Helper { public static string Title => \"Title from the helper.\"; }";

    private const string VendorSource =
        """
        using System.Collections.Immutable;
        using System.Threading.Tasks;
        using Microsoft.CodeAnalysis;
        using Microsoft.CodeAnalysis.CodeFixes;
        using Microsoft.CodeAnalysis.Diagnostics;

        [DiagnosticAnalyzer(LanguageNames.CSharp)]
        public sealed class VendorAnalyzer : DiagnosticAnalyzer
        {
            public override ImmutableArray<DiagnosticDescriptor> SupportedDiagnostics => ImmutableArray.Create(
                Rule("XX0005", DiagnosticSeverity.Warning, false),
                Rule("XX0004", DiagnosticSeverity.Hidden, true),
                Rule("XX0003", DiagnosticSeverity.Info, true),
                Rule("XX0002", DiagnosticSeverity.Warning, true),
                Rule("XX0001", DiagnosticSeverity.Error, true));

            public override void Initialize(AnalysisContext context) { }

            private static DiagnosticDescriptor Rule(string id, DiagnosticSeverity severity, bool enabled) =>
                new DiagnosticDescriptor(id, Helper.Title, "Message", "Category", severity, enabled, helpLinkUri: "https://example.com/" + id);
        }

        public sealed class WholeSolutionFixer : CodeFixProvider
        {
            public override ImmutableArray<string> FixableDiagnosticIds => ImmutableArray.Create("XX0001");
            public override FixAllProvider GetFixAllProvider() => WellKnownFixAllProviders.BatchFixer;
            public override Task RegisterCodeFixesAsync(CodeFixContext context) => Task.CompletedTask;
        }

        public sealed class OneAtATimeFixer : CodeFixProvider
        {
            public override ImmutableArray<string> FixableDiagnosticIds => ImmutableArray.Create("XX0002");
            public override FixAllProvider GetFixAllProvider() => null;
            public override Task RegisterCodeFixesAsync(CodeFixContext context) => Task.CompletedTask;
        }

        public sealed class EditorOnlyService : EditorService { }
        """;

    private static readonly IReadOnlyList<MetadataReference> PlatformReferences =
    [
        .. ((string)AppContext.GetData("TRUSTED_PLATFORM_ASSEMBLIES")!)
            .Split(Path.PathSeparator)
            .Select(path => MetadataReference.CreateFromFile(path)),
    ];

    private readonly TemporaryDirectory _directory = new();

    public void Dispose() => _directory.Dispose();

    [Fact]
    public void Each_rule_is_described_once_in_id_order()
    {
        var rules = LoadVendor();

        rules.Select(rule => (rule.Id, rule.VendorDefault)).ShouldBe(
        [
            ("XX0001", "error"),
            ("XX0002", "warning"),
            ("XX0003", "suggestion"),
            ("XX0004", "silent"),
            ("XX0005", "none"),
        ]);
        rules[0].ShouldBe(new Rule("XX0001", "Title from the helper", "error", Fixable: true, "https://example.com/XX0001"));
    }

    [Fact]
    public void Only_a_fix_for_a_whole_solution_makes_a_rule_fixable() =>
        LoadVendor().Where(rule => rule.Fixable).Select(rule => rule.Id).ShouldBe(["XX0001"]);

    [Fact]
    public void An_assembly_with_a_type_that_cannot_load_keeps_its_rules_but_loses_its_fixes()
    {
        var assembly = EmitVendor();
        File.Delete(_directory.PathOf("Editor.dll"));

        var rules = RuleCatalogue.Load([assembly]);

        rules.Count.ShouldBe(5);
        rules.ShouldAllBe(rule => !rule.Fixable);
    }

    [Theory]
    [InlineData("IDE0005", false, true)]
    [InlineData("CA1018", true, false)]
    [InlineData("XX0001", true, true)]
    [InlineData("XX0001", false, false)]
    public void Dotnet_format_follows_the_code_fix_unless_it_is_a_known_exception(string id, bool hasFixAll, bool expected) =>
        DotnetFormat.Fixes(id, hasFixAll).ShouldBe(expected);

    private IReadOnlyList<Rule> LoadVendor() => RuleCatalogue.Load([EmitVendor()]);

    private AnalyzerAssembly EmitVendor()
    {
        var helper = Emit("Helper", HelperSource);
        var editor = Emit("Editor", EditorSource);
        var vendor = Emit("Vendor", VendorSource, MetadataReference.CreateFromFile(helper), MetadataReference.CreateFromFile(editor));
        return new AnalyzerAssembly(vendor, "Vendor", "1.0.0");
    }

    private string Emit(string name, string source, params MetadataReference[] references)
    {
        var path = _directory.PathOf($"{name}.dll");
        var compilation = CSharpCompilation.Create(
            name,
            [CSharpSyntaxTree.ParseText(source, cancellationToken: TestContext.Current.CancellationToken)],
            [.. PlatformReferences, .. references],
            new CSharpCompilationOptions(OutputKind.DynamicallyLinkedLibrary));
        var result = compilation.Emit(path, cancellationToken: TestContext.Current.CancellationToken);
        result.Success.ShouldBeTrue(string.Join('\n', result.Diagnostics));
        return path;
    }
}

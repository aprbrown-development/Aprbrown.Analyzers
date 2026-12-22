using System.Globalization;
using System.Reflection;
using System.Text.RegularExpressions;
using Microsoft.CodeAnalysis;
using Microsoft.CodeAnalysis.CodeFixes;
using Microsoft.CodeAnalysis.Diagnostics;

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>Reads rules out of the analyzer assemblies themselves.</summary>
internal static partial class RuleCatalogue
{
    /// <summary>Every C# rule the assemblies define, one entry per diagnostic ID.</summary>
    public static IReadOnlyList<Rule> Load(IEnumerable<AnalyzerAssembly> assemblies)
    {
        var packages = assemblies.GroupBy(a => a.PackageId, StringComparer.Ordinal).Select(LoadPackage).ToList();
        var fixable = Instances<CodeFixProvider>(packages.SelectMany(package => package).SelectMany(AllTypesOrNone))
            .Where(FixesWholeSolution)
            .SelectMany(fixer => fixer.FixableDiagnosticIds)
            .ToHashSet(StringComparer.Ordinal);

        return
        [
            .. Instances<DiagnosticAnalyzer>(packages.SelectMany(package => package).SelectMany(LoadableTypes))
                .SelectMany(analyzer => analyzer.SupportedDiagnostics)
                .GroupBy(descriptor => descriptor.Id, StringComparer.Ordinal)
                .Select(group => Describe(group.First(), fixable))
                .OrderBy(rule => rule.Id, StringComparer.Ordinal),
        ];
    }

    /// <summary>
    /// Points a help link at this checkout's guide when it names the guide at the commit built, as
    /// this package's own rules do: that address changes with every commit.
    /// </summary>
    public static string StableLink(string helpLink) => GuideAtCommit().Replace(helpLink, "../");

    private static Rule Describe(DiagnosticDescriptor descriptor, HashSet<string> fixable) =>
        new(
            descriptor.Id,
            descriptor.Title.ToString(CultureInfo.InvariantCulture).TrimEnd('.'),
            VendorDefault(descriptor),
            DotnetFormat.Fixes(descriptor.Id, fixable.Contains(descriptor.Id)),
            StableLink(descriptor.HelpLinkUri),
            ReportedByBuild: !EditorOnlyRules.Contains(descriptor.Id));

    private static string VendorDefault(DiagnosticDescriptor descriptor)
    {
        if (!descriptor.IsEnabledByDefault)
        {
            return "none";
        }

        return descriptor.DefaultSeverity switch
        {
            DiagnosticSeverity.Error => "error",
            DiagnosticSeverity.Warning => "warning",
            DiagnosticSeverity.Info => "suggestion",
            _ => "silent",
        };
    }

    private static bool FixesWholeSolution(CodeFixProvider fixer) =>
        fixer.GetFixAllProvider()?.GetSupportedFixAllScopes().Contains(FixAllScope.Solution) == true;

    private static IReadOnlyList<Assembly> LoadPackage(IEnumerable<AnalyzerAssembly> package)
    {
        var assemblies = package.OrderBy(a => a.Path, StringComparer.Ordinal).ToList();
        var context = new AnalyzerLoadContext(assemblies);
        return [.. assemblies.Select(a => context.LoadFromAssemblyPath(a.Path))];
    }

    // A type that needs an assembly only an IDE has cannot be loaded here. The compiler carries on
    // with the assembly's other types.
    private static IEnumerable<Type> LoadableTypes(Assembly assembly)
    {
        try
        {
            return assembly.GetTypes();
        }
        catch (ReflectionTypeLoadException exception)
        {
            return exception.Types.OfType<Type>();
        }
    }

    // `dotnet format` finds none of the code fixes in such an assembly.
    private static IEnumerable<Type> AllTypesOrNone(Assembly assembly)
    {
        try
        {
            return assembly.GetTypes();
        }
        catch (ReflectionTypeLoadException)
        {
            return [];
        }
    }

    private static IEnumerable<T> Instances<T>(IEnumerable<Type> types)
        where T : class =>
        types
            .Where(type => !type.IsAbstract && typeof(T).IsAssignableFrom(type) && type.GetConstructor(BindingFlags.Instance | BindingFlags.Public | BindingFlags.NonPublic, Type.EmptyTypes) is not null)
            .OrderBy(type => type.FullName, StringComparer.Ordinal)
            .Select(type => (T)Activator.CreateInstance(type, nonPublic: true)!);

    [GeneratedRegex("^https://github\\.com/[^/]+/[^/]+/blob/[0-9a-f]{40}/docs/", RegexOptions.None, matchTimeoutMilliseconds: 1000)]
    private static partial Regex GuideAtCommit();
}

using System.Reflection;
using System.Runtime.Loader;

namespace Aprbrown.Analyzers.RuleReference;

/// <summary>
/// Loads one package's analyzer assemblies apart from every other's. Roslyn itself comes from this
/// process, so that the analyzers' base types are the ones the catalogue looks for.
/// </summary>
internal sealed class AnalyzerLoadContext : AssemblyLoadContext
{
    private readonly IReadOnlyList<string> _directories;

    public AnalyzerLoadContext(IEnumerable<AnalyzerAssembly> assemblies) =>
        _directories = [.. assemblies.Select(a => Path.GetDirectoryName(a.Path)!).Distinct(StringComparer.Ordinal)];

    protected override Assembly? Load(AssemblyName assemblyName)
    {
        try
        {
            return Default.LoadFromAssemblyName(new AssemblyName(assemblyName.Name!));
        }
        catch (FileNotFoundException)
        {
            var path = _directories.Select(d => Path.Combine(d, $"{assemblyName.Name}.dll")).FirstOrDefault(File.Exists);
            return path is null ? null : LoadFromAssemblyPath(path);
        }
    }
}

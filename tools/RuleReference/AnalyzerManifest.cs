namespace Aprbrown.Analyzers.RuleReference;

/// <summary>The .NET SDK and analyzer assemblies this project was compiled with.</summary>
/// <param name="SdkVersion">The .NET SDK's version.</param>
/// <param name="Assemblies">Every analyzer assembly the compiler was handed.</param>
internal sealed record AnalyzerManifest(string SdkVersion, IReadOnlyList<AnalyzerAssembly> Assemblies)
{
    /// <summary>Reads the manifest the build writes beside this assembly.</summary>
    public static AnalyzerManifest Load() =>
        Parse(File.ReadAllLines(Path.Combine(AppContext.BaseDirectory, "analyzers.txt")));

    /// <summary>Reads a manifest: the .NET SDK's version, then a line per assembly.</summary>
    public static AnalyzerManifest Parse(IReadOnlyList<string> lines)
    {
        var assemblies = lines.Skip(1)
            .Select(line => line.Split('|'))
            .Select(parts => new AnalyzerAssembly(parts[0], parts[1], parts[2]))
            .ToList();
        return new AnalyzerManifest(lines[0], assemblies);
    }

    /// <summary>The name and version of whatever delivers a rule set, as the documents print it.</summary>
    public string SourceLabel(RuleSet ruleSet)
    {
        if (ruleSet.PackageId is null)
        {
            return $".NET SDK {SdkVersion}";
        }

        var version = Assemblies.FirstOrDefault(a => string.Equals(a.PackageId, ruleSet.PackageId, StringComparison.OrdinalIgnoreCase))?.PackageVersion;
        return $"{ruleSet.PackageId} {version ?? "(Unreleased)"}";
    }
}

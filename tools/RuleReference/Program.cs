using Aprbrown.Analyzers.RuleReference;

var check = args is ["--check"];
if (args.Length > 0 && !check)
{
    await Console.Error.WriteLineAsync("usage: rule-reference [--check]");
    return 2;
}

var manifest = AnalyzerManifest.Load();
var update = new ReferenceUpdate(
    "src/Aprbrown.Analyzers.Package/build/Aprbrown.Analyzers.globalconfig",
    "docs/analyzer-rules",
    Console.Out,
    Console.Error);
return await update.RunAsync(manifest, [.. RuleCatalogue.Load(manifest.Assemblies), .. EditorOnlyRules.All], check);

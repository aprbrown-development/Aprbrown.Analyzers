using Aprbrown.Analyzers.RuleReference;

const string ConfigPath = "src/Aprbrown.Analyzers.Package/build/Aprbrown.Analyzers.globalconfig";
const string DocumentsPath = "docs/analyzer-rules";

var check = args is ["--check"];
if (args.Length > 0 && !check)
{
    await Console.Error.WriteLineAsync("usage: rule-reference [--check]");
    return 2;
}

var manifest = AnalyzerManifest.Load();
var severities = ShippedConfig.Severities(await File.ReadAllTextAsync(ConfigPath, CancellationToken.None));
var rules = RuleCatalogue.Load(manifest.Assemblies).Concat(EditorOnlyRules.All).ToList();
var documents = new List<(string FileName, RuleDocument Document)>();
var problems = new List<string>();

foreach (var ruleSet in RuleSet.All)
{
    var path = Path.Combine(DocumentsPath, ruleSet.FileName);
    var source = manifest.SourceLabel(ruleSet);
    var document = RuleDocument.Parse(await File.ReadAllTextAsync(path, CancellationToken.None));

    // CI takes whichever patch of the SDK is newest, so a check holds a document to the SDK it names.
    if (check && ruleSet.PackageId is null && !document.Describes(source))
    {
        Console.WriteLine($"note: {path} describes another .NET SDK than this one, {manifest.SdkVersion}; only its enabled flags were checked");
    }
    else
    {
        document = document.WithRules(rules.Where(rule => ruleSet.Contains(rule.Id)), source);
    }

    document = document.WithEnabled(severities);
    documents.Add((ruleSet.FileName, document));
    problems.AddRange(document.Sections.Where(s => s.IsUnwritten).Select(s => $"{path}: {s.Rule.Id} has no examples"));
}

problems.AddRange(RuleConflicts.Problems(RuleConflicts.All, documents));
documents = [.. RuleConflicts.Link(RuleConflicts.All, documents)];

foreach (var (fileName, document) in documents)
{
    await WriteAsync(Path.Combine(DocumentsPath, fileName), document.Render());
}

var overviewPath = Path.Combine(DocumentsPath, "README.md");
await WriteAsync(overviewPath, Overview.Refresh(await File.ReadAllTextAsync(overviewPath, CancellationToken.None), documents));

var documented = documents.SelectMany(d => d.Document.Sections).Select(s => s.Rule.Id).ToHashSet(StringComparer.Ordinal);
problems.AddRange(severities.Where(s => !documented.Contains(s.Key)).Select(s => $"{ConfigPath}: {s.Key} is in no document"));

foreach (var problem in problems)
{
    await Console.Error.WriteLineAsync(problem);
}

return problems.Count == 0 ? 0 : 1;

async Task WriteAsync(string path, string content)
{
    if (string.Equals(content, await File.ReadAllTextAsync(path, CancellationToken.None), StringComparison.Ordinal))
    {
        return;
    }

    if (check)
    {
        problems.Add($"{path}: out of date; run scripts/rule-reference");
        return;
    }

    await File.WriteAllTextAsync(path, content, CancellationToken.None);
    Console.WriteLine($"updated {path}");
}

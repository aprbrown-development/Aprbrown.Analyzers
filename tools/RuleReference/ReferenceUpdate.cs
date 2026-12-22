namespace Aprbrown.Analyzers.RuleReference;

/// <summary>Brings the documents in step with the analyzers and the shipped config.</summary>
/// <param name="ConfigPath">The shipped config.</param>
/// <param name="DocumentsPath">The directory that holds a document per rule set, and the overview.</param>
/// <param name="Output">Where to say what was updated.</param>
/// <param name="Error">Where to say what is wrong.</param>
internal sealed record ReferenceUpdate(string ConfigPath, string DocumentsPath, TextWriter Output, TextWriter Error)
{
    /// <summary>Updates every document, or finds out whether an update would change any.</summary>
    /// <param name="manifest">The .NET SDK and analyzer assemblies the rules came from.</param>
    /// <param name="rules">Every rule there is to document.</param>
    /// <param name="check">Whether to write nothing and report an out-of-date document as a problem.</param>
    /// <returns>The process exit code: 0, or 1 when there are problems.</returns>
    public async Task<int> RunAsync(AnalyzerManifest manifest, IReadOnlyList<Rule> rules, bool check)
    {
        var severities = ShippedConfig.Severities(await File.ReadAllTextAsync(ConfigPath, CancellationToken.None));
        var documents = new List<(string FileName, RuleDocument Document)>();
        foreach (var ruleSet in RuleSet.All)
        {
            var document = await ReadAsync(ruleSet, manifest, rules, check);
            documents.Add((ruleSet.FileName, document.WithEnabled(severities)));
        }

        var problems = documents.SelectMany(d => Unwritten(d.FileName, d.Document)).ToList();
        problems.AddRange(RuleConflicts.Problems(RuleConflicts.All, documents));
        documents = [.. RuleConflicts.Link(RuleConflicts.All, documents)];

        foreach (var (fileName, document) in documents)
        {
            problems.AddRange(await WriteAsync(Path.Combine(DocumentsPath, fileName), document.Render(), check));
        }

        var overviewPath = Path.Combine(DocumentsPath, "README.md");
        var overview = Overview.Refresh(await File.ReadAllTextAsync(overviewPath, CancellationToken.None), documents);
        problems.AddRange(await WriteAsync(overviewPath, overview, check));
        problems.AddRange(Undocumented(severities.Keys, documents));

        foreach (var problem in problems)
        {
            await Error.WriteLineAsync(problem);
        }

        return problems.Count == 0 ? 0 : 1;
    }

    private async Task<RuleDocument> ReadAsync(RuleSet ruleSet, AnalyzerManifest manifest, IReadOnlyList<Rule> rules, bool check)
    {
        var path = Path.Combine(DocumentsPath, ruleSet.FileName);
        var source = manifest.SourceLabel(ruleSet);
        var document = RuleDocument.Parse(await File.ReadAllTextAsync(path, CancellationToken.None));

        // CI takes whichever patch of the SDK is newest, so a check holds a document to the SDK it names.
        if (check && ruleSet.PackageId is null && !document.Describes(source))
        {
            await Output.WriteLineAsync($"note: {path} describes another .NET SDK than this one, {manifest.SdkVersion}; only its enabled flags were checked");
            return document;
        }

        return document.WithRules(rules.Where(rule => ruleSet.Contains(rule.Id)), source);
    }

    private IEnumerable<string> Unwritten(string fileName, RuleDocument document) =>
        document.Sections.Where(s => s.IsUnwritten).Select(s => $"{Path.Combine(DocumentsPath, fileName)}: {s.Rule.Id} has no examples");

    private IEnumerable<string> Undocumented(IEnumerable<string> ids, IEnumerable<(string FileName, RuleDocument Document)> documents)
    {
        var documented = documents.SelectMany(d => d.Document.Sections).Select(s => s.Rule.Id).ToHashSet(StringComparer.Ordinal);
        return ids.Where(id => !documented.Contains(id)).Select(id => $"{ConfigPath}: {id} is in no document");
    }

    private async Task<IReadOnlyList<string>> WriteAsync(string path, string content, bool check)
    {
        if (string.Equals(content, await File.ReadAllTextAsync(path, CancellationToken.None), StringComparison.Ordinal))
        {
            return [];
        }

        if (check)
        {
            return [$"{path}: out of date; run scripts/rule-reference"];
        }

        await File.WriteAllTextAsync(path, content, CancellationToken.None);
        await Output.WriteLineAsync($"updated {path}");
        return [];
    }
}

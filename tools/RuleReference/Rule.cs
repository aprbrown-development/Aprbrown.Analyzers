namespace Aprbrown.Analyzers.RuleReference;

/// <summary>What an analyzer assembly says about one rule.</summary>
/// <param name="Id">The diagnostic ID.</param>
/// <param name="Title">The vendor's title.</param>
/// <param name="VendorDefault">The severity the vendor gives it, in <c>.editorconfig</c> terms.</param>
/// <param name="Fixable">Whether <c>dotnet format</c> can fix it.</param>
/// <param name="HelpLink">The vendor's documentation, or empty when it names none.</param>
/// <param name="ReportedByBuild">False for a rule that only an IDE or <c>dotnet format</c> runs.</param>
internal sealed record Rule(string Id, string Title, string VendorDefault, bool Fixable, string HelpLink, bool ReportedByBuild = true);

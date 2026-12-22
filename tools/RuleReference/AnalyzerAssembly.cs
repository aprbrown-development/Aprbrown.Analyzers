namespace Aprbrown.Analyzers.RuleReference;

/// <summary>An analyzer or code fix assembly, and the package that delivers it.</summary>
/// <param name="Path">The assembly's full path.</param>
/// <param name="PackageId">The NuGet package it came from, or empty when the .NET SDK supplies it.</param>
/// <param name="PackageVersion">That package's version, or empty when the .NET SDK supplies it.</param>
internal sealed record AnalyzerAssembly(string Path, string PackageId, string PackageVersion);

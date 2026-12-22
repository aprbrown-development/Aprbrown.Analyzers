namespace Aprbrown.Analyzers.Tests;

/// <summary>A new, empty directory that is deleted with everything in it on disposal.</summary>
internal sealed class TemporaryDirectory : IDisposable
{
    private readonly DirectoryInfo _directory = Directory.CreateTempSubdirectory("aprbrown-analyzers-");

    /// <summary>The full path of a file in the directory.</summary>
    public string PathOf(string fileName) => Path.Combine(_directory.FullName, fileName);

    public void Dispose() => _directory.Delete(recursive: true);
}

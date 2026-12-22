using System.Collections.Concurrent;

namespace Fixture.Consumer;

// The performance tier's proof. Both rules below default to Info, so each firing at warning shows
// the shipped config raising a rule's severity, one rule per vendor.
public sealed class Hopper
{
    private readonly ConcurrentDictionary<int, int[]> _bins = new();

    // expect: CA1847 warning, CA1307 warning
    public static bool IsLabelled(string name) => name.Contains("#");

    // expect: MA0242 warning
    public int[] Bin(int size) => _bins.GetOrAdd(size, new int[size]);
}

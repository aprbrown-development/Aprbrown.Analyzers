namespace Fixture.Consumer;

// Triggers IDE0011 in the single-line form, which `csharp_prefer_braces = when_multiline` would allow.
// The braced `if` below it is the near-miss.
public static class Valve
{
    public static int Release(int pressure)
    {
        // expect: IDE0011 warning, IDE2001 warning
        if (pressure < 0) return 0;

        if (pressure > 100)
        {
            return 100;
        }

        return pressure;
    }
}

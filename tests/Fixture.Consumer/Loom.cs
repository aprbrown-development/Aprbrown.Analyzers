using System.Globalization;

namespace Fixture.Consumer;

// Proves the options that switch a rule on reach a consumer. IDE0007, IDE0024 and the IDE2000
// series each report nothing, or the opposite, under Roslyn's own defaults, so a line here goes silent
// if its option is lost. IDE2002 has no line: it reports a blank line directly above a closing brace,
// where a marker would have to stand.
public sealed class Loom
{
    private readonly int _threads;

    public Loom(int threads) => _threads = threads;

    public Loom()
        // expect: IDE2004 warning, SA1003 warning
        :
        this(1)
    {
    }

    // expect: IDE0024 warning
    public static Loom operator +(Loom left, Loom right)
    {
        return new Loom(left._threads + right._threads);
    }

    public int Weave(int rows)
    {
        // expect: IDE0007 warning
        int total = rows * _threads;
        if (total > 100)
        {
            total = 100;

            // expect: IDE2003 warning
        }
        total++;

        // expect: IDE2000 warning


        return total;
    }

    public string Describe(bool worn)
    {
        // expect: IDE2005 warning
        var state = worn ?
            "worn" :
            "new";
        if (_threads == 0)
        {
            state = "empty";
        }

        // expect: SA1025 warning, IDE0055 warning
        return state  + _threads.ToString(CultureInfo.InvariantCulture);
    }
}

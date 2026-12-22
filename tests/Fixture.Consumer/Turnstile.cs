namespace Fixture.Consumer;

// SA1107 reports a second statement sharing a line with the one before it, in a method body and in a
// one-line lambda body alike.
public sealed class Turnstile
{
    private int _entries;
    private int _exits;

    public int Occupancy => _entries - _exits;

    public void Reset()
    {
        // expect: SA1107 warning, IDE2001 warning
        _entries = 0; _exits = 0;
    }

    // expect: SA1107 warning, IDE2001 warning, IDE2001 warning
    public Action PassThrough() => () => { _entries++; _exits++; };
}

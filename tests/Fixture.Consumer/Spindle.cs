namespace Fixture.Consumer;

// Triggers APB0004: the expression body's arrow starts the line below the declaration instead of
// ending the declaration line. The marker declares the arrow's line, where the diagnostic is
// reported.
public class Spindle
{
    // expect: CA1822 warning
    public int Speed
        // expect: APB0004 warning
        => 1200;
}

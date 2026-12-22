// IDE0161 needs csharp_style_namespace_declarations = file_scoped: Roslyn's default asks for the
// block this file has.
// expect: IDE0161 warning
namespace Fixture.Consumer
{
    public sealed class Bolt
    {
        public int Length { get; init; }
    }
}

# IDE rules

<!-- source:start -->
Describes **.NET SDK 10.0.405**.
<!-- source:end -->

The .NET SDK's code-style rules. `EnforceCodeStyleInBuild`, which this package sets, is what lets a build report them.

Most follow an `.editorconfig` option as well as a severity. An entry names the option where the example depends on it. `dotnet format style` applies the fixes.

[About these documents](README.md)

<!-- index:start -->
104 of 123 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [IDE0001](#ide0001-simplify-name) | Simplify name | ✅ `warning` | yes | `silent` |
| [IDE0002](#ide0002-simplify-member-access) | Simplify member access | ✅ `warning` | yes | `silent` |
| [IDE0003](#ide0003-remove-this-qualification) | Remove 'this' qualification | ✅ `warning` | yes | `silent` |
| [IDE0004](#ide0004-remove-unnecessary-cast) | Remove Unnecessary Cast | ✅ `warning` | yes | `silent` |
| [IDE0005](#ide0005-using-directive-is-unnecessary) | Using directive is unnecessary | ✅ `warning` | yes | `silent` |
| [IDE0007](#ide0007-use-implicit-type) | Use implicit type | ✅ `warning` | yes | `silent` |
| [IDE0008](#ide0008-use-explicit-type) | Use explicit type |  | yes | `silent` |
| [IDE0009](#ide0009-member-access-should-be-qualified) | Member access should be qualified |  | yes | `silent` |
| [IDE0010](#ide0010-add-missing-cases) | Add missing cases |  | yes | `silent` |
| [IDE0011](#ide0011-add-braces) | Add braces | ✅ `warning` | yes | `silent` |
| [IDE0016](#ide0016-use-throw-expression) | Use 'throw' expression | ✅ `warning` | yes | `silent` |
| [IDE0017](#ide0017-simplify-object-initialization) | Simplify object initialization | ✅ `warning` | yes | `silent` |
| [IDE0018](#ide0018-inline-variable-declaration) | Inline variable declaration | ✅ `warning` | yes | `silent` |
| [IDE0019](#ide0019-use-pattern-matching) | Use pattern matching | ✅ `warning` | yes | `silent` |
| [IDE0020](#ide0020-use-pattern-matching) | Use pattern matching | ✅ `warning` | yes | `silent` |
| [IDE0021](#ide0021-use-expression-body-for-constructor) | Use expression body for constructor | ✅ `warning` | yes | `silent` |
| [IDE0022](#ide0022-use-expression-body-for-method) | Use expression body for method | ✅ `warning` | yes | `silent` |
| [IDE0023](#ide0023-use-expression-body-for-conversion-operator) | Use expression body for conversion operator | ✅ `warning` | yes | `silent` |
| [IDE0024](#ide0024-use-expression-body-for-operator) | Use expression body for operator | ✅ `warning` | yes | `silent` |
| [IDE0025](#ide0025-use-expression-body-for-property) | Use expression body for property | ✅ `warning` | yes | `silent` |
| [IDE0026](#ide0026-use-expression-body-for-indexer) | Use expression body for indexer | ✅ `warning` | yes | `silent` |
| [IDE0027](#ide0027-use-expression-body-for-accessor) | Use expression body for accessor | ✅ `warning` | yes | `silent` |
| [IDE0028](#ide0028-simplify-collection-initialization) | Simplify collection initialization | ✅ `warning` | yes | `silent` |
| [IDE0029](#ide0029-use-coalesce-expression) | Use coalesce expression | ✅ `warning` | yes | `silent` |
| [IDE0030](#ide0030-use-coalesce-expression) | Use coalesce expression | ✅ `warning` | yes | `silent` |
| [IDE0031](#ide0031-use-null-propagation) | Use null propagation | ✅ `warning` | yes | `silent` |
| [IDE0032](#ide0032-use-auto-property) | Use auto property | ✅ `warning` | yes | `silent` |
| [IDE0033](#ide0033-use-explicitly-provided-tuple-name) | Use explicitly provided tuple name | ✅ `warning` | yes | `silent` |
| [IDE0034](#ide0034-simplify-default-expression) | Simplify 'default' expression | ✅ `warning` | yes | `silent` |
| [IDE0035](#ide0035-unreachable-code-detected) | Unreachable code detected |  |  | `silent` |
| [IDE0036](#ide0036-order-modifiers) | Order modifiers | ✅ `warning` | yes | `silent` |
| [IDE0037](#ide0037-use-inferred-member-name) | Use inferred member name | ✅ `warning` | yes | `silent` |
| [IDE0039](#ide0039-use-local-function) | Use local function | ✅ `warning` | yes | `silent` |
| [IDE0040](#ide0040-add-accessibility-modifiers) | Add accessibility modifiers | ✅ `warning` | yes | `silent` |
| [IDE0041](#ide0041-use-is-null-check) | Use 'is null' check | ✅ `warning` | yes | `silent` |
| [IDE0042](#ide0042-deconstruct-variable-declaration) | Deconstruct variable declaration | ✅ `warning` | yes | `silent` |
| [IDE0043](#ide0043-invalid-format-string) | Invalid format string |  |  | `suggestion` |
| [IDE0044](#ide0044-add-readonly-modifier) | Add readonly modifier | ✅ `warning` | yes | `silent` |
| [IDE0045](#ide0045-convert-to-conditional-expression) | Convert to conditional expression | ⛔ by [APB0006](APB.md#apb0006-do-not-nest-conditional-expressions) | yes | `silent` |
| [IDE0046](#ide0046-convert-to-conditional-expression) | Convert to conditional expression | ⛔ by [APB0006](APB.md#apb0006-do-not-nest-conditional-expressions) | yes | `silent` |
| [IDE0047](#ide0047-remove-unnecessary-parentheses) | Remove unnecessary parentheses | ✅ `warning` | yes | `silent` |
| [IDE0048](#ide0048-add-parentheses-for-clarity) | Add parentheses for clarity | ✅ `warning` | yes | `silent` |
| [IDE0049](#ide0049-use-language-keywords-instead-of-framework-type-names-for-type-references) | Use language keywords instead of framework type names for type references | ✅ `warning` | yes | `silent` |
| [IDE0051](#ide0051-remove-unused-private-members) | Remove unused private members | ✅ `warning` | yes | `silent` |
| [IDE0052](#ide0052-remove-unread-private-members) | Remove unread private members | ✅ `warning` |  | `silent` |
| [IDE0053](#ide0053-use-expression-body-for-lambda-expression) | Use expression body for lambda expression | ✅ `warning` | yes | `silent` |
| [IDE0054](#ide0054-use-compound-assignment) | Use compound assignment | ✅ `warning` | yes | `silent` |
| [IDE0055](#ide0055-fix-formatting) | Fix formatting | ✅ `warning` | yes | `silent` |
| [IDE0056](#ide0056-use-index-operator) | Use index operator | ✅ `warning` | yes | `silent` |
| [IDE0057](#ide0057-use-range-operator) | Use range operator | ✅ `warning` | yes | `silent` |
| [IDE0058](#ide0058-expression-value-is-never-used) | Expression value is never used |  | yes | `silent` |
| [IDE0059](#ide0059-unnecessary-assignment-of-a-value) | Unnecessary assignment of a value | ✅ `warning` | yes | `silent` |
| [IDE0060](#ide0060-remove-unused-parameter) | Remove unused parameter | ✅ `warning` |  | `silent` |
| [IDE0061](#ide0061-use-expression-body-for-local-function) | Use expression body for local function | ✅ `warning` | yes | `silent` |
| [IDE0062](#ide0062-make-local-function-static) | Make local function 'static' | ✅ `warning` | yes | `silent` |
| [IDE0063](#ide0063-use-simple-using-statement) | Use simple 'using' statement | ✅ `warning` | yes | `silent` |
| [IDE0064](#ide0064-make-readonly-fields-writable) | Make readonly fields writable |  | yes | `suggestion` |
| [IDE0065](#ide0065-misplaced-using-directive) | Misplaced using directive | ✅ `warning` | yes | `silent` |
| [IDE0066](#ide0066-convert-switch-statement-to-expression) | Convert switch statement to expression | ✅ `warning` | yes | `silent` |
| [IDE0070](#ide0070-use-systemhashcode) | Use 'System.HashCode' | ✅ `warning` | yes | `silent` |
| [IDE0071](#ide0071-simplify-interpolation) | Simplify interpolation | ✅ `warning` | yes | `silent` |
| [IDE0072](#ide0072-add-missing-cases) | Add missing cases |  | yes | `silent` |
| [IDE0073](#ide0073-the-file-header-does-not-match-the-required-text) | The file header does not match the required text |  | yes | `silent` |
| [IDE0074](#ide0074-use-compound-assignment) | Use compound assignment | ✅ `warning` | yes | `silent` |
| [IDE0075](#ide0075-simplify-conditional-expression) | Simplify conditional expression | ✅ `warning` | yes | `silent` |
| [IDE0076](#ide0076-invalid-global-suppressmessageattribute) | Invalid global 'SuppressMessageAttribute' | ✅ `warning` | yes | `suggestion` |
| [IDE0077](#ide0077-avoid-legacy-format-target-in-suppressmessageattribute) | Avoid legacy format target in 'SuppressMessageAttribute' | ✅ `warning` | yes | `suggestion` |
| [IDE0078](#ide0078-use-pattern-matching) | Use pattern matching | ✅ `warning` | yes | `silent` |
| [IDE0079](#ide0079-remove-unnecessary-suppression) | Remove unnecessary suppression |  |  | `suggestion` |
| [IDE0080](#ide0080-remove-unnecessary-suppression-operator) | Remove unnecessary suppression operator | ✅ `warning` | yes | `silent` |
| [IDE0082](#ide0082-typeof-can-be-converted-to-nameof) | 'typeof' can be converted to 'nameof' | ✅ `warning` | yes | `silent` |
| [IDE0083](#ide0083-use-pattern-matching) | Use pattern matching | ✅ `warning` | yes | `silent` |
| [IDE0090](#ide0090-use-new) | Use 'new(...)' | ✅ `warning` | yes | `silent` |
| [IDE0100](#ide0100-remove-redundant-equality) | Remove redundant equality | ✅ `warning` | yes | `silent` |
| [IDE0110](#ide0110-remove-unnecessary-discard) | Remove unnecessary discard | ✅ `warning` | yes | `silent` |
| [IDE0120](#ide0120-simplify-linq-expression) | Simplify LINQ expression | ✅ `warning` | yes | `silent` |
| [IDE0121](#ide0121-simplify-linq-expression) | Simplify LINQ expression | ✅ `warning` | yes | `silent` |
| [IDE0130](#ide0130-namespace-does-not-match-folder-structure) | Namespace does not match folder structure | ✅ `warning` |  | `silent` |
| [IDE0150](#ide0150-prefer-null-check-over-type-check) | Prefer 'null' check over type check | ✅ `warning` | yes | `silent` |
| [IDE0160](#ide0160-convert-to-block-scoped-namespace) | Convert to block scoped namespace |  | yes | `silent` |
| [IDE0161](#ide0161-convert-to-file-scoped-namespace) | Convert to file-scoped namespace | ✅ `warning` | yes | `silent` |
| [IDE0170](#ide0170-property-pattern-can-be-simplified) | Property pattern can be simplified | ✅ `warning` | yes | `silent` |
| [IDE0180](#ide0180-use-tuple-to-swap-values) | Use tuple to swap values | ✅ `warning` | yes | `silent` |
| [IDE0200](#ide0200-remove-unnecessary-lambda-expression) | Remove unnecessary lambda expression | ✅ `warning` | yes | `silent` |
| [IDE0210](#ide0210-convert-to-top-level-statements) | Convert to top-level statements | ✅ `warning` | yes | `silent` |
| [IDE0211](#ide0211-convert-to-programmain-style-program) | Convert to 'Program.Main' style program |  | yes | `silent` |
| [IDE0220](#ide0220-add-explicit-cast) | Add explicit cast | ✅ `warning` | yes | `silent` |
| [IDE0221](#ide0221-add-explicit-cast) | Add explicit cast |  | yes | `silent` |
| [IDE0230](#ide0230-use-utf-8-string-literal) | Use UTF-8 string literal | ✅ `warning` | yes | `silent` |
| [IDE0240](#ide0240-remove-redundant-nullable-directive) | Remove redundant nullable directive | ✅ `warning` | yes | `silent` |
| [IDE0241](#ide0241-remove-unnecessary-nullable-directive) | Remove unnecessary nullable directive | ✅ `warning` | yes | `silent` |
| [IDE0250](#ide0250-make-struct-readonly) | Make struct 'readonly' | ✅ `warning` | yes | `silent` |
| [IDE0251](#ide0251-make-member-readonly) | Make member 'readonly' | ✅ `warning` | yes | `silent` |
| [IDE0260](#ide0260-use-pattern-matching) | Use pattern matching | ✅ `warning` | yes | `silent` |
| [IDE0270](#ide0270-use-coalesce-expression) | Use coalesce expression | ✅ `warning` | yes | `silent` |
| [IDE0280](#ide0280-use-nameof) | Use 'nameof' | ✅ `warning` | yes | `silent` |
| [IDE0290](#ide0290-use-primary-constructor) | Use primary constructor | ⛔ by [APB0001](APB.md#apb0001-do-not-use-primary-constructors-on-classes-or-structs) | yes | `silent` |
| [IDE0300](#ide0300-simplify-collection-initialization) | Simplify collection initialization | ✅ `warning` | yes | `silent` |
| [IDE0301](#ide0301-simplify-collection-initialization) | Simplify collection initialization | ✅ `warning` | yes | `silent` |
| [IDE0302](#ide0302-simplify-collection-initialization) | Simplify collection initialization | ✅ `warning` | yes | `silent` |
| [IDE0303](#ide0303-simplify-collection-initialization) | Simplify collection initialization | ✅ `warning` | yes | `silent` |
| [IDE0304](#ide0304-simplify-collection-initialization) | Simplify collection initialization | ✅ `warning` | yes | `silent` |
| [IDE0305](#ide0305-simplify-collection-initialization) | Simplify collection initialization | ✅ `warning` | yes | `silent` |
| [IDE0306](#ide0306-simplify-collection-initialization) | Simplify collection initialization | ✅ `warning` | yes | `silent` |
| [IDE0320](#ide0320-make-anonymous-function-static) | Make anonymous function static |  |  | `silent` |
| [IDE0330](#ide0330-use-systemthreadinglock) | Use 'System.Threading.Lock' | ✅ `warning` | yes | `silent` |
| [IDE0340](#ide0340-use-unbound-generic-type) | Use unbound generic type | ✅ `warning` | yes | `silent` |
| [IDE0350](#ide0350-use-implicitly-typed-lambda) | Use implicitly typed lambda | ✅ `warning` | yes | `silent` |
| [IDE0360](#ide0360-simplify-property-accessor) | Simplify property accessor | ✅ `warning` | yes | `silent` |
| [IDE0370](#ide0370-remove-unnecessary-suppression) | Remove unnecessary suppression | ✅ `warning` | yes | `silent` |
| [IDE0380](#ide0380-remove-unnecessary-unsafe-modifier) | Remove unnecessary 'unsafe' modifier | ✅ `warning` | yes | `silent` |
| [IDE0390](#ide0390-make-method-synchronous) | Make method synchronous | ✅ `warning` | yes | `silent` |
| [IDE0391](#ide0391-make-method-synchronous) | Make method synchronous | ✅ `warning` | yes | `silent` |
| [IDE0410](#ide0410-use-labeled-jump-statement) | Use labeled jump statement |  | yes | `silent` |
| [IDE1005](#ide1005-delegate-invocation-can-be-simplified) | Delegate invocation can be simplified | ✅ `warning` | yes | `silent` |
| [IDE1006](#ide1006-naming-styles) | Naming Styles | ✅ `warning` |  | `silent` |
| [IDE2000](#ide2000-avoid-multiple-blank-lines) | Avoid multiple blank lines | ✅ `warning` | yes | `silent` |
| [IDE2001](#ide2001-embedded-statements-must-be-on-their-own-line) | Embedded statements must be on their own line | ✅ `warning` | yes | `silent` |
| [IDE2002](#ide2002-consecutive-braces-must-not-have-blank-line-between-them) | Consecutive braces must not have blank line between them | ✅ `warning` | yes | `silent` |
| [IDE2003](#ide2003-blank-line-required-between-block-and-subsequent-statement) | Blank line required between block and subsequent statement | ✅ `warning` | yes | `silent` |
| [IDE2004](#ide2004-blank-line-not-allowed-after-constructor-initializer-colon) | Blank line not allowed after constructor initializer colon | ✅ `warning` | yes | `silent` |
| [IDE2005](#ide2005-blank-line-not-allowed-after-conditional-expression-token) | Blank line not allowed after conditional expression token | ✅ `warning` | yes | `silent` |
| [IDE2006](#ide2006-blank-line-not-allowed-after-arrow-expression-clause-token) | Blank line not allowed after arrow expression clause token | ⛔ by [APB0004](APB.md#apb0004-put-an-expression-bodys-arrow-at-the-end-of-the-declaration-line) | yes | `silent` |
<!-- index:end -->

## IDE0001: Simplify name

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- **Reported by a build:** no, only by an IDE
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0001)

A name is written with more qualification than it needs, such as a namespace that is already imported.

**Breaks the rule**

```csharp
public class Basket
{
    public System.Collections.Generic.List<string> Items { get; } = [];
}
```

**Fixed**

```csharp
public class Basket
{
    public List<string> Items { get; } = [];
}
```

## IDE0002: Simplify member access

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- **Reported by a build:** no, only by an IDE
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0002)

A member is reached through a type name that is not needed at that point, such as a static member inherited from a base class.

**Breaks the rule**

```csharp
public class Order
{
    public bool IsMissing(string? code) => Object.Equals(code, null);
}
```

**Fixed**

```csharp
public class Order
{
    public bool IsMissing(string? code) => Equals(code, null);
}
```

## IDE0003: Remove 'this' qualification

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- **Reported by a build:** no, only by an IDE
- **Mutually exclusive with:** [SA1101: Prefix local calls with this](SA.md#sa1101-prefix-local-calls-with-this), because one removes the `this.` the other requires, under the `dotnet_style_qualification_for_*` options this package sets
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0003-ide0009)

`this.` adds nothing when the member is unambiguous. `IDE0009` is the opposite rule, and the `dotnet_style_qualification_for_*` options decide which applies.

With this in `.editorconfig`:

```ini
[*.cs]
dotnet_style_qualification_for_field = false
```

**Breaks the rule**

```csharp
public class Counter
{
    private int _count;

    public int Next() => ++this._count;
}
```

**Fixed**

```csharp
public class Counter
{
    private int _count;

    public int Next() => ++_count;
}
```

## IDE0004: Remove Unnecessary Cast

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0004)

Reports a cast that changes neither the type nor the meaning of the expression. Removing it leaves only the casts that do something.

**Breaks the rule**

```csharp
int quantity = 3;
int total = (int)quantity * 2;

Console.WriteLine(total);
```

**Fixed**

```csharp
int quantity = 3;
int total = quantity * 2;

Console.WriteLine(total);
```

## IDE0005: Using directive is unnecessary

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0005)

Reports using directives that nothing in the file needs, including ones already covered by a global using. It only reports in a build when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
using System.Globalization;
using System.Text;

var builder = new StringBuilder("Invoice ");
Console.WriteLine(builder.Append(42));
```

**Fixed**

```csharp
using System.Text;

var builder = new StringBuilder("Invoice ");
Console.WriteLine(builder.Append(42));
```

## IDE0007: Use implicit type

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0007)

Reports explicit local types where the `csharp_style_var_*` options ask for `var`. It is the opposite of IDE0008: `true` gives this rule, `false` (the default) gives IDE0008, and each of the three options covers its own kind of declaration.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_var_when_type_is_apparent = true
```

**Breaks the rule**

```csharp
Dictionary<string, int> stock = new Dictionary<string, int>();
stock["apples"] = 4;

Console.WriteLine(stock.Count);
```

**Fixed**

```csharp
var stock = new Dictionary<string, int>();
stock["apples"] = 4;

Console.WriteLine(stock.Count);
```

## IDE0008: Use explicit type

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0008)

Reports `var` where the `csharp_style_var_*` options ask for the type to be written out. It is the opposite of IDE0007: `false` (the default) gives this rule, `true` gives IDE0007, so raising it without setting the options reports every `var`.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_var_elsewhere = false
```

**Breaks the rule**

```csharp
var root = Directory.GetParent(Environment.CurrentDirectory);

Console.WriteLine(root?.FullName);
```

**Fixed**

```csharp
DirectoryInfo? root = Directory.GetParent(Environment.CurrentDirectory);

Console.WriteLine(root?.FullName);
```

## IDE0009: Member access should be qualified

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0009)

Reports instance members used without `this.` when a `dotnet_style_qualification_for_*` option is `true`; the default is `false`. It contradicts a no-`this.` convention such as `_camelCase` fields.

With this in `.editorconfig`:

```ini
[*.cs]
dotnet_style_qualification_for_field = true
```

**Breaks the rule**

```csharp
public class Counter
{
    private int _count;

    public int Next() => ++_count;
}
```

**Fixed**

```csharp
public class Counter
{
    private int _count;

    public int Next() => ++this._count;
}
```

## IDE0010: Add missing cases

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0010)

Reports a `switch` statement over an enum that does not list every member, even when it has a `default`. New enum members then surface at each switch, but switches that deliberately handle a few values are reported too.

**Breaks the rule**

```csharp
public enum OrderStatus { Pending, Shipped, Cancelled }

public static class OrderPrinter
{
    public static void Print(OrderStatus status)
    {
        switch (status)
        {
            case OrderStatus.Pending:
                Console.WriteLine("Waiting");
                break;
            case OrderStatus.Shipped:
                Console.WriteLine("On its way");
                break;
            default:
                break;
        }
    }
}
```

**Fixed**

```csharp
public enum OrderStatus { Pending, Shipped, Cancelled }

public static class OrderPrinter
{
    public static void Print(OrderStatus status)
    {
        switch (status)
        {
            case OrderStatus.Pending:
                Console.WriteLine("Waiting");
                break;
            case OrderStatus.Shipped:
                Console.WriteLine("On its way");
                break;
            case OrderStatus.Cancelled:
                break;
            default:
                break;
        }
    }
}
```

## IDE0011: Add braces

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0011)

Reports control statements whose body has no braces, where a second line added later would silently fall outside the condition. `csharp_prefer_braces = when_multiline` limits it to bodies that span lines.

**Breaks the rule**

```csharp
if (args.Length == 0)
    Console.WriteLine("No orders given");
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders given");
}
```

## IDE0016: Use 'throw' expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0016)

Reports a null check that throws just before the value is assigned, which `?? throw` does in one expression. For arguments, `ArgumentNullException.ThrowIfNull` (CA1510) is the competing style.

**Breaks the rule**

```csharp
public class Customer
{
    private readonly string _name;

    public Customer(string name)
    {
        if (name == null)
        {
            throw new ArgumentNullException(nameof(name));
        }

        _name = name;
    }

    public override string ToString() => _name;
}
```

**Fixed**

```csharp
public class Customer
{
    private readonly string _name;

    public Customer(string name)
    {
        _name = name ?? throw new ArgumentNullException(nameof(name));
    }

    public override string ToString() => _name;
}
```

## IDE0017: Simplify object initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0017)

Reports property assignments that directly follow construction of the object. An object initializer keeps creation and setup in one expression.

**Breaks the rule**

```csharp
var invoice = new Invoice();
invoice.Number = 42;
invoice.Customer = "Ada";

Console.WriteLine(invoice.Number);

public class Invoice
{
    public int Number { get; set; }
    public string Customer { get; set; } = "";
}
```

**Fixed**

```csharp
var invoice = new Invoice
{
    Number = 42,
    Customer = "Ada"
};

Console.WriteLine(invoice.Number);

public class Invoice
{
    public int Number { get; set; }
    public string Customer { get; set; } = "";
}
```

## IDE0018: Inline variable declaration

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0018)

Reports a variable declared on its own line only to be passed as an `out` argument. Declaring it inline puts the declaration where the value is produced.

**Breaks the rule**

```csharp
int quantity;
if (int.TryParse(args[0], out quantity))
{
    Console.WriteLine(quantity);
}
```

**Fixed**

```csharp
if (int.TryParse(args[0], out int quantity))
{
    Console.WriteLine(quantity);
}
```

## IDE0019: Use pattern matching

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0019)

Reports an `as` cast followed by a null check. A type pattern does both and limits the variable to where the cast succeeded.

**Breaks the rule**

```csharp
public static class Shipping
{
    public static int WeightOf(object item)
    {
        var parcel = item as Parcel;
        if (parcel != null)
        {
            return parcel.Weight;
        }

        return 0;
    }
}

public class Parcel
{
    public int Weight { get; set; }
}
```

**Fixed**

```csharp
public static class Shipping
{
    public static int WeightOf(object item)
    {
        if (item is Parcel parcel)
        {
            return parcel.Weight;
        }

        return 0;
    }
}

public class Parcel
{
    public int Weight { get; set; }
}
```

## IDE0020: Use pattern matching

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0020)

Reports an `is` check followed by a cast of the same value into a variable. A type pattern tests and converts once, so the two types cannot drift apart.

**Breaks the rule**

```csharp
public static class Shipping
{
    public static int WeightOf(object item)
    {
        if (item is Parcel)
        {
            var parcel = (Parcel)item;
            return parcel.Weight;
        }

        return 0;
    }
}

public record Parcel(int Weight);
```

**Fixed**

```csharp
public static class Shipping
{
    public static int WeightOf(object item)
    {
        if (item is Parcel parcel)
        {
            return parcel.Weight;
        }

        return 0;
    }
}

public record Parcel(int Weight);
```

## IDE0021: Use expression body for constructor

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0021)

Reports single-statement constructors with a block body when the option asks for expression bodies. The default option value is `false`, which reports the opposite: expression-bodied constructors.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_expression_bodied_constructors = true
```

**Breaks the rule**

```csharp
public class Customer
{
    private readonly string _name;

    public Customer(string name)
    {
        _name = name;
    }

    public override string ToString() => _name;
}
```

**Fixed**

```csharp
public class Customer
{
    private readonly string _name;

    public Customer(string name) => _name = name;

    public override string ToString() => _name;
}
```

## IDE0022: Use expression body for method

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0022)

Reports single-statement methods with a block body when the option asks for expression bodies. The default option value is `false`, which reports the opposite: expression-bodied methods.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_expression_bodied_methods = true
```

**Breaks the rule**

```csharp
public class Basket
{
    private readonly List<decimal> _prices = [];

    public decimal Total()
    {
        return _prices.Sum();
    }
}
```

**Fixed**

```csharp
public class Basket
{
    private readonly List<decimal> _prices = [];

    public decimal Total() => _prices.Sum();
}
```

## IDE0023: Use expression body for conversion operator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0023)

Reports conversion operators with a block body when the option asks for expression bodies; the default `false` reports the opposite. The option is shared with IDE0024.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_expression_bodied_operators = true
```

**Breaks the rule**

```csharp
public readonly record struct Celsius(double Degrees)
{
    public static explicit operator double(Celsius value)
    {
        return value.Degrees;
    }
}
```

**Fixed**

```csharp
public readonly record struct Celsius(double Degrees)
{
    public static explicit operator double(Celsius value) => value.Degrees;
}
```

## IDE0024: Use expression body for operator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0024)

Reports operators with a block body when the option asks for expression bodies; the default `false` reports the opposite. The option is shared with IDE0023, which covers conversion operators.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_expression_bodied_operators = true
```

**Breaks the rule**

```csharp
public readonly record struct Money(decimal Amount)
{
    public static Money operator +(Money left, Money right)
    {
        return new Money(left.Amount + right.Amount);
    }
}
```

**Fixed**

```csharp
public readonly record struct Money(decimal Amount)
{
    public static Money operator +(Money left, Money right) => new Money(left.Amount + right.Amount);
}
```

## IDE0025: Use expression body for property

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0025)

Reports read-only properties whose getter is a block that only returns a value. Setting the option to `false` reports expression-bodied properties instead.

**Breaks the rule**

```csharp
public class Basket
{
    private readonly List<string> _items = [];

    public int Count
    {
        get { return _items.Count; }
    }
}
```

**Fixed**

```csharp
public class Basket
{
    private readonly List<string> _items = [];

    public int Count => _items.Count;
}
```

## IDE0026: Use expression body for indexer

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0026)

Reports read-only indexers whose getter is a block that only returns a value. Setting the option to `false` reports expression-bodied indexers instead.

**Breaks the rule**

```csharp
public class Basket
{
    private readonly List<string> _items = [];

    public string this[int index]
    {
        get { return _items[index]; }
    }
}
```

**Fixed**

```csharp
public class Basket
{
    private readonly List<string> _items = [];

    public string this[int index] => _items[index];
}
```

## IDE0027: Use expression body for accessor

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0027)

Reports single-statement `get` and `set` accessors written as blocks. It covers accessors one by one, where IDE0025 covers a read-only property as a whole.

**Breaks the rule**

```csharp
public class Thermostat
{
    private int _target;

    public int Target
    {
        get { return _target; }
        set { _target = Math.Clamp(value, 5, 30); }
    }
}
```

**Fixed**

```csharp
public class Thermostat
{
    private int _target;

    public int Target
    {
        get => _target;
        set => _target = Math.Clamp(value, 5, 30);
    }
}
```

## IDE0028: Simplify collection initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0028)

Reports a collection that is created and then filled with `Add` calls, or one whose `new` initializer could be a collection expression. `dotnet_style_prefer_collection_expression = false` keeps the fix to a classic initializer.

**Breaks the rule**

```csharp
List<string> carriers = new List<string>();
carriers.Add("DHL");
carriers.Add("UPS");

Console.WriteLine(carriers.Count);
```

**Fixed**

```csharp
List<string> carriers = ["DHL", "UPS"];

Console.WriteLine(carriers.Count);
```

## IDE0029: Use coalesce expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0029)

Reports a conditional that returns a reference when it is not null and a fallback otherwise, which is what `??` does. IDE0030 covers nullable value types and IDE0270 the `if` form; all three follow `dotnet_style_coalesce_expression`.

**Breaks the rule**

```csharp
string? nickname = Console.ReadLine();
string name = nickname != null ? nickname : "guest";

Console.WriteLine(name);
```

**Fixed**

```csharp
string? nickname = Console.ReadLine();
string name = nickname ?? "guest";

Console.WriteLine(name);
```

## IDE0030: Use coalesce expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0030)

Reports a conditional on `HasValue` that returns the value or a fallback, which is what `??` does. It is the nullable value type counterpart of IDE0029 and follows the same `dotnet_style_coalesce_expression` option.

**Breaks the rule**

```csharp
int? requested = args.Length > 0 ? args.Length : null;
int pageSize = requested.HasValue ? requested.Value : 20;

Console.WriteLine(pageSize);
```

**Fixed**

```csharp
int? requested = args.Length > 0 ? args.Length : null;
int pageSize = requested ?? 20;

Console.WriteLine(pageSize);
```

## IDE0031: Use null propagation

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0031)

Reports a conditional or `if` that only checks for null before accessing a member. `?.` evaluates the receiver once and says the same thing.

**Breaks the rule**

```csharp
string? note = Console.ReadLine();
int? length = note == null ? null : note.Length;

Console.WriteLine(length);
```

**Fixed**

```csharp
string? note = Console.ReadLine();
int? length = note?.Length;

Console.WriteLine(length);
```

## IDE0032: Use auto property

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0032)

Reports a property that only wraps a private field. An auto property removes the field, and can use the `field` keyword when one accessor has logic.

**Breaks the rule**

```csharp
public class Customer
{
    private string _name = "";

    public string Name
    {
        get => _name;
        set => _name = value;
    }
}
```

**Fixed**

```csharp
public class Customer
{
    public string Name { get; set; } = "";
}
```

## IDE0033: Use explicitly provided tuple name

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0033)

Reports tuple elements read as `Item1` or `Item2` when the tuple gives them names. The name tells the reader what the value is.

**Breaks the rule**

```csharp
(string Name, int Quantity) line = ("Apples", 4);

Console.WriteLine(line.Item1);
```

**Fixed**

```csharp
(string Name, int Quantity) line = ("Apples", 4);

Console.WriteLine(line.Name);
```

## IDE0034: Simplify 'default' expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0034)

Reports `default(T)` where the compiler can already infer `T`. The plain `default` literal avoids repeating the type.

**Breaks the rule**

```csharp
public class OrderStore
{
    public Task SaveAsync(string order, CancellationToken cancellationToken = default(CancellationToken)) =>
        File.WriteAllTextAsync("order.txt", order, cancellationToken);
}
```

**Fixed**

```csharp
public class OrderStore
{
    public Task SaveAsync(string order, CancellationToken cancellationToken = default) =>
        File.WriteAllTextAsync("order.txt", order, cancellationToken);
}
```

## IDE0035: Unreachable code detected

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- **Reported by a build:** no, only by an IDE
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0035)

Reports code that can never run, such as statements after a `throw` or `return`. It only surfaces in the IDE and never in a build, where the compiler's own CS0162 warning covers the same code.

**Breaks the rule**

```csharp
public static class Pricing
{
    public static decimal Discount(decimal total)
    {
        return total * 0.9m;
        Console.WriteLine("Discount applied");
    }
}
```

**Fixed**

```csharp
public static class Pricing
{
    public static decimal Discount(decimal total)
    {
        return total * 0.9m;
    }
}
```

## IDE0036: Order modifiers

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0036)

Reports modifiers that are not in the order set by `csharp_preferred_modifier_order`. The default order starts with accessibility, then `static`, and ends with `async`.

**Breaks the rule**

```csharp
public class OrderStore
{
    async public Task SaveAsync(string order) => await File.WriteAllTextAsync("order.txt", order);
}
```

**Fixed**

```csharp
public class OrderStore
{
    public async Task SaveAsync(string order) => await File.WriteAllTextAsync("order.txt", order);
}
```

## IDE0037: Use inferred member name

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0037)

Reports a tuple or anonymous type member whose explicit name repeats the name the compiler would infer. Separate options cover tuples and anonymous types.

**Breaks the rule**

```csharp
string name = "Apples";
int quantity = 4;
var line = (name: name, quantity: quantity);

Console.WriteLine(line.name);
```

**Fixed**

```csharp
string name = "Apples";
int quantity = 4;
var line = (name, quantity);

Console.WriteLine(line.name);
```

## IDE0039: Use local function

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0039)

Reports a lambda stored in a local variable only so it can be called. A local function needs no delegate for direct calls and can be recursive or generic.

**Breaks the rule**

```csharp
Func<decimal, decimal> addTax = price => price * 1.2m;

Console.WriteLine(addTax(10m));
```

**Fixed**

```csharp
static decimal addTax(decimal price) => price * 1.2m;

Console.WriteLine(addTax(10m));
```

## IDE0040: Add accessibility modifiers

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0040)

Reports types and members that rely on the default accessibility. `dotnet_style_require_accessibility_modifiers` can also ask for the opposite with `omit_if_default`.

**Breaks the rule**

```csharp
class Basket
{
    int _count;

    public void Add() => _count++;
}
```

**Fixed**

```csharp
internal class Basket
{
    private int _count;

    public void Add() => _count++;
}
```

## IDE0041: Use 'is null' check

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0041)

Reports null checks made with `ReferenceEquals` or a cast to `object`. `is null` ignores overloaded operators just the same and is easier to read.

**Breaks the rule**

```csharp
string? note = Console.ReadLine();

if (ReferenceEquals(note, null))
{
    Console.WriteLine("No note");
}
```

**Fixed**

```csharp
string? note = Console.ReadLine();

if (note is null)
{
    Console.WriteLine("No note");
}
```

## IDE0042: Deconstruct variable declaration

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0042)

Reports a tuple kept in one variable when only its elements are used. Deconstructing gives each element its own local.

**Breaks the rule**

```csharp
var range = FindRange([3, 9, 5]);
Console.WriteLine($"{range.min} to {range.max}");

static (int min, int max) FindRange(int[] values) => (values.Min(), values.Max());
```

**Fixed**

```csharp
var (min, max) = FindRange([3, 9, 5]);
Console.WriteLine($"{min} to {max}");

static (int min, int max) FindRange(int[] values) => (values.Min(), values.Max());
```

## IDE0043: Invalid format string

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`

Reports a composite format string whose placeholder has no matching argument, which throws `FormatException` at run time. CA2241 checks the same thing.

**Breaks the rule**

```csharp
string line = string.Format("{0} x {1}", "Apples");

Console.WriteLine(line);
```

**Fixed**

```csharp
string line = string.Format("{0} x {1}", "Apples", 4);

Console.WriteLine(line);
```

## IDE0044: Add readonly modifier

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0044)

Reports private fields that are only assigned in their declaration or a constructor. `readonly` makes the compiler keep it that way.

**Breaks the rule**

```csharp
public class Customer
{
    private string _name;

    public Customer(string name) => _name = name;

    public override string ToString() => _name;
}
```

**Fixed**

```csharp
public class Customer
{
    private readonly string _name;

    public Customer(string name) => _name = name;

    public override string ToString() => _name;
}
```

## IDE0045: Convert to conditional expression

⛔ **Cannot be enabled** alongside [APB0006](APB.md#apb0006-do-not-nest-conditional-expressions)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- **Mutually exclusive with:** [APB0006: Do not nest conditional expressions](APB.md#apb0006-do-not-nest-conditional-expressions), because one forbids the nested conditional expression the other asks for when a branch already holds one
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0045)

Reports an `if`/`else` whose branches only assign the same variable. It is a taste call, since long conditions can read worse as a conditional expression.

**Breaks the rule**

```csharp
string label;
if (args.Length > 0)
{
    label = "custom";
}
else
{
    label = "standard";
}

Console.WriteLine(label);
```

**Fixed**

```csharp
string label = args.Length > 0 ? "custom" : "standard";

Console.WriteLine(label);
```

## IDE0046: Convert to conditional expression

⛔ **Cannot be enabled** alongside [APB0006](APB.md#apb0006-do-not-nest-conditional-expressions)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- **Mutually exclusive with:** [APB0006: Do not nest conditional expressions](APB.md#apb0006-do-not-nest-conditional-expressions), because one forbids the nested conditional expression the other asks for when a branch already holds one
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0046)

Reports an `if` whose branches only return a value. It also reports guard clauses followed by a final `return`, so it can be noisy.

**Breaks the rule**

```csharp
public static class Shipping
{
    public static decimal CostFor(decimal total)
    {
        if (total >= 50m)
        {
            return 0m;
        }

        return 4.99m;
    }
}
```

**Fixed**

```csharp
public static class Shipping
{
    public static decimal CostFor(decimal total)
    {
        return total >= 50m ? 0m : 4.99m;
    }
}
```

## IDE0047: Remove unnecessary parentheses

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0047)

Reports parentheses that do not affect evaluation and that the `dotnet_style_parentheses_in_*` options do not ask for. Its opposite is IDE0048: `never_if_unnecessary` widens this rule, `always_for_clarity` favours IDE0048.

**Breaks the rule**

```csharp
int price = 5;
int quantity = 3;
int total = (price * quantity);

Console.WriteLine(total);
```

**Fixed**

```csharp
int price = 5;
int quantity = 3;
int total = price * quantity;

Console.WriteLine(total);
```

## IDE0048: Add parentheses for clarity

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0048)

Reports mixed operators whose precedence is left implicit. It is on for arithmetic, relational and other binary operators by default (`always_for_clarity`); `never_if_unnecessary` hands the same code to IDE0047.

**Breaks the rule**

```csharp
int price = 5;
int quantity = 3;
int total = 4 + price * quantity;

Console.WriteLine(total);
```

**Fixed**

```csharp
int price = 5;
int quantity = 3;
int total = 4 + (price * quantity);

Console.WriteLine(total);
```

## IDE0049: Use language keywords instead of framework type names for type references

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- **Reported by a build:** no, only by an IDE
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0049)

C# keywords such as `int` and `string` are preferred to the framework names `Int32` and `String`. Setting the options to `false` asks for the framework names instead.

With this in `.editorconfig`:

```ini
[*.cs]
dotnet_style_predefined_type_for_locals_parameters_members = true
dotnet_style_predefined_type_for_member_access = true
```

**Breaks the rule**

```csharp
public class Parser
{
    public Int32 Parse(String text) => Int32.Parse(text);
}
```

**Fixed**

```csharp
public class Parser
{
    public int Parse(string text) => int.Parse(text);
}
```

## IDE0051: Remove unused private members

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0051)

Reports private members that nothing reads, writes or calls. Members reached only through reflection are reported too.

**Breaks the rule**

```csharp
public class Basket
{
    private readonly List<decimal> _prices = [];

    public decimal Total() => _prices.Sum();

    private int CountItems() => _prices.Count;
}
```

**Fixed**

```csharp
public class Basket
{
    private readonly List<decimal> _prices = [];

    public decimal Total() => _prices.Sum();
}
```

## IDE0052: Remove unread private members

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0052)

Reports private fields and properties that are written but never read. The value is either dead or was meant to be used.

**Breaks the rule**

```csharp
public class Basket
{
    private readonly List<string> _items = [];
    private string? _lastAdded;

    public void Add(string item)
    {
        _items.Add(item);
        _lastAdded = item;
    }
}
```

**Fixed**

```csharp
public class Basket
{
    private readonly List<string> _items = [];

    public void Add(string item)
    {
        _items.Add(item);
    }
}
```

## IDE0053: Use expression body for lambda expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0053)

Reports a lambda whose block body holds a single statement; `false` reports expression-bodied lambdas instead. Unlike its siblings, a build ignores `dotnet_diagnostic.IDE0053.severity` on its own and reports only when the option carries a severity suffix, as here.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_expression_bodied_lambdas = true:warning
```

**Breaks the rule**

```csharp
int[] prices = [5, 12, 30];
var cheap = prices.Where(price => { return price < 20; });

Console.WriteLine(cheap.Count());
```

**Fixed**

```csharp
int[] prices = [5, 12, 30];
var cheap = prices.Where(price => price < 20);

Console.WriteLine(cheap.Count());
```

## IDE0054: Use compound assignment

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0054)

Reports an assignment that repeats its target as the left operand. A compound operator names the variable once; IDE0074 covers null checks that can become `??=`.

**Breaks the rule**

```csharp
int total = 10;
total = total + args.Length;

Console.WriteLine(total);
```

**Fixed**

```csharp
int total = 10;
total += args.Length;

Console.WriteLine(total);
```

## IDE0055: Fix formatting

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0055)

Reports whitespace, indentation and line breaks that differ from the `csharp_new_line_*`, `csharp_indent_*`, `csharp_space_*` and similar options. It is one rule for all formatting, so it cannot be enforced piecemeal.

**Breaks the rule**

```csharp
public class Basket
{
    private int _count;

    public void Add(int quantity) {
      _count+=quantity;
    }
}
```

**Fixed**

```csharp
public class Basket
{
    private int _count;

    public void Add(int quantity)
    {
        _count += quantity;
    }
}
```

## IDE0056: Use index operator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0056)

Reports indexing from the end by subtracting from the length. The `^` operator says it directly.

**Breaks the rule**

```csharp
string[] steps = ["pick", "pack", "ship"];

Console.WriteLine(steps[steps.Length - 1]);
```

**Fixed**

```csharp
string[] steps = ["pick", "pack", "ship"];

Console.WriteLine(steps[^1]);
```

## IDE0057: Use range operator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0057)

Reports `Substring` and `Slice` calls that a range can replace. On a string both forms allocate the same new string, so this is about readability.

**Breaks the rule**

```csharp
string reference = "INV-0042";
string number = reference.Substring(4);

Console.WriteLine(number);
```

**Fixed**

```csharp
string reference = "INV-0042";
string number = reference[4..];

Console.WriteLine(number);
```

## IDE0058: Expression value is never used

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0058)

Reports a call whose return value is silently dropped, and the fix assigns it to a discard. Fluent APIs such as `StringBuilder.Append` make it very noisy.

**Breaks the rule**

```csharp
public class Parcel
{
    private readonly HashSet<string> _tags = [];

    public void MarkFragile()
    {
        _tags.Add("fragile");
    }
}
```

**Fixed**

```csharp
public class Parcel
{
    private readonly HashSet<string> _tags = [];

    public void MarkFragile()
    {
        _ = _tags.Add("fragile");
    }
}
```

## IDE0059: Unnecessary assignment of a value

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0059)

Reports a value assigned to a local that is overwritten or never read. It often marks a leftover initializer or a result someone forgot to use.

**Breaks the rule**

```csharp
int shipping = 0;
shipping = args.Length > 0 ? 5 : 10;

Console.WriteLine(shipping);
```

**Fixed**

```csharp
int shipping = args.Length > 0 ? 5 : 10;

Console.WriteLine(shipping);
```

## IDE0060: Remove unused parameter

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0060)

Reports parameters a method never uses. `dotnet_code_quality_unused_parameters = non_public` leaves public signatures alone, where removing a parameter breaks callers.

**Breaks the rule**

```csharp
public static class Pricing
{
    public static decimal WithTax(decimal price, string currency) => price * 1.2m;
}
```

**Fixed**

```csharp
public static class Pricing
{
    public static decimal WithTax(decimal price) => price * 1.2m;
}
```

## IDE0061: Use expression body for local function

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0061)

Reports single-statement local functions with a block body when the option asks for expression bodies. The default option value is `false`, which reports the opposite: expression-bodied local functions.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_expression_bodied_local_functions = true
```

**Breaks the rule**

```csharp
Console.WriteLine(WithTax(10m));

static decimal WithTax(decimal price)
{
    return price * 1.2m;
}
```

**Fixed**

```csharp
Console.WriteLine(WithTax(10m));

static decimal WithTax(decimal price) => price * 1.2m;
```

## IDE0062: Make local function 'static'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0062)

Reports local functions that capture nothing from the enclosing method but are not `static`. Marking them `static` makes any later capture a compile error.

**Breaks the rule**

```csharp
Console.WriteLine(WithTax(10m));

decimal WithTax(decimal price) => price * 1.2m;
```

**Fixed**

```csharp
Console.WriteLine(WithTax(10m));

static decimal WithTax(decimal price) => price * 1.2m;
```

## IDE0063: Use simple 'using' statement

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0063)

Reports a `using` block that runs to the end of its scope. A `using` declaration disposes at the same point without the extra nesting.

**Breaks the rule**

```csharp
public static class OrderFile
{
    public static string? ReadFirstLine(string path)
    {
        using (var reader = new StreamReader(path))
        {
            return reader.ReadLine();
        }
    }
}
```

**Fixed**

```csharp
public static class OrderFile
{
    public static string? ReadFirstLine(string path)
    {
        using var reader = new StreamReader(path);
        return reader.ReadLine();
    }
}
```

## IDE0064: Make readonly fields writable

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0064)

Reports a struct with `readonly` fields that also assigns `this` outside a constructor. That assignment replaces the supposedly read-only values, so the fix drops `readonly` rather than hide it.

**Breaks the rule**

```csharp
public struct Cursor
{
    public readonly int Position;

    public Cursor(int position) => Position = position;

    public void Reset() => this = new Cursor(0);
}
```

**Fixed**

```csharp
public struct Cursor
{
    public int Position;

    public Cursor(int position) => Position = position;

    public void Reset() => this = new Cursor(0);
}
```

## IDE0065: Misplaced using directive

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0065)

Reports using directives on the wrong side of the namespace declaration. `csharp_using_directive_placement` decides: `outside_namespace` is the default, while SA1200 asks for them inside unless configured.

**Breaks the rule**

```csharp
namespace Shop.Orders
{
    using System.Text;

    public static class Receipt
    {
        public static StringBuilder Start() => new("Receipt");
    }
}
```

**Fixed**

```csharp
using System.Text;

namespace Shop.Orders
{
    public static class Receipt
    {
        public static StringBuilder Start() => new("Receipt");
    }
}
```

## IDE0066: Convert switch statement to expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0066)

Reports a `switch` statement whose cases all return or assign one value. A switch expression drops the repetition, and the compiler warns when it does not cover every input.

**Breaks the rule**

```csharp
public static class Shipping
{
    public static decimal CostFor(string zone)
    {
        switch (zone)
        {
            case "local":
                return 2.99m;
            case "national":
                return 4.99m;
            default:
                return 14.99m;
        }
    }
}
```

**Fixed**

```csharp
public static class Shipping
{
    public static decimal CostFor(string zone)
    {
        return zone switch
        {
            "local" => 2.99m,
            "national" => 4.99m,
            _ => 14.99m,
        };
    }
}
```

## IDE0070: Use 'System.HashCode'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0070)

Reports hand-written hash code arithmetic in `GetHashCode`. `HashCode.Combine` mixes the values for you and is hard to get wrong.

**Breaks the rule**

```csharp
public class Address
{
    public string City { get; init; } = "";
    public string Street { get; init; } = "";

    public override bool Equals(object? obj) =>
        obj is Address other && City == other.City && Street == other.Street;

    public override int GetHashCode()
    {
        var hash = 17;
        hash = hash * 23 + City.GetHashCode();
        hash = hash * 23 + Street.GetHashCode();
        return hash;
    }
}
```

**Fixed**

```csharp
public class Address
{
    public string City { get; init; } = "";
    public string Street { get; init; } = "";

    public override bool Equals(object? obj) =>
        obj is Address other && City == other.City && Street == other.Street;

    public override int GetHashCode()
    {
        return HashCode.Combine(City, Street);
    }
}
```

## IDE0071: Simplify interpolation

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0071)

Reports `ToString` or padding calls inside an interpolation that a format or alignment specifier can express. The specifier lets the interpolation handler format the value without an intermediate string.

**Breaks the rule**

```csharp
decimal total = 12.5m;

Console.WriteLine($"Total: {total.ToString("F2")}");
```

**Fixed**

```csharp
decimal total = 12.5m;

Console.WriteLine($"Total: {total:F2}");
```

## IDE0072: Add missing cases

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0072)

Reports a `switch` expression over an enum that does not list every member, even when it has a `_` arm. It is the expression counterpart of IDE0010 and is just as strict about deliberate catch-alls.

**Breaks the rule**

```csharp
public enum OrderStatus { Pending, Shipped, Cancelled }

public static class OrderText
{
    public static string For(OrderStatus status) => status switch
    {
        OrderStatus.Pending => "Waiting",
        OrderStatus.Shipped => "On its way",
        _ => throw new ArgumentOutOfRangeException(nameof(status)),
    };
}
```

**Fixed**

```csharp
public enum OrderStatus { Pending, Shipped, Cancelled }

public static class OrderText
{
    public static string For(OrderStatus status) => status switch
    {
        OrderStatus.Pending => "Waiting",
        OrderStatus.Shipped => "On its way",
        OrderStatus.Cancelled => "Cancelled",
        _ => throw new ArgumentOutOfRangeException(nameof(status)),
    };
}
```

## IDE0073: The file header does not match the required text

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0073)

Reports files that do not start with the comment set in `file_header_template`. It does nothing until that option is set; SA1633 and its siblings are the StyleCop equivalent.

With this in `.editorconfig`:

```ini
[*.cs]
file_header_template = Copyright (c) Example Shop. All rights reserved.
```

**Breaks the rule**

```csharp
namespace Shop.Orders;

public record Order(int Number);
```

**Fixed**

```csharp
// Copyright (c) Example Shop. All rights reserved.

namespace Shop.Orders;

public record Order(int Number);
```

## IDE0074: Use compound assignment

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0074)

Reports a null check whose only job is to assign a fallback to the same variable. `??=` names it once; IDE0054 covers the other compound assignments and shares `dotnet_style_prefer_compound_assignment`.

**Breaks the rule**

```csharp
string? name = Console.ReadLine();
if (name is null)
{
    name = "guest";
}

Console.WriteLine(name);
```

**Fixed**

```csharp
string? name = Console.ReadLine();
name ??= "guest";

Console.WriteLine(name);
```

## IDE0075: Simplify conditional expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0075)

Reports a conditional expression with a `true` or `false` literal as a branch. The condition is already the answer.

**Breaks the rule**

```csharp
int total = args.Length * 10;
bool freeShipping = total >= 50 ? true : false;

Console.WriteLine(freeShipping);
```

**Fixed**

```csharp
int total = args.Length * 10;
bool freeShipping = total >= 50;

Console.WriteLine(freeShipping);
```

## IDE0076: Invalid global 'SuppressMessageAttribute'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0076)

Reports an assembly-level `SuppressMessage` whose scope is invalid or whose target no longer exists. Such a suppression does nothing and is usually left over from a rename.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

[assembly: SuppressMessage("Usage", "CA1801", Scope = "member", Target = "~M:Shop.Basket.Clear")]

namespace Shop
{
    public class Basket
    {
        public void Empty() => Console.WriteLine("Emptied");
    }
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

[assembly: SuppressMessage("Usage", "CA1801", Scope = "member", Target = "~M:Shop.Basket.Empty")]

namespace Shop
{
    public class Basket
    {
        public void Empty() => Console.WriteLine("Emptied");
    }
}
```

## IDE0077: Avoid legacy format target in 'SuppressMessageAttribute'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0077)

Reports an assembly-level `SuppressMessage` whose target uses the old FxCop format. The docs say that format is slow to resolve and recommend documentation IDs.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

[assembly: SuppressMessage("Design", "CA1051", Scope = "member", Target = "Shop.Basket.#Count")]

namespace Shop
{
    public class Basket
    {
        public int Count;
    }
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

[assembly: SuppressMessage("Design", "CA1051", Scope = "member", Target = "~F:Shop.Basket.Count")]

namespace Shop
{
    public class Basket
    {
        public int Count;
    }
}
```

## IDE0078: Use pattern matching

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0078)

Reports repeated comparisons of one value that `and`, `or` and `not` patterns can combine. It is only a readability change, and some prefer the plain comparison for simple ranges.

**Breaks the rule**

```csharp
int quantity = args.Length;

if (quantity > 0 && quantity < 100)
{
    Console.WriteLine("In stock range");
}
```

**Fixed**

```csharp
int quantity = args.Length;

if (quantity is > 0 and < 100)
{
    Console.WriteLine("In stock range");
}
```

## IDE0079: Remove unnecessary suppression

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- **Reported by a build:** no, only by an IDE
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0079)

Reports a `#pragma warning disable` or `SuppressMessage` that no longer suppresses anything. The docs say it only surfaces in the IDE, so raising it to a warning does not affect a build.

**Note:** Example not verified against the analyzer: the rule only runs inside the IDE, not in a build.

**Breaks the rule**

```csharp
public class Basket
{
    private int _count;

    public void Add() => _count++;

#pragma warning disable IDE0051
    public int Count => _count;
#pragma warning restore IDE0051
}
```

**Fixed**

```csharp
public class Basket
{
    private int _count;

    public void Add() => _count++;

    public int Count => _count;
}
```

## IDE0080: Remove unnecessary suppression operator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0080)

Reports a null-forgiving `!` in front of `is`, where it has no effect. `item !is string` reads like a negation but tests the opposite.

**Breaks the rule**

```csharp
object? item = Console.ReadLine();

if (item !is string)
{
    Console.WriteLine("Got text");
}
```

**Fixed**

```csharp
object? item = Console.ReadLine();

if (item is string)
{
    Console.WriteLine("Got text");
}
```

## IDE0082: 'typeof' can be converted to 'nameof'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0082)

Reports `typeof(T).Name` where `nameof(T)` gives the same text. `nameof` is a compile-time constant and needs no reflection.

**Breaks the rule**

```csharp
Console.WriteLine(typeof(Invoice).Name);

public record Invoice(int Number);
```

**Fixed**

```csharp
Console.WriteLine(nameof(Invoice));

public record Invoice(int Number);
```

## IDE0083: Use pattern matching

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0083)

Reports `!(x is T)`, which `x is not T` says without the extra parentheses.

**Breaks the rule**

```csharp
object? item = Console.ReadLine();

if (!(item is string))
{
    Console.WriteLine("No input");
}
```

**Fixed**

```csharp
object? item = Console.ReadLine();

if (item is not string)
{
    Console.WriteLine("No input");
}
```

## IDE0090: Use 'new(...)'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0090)

Reports `new T(...)` where the declaration already names the type. It only applies to explicitly typed declarations, so code that uses `var` rarely triggers it.

**Breaks the rule**

```csharp
public class Basket
{
    private readonly Dictionary<string, int> _quantities = new Dictionary<string, int>(16);

    public void Add(string item) => _quantities[item] = 1;
}
```

**Fixed**

```csharp
public class Basket
{
    private readonly Dictionary<string, int> _quantities = new(16);

    public void Add(string item) => _quantities[item] = 1;
}
```

## IDE0100: Remove redundant equality

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0100)

Reports comparing a `bool` with `true` or `false`. The value is already the condition.

**Breaks the rule**

```csharp
bool isPaid = args.Length > 0;

if (isPaid == true)
{
    Console.WriteLine("Ready to ship");
}
```

**Fixed**

```csharp
bool isPaid = args.Length > 0;

if (isPaid)
{
    Console.WriteLine("Ready to ship");
}
```

## IDE0110: Remove unnecessary discard

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0110)

Reports a discard in a type pattern that has no effect. `case string:` matches exactly what `case string _:` does.

**Breaks the rule**

```csharp
object? item = Console.ReadLine();

switch (item)
{
    case string _:
        Console.WriteLine("Got text");
        break;
}
```

**Fixed**

```csharp
object? item = Console.ReadLine();

switch (item)
{
    case string:
        Console.WriteLine("Got text");
        break;
}
```

## IDE0120: Simplify LINQ expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0120)

Reports `Where(...)` followed by an operator such as `Count`, `Any` or `First` that takes the condition itself. One call replaces two.

**Breaks the rule**

```csharp
int[] prices = [5, 12, 30];

Console.WriteLine(prices.Where(price => price < 20).Count());
```

**Fixed**

```csharp
int[] prices = [5, 12, 30];

Console.WriteLine(prices.Count(price => price < 20));
```

## IDE0121: Simplify LINQ expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0121)

Reports a type check in `Where` followed by a cast of the whole sequence. `OfType` does both in one call.

**Breaks the rule**

```csharp
object[] items = ["Apples", 4, "Pears"];
IEnumerable<string> names = items.Where(item => item is string).Cast<string>();

Console.WriteLine(names.Count());
```

**Fixed**

```csharp
object[] items = ["Apples", 4, "Pears"];
IEnumerable<string> names = items.OfType<string>();

Console.WriteLine(names.Count());
```

## IDE0130: Namespace does not match folder structure

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0130)

Reports a namespace that differs from the root namespace plus the folder path. A file's location then predicts its namespace, but moving a file means renaming the namespace too.

**Breaks the rule**

```csharp
namespace Example.Billing;

public record Receipt(int Number);
```

**Fixed**

```csharp
namespace Example.Orders;

public record Receipt(int Number);
```

## IDE0150: Prefer 'null' check over type check

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0150)

Reports `x is SomeType` where the value already has that type, so the test only checks for null. `is not null` says what is being tested.

**Breaks the rule**

```csharp
string? note = Console.ReadLine();

if (note is string)
{
    Console.WriteLine("Note added");
}
```

**Fixed**

```csharp
string? note = Console.ReadLine();

if (note is not null)
{
    Console.WriteLine("Note added");
}
```

## IDE0160: Convert to block scoped namespace

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0160)

Reports file-scoped namespaces when block-scoped ones are preferred. `csharp_style_namespace_declarations` decides: `block_scoped` (the default) gives this rule and `file_scoped` gives its opposite, IDE0161.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_namespace_declarations = block_scoped
```

**Breaks the rule**

```csharp
namespace Shop.Orders;

public record Order(int Number);
```

**Fixed**

```csharp
namespace Shop.Orders
{
    public record Order(int Number);
}
```

## IDE0161: Convert to file-scoped namespace

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0161)

Reports block-scoped namespaces when file-scoped ones are preferred, which saves a level of indentation. `csharp_style_namespace_declarations` decides: `file_scoped` gives this rule and `block_scoped` (the default) gives its opposite, IDE0160.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_namespace_declarations = file_scoped
```

**Breaks the rule**

```csharp
namespace Shop.Orders
{
    public record Order(int Number);
}
```

**Fixed**

```csharp
namespace Shop.Orders;

public record Order(int Number);
```

## IDE0170: Property pattern can be simplified

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0170)

Reports a property pattern nested only to reach a member of a member. The dotted form is shorter and still handles null along the way.

**Breaks the rule**

```csharp
var order = new Order(new Address("Leeds"));

if (order is { ShipTo: { City: "Leeds" } })
{
    Console.WriteLine("Local delivery");
}

public record Order(Address? ShipTo);
public record Address(string City);
```

**Fixed**

```csharp
var order = new Order(new Address("Leeds"));

if (order is { ShipTo.City: "Leeds" })
{
    Console.WriteLine("Local delivery");
}

public record Order(Address? ShipTo);
public record Address(string City);
```

## IDE0180: Use tuple to swap values

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0180)

Reports a swap that goes through a temporary variable. A tuple assignment swaps in one statement.

**Breaks the rule**

```csharp
int low = 9;
int high = 3;

int temp = low;
low = high;
high = temp;

Console.WriteLine($"{low} to {high}");
```

**Fixed**

```csharp
int low = 9;
int high = 3;

(high, low) = (low, high);

Console.WriteLine($"{low} to {high}");
```

## IDE0200: Remove unnecessary lambda expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0200)

Reports a lambda that only passes its parameters on to a method. The method group says the same with less.

**Breaks the rule**

```csharp
string[] inputs = ["4", "12"];
var quantities = inputs.Select(input => int.Parse(input));

Console.WriteLine(quantities.Sum());
```

**Fixed**

```csharp
string[] inputs = ["4", "12"];
var quantities = inputs.Select(int.Parse);

Console.WriteLine(quantities.Sum());
```

## IDE0210: Convert to top-level statements

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0210)

Reports a `Program` class that holds only a `Main` method. `csharp_style_prefer_top_level_statements` decides: `true` (the default) gives this rule and `false` gives its opposite, IDE0211.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_prefer_top_level_statements = true
```

**Breaks the rule**

```csharp
internal class Program
{
    private static void Main(string[] args)
    {
        Console.WriteLine($"Importing {args.Length} orders");
    }
}
```

**Fixed**

```csharp
Console.WriteLine($"Importing {args.Length} orders");
```

## IDE0211: Convert to 'Program.Main' style program

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0211)

Reports top-level statements when an explicit entry point is preferred. `csharp_style_prefer_top_level_statements` decides: `false` gives this rule and `true` (the default) gives its opposite, IDE0210.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_prefer_top_level_statements = false
```

**Breaks the rule**

```csharp
Console.WriteLine($"Importing {args.Length} orders");
```

**Fixed**

```csharp
internal class Program
{
    private static void Main(string[] args)
    {
        Console.WriteLine($"Importing {args.Length} orders");
    }
}
```

## IDE0220: Add explicit cast

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0220)

Reports a `foreach` whose variable type makes the compiler cast every element, which can throw at run time. By default it only looks at strongly typed collections; `always` includes untyped ones such as `ArrayList`.

**Breaks the rule**

```csharp
List<object> lines = ["Apples", "Pears"];

foreach (string line in lines)
{
    Console.WriteLine(line);
}
```

**Fixed**

```csharp
List<object> lines = ["Apples", "Pears"];

foreach (string line in lines.Cast<string>())
{
    Console.WriteLine(line);
}
```

## IDE0221: Add explicit cast

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0221)

Reports an explicit cast that makes the compiler insert a second, hidden one. Both can fail at run time, so writing out the intermediate cast shows where.

**Breaks the rule**

```csharp
var label = new Label();
var parcel = (Parcel)label;

Console.WriteLine(parcel);

public class Item { }

public class Parcel : Item { }

public class Label
{
    public static explicit operator Item(Label label) => new Parcel();
}
```

**Fixed**

```csharp
var label = new Label();
var parcel = (Parcel)(Item)label;

Console.WriteLine(parcel);

public class Item { }

public class Parcel : Item { }

public class Label
{
    public static explicit operator Item(Label label) => new Parcel();
}
```

## IDE0230: Use UTF-8 string literal

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0230)

Reports a byte array or span whose values spell valid UTF-8 text. A `u8` literal shows the text itself.

**Breaks the rule**

```csharp
ReadOnlySpan<byte> method = new byte[] { 80, 79, 83, 84 };

Console.WriteLine(method.Length);
```

**Fixed**

```csharp
ReadOnlySpan<byte> method = "POST"u8;

Console.WriteLine(method.Length);
```

## IDE0240: Remove redundant nullable directive

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0240)

Reports a `#nullable` directive that repeats the setting already in force. It clears leftovers after a project turns nullable on as a whole.

**Breaks the rule**

```csharp
#nullable enable

public class Customer
{
    public string? Nickname { get; set; }
}
```

**Fixed**

```csharp
public class Customer
{
    public string? Nickname { get; set; }
}
```

## IDE0241: Remove unnecessary nullable directive

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0241)

Reports a `#nullable` directive that changes the setting for code with no reference types, so it has no effect. IDE0240 covers directives that repeat the current setting.

**Breaks the rule**

```csharp
#nullable disable

public enum OrderStatus
{
    Pending,
    Shipped
}
```

**Fixed**

```csharp
public enum OrderStatus
{
    Pending,
    Shipped
}
```

## IDE0250: Make struct 'readonly'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0250)

Reports a struct that never changes its own state but is not `readonly`. The modifier states the intent and lets the compiler skip defensive copies.

**Breaks the rule**

```csharp
public struct Money
{
    public Money(decimal amount) => Amount = amount;

    public decimal Amount { get; }
}
```

**Fixed**

```csharp
public readonly struct Money
{
    public Money(decimal amount) => Amount = amount;

    public decimal Amount { get; }
}
```

## IDE0251: Make member 'readonly'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0251)

Reports a member of a mutable struct that does not modify it but is not `readonly`. The modifier lets the compiler skip a defensive copy when the member is called through a read-only reference.

**Breaks the rule**

```csharp
public struct Tally
{
    private int _count;

    public void Add() => _count++;

    public string Describe() => $"{_count} items";
}
```

**Fixed**

```csharp
public struct Tally
{
    private int _count;

    public void Add() => _count++;

    public readonly string Describe() => $"{_count} items";
}
```

## IDE0260: Use pattern matching

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0260)

Reports an `as` cast followed by `?.` and a comparison. A property pattern tests the type and the member together.

**Breaks the rule**

```csharp
object? input = Console.ReadLine();

if ((input as string)?.Length == 0)
{
    Console.WriteLine("Empty line");
}
```

**Fixed**

```csharp
object? input = Console.ReadLine();

if (input is string { Length: 0 })
{
    Console.WriteLine("Empty line");
}
```

## IDE0270: Use coalesce expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0270)

Reports a variable that is assigned and then replaced, or thrown over, in an `if` null check. `??` folds both into the declaration; IDE0029 covers the conditional expression form and shares `dotnet_style_coalesce_expression`.

**Breaks the rule**

```csharp
string? line = Console.ReadLine();
if (line == null)
{
    throw new InvalidOperationException("No order number given");
}

Console.WriteLine(line);
```

**Fixed**

```csharp
string? line = Console.ReadLine() ?? throw new InvalidOperationException("No order number given");

Console.WriteLine(line);
```

## IDE0280: Use 'nameof'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0280)

Reports a parameter name written as a string in attributes such as `NotNullIfNotNull` and `CallerArgumentExpression`. `nameof` survives a rename.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class Text
{
    [return: NotNullIfNotNull("value")]
    public static string? Clean(string? value) => value?.Trim();
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class Text
{
    [return: NotNullIfNotNull(nameof(value))]
    public static string? Clean(string? value) => value?.Trim();
}
```

## IDE0290: Use primary constructor

⛔ **Cannot be enabled** alongside [APB0001](APB.md#apb0001-do-not-use-primary-constructors-on-classes-or-structs)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- **Mutually exclusive with:** [APB0001: Do not use primary constructors on classes or structs](APB.md#apb0001-do-not-use-primary-constructors-on-classes-or-structs), because one forbids the primary constructors the other asks for
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0290)

Reports a constructor that only copies its parameters into fields or properties. It contradicts APB0001, which forbids primary constructors on classes and structs, so enforce only one of them.

**Breaks the rule**

```csharp
public class OrderService
{
    private readonly TimeProvider _clock;

    public OrderService(TimeProvider clock)
    {
        _clock = clock;
    }

    public DateTimeOffset Now() => _clock.GetUtcNow();
}
```

**Fixed**

```csharp
public class OrderService(TimeProvider clock)
{
    private readonly TimeProvider _clock = clock;

    public DateTimeOffset Now() => _clock.GetUtcNow();
}
```

## IDE0300: Simplify collection initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0300)

Reports array creation that a collection expression can replace. `dotnet_style_prefer_collection_expression` drives IDE0300 to IDE0306, and `when_types_exactly_match` limits them to conversions that keep the same type.

**Breaks the rule**

```csharp
string[] carriers = new string[] { "DHL", "UPS" };

Console.WriteLine(carriers.Length);
```

**Fixed**

```csharp
string[] carriers = ["DHL", "UPS"];

Console.WriteLine(carriers.Length);
```

## IDE0301: Simplify collection initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0301)

Reports `Array.Empty<T>()` and similar `Empty` members where `[]` works. Where the target is an interface, `[]` may create a different type.

**Breaks the rule**

```csharp
string[] carriers = Array.Empty<string>();

Console.WriteLine(carriers.Length);
```

**Fixed**

```csharp
string[] carriers = [];

Console.WriteLine(carriers.Length);
```

## IDE0302: Simplify collection initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0302)

Reports a `stackalloc` with an initializer that a collection expression can replace. The docs limit it to .NET 8 and later, where the values can stay on the stack.

**Breaks the rule**

```csharp
ReadOnlySpan<int> sizes = stackalloc int[] { 5, 10, 20 };

Console.WriteLine(sizes.Length);
```

**Fixed**

```csharp
ReadOnlySpan<int> sizes = [5, 10, 20];

Console.WriteLine(sizes.Length);
```

## IDE0303: Simplify collection initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0303)

Reports factory calls such as `ImmutableArray.Create(...)` that a collection expression can replace. It mostly concerns the immutable collections.

**Breaks the rule**

```csharp
using System.Collections.Immutable;

ImmutableArray<int> sizes = ImmutableArray.Create(5, 10, 20);

Console.WriteLine(sizes.Length);
```

**Fixed**

```csharp
using System.Collections.Immutable;

ImmutableArray<int> sizes = [5, 10, 20];

Console.WriteLine(sizes.Length);
```

## IDE0304: Simplify collection initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0304)

Reports an immutable collection built through a builder when its contents are known up front. A collection expression builds it in one statement.

**Breaks the rule**

```csharp
using System.Collections.Immutable;

var builder = ImmutableArray.CreateBuilder<string>();
builder.Add("DHL");
builder.AddRange(args);
ImmutableArray<string> carriers = builder.ToImmutable();

Console.WriteLine(carriers.Length);
```

**Fixed**

```csharp
using System.Collections.Immutable;

ImmutableArray<string> carriers = ["DHL", .. args];

Console.WriteLine(carriers.Length);
```

## IDE0305: Simplify collection initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0305)

Reports chains ending in `ToList()` or `ToArray()` that a collection expression can replace. It reports long LINQ queries too, where wrapping the query in `[.. ]` is a matter of taste.

**Breaks the rule**

```csharp
int[] prices = [5, 12, 30];
List<int> cheap = prices.Where(price => price < 20).ToList();

Console.WriteLine(cheap.Count);
```

**Fixed**

```csharp
int[] prices = [5, 12, 30];
List<int> cheap = [.. prices.Where(price => price < 20)];

Console.WriteLine(cheap.Count);
```

## IDE0306: Simplify collection initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0306)

Reports a collection constructed from another sequence, such as `new List<T>(source)`. A spread in a collection expression copies it the same way.

**Breaks the rule**

```csharp
List<string> carriers = new List<string>(args);

Console.WriteLine(carriers.Count);
```

**Fixed**

```csharp
List<string> carriers = [.. args];

Console.WriteLine(carriers.Count);
```

## IDE0320: Make anonymous function static

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- **Reported by a build:** no, only by an IDE
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0320)

Reports lambdas and anonymous methods that capture nothing but are not `static`. Marking them `static` makes an accidental capture a compile error, at the cost of a modifier on most LINQ lambdas. No setting made a real build report it, so raising it to a warning enforces nothing.

**Breaks the rule**

```csharp
public class Catalogue
{
    public IEnumerable<int> Cheap(int[] prices) => prices.Where(price => price < 20);
}
```

**Fixed**

```csharp
public class Catalogue
{
    public IEnumerable<int> Cheap(int[] prices) => prices.Where(static price => price < 20);
}
```

## IDE0330: Use 'System.Threading.Lock'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0330)

Reports a private `object` field used only for locking. `System.Threading.Lock` states the purpose and is made for it, but needs .NET 9 or later.

**Breaks the rule**

```csharp
public class Counter
{
    private readonly object _gate = new object();
    private int _count;

    public void Add()
    {
        lock (_gate)
        {
            _count++;
        }
    }
}
```

**Fixed**

```csharp
public class Counter
{
    private readonly Lock _gate = new Lock();
    private int _count;

    public void Add()
    {
        lock (_gate)
        {
            _count++;
        }
    }
}
```

## IDE0340: Use unbound generic type

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0340)

Reports type arguments inside `nameof`, which never appear in the result. C# 14 allows the unbound form, so no placeholder type is needed.

**Breaks the rule**

```csharp
Console.WriteLine(nameof(Dictionary<string, int>));
```

**Fixed**

```csharp
Console.WriteLine(nameof(Dictionary<,>));
```

## IDE0350: Use implicitly typed lambda

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0350)

Reports lambda parameter types that the compiler can infer. Leaving them out shortens the lambda, though some teams keep them where the types are not obvious.

**Breaks the rule**

```csharp
int[] prices = [5, 12, 30];
var cheap = prices.Where((int price) => price < 20);

Console.WriteLine(cheap.Count());
```

**Fixed**

```csharp
int[] prices = [5, 12, 30];
var cheap = prices.Where(price => price < 20);

Console.WriteLine(cheap.Count());
```

## IDE0360: Simplify property accessor

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0360)

Reports a property accessor that only returns or assigns `field`. A plain `get;` or `set;` does the same.

**Breaks the rule**

```csharp
public class Thermostat
{
    public int Target
    {
        get => field;
        set => field = Math.Clamp(value, 5, 30);
    }
}
```

**Fixed**

```csharp
public class Thermostat
{
    public int Target
    {
        get;
        set => field = Math.Clamp(value, 5, 30);
    }
}
```

## IDE0370: Remove unnecessary suppression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0370)

Reports a null-forgiving `!` on a value the compiler already knows is not null. Removing it lets a real warning show if the value later becomes nullable.

**Breaks the rule**

```csharp
string name = Console.ReadLine() ?? "guest";

Console.WriteLine(name!.Length);
```

**Fixed**

```csharp
string name = Console.ReadLine() ?? "guest";

Console.WriteLine(name.Length);
```

## IDE0380: Remove unnecessary 'unsafe' modifier

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0380)

Reports an `unsafe` modifier on code that contains nothing unsafe. Removing it keeps the keyword as a reliable marker for code that needs a closer look.

**Breaks the rule**

```csharp
public static class Pricing
{
    public static unsafe decimal WithTax(decimal price) => price * 1.2m;
}
```

**Fixed**

```csharp
public static class Pricing
{
    public static decimal WithTax(decimal price) => price * 1.2m;
}
```

## IDE0390: Make method synchronous

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0390)

Reports an `async` method with no `await`, which runs synchronously but still pays for a state machine. The .NET 10.0.405 SDK's compiler did not report the older CS1998 warning for this code; IDE0391 covers overrides and interface implementations.

**Breaks the rule**

```csharp
public class PriceList
{
    public async Task<decimal> FindAsync(string item)
    {
        return item == "Apples" ? 1.5m : 2m;
    }
}
```

**Fixed**

```csharp
public class PriceList
{
    public decimal Find(string item)
    {
        return item == "Apples" ? 1.5m : 2m;
    }
}
```

## IDE0391: Make method synchronous

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0391)

Reports an `async` override or interface implementation with no `await`. The signature has to stay, so only the modifier can go; exceptions are then thrown directly instead of through the returned task.

**Breaks the rule**

```csharp
public interface IPriceList
{
    Task<decimal> FindAsync(string item);
}

public class FixedPriceList : IPriceList
{
    public async Task<decimal> FindAsync(string item)
    {
        return item == "Apples" ? 1.5m : 2m;
    }
}
```

**Fixed**

```csharp
public interface IPriceList
{
    Task<decimal> FindAsync(string item);
}

public class FixedPriceList : IPriceList
{
    public Task<decimal> FindAsync(string item)
    {
        return Task.FromResult(item == "Apples" ? 1.5m : 2m);
    }
}
```

## IDE0410: Use labeled jump statement

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide0410)

Reports a `goto` or flag variable used to leave or continue an outer loop. The labeled `break` and `continue` that replace it are a C# 15 feature, so on .NET 10 the rule needs a preview language version.

**Breaks the rule**

```csharp
int[][] shelves = [[4, 9], [7, 2]];

foreach (int[] shelf in shelves)
{
    foreach (int item in shelf)
    {
        if (item == 7)
        {
            goto found;
        }
    }
}

found:
Console.WriteLine("Search finished");
```

**Fixed**

```csharp
int[][] shelves = [[4, 9], [7, 2]];

found: foreach (int[] shelf in shelves)
{
    foreach (int item in shelf)
    {
        if (item == 7)
        {
            break found;
        }
    }
}

Console.WriteLine("Search finished");
```

## IDE1005: Delegate invocation can be simplified

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide1005)

Reports a null check around a delegate call. `?.Invoke` reads the delegate once, so another thread cannot clear it between the check and the call.

**Breaks the rule**

```csharp
public class Basket
{
    public event EventHandler? Changed;

    public void Clear()
    {
        if (Changed != null)
        {
            Changed(this, EventArgs.Empty);
        }
    }
}
```

**Fixed**

```csharp
public class Basket
{
    public event EventHandler? Changed;

    public void Clear()
    {
        Changed?.Invoke(this, EventArgs.Empty);
    }
}
```

## IDE1006: Naming Styles

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- **Mutually exclusive with:** [SA1306: Field names should begin with lower-case letter](SA.md#sa1306-field-names-should-begin-with-lower-case-letter), because the naming rules this package sets want a private static field in `PascalCase`, not `camelCase`
- **Mutually exclusive with:** [SA1309: Field names should not begin with underscore](SA.md#sa1309-field-names-should-not-begin-with-underscore), because the naming rules this package sets want a private instance field to start with an underscore
- **Mutually exclusive with:** [SX1309S: Static field names should begin with underscore](SA.md#sx1309s-static-field-names-should-begin-with-underscore), because the naming rules this package sets want a private static field in `PascalCase`, without an underscore
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide1006)

Reports names that break the naming rules defined by `dotnet_naming_*` options. The built-in rules only ask for PascalCase types and members and an `I` prefix on interfaces; anything else, such as `_camelCase` fields, has to be configured.

**Breaks the rule**

```csharp
public interface OrderStore
{
    void Save(string order);
}
```

**Fixed**

```csharp
public interface IOrderStore
{
    void Save(string order);
}
```

## IDE2000: Avoid multiple blank lines

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide2000)

Reports two or more blank lines in a row. It is off until the option is `false`, and the option is marked experimental; SA1507 checks the same thing.

With this in `.editorconfig`:

```ini
[*.cs]
dotnet_style_allow_multiple_blank_lines_experimental = false
```

**Breaks the rule**

```csharp
int quantity = args.Length;


Console.WriteLine(quantity);
```

**Fixed**

```csharp
int quantity = args.Length;

Console.WriteLine(quantity);
```

## IDE2001: Embedded statements must be on their own line

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide2001)

Reports a control statement with its body on the same line. It is off until the option is `false`, and the option is marked experimental; it also reports a braced body on one line, such as `if (done) { return; }`.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_allow_embedded_statements_on_same_line_experimental = false
```

**Breaks the rule**

```csharp
if (args.Length == 0) return;

Console.WriteLine(args[0]);
```

**Fixed**

```csharp
if (args.Length == 0)
    return;

Console.WriteLine(args[0]);
```

## IDE2002: Consecutive braces must not have blank line between them

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide2002)

Reports a blank line between two closing braces. It is off until the option is `false`, and the option is marked experimental; SA1508 covers blank lines before a closing brace more broadly.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_allow_blank_lines_between_consecutive_braces_experimental = false
```

**Breaks the rule**

```csharp
public class Basket
{
    private int _count;

    public void Add()
    {
        _count++;
    }

}
```

**Fixed**

```csharp
public class Basket
{
    private int _count;

    public void Add()
    {
        _count++;
    }
}
```

## IDE2003: Blank line required between block and subsequent statement

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide2003)

Reports a statement that directly follows a closing brace. It is off until the option is `false`, and the option is marked experimental; SA1513 is the StyleCop equivalent.

With this in `.editorconfig`:

```ini
[*.cs]
dotnet_style_allow_statement_immediately_after_block_experimental = false
```

**Breaks the rule**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders given");
}
Console.WriteLine("Done");
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders given");
}

Console.WriteLine("Done");
```

## IDE2004: Blank line not allowed after constructor initializer colon

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide2004)

Reports a constructor initializer whose colon ends its line, with or without a blank line after it. It is off until the experimental option is `false`; the fixer moves the colon but leaves any blank line behind.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_allow_blank_line_after_colon_in_constructor_initializer_experimental = false
```

**Breaks the rule**

```csharp
public class OrderException : Exception
{
    public OrderException(string message) :

        base(message)
    {
    }
}
```

**Fixed**

```csharp
public class OrderException : Exception
{
    public OrderException(string message)
        : base(message)
    {
    }
}
```

## IDE2005: Blank line not allowed after conditional expression token

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide2005)

Reports a conditional expression whose `?` or `:` ends its line, with or without a blank line after it. It is off until the experimental option is `false`; the fixer moves the operators but leaves any blank line behind.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_allow_blank_line_after_token_in_conditional_expression_experimental = false
```

**Breaks the rule**

```csharp
string label = args.Length > 0 ?

    "custom" :
    "standard";

Console.WriteLine(label);
```

**Fixed**

```csharp
string label = args.Length > 0
    ? "custom"
    : "standard";

Console.WriteLine(label);
```

## IDE2006: Blank line not allowed after arrow expression clause token

⛔ **Cannot be enabled** alongside [APB0004](APB.md#apb0004-put-an-expression-bodys-arrow-at-the-end-of-the-declaration-line)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- **Mutually exclusive with:** [APB0004: Put an expression body's arrow at the end of the declaration line](APB.md#apb0004-put-an-expression-bodys-arrow-at-the-end-of-the-declaration-line), because one requires a wrapped expression body's `=>` to end the declaration line and the other rejects it there
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/style-rules/ide2006)

Reports an expression body whose `=>` ends its line, with or without a blank line after it, so it rejects a common way to wrap long members. It is off until the experimental option is `false`; the fixer moves the arrow but leaves any blank line behind.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_style_allow_blank_line_after_token_in_arrow_expression_clause_experimental = false
```

**Breaks the rule**

```csharp
public class Basket
{
    private readonly List<decimal> _prices = [];

    public decimal Total() =>

        _prices.Sum();
}
```

**Fixed**

```csharp
public class Basket
{
    private readonly List<decimal> _prices = [];

    public decimal Total()
        => _prices.Sum();
}
```

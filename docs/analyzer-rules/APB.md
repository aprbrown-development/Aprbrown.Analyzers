# APB rules

<!-- source:start -->
Describes **Aprbrown.Analyzers (Unreleased)**.
<!-- source:end -->

The rules this package defines itself. [`docs/consuming.md`](../consuming.md#the-custom-rules) has the full detail.

[About these documents](README.md)

<!-- index:start -->
6 of 6 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [APB0001](#apb0001-do-not-use-primary-constructors-on-classes-or-structs) | Do not use primary constructors on classes or structs | ✅ `warning` |  | `warning` |
| [APB0002](#apb0002-do-not-give-a-cancellationtoken-parameter-a-default-value) | Do not give a CancellationToken parameter a default value | ✅ `warning` |  | `warning` |
| [APB0003](#apb0003-parameter-names-should-match-the-implemented-interface-member) | Parameter names should match the implemented interface member | ✅ `warning` |  | `warning` |
| [APB0004](#apb0004-put-an-expression-bodys-arrow-at-the-end-of-the-declaration-line) | Put an expression body's arrow at the end of the declaration line | ✅ `warning` | yes | `warning` |
| [APB0005](#apb0005-put-a-comment-on-its-own-line-above-the-code-it-describes) | Put a comment on its own line above the code it describes | ✅ `warning` | yes | `warning` |
| [APB0006](#apb0006-do-not-nest-conditional-expressions) | Do not nest conditional expressions | ✅ `warning` |  | `warning` |
<!-- index:end -->

## APB0001: Do not use primary constructors on classes or structs

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- **Mutually exclusive with:** [IDE0290: Use primary constructor](IDE.md#ide0290-use-primary-constructor), because one forbids the primary constructors the other asks for
- [Vendor documentation](../consuming.md#the-custom-rules)

A primary constructor on a class or struct spreads the type's dependencies through its body as mutable captured parameters. An explicit constructor assigning readonly fields keeps them in one place. Records are exempt.

**Breaks the rule**

```csharp
public class OrderService(TimeProvider clock)
{
    public DateTimeOffset Now() => clock.GetUtcNow();
}
```

**Fixed**

```csharp
public class OrderService
{
    private readonly TimeProvider _clock;

    public OrderService(TimeProvider clock) => _clock = clock;

    public DateTimeOffset Now() => _clock.GetUtcNow();
}
```

## APB0002: Do not give a CancellationToken parameter a default value

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](../consuming.md#the-custom-rules)

A defaulted token lets a caller drop cancellation without noticing. Overrides and implementations that repeat an inherited default are exempt.

**Breaks the rule**

```csharp
public class OrderStore
{
    public Task SaveAsync(string order, CancellationToken cancellationToken = default) =>
        File.WriteAllTextAsync("order.txt", order, cancellationToken);
}
```

**Fixed**

```csharp
public class OrderStore
{
    public Task SaveAsync(string order, CancellationToken cancellationToken) =>
        File.WriteAllTextAsync("order.txt", order, cancellationToken);
}
```

## APB0003: Parameter names should match the implemented interface member

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](../consuming.md#the-custom-rules)

An implementation whose parameter is named differently from the interface's breaks named arguments and misleads readers. Checked against every interface the method implements.

**Breaks the rule**

```csharp
public interface IResizable
{
    void Resize(int width);
}

public class Panel : IResizable
{
    public int Width { get; private set; }

    public void Resize(int size) => Width = size;
}
```

**Fixed**

```csharp
public interface IResizable
{
    void Resize(int width);
}

public class Panel : IResizable
{
    public int Width { get; private set; }

    public void Resize(int width) => Width = width;
}
```

## APB0004: Put an expression body's arrow at the end of the declaration line

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- **Mutually exclusive with:** [IDE2006: Blank line not allowed after arrow expression clause token](IDE.md#ide2006-blank-line-not-allowed-after-arrow-expression-clause-token), because one requires a wrapped expression body's `=>` to end the declaration line and the other rejects it there
- [Vendor documentation](../consuming.md#the-custom-rules)

When an expression body wraps, the `=>` ends the declaration line rather than starting the next one. Lambdas and switch-expression arms are not covered.

**Breaks the rule**

```csharp
public class Order
{
    public decimal Total(decimal net, decimal tax)
        => net + tax;
}
```

**Fixed**

```csharp
public class Order
{
    public decimal Total(decimal net, decimal tax) =>
        net + tax;
}
```

## APB0005: Put a comment on its own line above the code it describes

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](../consuming.md#the-custom-rules)

A comment sits on its own line above the code it describes, never trailing it. Block comments, documentation, directive lines and tool directives are exempt.

**Breaks the rule**

```csharp
public class Retry
{
    public int Attempts { get; } = 3; // the gateway drops the fourth call
}
```

**Fixed**

```csharp
public class Retry
{
    // the gateway drops the fourth call
    public int Attempts { get; } = 3;
}
```

## APB0006: Do not nest conditional expressions

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- **Mutually exclusive with:** [IDE0045: Convert to conditional expression](IDE.md#ide0045-convert-to-conditional-expression), because one forbids the nested conditional expression the other asks for when a branch already holds one
- **Mutually exclusive with:** [IDE0046: Convert to conditional expression](IDE.md#ide0046-convert-to-conditional-expression), because one forbids the nested conditional expression the other asks for when a branch already holds one
- [Vendor documentation](../consuming.md#the-custom-rules)

A conditional expression inside another's condition or branches is hard to follow. Use a switch expression or an `if` statement.

**Breaks the rule**

```csharp
public static class Grade
{
    public static string For(int score) => score > 80 ? "A" : score > 60 ? "B" : "C";
}
```

**Fixed**

```csharp
public static class Grade
{
    public static string For(int score) => score switch
    {
        > 80 => "A",
        > 60 => "B",
        _ => "C",
    };
}
```

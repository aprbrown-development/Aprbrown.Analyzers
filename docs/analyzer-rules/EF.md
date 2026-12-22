# EF rules

<!-- source:start -->
Describes **Microsoft.EntityFrameworkCore.Analyzers 10.0.16**.
<!-- source:end -->

The rules of `Microsoft.EntityFrameworkCore.Analyzers`, which EF Core brings with it. Every project that uses EF Core already has the analyzers; this package's blanket switches them off. `dotnet format analyzers` applies the fixes.

[About these documents](README.md)

<!-- index:start -->
0 of 3 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [EF1001](#ef1001-internal-ef-core-api-usage) | Internal EF Core API usage |  |  | `warning` |
| [EF1002](#ef1002-risk-of-vulnerability-to-sql-injection) | Risk of vulnerability to SQL injection |  | yes | `warning` |
| [EF1003](#ef1003-risk-of-vulnerability-to-sql-injection) | Risk of vulnerability to SQL injection |  |  | `warning` |
<!-- index:end -->

## EF1001: Internal EF Core API usage

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports use of EF Core types from `Internal` namespaces or marked as internal API. They can change or disappear in any release, including patches.

**Breaks the rule**

```csharp
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.ChangeTracking.Internal;
using Microsoft.EntityFrameworkCore.Infrastructure;

public class ShopContext : DbContext
{
    public void Forget() => this.GetService<IStateManager>().Clear(resetting: false);
}
```

**Fixed**

```csharp
using Microsoft.EntityFrameworkCore;

public class ShopContext : DbContext
{
    public void Forget() => ChangeTracker.Clear();
}
```

## EF1002: Risk of vulnerability to SQL injection

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`

Reports an interpolated string passed to a raw SQL method, where values are pasted into the SQL text and open the door to injection. The fixer switches to the parameterised method but leaves any quotes around a placeholder, which must then be removed by hand.

**Breaks the rule**

```csharp
using Microsoft.EntityFrameworkCore;

public class ShopContext : DbContext
{
    public Task<int> CancelAsync(string customer) =>
        Database.ExecuteSqlRawAsync($"DELETE FROM Orders WHERE Customer = '{customer}'");
}
```

**Fixed**

```csharp
using Microsoft.EntityFrameworkCore;

public class ShopContext : DbContext
{
    public Task<int> CancelAsync(string customer) =>
        Database.ExecuteSqlAsync($"DELETE FROM Orders WHERE Customer = {customer}");
}
```

## EF1003: Risk of vulnerability to SQL injection

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports a concatenated string passed to a raw SQL method, where values are pasted into the SQL text and open the door to injection. The interpolated counterpart sends each value as a parameter.

**Breaks the rule**

```csharp
using Microsoft.EntityFrameworkCore;

public class ShopContext : DbContext
{
    public Task<int> CancelAsync(string customer) =>
        Database.ExecuteSqlRawAsync("DELETE FROM Orders WHERE Customer = '" + customer + "'");
}
```

**Fixed**

```csharp
using Microsoft.EntityFrameworkCore;

public class ShopContext : DbContext
{
    public Task<int> CancelAsync(string customer) =>
        Database.ExecuteSqlAsync($"DELETE FROM Orders WHERE Customer = {customer}");
}
```

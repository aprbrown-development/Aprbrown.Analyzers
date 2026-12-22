# ASP.NET Core rules

<!-- source:start -->
Describes **.NET SDK 10.0.405**.
<!-- source:end -->

The `API`, `ASP`, `BL` (Blazor) and `MVC` rules. Every project that uses the Web SDK or references `Microsoft.AspNetCore.App` already has the analyzers; this package's blanket switches them off.

The `ASP` rules have code fixes in an editor, but `dotnet format` does not find them. The `API` rules also need `IncludeOpenAPIAnalyzers`, which .NET 10 deprecates.

[About these documents](README.md)

<!-- index:start -->
0 of 48 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [API1000](#api1000-action-returns-undeclared-status-code) | Action returns undeclared status code |  | yes | `warning` |
| [API1001](#api1001-action-returns-undeclared-success-result) | Action returns undeclared success result |  | yes | `warning` |
| [API1002](#api1002-action-documents-status-code-that-is-not-returned) | Action documents status code that is not returned |  |  | `none` |
| [API1003](#api1003-action-methods-on-apicontroller-instances-do-not-require-explicit-model-validation-check) | Action methods on ApiController instances do not require explicit model validation check |  | yes | `suggestion` |
| [ASP0000](#asp0000-do-not-call-iservicecollectionbuildserviceprovider-in-configureservices) | Do not call 'IServiceCollection.BuildServiceProvider' in 'ConfigureServices' |  |  | `warning` |
| [ASP0001](#asp0001-authorization-middleware-is-incorrectly-configured) | Authorization middleware is incorrectly configured |  |  | `warning` |
| [ASP0003](#asp0003-do-not-use-model-binding-attributes-with-route-handlers) | Do not use model binding attributes with route handlers |  |  | `warning` |
| [ASP0004](#asp0004-do-not-use-action-results-with-route-handlers) | Do not use action results with route handlers |  |  | `warning` |
| [ASP0005](#asp0005-do-not-place-attribute-on-method-called-by-route-handler-lambda) | Do not place attribute on method called by route handler lambda |  |  | `warning` |
| [ASP0006](#asp0006-do-not-use-non-literal-sequence-numbers) | Do not use non-literal sequence numbers |  |  | `warning` |
| [ASP0007](#asp0007-route-parameter-and-argument-optionality-is-mismatched) | Route parameter and argument optionality is mismatched |  |  | `warning` |
| [ASP0008](#asp0008-do-not-use-configurewebhost-with-webapplicationbuilderhost) | Do not use ConfigureWebHost with WebApplicationBuilder.Host |  |  | `error` |
| [ASP0009](#asp0009-do-not-use-configure-with-webapplicationbuilderwebhost) | Do not use Configure with WebApplicationBuilder.WebHost |  |  | `error` |
| [ASP0010](#asp0010-do-not-use-usestartup-with-webapplicationbuilderwebhost) | Do not use UseStartup with WebApplicationBuilder.WebHost |  |  | `error` |
| [ASP0011](#asp0011-suggest-using-builderlogging-over-hostconfigurelogging-or-webhostconfigurelogging) | Suggest using builder.Logging over Host.ConfigureLogging or WebHost.ConfigureLogging |  |  | `warning` |
| [ASP0012](#asp0012-suggest-using-builderservices-over-hostconfigureservices-or-webhostconfigureservices) | Suggest using builder.Services over Host.ConfigureServices or WebHost.ConfigureServices |  |  | `warning` |
| [ASP0013](#asp0013-suggest-switching-from-using-configure-methods-to-webapplicationbuilderconfiguration) | Suggest switching from using Configure methods to WebApplicationBuilder.Configuration |  |  | `warning` |
| [ASP0014](#asp0014-suggest-using-top-level-route-registrations) | Suggest using top level route registrations |  |  | `warning` |
| [ASP0015](#asp0015-suggest-using-iheaderdictionary-properties) | Suggest using IHeaderDictionary properties |  |  | `suggestion` |
| [ASP0016](#asp0016-do-not-return-a-value-from-requestdelegate) | Do not return a value from RequestDelegate |  |  | `warning` |
| [ASP0017](#asp0017-invalid-route-pattern) | Invalid route pattern |  |  | `warning` |
| [ASP0018](#asp0018-unused-route-parameter) | Unused route parameter |  |  | `suggestion` |
| [ASP0019](#asp0019-suggest-using-iheaderdictionaryappend-or-the-indexer) | Suggest using IHeaderDictionary.Append or the indexer |  |  | `warning` |
| [ASP0020](#asp0020-complex-types-referenced-by-route-parameters-must-be-parsable) | Complex types referenced by route parameters must be parsable |  |  | `error` |
| [ASP0021](#asp0021-when-implementing-bindasync-method-the-return-type-must-be-valuetaskt) | When implementing BindAsync(...) method, the return type must be ValueTask\<T\> |  |  | `error` |
| [ASP0022](#asp0022-route-conflict-detected-between-route-handlers) | Route conflict detected between route handlers |  |  | `warning` |
| [ASP0023](#asp0023-route-conflict-detected-between-controller-actions) | Route conflict detected between controller actions |  |  | `warning` |
| [ASP0024](#asp0024-route-handler-has-multiple-parameters-with-the-frombody-attribute) | Route handler has multiple parameters with the \[FromBody\] attribute |  |  | `error` |
| [ASP0025](#asp0025-use-addauthorizationbuilder) | Use AddAuthorizationBuilder |  |  | `suggestion` |
| [ASP0026](#asp0026-authorize-overridden-by-allowanonymous-from-farther-away) | \[Authorize\] overridden by \[AllowAnonymous\] from farther away |  |  | `warning` |
| [ASP0027](#asp0027-unnecessary-public-program-class-declaration) | Unnecessary public Program class declaration |  |  | `suggestion` |
| [ASP0028](#asp0028-consider-using-listenanyip-instead-of-listenipaddressany) | Consider using ListenAnyIP() instead of Listen(IPAddress.Any) |  |  | `suggestion` |
| [BL0001](#bl0001-component-parameter-should-have-public-setters) | Component parameter should have public setters |  |  | `error` |
| [BL0002](#bl0002-component-has-multiple-captureunmatchedvalues-parameters) | Component has multiple CaptureUnmatchedValues parameters |  |  | `warning` |
| [BL0003](#bl0003-component-parameter-with-captureunmatchedvalues-has-the-wrong-type) | Component parameter with CaptureUnmatchedValues has the wrong type |  |  | `warning` |
| [BL0004](#bl0004-component-parameter-should-be-public) | Component parameter should be public |  | yes | `error` |
| [BL0005](#bl0005-component-parameter-should-not-be-set-outside-of-its-component) | Component parameter should not be set outside of its component |  |  | `warning` |
| [BL0006](#bl0006-do-not-use-rendertree-types) | Do not use RenderTree types |  |  | `warning` |
| [BL0007](#bl0007-component-parameters-should-be-auto-properties) | Component parameters should be auto properties |  |  | `warning` |
| [BL0008](#bl0008-property-with-supplyparameterfromform-should-not-have-initializer) | Property with \[SupplyParameterFromForm\] should not have initializer |  |  | `warning` |
| [BL0009](#bl0009-property-with-persistentstate-should-not-have-initializer) | Property with \[PersistentState\] should not have initializer |  |  | `warning` |
| [MVC1000](#mvc1000-use-of-ihtmlhelper0-should-be-avoided) | Use of IHtmlHelper.{0} should be avoided |  |  | `warning` |
| [MVC1001](#mvc1001-filters-cannot-be-applied-to-page-handler-methods) | Filters cannot be applied to page handler methods |  |  | `warning` |
| [MVC1002](#mvc1002-route-attributes-cannot-be-applied-to-page-handler-methods) | Route attributes cannot be applied to page handler methods |  |  | `warning` |
| [MVC1003](#mvc1003-route-attributes-cannot-be-applied-to-page-models) | Route attributes cannot be applied to page models |  |  | `warning` |
| [MVC1004](#mvc1004-rename-model-bound-parameter) | Rename model bound parameter |  |  | `warning` |
| [MVC1005](#mvc1005-cannot-use-usemvc-with-endpoint-routing) | Cannot use UseMvc with Endpoint Routing |  |  | `warning` |
| [MVC1006](#mvc1006-methods-containing-taghelpers-must-be-async-and-return-task) | Methods containing TagHelpers must be async and return Task |  |  | `error` |
<!-- index:end -->

## API1000: Action returns undeclared status code

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`

Reports a controller action that returns a status code missing from its `ProducesResponseType` attributes, which leaves OpenAPI documents incomplete. Only runs on `[ApiController]` types in projects that set `IncludeOpenAPIAnalyzers`, which .NET 10 deprecates.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

[ApiController]
[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpGet("{id}")]
    [ProducesResponseType(StatusCodes.Status200OK)]
    public IActionResult Get(int id)
    {
        if (id <= 0)
        {
            return NotFound();
        }

        return Ok(id);
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

[ApiController]
[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpGet("{id}")]
    [ProducesResponseType(StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    [ProducesDefaultResponseType]
    public IActionResult Get(int id)
    {
        if (id <= 0)
        {
            return NotFound();
        }

        return Ok(id);
    }
}
```

## API1001: Action returns undeclared success result

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`

Reports an action that documents some responses but not the success result it returns, so the OpenAPI document has no success response. Only runs on `[ApiController]` types in projects that set `IncludeOpenAPIAnalyzers`, which .NET 10 deprecates.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

[ApiController]
[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpGet("{id}")]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public ActionResult<string> Get(int id)
    {
        if (id <= 0)
        {
            return NotFound();
        }

        return $"Order {id}";
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

[ApiController]
[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpGet("{id}")]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    [ProducesResponseType(StatusCodes.Status200OK)]
    [ProducesDefaultResponseType]
    public ActionResult<string> Get(int id)
    {
        if (id <= 0)
        {
            return NotFound();
        }

        return $"Order {id}";
    }
}
```

## API1002: Action documents status code that is not returned

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`

Reports a documented status code that the action never returns, so clients are told to handle a response that cannot happen. Off by default, and only runs in projects that set `IncludeOpenAPIAnalyzers`, which .NET 10 deprecates.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

[ApiController]
[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpGet("{id}")]
    [ProducesResponseType(StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public IActionResult Get(int id)
    {
        return Ok(id);
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

[ApiController]
[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpGet("{id}")]
    [ProducesResponseType(StatusCodes.Status200OK)]
    public IActionResult Get(int id)
    {
        return Ok(id);
    }
}
```

## API1003: Action methods on ApiController instances do not require explicit model validation check

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`

Reports a `ModelState.IsValid` check that returns a bad request from an `[ApiController]` action. The attribute already returns a 400 for invalid models, so the check is redundant; only runs in projects that set `IncludeOpenAPIAnalyzers`, which .NET 10 deprecates.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

public record Order(string Customer);

[ApiController]
[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpPost]
    public IActionResult Create(Order order)
    {
        if (!ModelState.IsValid)
        {
            return BadRequest();
        }

        return Ok(order);
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

public record Order(string Customer);

[ApiController]
[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpPost]
    public IActionResult Create(Order order)
    {
        return Ok(order);
    }
}
```

## ASP0000: Do not call 'IServiceCollection.BuildServiceProvider' in 'ConfigureServices'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/AA5k895)

Reports `BuildServiceProvider` called inside a `Startup.ConfigureServices` method, which builds a second container with its own copies of every singleton. Only relevant to apps that still use a `Startup` class.

**Breaks the rule**

```csharp
public class PriceList;

public class Startup
{
    public void ConfigureServices(IServiceCollection services)
    {
        services.AddSingleton<PriceList>();
        services.BuildServiceProvider().GetRequiredService<PriceList>();
    }

    public void Configure(IApplicationBuilder app)
    {
        app.UseRouting();
    }
}
```

**Fixed**

```csharp
public class PriceList;

public class Startup
{
    public void ConfigureServices(IServiceCollection services)
    {
        services.AddSingleton<PriceList>();
    }

    public void Configure(IApplicationBuilder app, PriceList prices)
    {
        app.UseRouting();
    }
}
```

## ASP0001: Authorization middleware is incorrectly configured

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/AA64fv1)

Reports `UseAuthorization` placed outside the span between `UseRouting` and `UseEndpoints`, where it runs without knowing the endpoint and cannot apply its policies. Only checks `Configure` methods of a `Startup` class.

**Breaks the rule**

```csharp
public class Startup
{
    public void Configure(IApplicationBuilder app)
    {
        app.UseAuthorization();
        app.UseRouting();
        app.UseEndpoints(endpoints => endpoints.MapControllers());
    }
}
```

**Fixed**

```csharp
public class Startup
{
    public void Configure(IApplicationBuilder app)
    {
        app.UseRouting();
        app.UseAuthorization();
        app.UseEndpoints(endpoints => endpoints.MapControllers());
    }
}
```

## ASP0003: Do not use model binding attributes with route handlers

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports MVC model binding attributes such as `[Bind]` on a minimal API handler's parameters, where they have no effect. Bind to a type that only holds the properties the caller may set.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

var app = WebApplication.Create(args);
app.MapPost("/orders", ([Bind("Customer")] Order order) => order.Customer);
app.Run();

public record Order(string Customer, bool Approved);
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapPost("/orders", (NewOrder order) => order.Customer);
app.Run();

public record NewOrder(string Customer);
```

## ASP0004: Do not use action results with route handlers

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a minimal API handler that returns an MVC action result, which is serialised as an object instead of being executed as a response. Use the `Results` or `TypedResults` equivalent.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

var app = WebApplication.Create(args);
app.MapGet("/orders/{id}", (int id) => new OkObjectResult($"Order {id}"));
app.Run();
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{id}", (int id) => Results.Ok($"Order {id}"));
app.Run();
```

## ASP0005: Do not place attribute on method called by route handler lambda

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports an endpoint attribute such as `[Authorize]` on a method that a handler lambda merely calls, where routing never sees it. The endpoint is left unprotected although the code looks secured.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Authorization;

var app = WebApplication.Create(args);
app.MapGet("/orders", () => ListOrders());
app.Run();

[Authorize]
static string[] ListOrders() => ["A-1", "A-2"];
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Authorization;

var app = WebApplication.Create(args);
app.MapGet("/orders", [Authorize] () => ListOrders());
app.Run();

static string[] ListOrders() => ["A-1", "A-2"];
```

## ASP0006: Do not use non-literal sequence numbers

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a computed sequence number passed to a `RenderTreeBuilder` method. Blazor's diffing relies on each number identifying a fixed place in the source, so counters cause needless re-rendering and lost element state.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Rendering;

public class OrderHeading : ComponentBase
{
    protected override void BuildRenderTree(RenderTreeBuilder builder)
    {
        var sequence = 0;
        builder.OpenElement(sequence++, "h1");
        builder.AddContent(sequence++, "Orders");
        builder.CloseElement();
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Rendering;

public class OrderHeading : ComponentBase
{
    protected override void BuildRenderTree(RenderTreeBuilder builder)
    {
        builder.OpenElement(0, "h1");
        builder.AddContent(1, "Orders");
        builder.CloseElement();
    }
}
```

## ASP0007: Route parameter and argument optionality is mismatched

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a route parameter marked optional (`{name?}`) whose handler argument is neither nullable nor defaulted. Leaving the segment out then fails the request instead of passing null.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/customers/{name?}", (string name) => $"Customer {name}");
app.Run();
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/customers/{name?}", (string? name) => $"Customer {name}");
app.Run();
```

## ASP0008: Do not use ConfigureWebHost with WebApplicationBuilder.Host

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports `ConfigureWebHost` called on `WebApplicationBuilder.Host`, which throws at runtime. Configure the web host through `builder.WebHost`.

**Breaks the rule**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Host.ConfigureWebHost(webHost => webHost.UseUrls("http://localhost:5001"));
builder.Build().Run();
```

**Fixed**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.WebHost.UseUrls("http://localhost:5001");
builder.Build().Run();
```

## ASP0009: Do not use Configure with WebApplicationBuilder.WebHost

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports `Configure` called on `WebApplicationBuilder.WebHost`, which throws at runtime. Add the middleware to the built `WebApplication` instead.

**Breaks the rule**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.WebHost.Configure(app => app.UseStaticFiles());
builder.Build().Run();
```

**Fixed**

```csharp
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
app.UseStaticFiles();
app.Run();
```

## ASP0010: Do not use UseStartup with WebApplicationBuilder.WebHost

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports `UseStartup` called on `WebApplicationBuilder.WebHost`, which throws at runtime. Move the contents of the `Startup` class onto the builder and the built app.

**Breaks the rule**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.WebHost.UseStartup<Startup>();
builder.Build().Run();

public class Startup
{
    public void ConfigureServices(IServiceCollection services) => services.AddControllers();

    public void Configure(IApplicationBuilder app) => app.UseStaticFiles();
}
```

**Fixed**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddControllers();

var app = builder.Build();
app.UseStaticFiles();
app.Run();
```

## ASP0011: Suggest using builder.Logging over Host.ConfigureLogging or WebHost.ConfigureLogging

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports logging configured through `builder.Host` or `builder.WebHost` when `builder.Logging` exposes the same settings directly. The callback adds nesting for no benefit.

**Breaks the rule**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Host.ConfigureLogging(logging => logging.AddJsonConsole());
builder.Build().Run();
```

**Fixed**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Logging.AddJsonConsole();
builder.Build().Run();
```

## ASP0012: Suggest using builder.Services over Host.ConfigureServices or WebHost.ConfigureServices

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports services registered through `builder.Host` or `builder.WebHost` when `builder.Services` exposes the same collection directly. The callback adds nesting for no benefit.

**Breaks the rule**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Host.ConfigureServices(services => services.AddMemoryCache());
builder.Build().Run();
```

**Fixed**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddMemoryCache();
builder.Build().Run();
```

## ASP0013: Suggest switching from using Configure methods to WebApplicationBuilder.Configuration

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports configuration sources added through a `ConfigureAppConfiguration` or `ConfigureHostConfiguration` callback when `builder.Configuration` can be used directly. The callback adds nesting for no benefit.

**Breaks the rule**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Host.ConfigureAppConfiguration(config => config.AddJsonFile("prices.json"));
builder.Build().Run();
```

**Fixed**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration.AddJsonFile("prices.json");
builder.Build().Run();
```

## ASP0014: Suggest using top level route registrations

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports endpoints mapped inside `UseEndpoints` on a `WebApplication`, which can map routes directly. Microsoft's docs allow suppressing it where `UseEndpoints` is only there to order middleware.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.UseRouting();
app.UseEndpoints(endpoints => endpoints.MapGet("/health", () => "Healthy"));
app.Run();
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/health", () => "Healthy");
app.Run();
```

## ASP0015: Suggest using IHeaderDictionary properties

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a well-known header read or written by its string name when `IHeaderDictionary` has a property for it. The property rules out typing mistakes in the name.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/agent", (HttpRequest request) => request.Headers["User-Agent"].ToString());
app.Run();
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/agent", (HttpRequest request) => request.Headers.UserAgent.ToString());
app.Run();
```

## ASP0016: Do not return a value from RequestDelegate

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a method returning `Task<T>` used as a `RequestDelegate`, which awaits the task and throws the value away. The endpoint answers with an empty body.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/status", GetStatus);
app.Run();

static Task<string> GetStatus(HttpContext context) => Task.FromResult("Ready");
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/status", GetStatus);
app.Run();

static Task GetStatus(HttpContext context) => context.Response.WriteAsync("Ready");
```

## ASP0017: Invalid route pattern

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a route template with invalid syntax, such as an unclosed parameter. Without it the mistake only surfaces as an exception when the app starts.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{id", () => "Order");
app.Run();
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{id}", (int id) => $"Order {id}");
app.Run();
```

## ASP0018: Unused route parameter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a route parameter that the handler never takes as an argument, which is often a missing or misspelled parameter. Parameters read through a `[FromRoute]` property of a bound model may be reported wrongly.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{id}", () => "Order");
app.Run();
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{id}", (string id) => "Order");
app.Run();
```

## ASP0019: Suggest using IHeaderDictionary.Append or the indexer

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports `Headers.Add`, which throws when the header is already present. Use the indexer to replace a value or `Append` to add another.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.Use((context, next) =>
{
    context.Response.Headers.Add("X-Region", "eu-west");
    return next(context);
});
app.Run();
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.Use((context, next) =>
{
    context.Response.Headers.Append("X-Region", "eu-west");
    return next(context);
});
app.Run();
```

## ASP0020: Complex types referenced by route parameters must be parsable

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a handler parameter taken from the route whose type cannot be parsed from a string. ASP.NET Core would otherwise throw when it builds the endpoint.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{number}", (OrderNumber number) => $"Order {number.Value}");
app.Run();

public record OrderNumber(string Value);
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{number}", (OrderNumber number) => $"Order {number.Value}");
app.Run();

public record OrderNumber(string Value)
{
    public static bool TryParse(string? text, IFormatProvider? provider, out OrderNumber number)
    {
        number = new OrderNumber(text ?? "");
        return text is not null;
    }
}
```

## ASP0021: When implementing BindAsync(...) method, the return type must be ValueTask\<T\>

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a `BindAsync` method on a handler's parameter type that does not return `ValueTask<T>`. ASP.NET Core throws when it builds an endpoint whose parameter type has such a method.

**Note:** ASP.NET Core 10 declares this rule but has no code that reports it, so it never fires.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders", (Paging paging) => $"Page {paging.Page}");
app.Run();

public record Paging(string? Page)
{
    public static Task<Paging> BindAsync(HttpContext context) =>
        Task.FromResult(new Paging(context.Request.Query["page"]));
}
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders", (Paging paging) => $"Page {paging.Page}");
app.Run();

public record Paging(string? Page)
{
    public static ValueTask<Paging> BindAsync(HttpContext context) =>
        ValueTask.FromResult(new Paging(context.Request.Query["page"]));
}
```

## ASP0022: Route conflict detected between route handlers

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports two minimal API handlers with equivalent route patterns and the same HTTP method. A matching request fails with an ambiguous match error at runtime.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{id}", (string id) => $"Order {id}");
app.MapGet("/orders/{customer}", (string customer) => $"Orders for {customer}");
app.Run();
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/orders/{id}", (string id) => $"Order {id}");
app.MapGet("/customers/{customer}/orders", (string customer) => $"Orders for {customer}");
app.Run();
```

## ASP0023: Route conflict detected between controller actions

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports two actions on a controller with equivalent route patterns and the same HTTP method. A matching request fails with an ambiguous match error at runtime.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpGet("{id}")]
    public string Get(string id) => $"Order {id}";

    [HttpGet("{customer}")]
    public string List(string customer) => $"Orders for {customer}";
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

[Route("orders")]
public class OrdersController : ControllerBase
{
    [HttpGet("{id}")]
    public string Get(string id) => $"Order {id}";

    [HttpGet("by-customer/{customer}")]
    public string List(string customer) => $"Orders for {customer}";
}
```

## ASP0024: Route handler has multiple parameters with the \[FromBody\] attribute

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a handler with more than one `[FromBody]` parameter. The body can only be read once, so ASP.NET Core throws when it builds the endpoint.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

var app = WebApplication.Create(args);
app.MapPost("/orders", ([FromBody] Order order, [FromBody] Address address) => $"{order.Item} to {address.City}");
app.Run();

public record Order(string Item);
public record Address(string City);
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

var app = WebApplication.Create(args);
app.MapPost("/orders", ([FromBody] OrderRequest request) => $"{request.Order.Item} to {request.Address.City}");
app.Run();

public record Order(string Item);
public record Address(string City);
public record OrderRequest(Order Order, Address Address);
```

## ASP0025: Use AddAuthorizationBuilder

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Suggests the fluent `AddAuthorizationBuilder` over `AddAuthorization` with an options callback. This is a style preference: both register the same policies.

**Breaks the rule**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddAuthorization(options =>
    options.AddPolicy("Refunds", policy => policy.RequireRole("Manager")));
builder.Build().Run();
```

**Fixed**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddAuthorizationBuilder()
    .AddPolicy("Refunds", policy => policy.RequireRole("Manager"));
builder.Build().Run();
```

## ASP0026: \[Authorize\] overridden by \[AllowAnonymous\] from farther away

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports an `[Authorize]` attribute that has no effect because `[AllowAnonymous]` on the controller or a base class wins regardless of distance. The action is open to everyone although it looks protected.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

[AllowAnonymous]
public class OrdersController : ControllerBase
{
    public string Status() => "Open";

    [Authorize]
    public string Refund(int id) => $"Refunded {id}";
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

public class OrdersController : ControllerBase
{
    [AllowAnonymous]
    public string Status() => "Open";

    [Authorize]
    public string Refund(int id) => $"Refunded {id}";
}
```

## ASP0027: Unnecessary public Program class declaration

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports a `public partial class Program` declared only to make the generated class visible to integration tests. ASP.NET Core now makes `Program` public itself, so the line is redundant.

**Breaks the rule**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/", () => "Orders");
app.Run();

public partial class Program { }
```

**Fixed**

```csharp
var app = WebApplication.Create(args);
app.MapGet("/", () => "Orders");
app.Run();
```

## ASP0028: Consider using ListenAnyIP() instead of Listen(IPAddress.Any)

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://aka.ms/aspnet/analyzers)

Reports Kestrel listening on `IPAddress.Any`, which accepts IPv4 connections only. `ListenAnyIP` covers IPv4 and IPv6; ignore it where the server must refuse IPv6.

**Breaks the rule**

```csharp
using System.Net;

var builder = WebApplication.CreateBuilder(args);
builder.WebHost.ConfigureKestrel(kestrel => kestrel.Listen(IPAddress.Any, 5000));
builder.Build().Run();
```

**Fixed**

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.WebHost.ConfigureKestrel(kestrel => kestrel.ListenAnyIP(5000));
builder.Build().Run();
```

## BL0001: Component parameter should have public setters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`

Reports a `[Parameter]` property without a public setter. Blazor assigns parameters through the setter and throws when it is missing or not public.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    [Parameter]
    public string? Customer { get; private set; }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    [Parameter]
    public string? Customer { get; set; }
}
```

## BL0002: Component has multiple CaptureUnmatchedValues parameters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports a component with more than one parameter that captures unmatched attributes. Blazor cannot tell which one should receive them and throws when the component renders.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderButton : ComponentBase
{
    [Parameter(CaptureUnmatchedValues = true)]
    public Dictionary<string, object>? ButtonAttributes { get; set; }

    [Parameter(CaptureUnmatchedValues = true)]
    public Dictionary<string, object>? IconAttributes { get; set; }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderButton : ComponentBase
{
    [Parameter(CaptureUnmatchedValues = true)]
    public Dictionary<string, object>? ButtonAttributes { get; set; }

    [Parameter]
    public Dictionary<string, object>? IconAttributes { get; set; }
}
```

## BL0003: Component parameter with CaptureUnmatchedValues has the wrong type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports a `CaptureUnmatchedValues` parameter whose type cannot hold a `Dictionary<string, object>`. Blazor throws when it tries to assign the captured attributes.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderButton : ComponentBase
{
    [Parameter(CaptureUnmatchedValues = true)]
    public Dictionary<string, string>? Attributes { get; set; }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderButton : ComponentBase
{
    [Parameter(CaptureUnmatchedValues = true)]
    public Dictionary<string, object>? Attributes { get; set; }
}
```

## BL0004: Component parameter should be public

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`

Reports a `[Parameter]` property that is not public. Blazor only accepts public parameters and throws when a parent tries to set this one.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    [Parameter]
    internal string? Customer { get; set; }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    [Parameter]
    public string? Customer { get; set; }
}
```

## BL0005: Component parameter should not be set outside of its component

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports code that assigns another component's parameter through a reference to it. The child does not re-render, and the parent's next render can overwrite the value.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    [Parameter]
    public string? Status { get; set; }
}

public class OrderPage : ComponentBase
{
    private OrderCard _card = null!;

    private void Ship() => _card.Status = "Shipped";
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    [Parameter]
    public string? Status { get; set; }

    public void SetStatus(string status)
    {
        Status = status;
        StateHasChanged();
    }
}

public class OrderPage : ComponentBase
{
    private OrderCard _card = null!;

    private void Ship() => _card.SetStatus("Shipped");
}
```

## BL0006: Do not use RenderTree types

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports use of types in `Microsoft.AspNetCore.Components.RenderTree`, which are framework internals that change between releases. Usually seen in code that inspects rendered frames.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Rendering;

public class OrderPanel : ComponentBase
{
    [Parameter]
    public RenderFragment? ChildContent { get; set; }

    private bool HasContent()
    {
        var probe = new RenderTreeBuilder();
        probe.AddContent(0, ChildContent);
        return probe.GetFrames().Count > 0;
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderPanel : ComponentBase
{
    [Parameter]
    public RenderFragment? ChildContent { get; set; }

    private bool HasContent()
    {
        return ChildContent is not null;
    }
}
```

## BL0007: Component parameters should be auto properties

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports a `[Parameter]` property with logic in its accessors. Blazor sets parameters in no guaranteed order and on every parent render, so the logic belongs in `OnParametersSet`.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    private string _customer = "";

    [Parameter]
    public string Customer
    {
        get => _customer;
        set => _customer = value.Trim();
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    private string _customer = "";

    [Parameter]
    public string Customer { get; set; } = "";

    protected override void OnParametersSet() => _customer = Customer.Trim();
}
```

## BL0008: Property with \[SupplyParameterFromForm\] should not have initializer

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports an initializer on a `[SupplyParameterFromForm]` property, whose value can be overwritten with null during a form post. Assign the default in `OnInitialized` instead.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderForm : ComponentBase
{
    [SupplyParameterFromForm]
    public OrderInput? Input { get; set; } = new();
}

public class OrderInput
{
    public string? Customer { get; set; }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderForm : ComponentBase
{
    [SupplyParameterFromForm]
    public OrderInput? Input { get; set; }

    protected override void OnInitialized() => Input ??= new();
}

public class OrderInput
{
    public string? Customer { get; set; }
}
```

## BL0009: Property with \[PersistentState\] should not have initializer

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports an initializer on a `[PersistentState]` property, whose value can be overwritten when the component receives its parameters. Assign the default in `OnInitialized` instead.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderList : ComponentBase
{
    [PersistentState]
    public List<string>? Orders { get; set; } = [];
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderList : ComponentBase
{
    [PersistentState]
    public List<string>? Orders { get; set; }

    protected override void OnInitialized() => Orders ??= [];
}
```

## MVC1000: Use of IHtmlHelper.{0} should be avoided

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports the synchronous `Html.Partial` and `Html.RenderPartial`, which block on asynchronous rendering and can deadlock. In a view, use the `<partial>` tag helper or the `Async` method.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc.Rendering;

public static class OrderHtml
{
    public static IHtmlContent OrderSummary(this IHtmlHelper html, int id)
    {
        return html.Partial("_OrderSummary", id);
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc.Rendering;

public static class OrderHtml
{
    public static async Task<IHtmlContent> OrderSummaryAsync(this IHtmlHelper html, int id)
    {
        return await html.PartialAsync("_OrderSummary", id);
    }
}
```

## MVC1001: Filters cannot be applied to page handler methods

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports a filter attribute such as `[Authorize]` on a Razor Pages handler method, where it is ignored. The page is left unprotected although the code looks secured.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc.RazorPages;

public class RefundModel : PageModel
{
    [Authorize]
    public void OnPost()
    {
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc.RazorPages;

[Authorize]
public class RefundModel : PageModel
{
    public void OnPost()
    {
    }
}
```

## MVC1002: Route attributes cannot be applied to page handler methods

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports a route attribute on a Razor Pages handler method, where it is ignored. The route belongs in the view's `@page` directive, here `@page "/orders/{id}"`.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

public class OrderModel : PageModel
{
    [HttpGet("/orders/{id}")]
    public void OnGet(int id)
    {
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc.RazorPages;

public class OrderModel : PageModel
{
    public void OnGet(int id)
    {
    }
}
```

## MVC1003: Route attributes cannot be applied to page models

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`

Reports a route attribute on a Razor Pages model class, where it is ignored. The route belongs in the view's `@page` directive, here `@page "/orders/{id}"`.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

[Route("/orders/{id}")]
public class OrderModel : PageModel
{
    public void OnGet(int id)
    {
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc.RazorPages;

public class OrderModel : PageModel
{
    public void OnGet(int id)
    {
    }
}
```

## MVC1004: Rename model bound parameter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/AA20pbc)

Reports an action parameter with the same name as a property on its type. Model binding takes the matching request value as a prefix for the whole object, and the properties can stay empty.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

public class OrderSearch
{
    public string? Search { get; set; }
}

public class OrdersController : Controller
{
    public IActionResult Index(OrderSearch search) => View(search);
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

public class OrderSearch
{
    public string? Search { get; set; }
}

public class OrdersController : Controller
{
    public IActionResult Index(OrderSearch criteria) => View(criteria);
}
```

## MVC1005: Cannot use UseMvc with Endpoint Routing

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://aka.ms/YJggeFn)

Reports `UseMvc` in a `Startup` class while endpoint routing is on, a combination that is not supported. Map the routes as endpoints, or set `EnableEndpointRouting = false`.

**Breaks the rule**

```csharp
public class Startup
{
    public void ConfigureServices(IServiceCollection services)
    {
        services.AddMvc();
    }

    public void Configure(IApplicationBuilder app)
    {
        app.UseMvcWithDefaultRoute();
    }
}
```

**Fixed**

```csharp
public class Startup
{
    public void ConfigureServices(IServiceCollection services)
    {
        services.AddMvc();
    }

    public void Configure(IApplicationBuilder app)
    {
        app.UseRouting();
        app.UseEndpoints(endpoints => endpoints.MapDefaultControllerRoute());
    }
}
```

## MVC1006: Methods containing TagHelpers must be async and return Task

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`

Reports a method in a Razor view that contains a tag helper but does not return `Task`, so the page can finish before the helper has rendered. The example shows the C# Razor generates; in a view, the fix is to make the `@functions` method `async Task` and await it.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Razor.Runtime.TagHelpers;

public class OrderView
{
    private readonly TagHelperRunner _runner = new();

    public async void RenderLink(TagHelperExecutionContext link)
    {
        await _runner.RunAsync(link);
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Razor.Runtime.TagHelpers;

public class OrderView
{
    private readonly TagHelperRunner _runner = new();

    public async Task RenderLink(TagHelperExecutionContext link)
    {
        await _runner.RunAsync(link);
    }
}
```

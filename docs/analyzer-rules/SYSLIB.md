# SYSLIB rules

<!-- source:start -->
Describes **.NET SDK 10.0.405**.
<!-- source:end -->

The rules .NET's own source generators bring, for regular expressions, P/Invoke and COM. Every .NET project already has the analyzers; this package's blanket switches them off. `dotnet format analyzers` applies the fixes.

The other `SYSLIB` diagnostics are errors from the generators and obsoletion warnings from the compiler. The blanket does not reach either, so they are not listed.

[About these documents](README.md)

<!-- index:start -->
0 of 13 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [SYSLIB1045](#syslib1045-convert-to-generatedregexattribute) | Convert to 'GeneratedRegexAttribute' |  | yes | `suggestion` |
| [SYSLIB1054](#syslib1054-use-libraryimportattribute-instead-of-dllimportattribute-to-generate-pinvoke-marshalling-code-at-compile-time) | Use 'LibraryImportAttribute' instead of 'DllImportAttribute' to generate P/Invoke marshalling code at compile time |  | yes | `suggestion` |
| [SYSLIB1055](#syslib1055-invalid-custommarshallerattribute-usage) | Invalid 'CustomMarshallerAttribute' usage |  |  | `error` |
| [SYSLIB1056](#syslib1056-specified-marshaller-type-is-invalid) | Specified marshaller type is invalid |  |  | `error` |
| [SYSLIB1057](#syslib1057-marshaller-type-does-not-have-the-required-shape) | Marshaller type does not have the required shape |  | yes | `error` |
| [SYSLIB1058](#syslib1058-invalid-nativemarshallingattribute-usage) | Invalid 'NativeMarshallingAttribute' usage |  |  | `error` |
| [SYSLIB1060](#syslib1060-specified-marshaller-type-is-invalid) | Specified marshaller type is invalid |  |  | `error` |
| [SYSLIB1061](#syslib1061-marshaller-type-has-incompatible-method-signatures) | Marshaller type has incompatible method signatures |  |  | `error` |
| [SYSLIB1090](#syslib1090-generatedcominterfacetype-does-not-support-the-cominterfacetype-value-supplied-to-interfacetypeattribute-on-the-same-type) | 'GeneratedComInterfaceType' does not support the 'ComInterfaceType' value supplied to 'InterfaceTypeAttribute' on the same type |  |  | `error` |
| [SYSLIB1096](#syslib1096-convert-to-generatedcominterface) | Convert to 'GeneratedComInterface' |  | yes | `suggestion` |
| [SYSLIB1097](#syslib1097-add-generatedcomclassattribute-to-enable-passing-objects-of-this-type-to-com) | Add 'GeneratedComClassAttribute' to enable passing objects of this type to COM |  | yes | `suggestion` |
| [SYSLIB1098](#syslib1098-net-com-hosting-with-enablecomhosting-does-not-support-interfaces-with-the-generatedcominterfaceattribute) | .NET COM hosting with 'EnableComHosting' does not support interfaces with the 'GeneratedComInterfaceAttribute' |  |  | `warning` |
| [SYSLIB1099](#syslib1099-com-interop-apis-on-systemruntimeinteropservicesmarshal-do-not-support-source-generated-com) | COM Interop APIs on 'System.Runtime.InteropServices.Marshal' do not support source-generated COM |  |  | `warning` |
<!-- index:end -->

## SYSLIB1045: Convert to 'GeneratedRegexAttribute'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1045)

Reports a `Regex` built from constant arguments, which can be generated at compile time instead. Generated regexes start faster, work with trimming and can be stepped through in the debugger.

**Breaks the rule**

```csharp
using System.Text.RegularExpressions;

public static class OrderNumber
{
    public static bool IsValid(string text) => Regex.IsMatch(text, "^[A-Z]{2}-[0-9]+$");
}
```

**Fixed**

```csharp
using System.Text.RegularExpressions;

public static partial class OrderNumber
{
    public static bool IsValid(string text) => MyRegex().IsMatch(text);

    [GeneratedRegex("^[A-Z]{2}-[0-9]+$")]
    private static partial Regex MyRegex();
}
```

## SYSLIB1054: Use 'LibraryImportAttribute' instead of 'DllImportAttribute' to generate P/Invoke marshalling code at compile time

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1054)

Reports a `[DllImport]` method that `[LibraryImport]` could handle by generating the marshalling code at compile time. The generated code works with trimming and Native AOT, but the project must allow unsafe code.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public static class NativeMethods
{
    [DllImport("libc")]
    public static extern int getpid();
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public static partial class NativeMethods
{
    [LibraryImport("libc")]
    public static partial int getpid();
}
```

## SYSLIB1055: Invalid 'CustomMarshallerAttribute' usage

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1055)

Reports a `[CustomMarshaller]` attribute whose managed type is null or an open generic that does not match the marshaller's own type parameters. Only relevant to code that writes custom interop marshallers.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record struct Handle<T>(int Value);

[CustomMarshaller(typeof(Handle<>), MarshalMode.Default, typeof(HandleMarshaller))]
public static class HandleMarshaller
{
    public static int ConvertToUnmanaged(Handle<string> managed) => managed.Value;
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record struct Handle<T>(int Value);

[CustomMarshaller(typeof(Handle<string>), MarshalMode.Default, typeof(HandleMarshaller))]
public static class HandleMarshaller
{
    public static int ConvertToUnmanaged(Handle<string> managed) => managed.Value;
}
```

## SYSLIB1056: Specified marshaller type is invalid

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1056)

Reports a custom marshaller whose native representation is not an unmanaged type, so it cannot be passed to native code. Only relevant to code that writes custom interop marshallers.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.ManagedToUnmanagedIn, typeof(OrderIdMarshaller))]
public static class OrderIdMarshaller
{
    public static string ConvertToUnmanaged(OrderId managed) => managed.Value.ToString();
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.ManagedToUnmanagedIn, typeof(OrderIdMarshaller))]
public static class OrderIdMarshaller
{
    public static int ConvertToUnmanaged(OrderId managed) => managed.Value;
}
```

## SYSLIB1057: Marshaller type does not have the required shape

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1057)

Reports a custom marshaller that lacks the methods its declared marshal mode needs. The fixer adds stubs that throw `NotImplementedException`, so the bodies still have to be written.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.ManagedToUnmanagedIn, typeof(OrderIdMarshaller))]
public static class OrderIdMarshaller
{
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.ManagedToUnmanagedIn, typeof(OrderIdMarshaller))]
public static class OrderIdMarshaller
{
    public static int ConvertToUnmanaged(OrderId managed) => managed.Value;
}
```

## SYSLIB1058: Invalid 'NativeMarshallingAttribute' usage

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1058)

Reports a `[NativeMarshalling]` attribute that points to a type which is not declared as a marshaller for the annotated type. Only relevant to code that writes custom interop marshallers.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices.Marshalling;

[NativeMarshalling(typeof(OrderIdMarshaller))]
public record OrderId(int Value);

public static class OrderIdMarshaller
{
    public static int ConvertToUnmanaged(OrderId managed) => managed.Value;
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices.Marshalling;

[NativeMarshalling(typeof(OrderIdMarshaller))]
public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.Default, typeof(OrderIdMarshaller))]
public static class OrderIdMarshaller
{
    public static int ConvertToUnmanaged(OrderId managed) => managed.Value;
}
```

## SYSLIB1060: Specified marshaller type is invalid

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1060)

Reports a custom marshaller that is neither a static class nor a struct, or a stateful one used in a mode that forbids state. Only relevant to code that writes custom interop marshallers.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.Default, typeof(OrderIdMarshaller))]
public class OrderIdMarshaller
{
    public static int ConvertToUnmanaged(OrderId managed) => managed.Value;
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.Default, typeof(OrderIdMarshaller))]
public static class OrderIdMarshaller
{
    public static int ConvertToUnmanaged(OrderId managed) => managed.Value;
}
```

## SYSLIB1061: Marshaller type has incompatible method signatures

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1061)

Reports a custom marshaller whose methods disagree about the native type, such as converting to `int` but back from `long`. Only relevant to code that writes custom interop marshallers.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.Default, typeof(OrderIdMarshaller))]
public static class OrderIdMarshaller
{
    public static int ConvertToUnmanaged(OrderId managed) => managed.Value;

    public static OrderId ConvertToManaged(long unmanaged) => new((int)unmanaged);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices.Marshalling;

public record OrderId(int Value);

[CustomMarshaller(typeof(OrderId), MarshalMode.Default, typeof(OrderIdMarshaller))]
public static class OrderIdMarshaller
{
    public static int ConvertToUnmanaged(OrderId managed) => managed.Value;

    public static OrderId ConvertToManaged(int unmanaged) => new(unmanaged);
}
```

## SYSLIB1090: 'GeneratedComInterfaceType' does not support the 'ComInterfaceType' value supplied to 'InterfaceTypeAttribute' on the same type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1090)

Reports a `[GeneratedComInterface]` declared as a dual or `IDispatch` interface, which the COM source generator does not support. Only `IUnknown`-based interfaces can be generated.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.Marshalling;

[GeneratedComInterface]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
[InterfaceType(ComInterfaceType.InterfaceIsDual)]
public partial interface IOrderPrinter
{
    void Print(int orderId);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.Marshalling;

[GeneratedComInterface]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
[InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
public partial interface IOrderPrinter
{
    void Print(int orderId);
}
```

## SYSLIB1096: Convert to 'GeneratedComInterface'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1096)

Reports a `[ComImport]` interface that `[GeneratedComInterface]` could handle by generating the marshalling code at compile time. The two COM systems do not mix, so convert related interfaces together.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

[ComImport]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
[InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
public interface IOrderPrinter
{
    void Print(int orderId);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.Marshalling;

[GeneratedComInterface]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
[InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
public partial interface IOrderPrinter
{
    void Print(int orderId);
}
```

## SYSLIB1097: Add 'GeneratedComClassAttribute' to enable passing objects of this type to COM

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1097)

Reports a class that implements a `[GeneratedComInterface]` interface without `[GeneratedComClass]`. Objects of the class cannot be passed to COM until the attribute is added.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.Marshalling;

[GeneratedComInterface]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
public partial interface IOrderPrinter
{
    void Print(int orderId);
}

public class OrderPrinter : IOrderPrinter
{
    public void Print(int orderId) => Console.WriteLine(orderId);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.Marshalling;

[GeneratedComInterface]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
public partial interface IOrderPrinter
{
    void Print(int orderId);
}

[GeneratedComClass]
public partial class OrderPrinter : IOrderPrinter
{
    public void Print(int orderId) => Console.WriteLine(orderId);
}
```

## SYSLIB1098: .NET COM hosting with 'EnableComHosting' does not support interfaces with the 'GeneratedComInterfaceAttribute'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1098)

Reports a COM-visible class that implements a `[GeneratedComInterface]` interface in a project with `EnableComHosting`. That hosting only supports the runtime's built-in COM interop.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.Marshalling;

[GeneratedComInterface]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
public partial interface IOrderPrinter
{
    void Print(int orderId);
}

[ComVisible(true)]
[Guid("0c7f1c52-3b0a-4d0e-8a53-7a1c1d3d9b22")]
public class OrderPrinter : IOrderPrinter
{
    public void Print(int orderId) => Console.WriteLine(orderId);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

[ComVisible(true)]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
[InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
public interface IOrderPrinter
{
    void Print(int orderId);
}

[ComVisible(true)]
[Guid("0c7f1c52-3b0a-4d0e-8a53-7a1c1d3d9b22")]
public class OrderPrinter : IOrderPrinter
{
    public void Print(int orderId) => Console.WriteLine(orderId);
}
```

## SYSLIB1099: COM Interop APIs on 'System.Runtime.InteropServices.Marshal' do not support source-generated COM

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/syslib-diagnostics/syslib1099)

Reports a `Marshal` COM method or a cast that mixes the runtime's built-in COM interop with source-generated COM types. The two systems do not share wrappers, so the call fails at runtime.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.Marshalling;

[GeneratedComInterface]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
public partial interface IOrderPrinter
{
    void Print(int orderId);
}

public static class PrinterInterop
{
    public static nint GetPointer(IOrderPrinter printer) =>
        Marshal.GetComInterfaceForObject(printer, typeof(IOrderPrinter));
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.Marshalling;

[GeneratedComInterface]
[Guid("5a4b9f0e-6f1d-4c55-9d0c-2f6b1f7f3a11")]
public partial interface IOrderPrinter
{
    void Print(int orderId);
}

public static class PrinterInterop
{
    public static unsafe nint GetPointer(IOrderPrinter printer) =>
        (nint)ComInterfaceMarshaller<IOrderPrinter>.ConvertToUnmanaged(printer);
}
```

# xUnit rules

<!-- source:start -->
Describes **xunit.analyzers 2.4.0**.
<!-- source:end -->

The rules of `xunit.analyzers`, which the `xunit` and `xunit.v3` packages bring with them. Every test project that uses xUnit already has the analyzers; this package's blanket switches them off. `dotnet format analyzers` applies the fixes.

[About these documents](README.md)

<!-- index:start -->
0 of 115 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [xUnit1000](#xunit1000-test-classes-must-be-public) | Test classes must be public |  | yes | `error` |
| [xUnit1001](#xunit1001-fact-methods-cannot-have-parameters) | Fact methods cannot have parameters |  | yes | `error` |
| [xUnit1002](#xunit1002-test-methods-cannot-have-multiple-fact-or-theory-attributes) | Test methods cannot have multiple Fact or Theory attributes |  | yes | `error` |
| [xUnit1003](#xunit1003-theory-methods-must-have-test-data) | Theory methods must have test data |  | yes | `error` |
| [xUnit1004](#xunit1004-test-methods-should-not-be-skipped) | Test methods should not be skipped |  | yes | `suggestion` |
| [xUnit1005](#xunit1005-fact-methods-should-not-have-test-data) | Fact methods should not have test data |  | yes | `warning` |
| [xUnit1006](#xunit1006-theory-methods-should-have-parameters) | Theory methods should have parameters |  | yes | `warning` |
| [xUnit1007](#xunit1007-classdata-must-point-at-a-valid-class) | ClassData must point at a valid class |  |  | `error` |
| [xUnit1008](#xunit1008-test-data-attribute-should-only-be-used-on-a-theory) | Test data attribute should only be used on a Theory |  | yes | `warning` |
| [xUnit1009](#xunit1009-inlinedata-values-must-match-the-number-of-method-parameters) | InlineData values must match the number of method parameters |  | yes | `error` |
| [xUnit1010](#xunit1010-the-value-is-not-convertible-to-the-method-parameter-type) | The value is not convertible to the method parameter type |  |  | `error` |
| [xUnit1011](#xunit1011-there-is-no-matching-method-parameter) | There is no matching method parameter |  | yes | `error` |
| [xUnit1012](#xunit1012-null-should-only-be-used-for-nullable-parameters) | Null should only be used for nullable parameters |  | yes | `warning` |
| [xUnit1013](#xunit1013-public-method-should-be-marked-as-test) | Public method should be marked as test |  | yes | `warning` |
| [xUnit1014](#xunit1014-memberdata-should-use-nameof-operator-for-member-name) | MemberData should use nameof operator for member name |  | yes | `warning` |
| [xUnit1015](#xunit1015-memberdata-must-reference-an-existing-member) | MemberData must reference an existing member |  |  | `error` |
| [xUnit1016](#xunit1016-memberdata-must-reference-a-public-member) | MemberData must reference a public member |  | yes | `error` |
| [xUnit1017](#xunit1017-memberdata-must-reference-a-static-member) | MemberData must reference a static member |  | yes | `error` |
| [xUnit1018](#xunit1018-memberdata-must-reference-a-valid-member-kind) | MemberData must reference a valid member kind |  |  | `error` |
| [xUnit1019](#xunit1019-memberdata-must-reference-a-member-providing-a-valid-data-type) | MemberData must reference a member providing a valid data type |  | yes | `error` |
| [xUnit1020](#xunit1020-memberdata-must-reference-a-property-with-a-public-getter) | MemberData must reference a property with a public getter |  |  | `error` |
| [xUnit1021](#xunit1021-memberdata-should-not-have-parameters-if-the-referenced-member-is-not-a-method) | MemberData should not have parameters if the referenced member is not a method |  | yes | `warning` |
| [xUnit1022](#xunit1022-theory-methods-cannot-have-a-parameter-array) | Theory methods cannot have a parameter array |  |  | `error` |
| [xUnit1023](#xunit1023-theory-methods-cannot-have-default-parameter-values) | Theory methods cannot have default parameter values |  | yes | `error` |
| [xUnit1024](#xunit1024-test-methods-cannot-have-overloads) | Test methods cannot have overloads |  |  | `error` |
| [xUnit1025](#xunit1025-inlinedata-should-be-unique-within-the-theory-it-belongs-to) | InlineData should be unique within the Theory it belongs to |  | yes | `warning` |
| [xUnit1026](#xunit1026-theory-methods-should-use-all-of-their-parameters) | Theory methods should use all of their parameters |  |  | `warning` |
| [xUnit1027](#xunit1027-collection-definition-classes-must-be-public) | Collection definition classes must be public |  | yes | `error` |
| [xUnit1028](#xunit1028-test-method-must-have-valid-return-type) | Test method must have valid return type |  |  | `error` |
| [xUnit1029](#xunit1029-local-functions-cannot-be-test-functions) | Local functions cannot be test functions |  | yes | `error` |
| [xUnit1030](#xunit1030-do-not-call-configureawaitfalse-in-test-method) | Do not call ConfigureAwait(false) in test method |  | yes | `warning` |
| [xUnit1031](#xunit1031-do-not-use-blocking-task-operations-in-test-method) | Do not use blocking task operations in test method |  |  | `warning` |
| [xUnit1032](#xunit1032-test-classes-cannot-be-nested-within-a-generic-class) | Test classes cannot be nested within a generic class |  |  | `error` |
| [xUnit1033](#xunit1033-test-classes-decorated-with-xuniticlassfixturetfixture-or-xuniticollectionfixturetfixture-should-add-a-constructor-argument-of-type-tfixture) | Test classes decorated with 'Xunit.IClassFixture\<TFixture\>' or 'Xunit.ICollectionFixture\<TFixture\>' should add a constructor argument of type TFixture |  |  | `suggestion` |
| [xUnit1034](#xunit1034-null-should-only-be-used-for-nullable-parameters) | Null should only be used for nullable parameters |  | yes | `warning` |
| [xUnit1035](#xunit1035-the-value-is-not-convertible-to-the-method-parameter-type) | The value is not convertible to the method parameter type |  |  | `error` |
| [xUnit1036](#xunit1036-there-is-no-matching-method-parameter) | There is no matching method parameter |  | yes | `error` |
| [xUnit1037](#xunit1037-there-are-fewer-arguments-than-required-by-the-parameters-of-the-test-method) | There are fewer arguments than required by the parameters of the test method |  |  | `error` |
| [xUnit1038](#xunit1038-there-are-more-arguments-than-allowed-by-the-parameters-of-the-test-method) | There are more arguments than allowed by the parameters of the test method |  |  | `error` |
| [xUnit1039](#xunit1039-the-theory-argument-type-is-not-compatible-with-the-type-of-the-corresponding-test-method-parameter) | The theory argument type is not compatible with the type of the corresponding test method parameter |  |  | `error` |
| [xUnit1040](#xunit1040-the-theory-argument-type-is-nullable-while-the-type-of-the-corresponding-test-method-parameter-is-not) | The theory argument type is nullable, while the type of the corresponding test method parameter is not |  |  | `warning` |
| [xUnit1041](#xunit1041-fixture-arguments-to-test-classes-must-have-fixture-sources) | Fixture arguments to test classes must have fixture sources |  |  | `warning` |
| [xUnit1042](#xunit1042-the-member-referenced-by-the-memberdata-attribute-returns-untyped-data-rows) | The member referenced by the MemberData attribute returns untyped data rows |  |  | `suggestion` |
| [xUnit1043](#xunit1043-constructors-on-classes-derived-from-factattribute-must-be-public-when-used-on-test-methods) | Constructors on classes derived from FactAttribute must be public when used on test methods |  |  | `error` |
| [xUnit1044](#xunit1044-avoid-using-theorydata-type-arguments-that-are-not-serializable) | Avoid using TheoryData type arguments that are not serializable |  |  | `suggestion` |
| [xUnit1045](#xunit1045-avoid-using-theorydata-type-arguments-that-might-not-be-serializable) | Avoid using TheoryData type arguments that might not be serializable |  |  | `suggestion` |
| [xUnit1046](#xunit1046-avoid-using-theorydatarow-arguments-that-are-not-serializable) | Avoid using TheoryDataRow arguments that are not serializable |  |  | `suggestion` |
| [xUnit1047](#xunit1047-avoid-using-theorydatarow-arguments-that-might-not-be-serializable) | Avoid using TheoryDataRow arguments that might not be serializable |  |  | `suggestion` |
| [xUnit1048](#xunit1048-avoid-using-async-void-for-test-methods-as-it-is-deprecated-in-xunitnet-v3) | Avoid using 'async void' for test methods as it is deprecated in xUnit.net v3 |  | yes | `warning` |
| [xUnit1049](#xunit1049-do-not-use-async-void-for-test-methods-as-it-is-no-longer-supported) | Do not use 'async void' for test methods as it is no longer supported |  | yes | `error` |
| [xUnit1050](#xunit1050-the-class-referenced-by-the-classdata-attribute-returns-untyped-data-rows) | The class referenced by the ClassData attribute returns untyped data rows |  |  | `suggestion` |
| [xUnit1051](#xunit1051-calls-to-methods-which-accept-cancellationtoken-should-use-testcontextcurrentcancellationtoken) | Calls to methods which accept CancellationToken should use TestContext.Current.CancellationToken |  | yes | `warning` |
| [xUnit1052](#xunit1052-avoid-using-theorydata-with-types-that-implement-itheorydatarow) | Avoid using 'TheoryData\<...\>' with types that implement 'ITheoryDataRow' |  | yes | `warning` |
| [xUnit1053](#xunit1053-the-static-member-used-as-theory-data-must-be-statically-initialized) | The static member used as theory data must be statically initialized |  |  | `warning` |
| [xUnit1054](#xunit1054-properties-used-for-conditional-skipping-must-be-public-static-and-return-bool) | Properties used for conditional skipping must be public, static, and return bool |  |  | `error` |
| [xUnit1055](#xunit1055-conditional-skipping-cannot-set-both-skipunless-and-skipwhen) | Conditional skipping cannot set both SkipUnless and SkipWhen |  |  | `error` |
| [xUnit1056](#xunit1056-type-must-have-a-single-public-non-static-constructor) | Type must have a single public non-static constructor |  |  | `error` |
| [xUnit1057](#xunit1057-type-must-be-public-or-internal) | Type must be public or internal |  |  | `error` |
| [xUnit1058](#xunit1058-generic-collection-definitions-are-not-supported-in-native-aot) | Generic collection definitions are not supported in Native AOT |  |  | `error` |
| [xUnit1059](#xunit1059-test-classes-may-not-be-decorated-with-icollectionfixture) | Test classes may not be decorated with ICollectionFixture\<\> |  |  | `warning` |
| [xUnit1060](#xunit1060-cultured-test-methods-must-have-at-least-one-culture) | Cultured test methods must have at least one culture |  |  | `error` |
| [xUnit1061](#xunit1061-fact-methods-cannot-be-generic) | Fact methods cannot be generic |  |  | `error` |
| [xUnit1062](#xunit1062-theory-methods-cannot-be-generic-in-native-aot) | Theory methods cannot be generic in Native AOT |  |  | `error` |
| [xUnit1063](#xunit1063-test-classes-cannot-be-an-open-generic-type) | Test classes cannot be an open generic type |  |  | `error` |
| [xUnit1064](#xunit1064-theory-parameter-cannot-use-params-modifier-in-native-aot) | Theory parameter cannot use params modifier in Native AOT |  |  | `error` |
| [xUnit1065](#xunit1065-memberdata-method-is-ambiguous) | MemberData method is ambiguous |  |  | `error` |
| [xUnit1066](#xunit1066-memberdata-parameter-cannot-use-params-modifier-in-native-aot) | MemberData parameter cannot use params modifier in Native AOT |  |  | `error` |
| [xUnit1067](#xunit1067-there-is-no-matching-memberdata-method-argument) | There is no matching MemberData method argument |  |  | `error` |
| [xUnit1068](#xunit1068-memberdata-cannot-point-to-an-open-generic-type) | MemberData cannot point to an open generic type |  |  | `error` |
| [xUnit1069](#xunit1069-test-methods-with-a-timeout-should-reference-testcontextcurrentcancellationtoken) | Test methods with a Timeout should reference TestContext.Current.CancellationToken |  |  | `warning` |
| [xUnit1070](#xunit1070-cultured-test-methods-cannot-have-null-cultures) | Cultured test methods cannot have null cultures |  |  | `error` |
| [xUnit1071](#xunit1071-cultured-test-methods-should-not-have-duplicate-cultures) | Cultured test methods should not have duplicate cultures |  |  | `warning` |
| [xUnit1072](#xunit1072-test-methods-from-referenced-assemblies-are-not-supported-in-native-aot) | Test methods from referenced assemblies are not supported in Native AOT |  |  | `warning` |
| [xUnit1073](#xunit1073-collection-definition-is-never-used) | Collection definition is never used |  |  | `warning` |
| [xUnit2000](#xunit2000-constants-and-literals-should-be-the-expected-argument) | Constants and literals should be the expected argument |  | yes | `warning` |
| [xUnit2001](#xunit2001-do-not-use-invalid-equality-check) | Do not use invalid equality check |  | yes | `silent` |
| [xUnit2002](#xunit2002-do-not-use-null-check-on-value-type) | Do not use null check on value type |  | yes | `warning` |
| [xUnit2003](#xunit2003-do-not-use-equality-check-to-test-for-null-value) | Do not use equality check to test for null value |  | yes | `warning` |
| [xUnit2004](#xunit2004-do-not-use-equality-check-to-test-for-boolean-conditions) | Do not use equality check to test for boolean conditions |  | yes | `warning` |
| [xUnit2005](#xunit2005-do-not-use-identity-check-on-value-type) | Do not use identity check on value type |  | yes | `warning` |
| [xUnit2006](#xunit2006-do-not-use-invalid-string-equality-check) | Do not use invalid string equality check |  | yes | `warning` |
| [xUnit2007](#xunit2007-do-not-use-typeof-expression-to-check-the-type) | Do not use typeof expression to check the type |  | yes | `warning` |
| [xUnit2008](#xunit2008-do-not-use-boolean-check-to-match-on-regular-expressions) | Do not use boolean check to match on regular expressions |  | yes | `warning` |
| [xUnit2009](#xunit2009-do-not-use-boolean-check-to-check-for-substrings) | Do not use boolean check to check for substrings |  | yes | `warning` |
| [xUnit2010](#xunit2010-do-not-use-boolean-check-to-check-for-string-equality) | Do not use boolean check to check for string equality |  | yes | `warning` |
| [xUnit2011](#xunit2011-do-not-use-empty-collection-check) | Do not use empty collection check |  | yes | `warning` |
| [xUnit2012](#xunit2012-do-not-use-boolean-check-to-check-if-a-value-exists-in-a-collection) | Do not use boolean check to check if a value exists in a collection |  | yes | `warning` |
| [xUnit2013](#xunit2013-do-not-use-equality-check-to-check-for-collection-size) | Do not use equality check to check for collection size |  | yes | `warning` |
| [xUnit2014](#xunit2014-do-not-use-throws-check-to-check-for-asynchronously-thrown-exception) | Do not use throws check to check for asynchronously thrown exception |  |  | `error` |
| [xUnit2015](#xunit2015-do-not-use-typeof-expression-to-check-the-exception-type) | Do not use typeof expression to check the exception type |  | yes | `warning` |
| [xUnit2016](#xunit2016-keep-precision-in-the-allowed-range-when-asserting-equality-of-doubles-or-decimals) | Keep precision in the allowed range when asserting equality of doubles or decimals |  | yes | `error` |
| [xUnit2017](#xunit2017-do-not-use-contains-to-check-if-a-value-exists-in-a-collection) | Do not use Contains() to check if a value exists in a collection |  | yes | `warning` |
| [xUnit2018](#xunit2018-do-not-compare-an-objects-exact-type-to-an-abstract-class-or-interface) | Do not compare an object's exact type to an abstract class or interface |  | yes | `warning` |
| [xUnit2020](#xunit2020-do-not-use-always-failing-boolean-assertions) | Do not use always-failing boolean assertions |  | yes | `warning` |
| [xUnit2021](#xunit2021-async-assertions-should-be-awaited) | Async assertions should be awaited |  |  | `error` |
| [xUnit2022](#xunit2022-boolean-assertions-should-not-be-negated) | Boolean assertions should not be negated |  | yes | `suggestion` |
| [xUnit2023](#xunit2023-do-not-use-collection-methods-for-single-item-collections) | Do not use collection methods for single-item collections |  |  | `suggestion` |
| [xUnit2024](#xunit2024-do-not-use-boolean-asserts-for-simple-equality-tests) | Do not use boolean asserts for simple equality tests |  | yes | `suggestion` |
| [xUnit2025](#xunit2025-the-boolean-assertion-statement-can-be-simplified) | The boolean assertion statement can be simplified |  | yes | `suggestion` |
| [xUnit2026](#xunit2026-comparison-of-sets-must-be-done-with-iequalitycomparer) | Comparison of sets must be done with IEqualityComparer |  |  | `warning` |
| [xUnit2027](#xunit2027-comparison-of-sets-to-linear-containers-have-undefined-results) | Comparison of sets to linear containers have undefined results |  |  | `warning` |
| [xUnit2028](#xunit2028-do-not-use-assertempty-or-assertnotempty-with-problematic-types) | Do not use Assert.Empty or Assert.NotEmpty with problematic types |  |  | `warning` |
| [xUnit2029](#xunit2029-do-not-use-assertempty-to-check-if-a-value-does-not-exist-in-a-collection) | Do not use Assert.Empty to check if a value does not exist in a collection |  | yes | `warning` |
| [xUnit2030](#xunit2030-do-not-use-assertnotempty-to-check-if-a-value-exists-in-a-collection) | Do not use Assert.NotEmpty to check if a value exists in a collection |  | yes | `warning` |
| [xUnit2031](#xunit2031-do-not-use-where-clause-with-assertsingle) | Do not use Where clause with Assert.Single |  | yes | `warning` |
| [xUnit2032](#xunit2032-type-assertions-based-on-assignable-from-are-confusingly-named) | Type assertions based on 'assignable from' are confusingly named |  | yes | `suggestion` |
| [xUnit2033](#xunit2033-use-the-assertion-return-value-instead-of-re-deriving-it) | Use the assertion return value instead of re-deriving it |  | yes | `suggestion` |
| [xUnit3000](#xunit3000-classes-which-cross-appdomain-boundaries-must-derive-directly-or-indirectly-from-longlivedmarshalbyrefobject) | Classes which cross AppDomain boundaries must derive directly or indirectly from LongLivedMarshalByRefObject |  | yes | `error` |
| [xUnit3001](#xunit3001-classes-that-are-marked-as-serializable-or-created-by-the-test-framework-at-runtime-must-have-a-public-parameterless-constructor) | Classes that are marked as serializable (or created by the test framework at runtime) must have a public parameterless constructor |  | yes | `error` |
| [xUnit3002](#xunit3002-classes-which-are-json-serializable-should-not-be-tested-for-their-concrete-type) | Classes which are JSON serializable should not be tested for their concrete type |  |  | `warning` |
| [xUnit3003](#xunit3003-classes-which-extend-factattribute-directly-or-indirectly-should-provide-a-public-constructor-for-source-information) | Classes which extend FactAttribute (directly or indirectly) should provide a public constructor for source information |  |  | `warning` |
| [xUnit3004](#xunit3004-the-given-type-is-missing-a-required-interface-implementation) | The given type is missing a required interface implementation |  |  | `error` |
| [xUnit3005](#xunit3005-type-must-have-an-appropriate-non-obsolete-public-constructor) | Type must have an appropriate non-obsolete public constructor |  |  | `error` |
| [xUnit3006](#xunit3006-test-case-implementation-must-be-serializable) | Test case implementation must be serializable |  |  | `error` |
| [xUnit3007](#xunit3007-test-case-implementation-might-not-be-serializable) | Test case implementation might not be serializable |  |  | `warning` |
<!-- index:end -->

## xUnit1000: Test classes must be public

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1000)

A non-public test class is not discovered, so its tests silently never run.

**Breaks the rule**

```csharp
using Xunit;

class OrderTests
{
    [Fact]
    public void New_order_is_unpaid() => Assert.False(new Order().IsPaid);
}

public record Order(bool IsPaid = false);
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_order_is_unpaid() => Assert.False(new Order().IsPaid);
}

public record Order(bool IsPaid = false);
```

## xUnit1001: Fact methods cannot have parameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1001)

A `[Fact]` has no source for argument values, so one with parameters fails at run time. Either remove the parameters or make it a `[Theory]` with data; the code fix changes the attribute but adds no data.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public void Doubling_is_adding_twice(int price)
    {
        Assert.Equal(price + price, price * 2);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Doubling_is_adding_twice(int price)
    {
        Assert.Equal(price + price, price * 2);
    }
}
```

## xUnit1002: Test methods cannot have multiple Fact or Theory attributes

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1002)

A test method may carry only one attribute derived from `[Fact]`, and `[Theory]` is one of them. With two, the framework cannot tell which applies.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    [Theory]
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1003: Theory methods must have test data

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1003)

A `[Theory]` with no data attribute has nothing to run and fails with "No data found". The code fix turns it into a `[Fact]`, which only suits a method without parameters.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1004: Test methods should not be skipped

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1004)

Reports an unconditional `Skip`, which tends to outlive the reason it was added. Enforcing it means a skipped test needs a suppression, and the code fix simply starts running the test again.

**Breaks the rule**

```csharp
using Xunit;

public class ClockTests
{
    [Fact(Skip = "Flaky on CI")]
    public void Utc_has_no_offset() => Assert.Equal(TimeSpan.Zero, DateTimeOffset.UtcNow.Offset);
}
```

**Fixed**

```csharp
using Xunit;

public class ClockTests
{
    [Fact]
    public void Utc_has_no_offset() => Assert.Equal(TimeSpan.Zero, DateTimeOffset.UtcNow.Offset);
}
```

## xUnit1005: Fact methods should not have test data

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1005)

A `[Fact]` ignores data attributes, so the rows never reach the test. The method was probably meant to be a `[Theory]`.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    [InlineData(5)]
    [InlineData(10)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    [InlineData(10)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1006: Theory methods should have parameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1006)

A `[Theory]` without parameters cannot receive its data, so it is a `[Fact]` in disguise.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Theory]
    public void New_list_is_empty() => Assert.Empty(new List<string>());
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<string>());
}
```

## xUnit1007: ClassData must point at a valid class

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1007)

The framework creates the `[ClassData]` type itself, so it needs a public parameterless constructor and must yield theory rows. The message also asks for a public class, but the analyzer accepts an internal one.

**Breaks the rule**

```csharp
using Xunit;

public class PriceCases : TheoryData<int>
{
    public PriceCases(int lowest) => Add(lowest);
}

public class PriceTests
{
    [Theory]
    [ClassData(typeof(PriceCases))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceCases : TheoryData<int>
{
    public PriceCases() => Add(5);
}

public class PriceTests
{
    [Theory]
    [ClassData(typeof(PriceCases))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1008: Test data attribute should only be used on a Theory

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1008)

Data attributes on a method with no `[Theory]` do nothing, and the method never runs as a test.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1009: InlineData values must match the number of method parameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1009)

An `[InlineData]` row with fewer values than the method has required parameters fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5, 10)]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

## xUnit1010: The value is not convertible to the method parameter type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1010)

Attribute arguments are untyped, so the compiler accepts an `[InlineData]` value the parameter cannot hold and the row fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData("five")]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1011: There is no matching method parameter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1011)

An `[InlineData]` row with more values than the method has parameters fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5, 10)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1012: Null should only be used for nullable parameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1012)

Reports `null` in `[InlineData]` for a parameter that is not nullable, a mismatch the compiler's own nullable analysis cannot see through an attribute.

**Breaks the rule**

```csharp
using Xunit;

public class NameTests
{
    [Theory]
    [InlineData(null)]
    public void Missing_name_is_blank(string name) => Assert.True(string.IsNullOrWhiteSpace(name));
}
```

**Fixed**

```csharp
using Xunit;

public class NameTests
{
    [Theory]
    [InlineData(null)]
    public void Missing_name_is_blank(string? name) => Assert.True(string.IsNullOrWhiteSpace(name));
}
```

## xUnit1013: Public method should be marked as test

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1013)

A public method with no test attribute in a test class is usually a forgotten `[Fact]`, so the test never runs. Helper methods have to be made non-public.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public void Doubles_the_price() => Assert.Equal(10, 5 * 2);

    public void Halves_the_price() => Assert.Equal(5, 10 / 2);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public void Doubles_the_price() => Assert.Equal(10, 5 * 2);

    [Fact]
    public void Halves_the_price() => Assert.Equal(5, 10 / 2);
}
```

## xUnit1014: MemberData should use nameof operator for member name

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1014)

A member name written as a string is missed by a rename and only fails when the theory runs. `nameof` makes the compiler check it.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData("Prices")]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1015: MemberData must reference an existing member

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1015)

`[MemberData]` naming a member that does not exist fails at run time. It also catches `nameof` pointing at a member of another type when `MemberType` is missing.

**Breaks the rule**

```csharp
using Xunit;

public static class SharedCases
{
    public static TheoryData<int> Prices => [5, 10];
}

public class PriceTests
{
    [Theory]
    [MemberData(nameof(SharedCases.Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public static class SharedCases
{
    public static TheoryData<int> Prices => [5, 10];
}

public class PriceTests
{
    [Theory]
    [MemberData(nameof(SharedCases.Prices), MemberType = typeof(SharedCases))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1016: MemberData must reference a public member

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1016)

The framework only looks for public members when it resolves `[MemberData]`, so a private data source fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    private static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1017: MemberData must reference a static member

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1017)

Theory data is read before any test class instance exists, so a non-static `[MemberData]` source fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1018: MemberData must reference a valid member kind

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1018)

`[MemberData]` can only read a property, field or method. Naming anything else, such as a nested type, compiles through `nameof` but fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class RegionTests
{
    public enum Region { France, Spain }

    [Theory]
    [MemberData(nameof(Region))]
    public void Region_is_defined(Region region) => Assert.True(Enum.IsDefined(region));
}
```

**Fixed**

```csharp
using Xunit;

public class RegionTests
{
    public enum Region { France, Spain }

    public static TheoryData<Region> Regions => [.. Enum.GetValues<Region>()];

    [Theory]
    [MemberData(nameof(Regions))]
    public void Region_is_defined(Region region) => Assert.True(Enum.IsDefined(region));
}
```

## xUnit1019: MemberData must reference a member providing a valid data type

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1019)

A `[MemberData]` source must yield rows (`TheoryData<>`, `object[]` or, in v3, `ITheoryDataRow`), not bare values. The code fix changes only the declared type, so the body still needs editing.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static IEnumerable<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1020: MemberData must reference a property with a public getter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1020)

The framework reads a `[MemberData]` property through its public getter, so one that is missing or non-public fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices { private get; set; } = [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices { get; set; } = [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1021: MemberData should not have parameters if the referenced member is not a method

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1021)

Extra `[MemberData]` arguments are only passed to a method, so on a property or field they are ignored.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices), 3)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1022: Theory methods cannot have a parameter array

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1022)

Theories could not take a `params` array before xUnit 2.2. Only relevant to v2 projects older than that, so enforcing it does nothing on a current version.

**Note:** The rule never reports on xUnit 2.2 or later, where `params` arrays are supported.

**Breaks the rule**

```csharp
using Xunit;

public class BasketTests
{
    [Theory]
    [InlineData(5, 10)]
    public void Prices_are_positive(params int[] prices) => Assert.All(prices, price => Assert.True(price > 0));
}
```

**Fixed**

```csharp
using Xunit;

public class BasketTests
{
    [Theory]
    [InlineData(new[] { 5, 10 })]
    public void Prices_are_positive(int[] prices) => Assert.All(prices, price => Assert.True(price > 0));
}
```

## xUnit1023: Theory methods cannot have default parameter values

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1023)

Theories could not use default parameter values before xUnit 2.2. Only relevant to v2 projects older than that, so enforcing it does nothing on a current version.

**Note:** The rule never reports on xUnit 2.2 or later, where default parameter values are supported.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Price_covers_quantity(int price, int quantity = 1) => Assert.True(price >= quantity);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5, 1)]
    public void Price_covers_quantity(int price, int quantity) => Assert.True(price >= quantity);
}
```

## xUnit1024: Test methods cannot have overloads

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1024)

Test methods that share a name, including one inherited from a base class, are not supported as overloads and are ambiguous in results and filters. There is no code fix, so rename one.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public void Price_is_positive() => Assert.True(5 > 0);

    [Theory]
    [InlineData(10)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public void Default_price_is_positive() => Assert.True(5 > 0);

    [Theory]
    [InlineData(10)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1025: InlineData should be unique within the Theory it belongs to

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1025)

Two identical `[InlineData]` rows run the same case twice and produce tests with the same identity. Usually a copy-paste slip where one value should have changed.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1026: Theory methods should use all of their parameters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1026)

A theory parameter the body never reads means the rows vary something the test does not check. Parameters named as discards (`_`, `_1`) are exempt.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5, 10)]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(10, price * 2);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [InlineData(5, 10)]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

## xUnit1027: Collection definition classes must be public

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- **Mutually exclusive with:** [CA1515: Consider making public types internal](CA.md#ca1515-consider-making-public-types-internal), because in a test project that builds an executable, one wants a collection definition class internal and the other wants it public
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1027)

The framework ignores a collection definition that is not public, so the fixtures it declares are never supplied.

**Breaks the rule**

```csharp
using Xunit;

[CollectionDefinition("Database")]
class DatabaseCollection : ICollectionFixture<DatabaseFixture>
{
}

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

**Fixed**

```csharp
using Xunit;

[CollectionDefinition("Database")]
public class DatabaseCollection : ICollectionFixture<DatabaseFixture>
{
}

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

## xUnit1028: Test method must have valid return type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1028)

The framework supports only `void`, `Task` and, in v3, `ValueTask` test methods, so any other return type fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public int Doubles_the_price()
    {
        var total = 5 * 2;
        Assert.Equal(10, total);
        return total;
    }
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public void Doubles_the_price()
    {
        var total = 5 * 2;
        Assert.Equal(10, total);
    }
}
```

## xUnit1029: Local functions cannot be test functions

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1029)

Test discovery does not see local functions, so a `[Fact]` on one never runs. The code fix only removes the attribute, so move the function to a method if it was meant to be a test.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public void Doubles_the_price()
    {
        AssertDoubled(5, 10);

        [Fact]
        void AssertDoubled(int price, int expected) => Assert.Equal(expected, price * 2);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Fact]
    public void Doubles_the_price()
    {
        AssertDoubled(5, 10);

        void AssertDoubled(int price, int expected) => Assert.Equal(expected, price * 2);
    }
}
```

## xUnit1030: Do not call ConfigureAwait(false) in test method

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1030)

After `ConfigureAwait(false)` the rest of the test runs on the thread pool, outside xUnit's limit on parallel tests. Conflicts with CA2007, which asks for `ConfigureAwait` everywhere; turn that off in test projects.

**Breaks the rule**

```csharp
using Xunit;

public class CatalogueTests
{
    [Fact]
    public async Task Load_returns_items()
    {
        var items = await LoadAsync().ConfigureAwait(false);
        Assert.NotEmpty(items);
    }

    private static Task<string[]> LoadAsync() => Task.FromResult(new[] { "Lamp" });
}
```

**Fixed**

```csharp
using Xunit;

public class CatalogueTests
{
    [Fact]
    public async Task Load_returns_items()
    {
        var items = await LoadAsync();
        Assert.NotEmpty(items);
    }

    private static Task<string[]> LoadAsync() => Task.FromResult(new[] { "Lamp" });
}
```

## xUnit1031: Do not use blocking task operations in test method

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1031)

Blocking on a task with `.Result`, `.Wait()` or `GetAwaiter().GetResult()` in a test can deadlock, because xUnit limits the threads tests run on. Applies only inside test methods.

**Breaks the rule**

```csharp
using Xunit;

public class CatalogueTests
{
    [Fact]
    public void Load_returns_items()
    {
        var items = LoadAsync().Result;
        Assert.NotEmpty(items);
    }

    private static Task<string[]> LoadAsync() => Task.FromResult(new[] { "Lamp" });
}
```

**Fixed**

```csharp
using Xunit;

public class CatalogueTests
{
    [Fact]
    public async Task Load_returns_items()
    {
        var items = await LoadAsync();
        Assert.NotEmpty(items);
    }

    private static Task<string[]> LoadAsync() => Task.FromResult(new[] { "Lamp" });
}
```

## xUnit1032: Test classes cannot be nested within a generic class

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1032)

The framework cannot supply type arguments for the outer class, so tests nested in a generic type never run.

**Breaks the rule**

```csharp
using Xunit;

public class Repository<T>
{
    public class SaveTests
    {
        [Fact]
        public void New_list_is_empty() => Assert.Empty(new List<string>());
    }
}
```

**Fixed**

```csharp
using Xunit;

public class Repository<T>
{
}

public class SaveTests
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<string>());
}
```

## xUnit1033: Test classes decorated with 'Xunit.IClassFixture\<TFixture\>' or 'Xunit.ICollectionFixture\<TFixture\>' should add a constructor argument of type TFixture

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1033)

A test class that declares a fixture but never takes it in its constructor may have forgotten to use it. Noisy where the fixture exists only for its setup and teardown, which is legitimate.

**Breaks the rule**

```csharp
using Xunit;

public class OrderStoreTests : IClassFixture<DatabaseFixture>
{
    [Fact]
    public void Uses_memory_database() => Assert.Contains("memory", new DatabaseFixture().ConnectionString);
}

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

**Fixed**

```csharp
using Xunit;

public class OrderStoreTests : IClassFixture<DatabaseFixture>
{
    private readonly DatabaseFixture _database;

    public OrderStoreTests(DatabaseFixture database) => _database = database;

    [Fact]
    public void Uses_memory_database() => Assert.Contains("memory", _database.ConnectionString);
}

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

## xUnit1034: Null should only be used for nullable parameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1034)

The counterpart of xUnit1012 for arguments `[MemberData]` passes to a data method: `null` for a non-nullable parameter, which the compiler cannot see.

**Breaks the rule**

```csharp
using Xunit;

public class NameTests
{
    public static TheoryData<string> Names(string first, string second) => [first, first + second];

    [Theory]
    [MemberData(nameof(Names), "Ada", null)]
    public void Name_is_present(string name) => Assert.NotEmpty(name);
}
```

**Fixed**

```csharp
using Xunit;

public class NameTests
{
    public static TheoryData<string> Names(string first, string? second) => [first, first + second];

    [Theory]
    [MemberData(nameof(Names), "Ada", null)]
    public void Name_is_present(string name) => Assert.NotEmpty(name);
}
```

## xUnit1035: The value is not convertible to the method parameter type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1035)

The counterpart of xUnit1010 for arguments `[MemberData]` passes to a data method: a value the parameter cannot hold compiles, then fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> PricesFrom(int lowest) => [lowest, lowest + 1];

    [Theory]
    [MemberData(nameof(PricesFrom), "five")]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> PricesFrom(int lowest) => [lowest, lowest + 1];

    [Theory]
    [MemberData(nameof(PricesFrom), 5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1036: There is no matching method parameter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1036)

The counterpart of xUnit1011 for arguments `[MemberData]` passes to a data method: with too many, the method cannot be called and the test fails.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> PricesFrom(int lowest) => [lowest, lowest + 1];

    [Theory]
    [MemberData(nameof(PricesFrom), 5, 10)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> PricesFrom(int lowest) => [lowest, lowest + 1];

    [Theory]
    [MemberData(nameof(PricesFrom), 5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1037: There are fewer arguments than required by the parameters of the test method

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1037)

Typed theory data with fewer type arguments than the method has parameters fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => new() { 5 };

    [Theory]
    [MemberData(nameof(Prices))]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int, int> Prices => new() { { 5, 10 } };

    [Theory]
    [MemberData(nameof(Prices))]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

## xUnit1038: There are more arguments than allowed by the parameters of the test method

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1038)

Typed theory data with more type arguments than the method has parameters fails at run time.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int, int> Prices => new() { { 5, 10 } };

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => new() { 5 };

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1039: The theory argument type is not compatible with the type of the corresponding test method parameter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1039)

Typed theory data whose type argument does not fit the test method's parameter fails at run time with a type mismatch.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<string> Prices => ["5", "10"];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices => [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1040: The theory argument type is nullable, while the type of the corresponding test method parameter is not

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1040)

Typed theory data allows `null` where the test method's parameter does not, a mismatch the compiler cannot see through the attribute.

**Breaks the rule**

```csharp
using Xunit;

public class NameTests
{
    public static TheoryData<string?> Names => ["", null];

    [Theory]
    [MemberData(nameof(Names))]
    public void Missing_name_is_blank(string name) => Assert.True(string.IsNullOrWhiteSpace(name));
}
```

**Fixed**

```csharp
using Xunit;

public class NameTests
{
    public static TheoryData<string?> Names => ["", null];

    [Theory]
    [MemberData(nameof(Names))]
    public void Missing_name_is_blank(string? name) => Assert.True(string.IsNullOrWhiteSpace(name));
}
```

## xUnit1041: Fixture arguments to test classes must have fixture sources

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1041)

A constructor argument that no class, collection or assembly fixture supplies makes every test in the class fail. Disable it if a third-party library supplies fixtures, because the analyzer does not know about those.

**Breaks the rule**

```csharp
using Xunit;

public class OrderStoreTests(DatabaseFixture database)
{
    [Fact]
    public void Uses_memory_database() => Assert.Contains("memory", database.ConnectionString);
}

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

**Fixed**

```csharp
using Xunit;

public class OrderStoreTests(DatabaseFixture database) : IClassFixture<DatabaseFixture>
{
    [Fact]
    public void Uses_memory_database() => Assert.Contains("memory", database.ConnectionString);
}

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

## xUnit1042: The member referenced by the MemberData attribute returns untyped data rows

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1042)

`object[]` rows let a wrong count or type through to run time, while `TheoryData<>` or v3's `TheoryDataRow<>` is checked by the compiler and by xUnit1037 to xUnit1040. No code fix, so an older suite needs editing by hand.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static IEnumerable<object[]> Prices => [[5, 10], [7, 14]];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int, int> Prices => new() { { 5, 10 }, { 7, 14 } };

    [Theory]
    [MemberData(nameof(Prices))]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

## xUnit1043: Constructors on classes derived from FactAttribute must be public when used on test methods

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1043)

The compiler allows an internal constructor on a custom `[Fact]` attribute, but the framework requires a public one.

**Breaks the rule**

```csharp
using Xunit;

public sealed class SlowFactAttribute : FactAttribute
{
    internal SlowFactAttribute() => Timeout = 60_000;
}

public class PriceTests
{
    [SlowFact]
    public void Doubles_the_price() => Assert.Equal(10, 5 * 2);
}
```

**Fixed**

```csharp
using Xunit;

public sealed class SlowFactAttribute : FactAttribute
{
    public SlowFactAttribute() => Timeout = 60_000;
}

public class PriceTests
{
    [SlowFact]
    public void Doubles_the_price() => Assert.Equal(10, 5 * 2);
}
```

## xUnit1044: Avoid using TheoryData type arguments that are not serializable

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1044)

Test Explorer cannot list or run rows individually when a `TheoryData<>` type argument is known not to be serializable. The tests still run, so this is about tooling; pass simple values or implement `IXunitSerializable`.

**Breaks the rule**

```csharp
using Xunit;

public sealed record Order(int Quantity);

public class OrderTests
{
    public static TheoryData<Order> Orders => [new Order(1), new Order(2)];

    [Theory]
    [MemberData(nameof(Orders))]
    public void Order_has_items(Order order) => Assert.True(order.Quantity > 0);
}
```

**Fixed**

```csharp
using Xunit;

public sealed record Order(int Quantity);

public class OrderTests
{
    public static TheoryData<int> Quantities => [1, 2];

    [Theory]
    [MemberData(nameof(Quantities))]
    public void Order_has_items(int quantity) => Assert.True(new Order(quantity).Quantity > 0);
}
```

## xUnit1045: Avoid using TheoryData type arguments that might not be serializable

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1045)

The weaker form of xUnit1044, for interfaces and unsealed types that might turn out to be serializable at run time. Noisier, because it reports most ordinary classes used as theory data.

**Breaks the rule**

```csharp
using Xunit;

public record Order(int Quantity);

public class OrderTests
{
    public static TheoryData<Order> Orders => [new Order(1), new Order(2)];

    [Theory]
    [MemberData(nameof(Orders))]
    public void Order_has_items(Order order) => Assert.True(order.Quantity > 0);
}
```

**Fixed**

```csharp
using Xunit;

public record Order(int Quantity);

public class OrderTests
{
    public static TheoryData<int> Quantities => [1, 2];

    [Theory]
    [MemberData(nameof(Quantities))]
    public void Order_has_items(int quantity) => Assert.True(new Order(quantity).Quantity > 0);
}
```

## xUnit1046: Avoid using TheoryDataRow arguments that are not serializable

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1046)

The same as xUnit1044 for values passed to a `TheoryDataRow`: Test Explorer cannot list the row individually. v3 only.

**Breaks the rule**

```csharp
using Xunit;

public sealed record Order(int Quantity);

public class OrderTests
{
    public static IEnumerable<TheoryDataRow<Order>> Orders => [new TheoryDataRow<Order>(new Order(1))];

    [Theory]
    [MemberData(nameof(Orders))]
    public void Order_has_items(Order order) => Assert.True(order.Quantity > 0);
}
```

**Fixed**

```csharp
using Xunit;

public sealed record Order(int Quantity);

public class OrderTests
{
    public static IEnumerable<TheoryDataRow<int>> Quantities => [new TheoryDataRow<int>(1)];

    [Theory]
    [MemberData(nameof(Quantities))]
    public void Order_has_items(int quantity) => Assert.True(new Order(quantity).Quantity > 0);
}
```

## xUnit1047: Avoid using TheoryDataRow arguments that might not be serializable

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1047)

The weaker form of xUnit1046, for interfaces and unsealed types that might turn out to be serializable at run time. v3 only.

**Breaks the rule**

```csharp
using Xunit;

public record Order(int Quantity);

public class OrderTests
{
    public static IEnumerable<TheoryDataRow<Order>> Orders => [new TheoryDataRow<Order>(new Order(1))];

    [Theory]
    [MemberData(nameof(Orders))]
    public void Order_has_items(Order order) => Assert.True(order.Quantity > 0);
}
```

**Fixed**

```csharp
using Xunit;

public record Order(int Quantity);

public class OrderTests
{
    public static IEnumerable<TheoryDataRow<int>> Quantities => [new TheoryDataRow<int>(1)];

    [Theory]
    [MemberData(nameof(Quantities))]
    public void Order_has_items(int quantity) => Assert.True(new Order(quantity).Quantity > 0);
}
```

## xUnit1048: Avoid using 'async void' for test methods as it is deprecated in xUnit.net v3

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1048)

xUnit v3 dropped support for `async void` tests, so this prepares a v2 project for the upgrade. v2 only; xUnit1049 is the v3 equivalent.

**Breaks the rule**

```csharp
using Xunit;

public class CatalogueTests
{
    [Fact]
    public async void Load_returns_items()
    {
        var items = await Task.FromResult(new[] { "Lamp" });
        Assert.NotEmpty(items);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class CatalogueTests
{
    [Fact]
    public async Task Load_returns_items()
    {
        var items = await Task.FromResult(new[] { "Lamp" });
        Assert.NotEmpty(items);
    }
}
```

## xUnit1049: Do not use 'async void' for test methods as it is no longer supported

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1049)

xUnit v3 does not support `async void` tests. v3 only; xUnit1048 is the v2 equivalent.

**Breaks the rule**

```csharp
using Xunit;

public class CatalogueTests
{
    [Fact]
    public async void Load_returns_items()
    {
        var items = await Task.FromResult(new[] { "Lamp" });
        Assert.NotEmpty(items);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class CatalogueTests
{
    [Fact]
    public async Task Load_returns_items()
    {
        var items = await Task.FromResult(new[] { "Lamp" });
        Assert.NotEmpty(items);
    }
}
```

## xUnit1050: The class referenced by the ClassData attribute returns untyped data rows

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1050)

The counterpart of xUnit1042 for `[ClassData]`: untyped rows hide a wrong count or type until run time. v3 only, because it asks for v3's `TheoryDataRow<>`.

**Breaks the rule**

```csharp
using System.Collections;
using Xunit;

public class PriceCases : IEnumerable<object[]>
{
    public IEnumerator<object[]> GetEnumerator()
    {
        yield return [5, 10];
    }

    IEnumerator IEnumerable.GetEnumerator() => GetEnumerator();
}

public class PriceTests
{
    [Theory]
    [ClassData(typeof(PriceCases))]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

**Fixed**

```csharp
using System.Collections;
using Xunit;

public class PriceCases : IEnumerable<TheoryDataRow<int, int>>
{
    public IEnumerator<TheoryDataRow<int, int>> GetEnumerator()
    {
        yield return new(5, 10);
    }

    IEnumerator IEnumerable.GetEnumerator() => GetEnumerator();
}

public class PriceTests
{
    [Theory]
    [ClassData(typeof(PriceCases))]
    public void Doubles_the_price(int price, int expected) => Assert.Equal(expected, price * 2);
}
```

## xUnit1051: Calls to methods which accept CancellationToken should use TestContext.Current.CancellationToken

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1051)

Without the test's cancellation token, a cancelled or timed-out test keeps running until its slowest call finishes. v3 only, and it reports every call with a token overload, so expect many hits in an async suite; the code fix handles them.

**Breaks the rule**

```csharp
using Xunit;

public class ExportTests
{
    [Fact]
    public async Task Export_writes_header()
    {
        var export = await File.ReadAllTextAsync("export.csv");
        Assert.StartsWith("Id,Total", export);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class ExportTests
{
    [Fact]
    public async Task Export_writes_header()
    {
        var export = await File.ReadAllTextAsync("export.csv", TestContext.Current.CancellationToken);
        Assert.StartsWith("Id,Total", export);
    }
}
```

## xUnit1052: Avoid using 'TheoryData\<...\>' with types that implement 'ITheoryDataRow'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1052)

`TheoryData<>` wraps each value in a row itself, so giving it rows as values is not supported. Return the rows in an ordinary collection; v3 only.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<TheoryDataRow<int>> Prices => [new TheoryDataRow<int>(5)];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static IEnumerable<TheoryDataRow<int>> Prices => [new TheoryDataRow<int>(5)];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1053: The static member used as theory data must be statically initialized

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1053)

A `[MemberData]` field or property that is never assigned is `null` when the framework reads it, so the theory has no rows.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices { get; set; }

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices { get; set; } = [5, 10];

    [Theory]
    [MemberData(nameof(Prices))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1054: Properties used for conditional skipping must be public, static, and return bool

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1054)

`SkipWhen` and `SkipUnless` name a property by string, and the framework can only read one that is public, static and returns `bool`. v3 only.

**Breaks the rule**

```csharp
using Xunit;

public class PathTests
{
    private static bool IsWindows => OperatingSystem.IsWindows();

    [Fact(Skip = "Unix paths only", SkipWhen = nameof(IsWindows))]
    public void Root_is_slash() => Assert.Equal("/", Path.GetPathRoot("/etc"));
}
```

**Fixed**

```csharp
using Xunit;

public class PathTests
{
    public static bool IsWindows => OperatingSystem.IsWindows();

    [Fact(Skip = "Unix paths only", SkipWhen = nameof(IsWindows))]
    public void Root_is_slash() => Assert.Equal("/", Path.GetPathRoot("/etc"));
}
```

## xUnit1055: Conditional skipping cannot set both SkipUnless and SkipWhen

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1055)

`SkipWhen` and `SkipUnless` are mutually exclusive, so setting both is an error. Combine the conditions in one property; v3 only.

**Breaks the rule**

```csharp
using Xunit;

public class PathTests
{
    public static bool IsWindows => OperatingSystem.IsWindows();
    public static bool IsLinux => OperatingSystem.IsLinux();

    [Fact(Skip = "Linux only", SkipWhen = nameof(IsWindows), SkipUnless = nameof(IsLinux))]
    public void Root_is_slash() => Assert.Equal("/", Path.GetPathRoot("/etc"));
}
```

**Fixed**

```csharp
using Xunit;

public class PathTests
{
    public static bool IsLinux => OperatingSystem.IsLinux();

    [Fact(Skip = "Linux only", SkipUnless = nameof(IsLinux))]
    public void Root_is_slash() => Assert.Equal("/", Path.GetPathRoot("/etc"));
}
```

## xUnit1056: Type must have a single public non-static constructor

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1056)

The framework creates test classes and fixtures itself, so with several public constructors, or none, it cannot choose one.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    private readonly int _price;

    public PriceTests() : this(5) { }

    public PriceTests(int price) => _price = price;

    [Fact]
    public void Price_is_positive() => Assert.True(_price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    private readonly int _price;

    public PriceTests() => _price = 5;

    [Fact]
    public void Price_is_positive() => Assert.True(_price > 0);
}
```

## xUnit1057: Type must be public or internal

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1057)

Code generated for Native AOT must be able to name the fixtures, attributes and data classes a test uses, so they cannot be private. Native AOT mode of v3 only; v2 and ordinary v3 allow private types.

**Note:** Example not verified against the analyzer: the rule only runs in projects that reference xUnit v3's Native AOT packages, which the checker does not have.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [MemberData(nameof(Cases.Prices), MemberType = typeof(Cases))]
    public void Price_is_positive(int price) => Assert.True(price > 0);

    private static class Cases
    {
        public static TheoryData<int> Prices => [5, 10];
    }
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [Theory]
    [MemberData(nameof(Cases.Prices), MemberType = typeof(Cases))]
    public void Price_is_positive(int price) => Assert.True(price > 0);

    internal static class Cases
    {
        public static TheoryData<int> Prices => [5, 10];
    }
}
```

## xUnit1058: Generic collection definitions are not supported in Native AOT

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1058)

A generic collection definition has to be closed by reflection, which Native AOT does not have. Native AOT mode of v3 only.

**Note:** Example not verified against the analyzer: the rule only runs in projects that reference xUnit v3's Native AOT packages, which the checker does not have.

**Breaks the rule**

```csharp
using Xunit;

[CollectionDefinition]
public class StoreCollection<T> : ICollectionFixture<StoreFixture<T>>
{
}

public class StoreFixture<T>
{
    public List<T> Items { get; } = [];
}
```

**Fixed**

```csharp
using Xunit;

[CollectionDefinition]
public class StoreCollection : ICollectionFixture<StoreFixture<int>>
{
}

public class StoreFixture<T>
{
    public List<T> Items { get; } = [];
}
```

## xUnit1059: Test classes may not be decorated with ICollectionFixture\<\>

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1059)

`ICollectionFixture<>` counts only on a collection definition class. On a test class it is ignored, so the fixture is never created; usually `IClassFixture<>` was meant.

**Breaks the rule**

```csharp
using Xunit;

public class OrderStoreTests : ICollectionFixture<DatabaseFixture>
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<string>());
}

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

**Fixed**

```csharp
using Xunit;

public class OrderStoreTests : IClassFixture<DatabaseFixture>
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<string>());
}

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

## xUnit1060: Cultured test methods must have at least one culture

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1060)

A cultured test runs once per listed culture, so an empty list means it silently never runs. v3 only.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [CulturedFact([])]
    public void Price_round_trips() => Assert.Equal(1.5m, decimal.Parse(1.5m.ToString()));
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [CulturedFact(["en-GB", "fr-FR"])]
    public void Price_round_trips() => Assert.Equal(1.5m, decimal.Parse(1.5m.ToString()));
}
```

## xUnit1061: Fact methods cannot be generic

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1061)

A `[Fact]` has no data from which to work out a type argument, so a generic one cannot run.

**Breaks the rule**

```csharp
using Xunit;

public class ListTests
{
    [Fact]
    public void New_list_is_empty<T>() => Assert.Empty(new List<T>());
}
```

**Fixed**

```csharp
using Xunit;

public class ListTests
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<int>());
}
```

## xUnit1062: Theory methods cannot be generic in Native AOT

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1062)

Working out a generic theory's type argument from its data needs reflection that Native AOT does not have. Native AOT mode of v3 only; ordinary v3 supports generic theories.

**Note:** Example not verified against the analyzer: the rule only runs in projects that reference xUnit v3's Native AOT packages, which the checker does not have.

**Breaks the rule**

```csharp
using Xunit;

public class FormatTests
{
    [Theory]
    [InlineData(5)]
    [InlineData(10L)]
    public void Value_has_text<T>(T value) => Assert.NotEmpty($"{value}");
}
```

**Fixed**

```csharp
using Xunit;

public class FormatTests
{
    [Theory]
    [InlineData(5)]
    [InlineData(10L)]
    public void Value_has_text(long value) => Assert.NotEmpty($"{value}");
}
```

## xUnit1063: Test classes cannot be an open generic type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1063)

The framework cannot choose a type argument for a generic test class. Mark a shared base class `abstract`, or make the class non-generic.

**Breaks the rule**

```csharp
using Xunit;

public class ListTests<T>
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<T>());
}

public class IntListTests : ListTests<int>
{
}
```

**Fixed**

```csharp
using Xunit;

public abstract class ListTests<T>
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<T>());
}

public class IntListTests : ListTests<int>
{
}
```

## xUnit1064: Theory parameter cannot use params modifier in Native AOT

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1064)

Packing loose values into a `params` array needs reflection that Native AOT does not have. Native AOT mode of v3 only; ordinary v3 supports it.

**Note:** Example not verified against the analyzer: the rule only runs in projects that reference xUnit v3's Native AOT packages, which the checker does not have.

**Breaks the rule**

```csharp
using Xunit;

public class BasketTests
{
    [Theory]
    [InlineData(15, 5, 10)]
    public void Total_adds_prices(int total, params int[] prices) => Assert.Equal(total, prices.Sum());
}
```

**Fixed**

```csharp
using Xunit;

public class BasketTests
{
    [Theory]
    [InlineData(15, new[] { 5, 10 })]
    public void Total_adds_prices(int total, int[] prices) => Assert.Equal(total, prices.Sum());
}
```

## xUnit1065: MemberData method is ambiguous

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1065)

When several overloads of a `[MemberData]` method accept the same arguments, the framework cannot choose one. Under Native AOT any overload is reported, not just an ambiguous one.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices(int lowest, int step = 1) => [lowest, lowest + step];
    public static TheoryData<int> Prices(int lowest, string unit = "GBP") => [lowest + unit.Length];

    [Theory]
    [MemberData(nameof(Prices), 5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Prices(int lowest, int step = 1) => [lowest, lowest + step];
    public static TheoryData<int> PricesInUnit(int lowest, string unit = "GBP") => [lowest + unit.Length];

    [Theory]
    [MemberData(nameof(Prices), 5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1066: MemberData parameter cannot use params modifier in Native AOT

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1066)

The counterpart of xUnit1064 for a `[MemberData]` method: Native AOT cannot pack loose arguments into its `params` array. Native AOT mode of v3 only.

**Note:** Example not verified against the analyzer: the rule only runs in projects that reference xUnit v3's Native AOT packages, which the checker does not have.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Scaled(params int[] scales) => [.. scales.Select(scale => 5 * scale)];

    [Theory]
    [MemberData(nameof(Scaled), 1, 2)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> Scaled(int[] scales) => [.. scales.Select(scale => 5 * scale)];

    [Theory]
    [MemberData(nameof(Scaled), new[] { 1, 2 })]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1067: There is no matching MemberData method argument

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1067)

A `[MemberData]` method with a required parameter cannot be called when the attribute supplies no argument for it.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> PricesFrom(int lowest) => [lowest, lowest + 1];

    [Theory]
    [MemberData(nameof(PricesFrom))]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    public static TheoryData<int> PricesFrom(int lowest) => [lowest, lowest + 1];

    [Theory]
    [MemberData(nameof(PricesFrom), 5)]
    public void Price_is_positive(int price) => Assert.True(price > 0);
}
```

## xUnit1068: MemberData cannot point to an open generic type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1068)

Data declared in an open generic class has to be closed by reflection, which Native AOT does not have. Native AOT mode of v3 only.

**Note:** Example not verified against the analyzer: the rule only runs in projects that reference xUnit v3's Native AOT packages, which the checker does not have.

**Breaks the rule**

```csharp
using Xunit;

public abstract class ListTests<T>
{
    public static TheoryData<int> Sizes => [0, 5];

    [Theory]
    [MemberData(nameof(Sizes))]
    public void Capacity_is_kept(int size) => Assert.Equal(size, new List<T>(size).Capacity);
}
```

**Fixed**

```csharp
using Xunit;

public static class ListCases
{
    public static TheoryData<int> Sizes => [0, 5];
}

public abstract class ListTests<T>
{
    [Theory]
    [MemberData(nameof(ListCases.Sizes), MemberType = typeof(ListCases))]
    public void Capacity_is_kept(int size) => Assert.Equal(size, new List<T>(size).Capacity);
}
```

## xUnit1069: Test methods with a Timeout should reference TestContext.Current.CancellationToken

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1069)

A timeout only signals the test's cancellation token, so a test that ignores it keeps running after the limit. v3 only.

**Breaks the rule**

```csharp
using Xunit;

public class ExportTests
{
    [Fact(Timeout = 1000)]
    public async Task Export_finishes()
    {
        await Task.Delay(100);
        Assert.True(true);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class ExportTests
{
    [Fact(Timeout = 1000)]
    public async Task Export_finishes()
    {
        await Task.Delay(100, TestContext.Current.CancellationToken);
        Assert.True(true);
    }
}
```

## xUnit1070: Cultured test methods cannot have null cultures

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1070)

Every entry in a cultured test's list must be a culture name, so `null` makes discovery of the test fail. v3 only.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [CulturedFact(["en-GB", null])]
    public void Price_round_trips() => Assert.Equal(1.5m, decimal.Parse(1.5m.ToString()));
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [CulturedFact(["en-GB", "fr-FR"])]
    public void Price_round_trips() => Assert.Equal(1.5m, decimal.Parse(1.5m.ToString()));
}
```

## xUnit1071: Cultured test methods should not have duplicate cultures

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1071)

Listing a culture twice runs the same case twice and gives both the same identity. Names are compared ignoring case; v3 only.

**Breaks the rule**

```csharp
using Xunit;

public class PriceTests
{
    [CulturedFact(["en-GB", "fr-FR", "en-gb"])]
    public void Price_round_trips() => Assert.Equal(1.5m, decimal.Parse(1.5m.ToString()));
}
```

**Fixed**

```csharp
using Xunit;

public class PriceTests
{
    [CulturedFact(["en-GB", "fr-FR"])]
    public void Price_round_trips() => Assert.Equal(1.5m, decimal.Parse(1.5m.ToString()));
}
```

## xUnit1072: Test methods from referenced assemblies are not supported in Native AOT

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1072)

Native AOT finds tests by generating code from source, so a test inherited from a compiled library is not run. Native AOT mode of v3 only.

**Note:** Example not verified against the analyzer: the rule only runs in projects that reference xUnit v3's Native AOT packages, which the checker does not have.

**Breaks the rule**

```csharp
using Shared.Testing;

public class OrderStoreTests : StoreTestsBase
{
}
```

**Fixed**

```csharp
using Xunit;

public abstract class StoreTestsBase
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<string>());
}

public class OrderStoreTests : StoreTestsBase
{
}
```

## xUnit1073: Collection definition is never used

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit1073)

A collection definition no test refers to is either left over or, worse, misspelt in a `[Collection]` attribute, so its fixtures are not shared as intended. Reported by a build but possibly not live in the editor.

**Breaks the rule**

```csharp
using Xunit;

[CollectionDefinition("Database")]
public class DatabaseCollection
{
}

[Collection("Databse")]
public class OrderStoreTests
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<string>());
}
```

**Fixed**

```csharp
using Xunit;

[CollectionDefinition("Database")]
public class DatabaseCollection
{
}

[Collection("Database")]
public class OrderStoreTests
{
    [Fact]
    public void New_list_is_empty() => Assert.Empty(new List<string>());
}
```

## xUnit2000: Constants and literals should be the expected argument

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2000)

The first argument of an equality assertion is reported as the expected value, so swapping them makes the failure message state the wrong thing.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Total_is_doubled()
    {
        var total = 5 * 2;
        Assert.Equal(total, 10);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Total_is_doubled()
    {
        var total = 5 * 2;
        Assert.Equal(10, total);
    }
}
```

## xUnit2001: Do not use invalid equality check

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2001)

`Assert.Equals` and `Assert.ReferenceEquals` are the methods inherited from `object`, hidden so nobody mistakes them for assertions. Current xUnit marks them obsolete as an error, so the build already fails and the rule mainly offers the code fix.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Total_is_doubled()
    {
        var total = 5 * 2;
        Assert.Equals(10, total);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Total_is_doubled()
    {
        var total = 5 * 2;
        Assert.Equal(10, total);
    }
}
```

## xUnit2002: Do not use null check on value type

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2002)

A value type can never be `null`, so the assertion checks nothing.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Quantity_is_positive()
    {
        var quantity = 5;
        Assert.NotNull(quantity);
        Assert.True(quantity > 0);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Quantity_is_positive()
    {
        var quantity = 5;
        Assert.True(quantity > 0);
    }
}
```

## xUnit2003: Do not use equality check to test for null value

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2003)

`Assert.Null` and `Assert.NotNull` state the intent directly where `Assert.Equal(null, ...)` does not.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Missing_key_has_no_value()
    {
        var value = new Dictionary<string, string>().GetValueOrDefault("missing");
        Assert.Equal(null, value);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Missing_key_has_no_value()
    {
        var value = new Dictionary<string, string>().GetValueOrDefault("missing");
        Assert.Null(value);
    }
}
```

## xUnit2004: Do not use equality check to test for boolean conditions

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2004)

`Assert.True` and `Assert.False` state the intent directly where comparing with a `bool` literal does not.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_order_is_unpaid()
    {
        var isPaid = new Queue<string>().Any();
        Assert.Equal(false, isPaid);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_order_is_unpaid()
    {
        var isPaid = new Queue<string>().Any();
        Assert.False(isPaid);
    }
}
```

## xUnit2005: Do not use identity check on value type

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2005)

`Assert.Same` on a value type boxes both arguments into separate objects, so it always fails and `Assert.NotSame` always passes.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Total_is_doubled()
    {
        var total = 5 * 2;
        Assert.Same(10, total);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Total_is_doubled()
    {
        var total = 5 * 2;
        Assert.Equal(10, total);
    }
}
```

## xUnit2006: Do not use invalid string equality check

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2006)

`Assert.Equal<string>` picks the general overload, while the string overload shows where two strings differ. `Assert.StrictEqual` on strings is reported too.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Name_is_trimmed()
    {
        var name = " Ada ".Trim();
        Assert.Equal<string>("Ada", name);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Name_is_trimmed()
    {
        var name = " Ada ".Trim();
        Assert.Equal("Ada", name);
    }
}
```

## xUnit2007: Do not use typeof expression to check the type

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2007)

The generic overload is shorter and returns the value cast to the type, ready for the next assertion.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Value_is_text()
    {
        object value = "Ada";
        Assert.IsType(typeof(string), value);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Value_is_text()
    {
        object value = "Ada";
        Assert.IsType<string>(value);
    }
}
```

## xUnit2008: Do not use boolean check to match on regular expressions

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2008)

`Assert.Matches` reports the pattern and the text when it fails, where `Assert.True` reports only `False`.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Reference_has_digits()
    {
        var reference = "INV-" + 42;
        Assert.True(System.Text.RegularExpressions.Regex.IsMatch(reference, @"^INV-\d+$"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Reference_has_digits()
    {
        var reference = "INV-" + 42;
        Assert.Matches(@"^INV-\d+$", reference);
    }
}
```

## xUnit2009: Do not use boolean check to check for substrings

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2009)

`Assert.Contains`, `Assert.StartsWith` and `Assert.EndsWith` report both strings when they fail, where `Assert.True` reports only `False`.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Greeting_names_customer()
    {
        var greeting = "Hello, " + "Ada";
        Assert.True(greeting.Contains("Ada"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Greeting_names_customer()
    {
        var greeting = "Hello, " + "Ada";
        Assert.Contains("Ada", greeting);
    }
}
```

## xUnit2010: Do not use boolean check to check for string equality

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2010)

`Assert.Equal` reports both strings when it fails, where `Assert.True` reports only `False`.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Name_is_trimmed()
    {
        var name = " Ada ".Trim();
        Assert.True(string.Equals("Ada", name));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Name_is_trimmed()
    {
        var name = " Ada ".Trim();
        Assert.Equal("Ada", name);
    }
}
```

## xUnit2011: Do not use empty collection check

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2011)

`Assert.Collection` with no element inspectors only checks that the collection is empty, which `Assert.Empty` says plainly. It may also mean the inspectors were forgotten.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_basket_is_empty()
    {
        var basket = new List<string>();
        Assert.Collection(basket);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_basket_is_empty()
    {
        var basket = new List<string>();
        Assert.Empty(basket);
    }
}
```

## xUnit2012: Do not use boolean check to check if a value exists in a collection

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2012)

`Assert.Contains` and `Assert.DoesNotContain` show the collection when they fail, where `Assert.True(items.Any(...))` reports only `False`.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_a_lamp()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.True(basket.Any(item => item == "Lamp"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_a_lamp()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.Contains(basket, item => item == "Lamp");
    }
}
```

## xUnit2013: Do not use equality check to check for collection size

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2013)

`Assert.Empty`, `Assert.Single` and `Assert.NotEmpty` say what is meant when comparing a size with 0 or 1. Other sizes are not reported.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_basket_is_empty()
    {
        var basket = new List<string>();
        Assert.Equal(0, basket.Count);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_basket_is_empty()
    {
        var basket = new List<string>();
        Assert.Empty(basket);
    }
}
```

## xUnit2014: Do not use throws check to check for asynchronously thrown exception

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2014)

`Assert.Throws` does not await the task it is given, so it misses an exception thrown asynchronously. xUnit marks that overload obsolete as an error, so the build already fails and the rule mainly offers the code fix.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Missing_file_throws()
    {
        Assert.Throws<FileNotFoundException>(() => File.ReadAllTextAsync("missing.csv"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public async Task Missing_file_throws()
    {
        await Assert.ThrowsAsync<FileNotFoundException>(() => File.ReadAllTextAsync("missing.csv"));
    }
}
```

## xUnit2015: Do not use typeof expression to check the exception type

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2015)

The generic overload is shorter and returns the exception as its own type, ready for the next assertion.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Bad_number_throws()
    {
        Assert.Throws(typeof(FormatException), () => int.Parse("five"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Bad_number_throws()
    {
        Assert.Throws<FormatException>(() => int.Parse("five"));
    }
}
```

## xUnit2016: Keep precision in the allowed range when asserting equality of doubles or decimals

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2016)

The precision is passed to `Math.Round`, which accepts 0 to 15 for `double` and 0 to 28 for `decimal`. Anything else throws at run time.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Vat_is_a_fifth()
    {
        var vat = 10.0 * 0.2;
        Assert.Equal(2.0, vat, 16);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Vat_is_a_fifth()
    {
        var vat = 10.0 * 0.2;
        Assert.Equal(2.0, vat, 15);
    }
}
```

## xUnit2017: Do not use Contains() to check if a value exists in a collection

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2017)

`Assert.Contains` and `Assert.DoesNotContain` show the collection when they fail, where `Assert.True` reports only `False`.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_a_lamp()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.True(basket.Contains("Lamp"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_a_lamp()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.Contains("Lamp", basket);
    }
}
```

## xUnit2018: Do not compare an object's exact type to an abstract class or interface

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2018)

`Assert.IsType` compares exact types and no object's exact type is an interface or abstract class, so `IsType` always fails and `IsNotType` always passes.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Reader_is_disposable()
    {
        object reader = new StringReader("Id,Total");
        Assert.IsType<IDisposable>(reader);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Reader_is_disposable()
    {
        object reader = new StringReader("Id,Total");
        Assert.IsType<IDisposable>(reader, exactMatch: false);
    }
}
```

## xUnit2020: Do not use always-failing boolean assertions

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2020)

`Assert.Fail` says that reaching the line is the failure, where `Assert.True(false, ...)` disguises it as a check.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Region_is_known()
    {
        var region = "UK";
        if (region != "UK")
        {
            Assert.True(false, "Unknown region");
        }
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Region_is_known()
    {
        var region = "UK";
        if (region != "UK")
        {
            Assert.Fail("Unknown region");
        }
    }
}
```

## xUnit2021: Async assertions should be awaited

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2021)

An async assertion that is not awaited cannot fail the test, so the test passes whatever happens.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Missing_file_throws()
    {
        Assert.ThrowsAsync<FileNotFoundException>(() => File.ReadAllTextAsync("missing.csv"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public async Task Missing_file_throws()
    {
        await Assert.ThrowsAsync<FileNotFoundException>(() => File.ReadAllTextAsync("missing.csv"));
    }
}
```

## xUnit2022: Boolean assertions should not be negated

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2022)

A negated condition reads more directly as the opposite assertion.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_basket_has_no_items()
    {
        var hasItems = new List<string>().Any();
        Assert.True(!hasItems);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_basket_has_no_items()
    {
        var hasItems = new List<string>().Any();
        Assert.False(hasItems);
    }
}
```

## xUnit2023: Do not use collection methods for single-item collections

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2023)

`Assert.Single` returns the only item, so its checks can be ordinary statements instead of a lambda passed to `Assert.Collection`.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_holds_one_lamp()
    {
        var basket = new List<string> { "Lamp" };
        Assert.Collection(basket, item => Assert.Equal("Lamp", item));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_holds_one_lamp()
    {
        var basket = new List<string> { "Lamp" };
        var item = Assert.Single(basket);
        Assert.Equal("Lamp", item);
    }
}
```

## xUnit2024: Do not use boolean asserts for simple equality tests

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2024)

`Assert.Equal`, `Assert.Null` and their opposites show the actual value when they fail, where `Assert.True` reports only `False`. Applies to comparisons with a literal.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Total_is_doubled()
    {
        var total = 5 * 2;
        Assert.True(total == 10);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Total_is_doubled()
    {
        var total = 5 * 2;
        Assert.Equal(10, total);
    }
}
```

## xUnit2025: The boolean assertion statement can be simplified

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2025)

Comparing with a `bool` literal inside `Assert.True` or `Assert.False` adds nothing and can be confusing to read.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_basket_has_no_items()
    {
        var hasItems = new List<string>().Any();
        Assert.True(hasItems == false);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void New_basket_has_no_items()
    {
        var hasItems = new List<string>().Any();
        Assert.False(hasItems);
    }
}
```

## xUnit2026: Comparison of sets must be done with IEqualityComparer

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2026)

Sets find items by hash code, so comparing two with only an equality function can give inconsistent results. An `IEqualityComparer<T>` supplies both halves.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Tags_match_ignoring_case()
    {
        var expected = new HashSet<string> { "sale" };
        var actual = new HashSet<string> { "SALE" };

        Assert.Equal(expected, actual, (x, y) => string.Equals(x, y, StringComparison.OrdinalIgnoreCase));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Tags_match_ignoring_case()
    {
        var expected = new HashSet<string> { "sale" };
        var actual = new HashSet<string> { "SALE" };

        Assert.Equal(expected, actual, StringComparer.OrdinalIgnoreCase);
    }
}
```

## xUnit2027: Comparison of sets to linear containers have undefined results

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2027)

A set has no defined order, so comparing it with a list may pass or fail by luck; sort the set first. An array passed as the expected value is not reported, although the docs mention arrays.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Tags_are_kept()
    {
        var expected = new List<string> { "new", "sale" };
        var tags = new HashSet<string> { "sale", "new" };
        Assert.Equal(expected, tags);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Tags_are_kept()
    {
        var expected = new List<string> { "new", "sale" };
        var tags = new HashSet<string> { "sale", "new" };
        Assert.Equal(expected, tags.Order());
    }
}
```

## xUnit2028: Do not use Assert.Empty or Assert.NotEmpty with problematic types

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2028)

Enumerating a default `ArraySegment<T>` throws, and an empty `StringValues` converts to a null string, so `Assert.Empty` and `Assert.NotEmpty` misbehave on both. Applies only to those two types.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Default_segment_has_no_items()
    {
        var segment = default(ArraySegment<int>);
        Assert.Empty(segment);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Default_segment_has_no_items()
    {
        var segment = default(ArraySegment<int>);
        Assert.Equal(0, segment.Count);
    }
}
```

## xUnit2029: Do not use Assert.Empty to check if a value does not exist in a collection

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2029)

`Assert.DoesNotContain` states the intent and gives a more useful failure than filtering first and asserting on the remainder.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_no_chairs()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.Empty(basket.Where(item => item == "Chair"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_no_chairs()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.DoesNotContain(basket, item => item == "Chair");
    }
}
```

## xUnit2030: Do not use Assert.NotEmpty to check if a value exists in a collection

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2030)

`Assert.Contains` states the intent and gives a more useful failure than filtering first and asserting on the remainder.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_a_lamp()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.NotEmpty(basket.Where(item => item == "Lamp"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_a_lamp()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.Contains(basket, item => item == "Lamp");
    }
}
```

## xUnit2031: Do not use Where clause with Assert.Single

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2031)

`Assert.Single` has an overload that takes the filter, which is shorter and shows the intent.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_one_lamp()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.Single(basket.Where(item => item == "Lamp"));
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Basket_has_one_lamp()
    {
        var basket = new List<string> { "Lamp", "Desk" };
        Assert.Single(basket, item => item == "Lamp");
    }
}
```

## xUnit2032: Type assertions based on 'assignable from' are confusingly named

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2032)

`IsAssignableFrom` leaves the reader working out which type is assigned from which. `IsType` with `exactMatch: false` does the same check and says so.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Reader_is_disposable()
    {
        object reader = new StringReader("Id,Total");
        Assert.IsAssignableFrom<IDisposable>(reader);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Reader_is_disposable()
    {
        object reader = new StringReader("Id,Total");
        Assert.IsType<IDisposable>(reader, exactMatch: false);
    }
}
```

## xUnit2033: Use the assertion return value instead of re-deriving it

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit2033)

`Assert.Single`, `Assert.IsType` and similar return the value they checked, so casting or searching for it again repeats the work.

**Breaks the rule**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Value_is_a_greeting()
    {
        object value = "Hello, Ada";
        Assert.IsType<string>(value);
        Assert.StartsWith("Hello", (string)value);
    }
}
```

**Fixed**

```csharp
using Xunit;

public class OrderTests
{
    [Fact]
    public void Value_is_a_greeting()
    {
        object value = "Hello, Ada";
        var text = Assert.IsType<string>(value);
        Assert.StartsWith("Hello", text);
    }
}
```

## xUnit3000: Classes which cross AppDomain boundaries must derive directly or indirectly from LongLivedMarshalByRefObject

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit3000)

xUnit v2 on .NET Framework passes these objects between app domains, where a proxy expires after five minutes unless the class derives from `LongLivedMarshalByRefObject`. v2 only, and only for code that extends the framework.

**Breaks the rule**

```csharp
using Xunit.Abstractions;

public class ConsoleSink : IMessageSink
{
    public bool OnMessage(IMessageSinkMessage message)
    {
        Console.WriteLine(message);
        return true;
    }
}
```

**Fixed**

```csharp
using Xunit.Abstractions;

public class ConsoleSink : Xunit.LongLivedMarshalByRefObject, IMessageSink
{
    public bool OnMessage(IMessageSinkMessage message)
    {
        Console.WriteLine(message);
        return true;
    }
}
```

## xUnit3001: Classes that are marked as serializable (or created by the test framework at runtime) must have a public parameterless constructor

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit3001)

The framework creates serializable theory data and similar types itself before filling them in, so they need a public parameterless constructor. Without one, deserializing fails at run time.

**Breaks the rule**

```csharp
using Xunit.Sdk;

public class OrderCase : IXunitSerializable
{
    public OrderCase(int quantity) => Quantity = quantity;

    public int Quantity { get; private set; }

    public void Serialize(IXunitSerializationInfo info) => info.AddValue("quantity", Quantity);

    public void Deserialize(IXunitSerializationInfo info) => Quantity = info.GetValue<int>("quantity");
}
```

**Fixed**

```csharp
using Xunit.Sdk;

public class OrderCase : IXunitSerializable
{
    [Obsolete("Called by the de-serializer; should only be called by deriving classes for de-serialization purposes")]
    public OrderCase()
    {
    }

    public OrderCase(int quantity) => Quantity = quantity;

    public int Quantity { get; private set; }

    public void Serialize(IXunitSerializationInfo info) => info.AddValue("quantity", Quantity);

    public void Deserialize(IXunitSerializationInfo info) => Quantity = info.GetValue<int>("quantity");
}
```

## xUnit3002: Classes which are JSON serializable should not be tested for their concrete type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit3002)

xUnit's messages have different concrete types in the test process and in the runner, so a check for one of them can miss the other; test for the interface. v3 only, and only for code that extends the framework.

**Breaks the rule**

```csharp
using Xunit.Sdk;
using Xunit.v3;

public class ConsoleSink : IMessageSink
{
    public bool OnMessage(IMessageSinkMessage message)
    {
        if (message is TestFailed)
        {
            Console.WriteLine("Failed");
        }

        return true;
    }
}
```

**Fixed**

```csharp
using Xunit.Sdk;
using Xunit.v3;

public class ConsoleSink : IMessageSink
{
    public bool OnMessage(IMessageSinkMessage message)
    {
        if (message is ITestFailed)
        {
            Console.WriteLine("Failed");
        }

        return true;
    }
}
```

## xUnit3003: Classes which extend FactAttribute (directly or indirectly) should provide a public constructor for source information

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit3003)

A custom `[Fact]` attribute that does not pass on the caller's file and line leaves its tests without a source location in Test Explorer and `dotnet test`. v3 only.

**Breaks the rule**

```csharp
using Xunit;

public sealed class SlowFactAttribute : FactAttribute
{
    public SlowFactAttribute() => Timeout = 60_000;
}
```

**Fixed**

```csharp
using System.Runtime.CompilerServices;
using Xunit;

public sealed class SlowFactAttribute : FactAttribute
{
    public SlowFactAttribute(
        [CallerFilePath] string? sourceFilePath = null,
        [CallerLineNumber] int sourceLineNumber = -1)
        : base(sourceFilePath, sourceLineNumber) => Timeout = 60_000;
}
```

## xUnit3004: The given type is missing a required interface implementation

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit3004)

Assembly attributes such as `[TestCollectionOrderer]` take any `Type`, so the compiler accepts one that lacks the interface the framework needs. v3 only, and only for code that extends the framework.

**Breaks the rule**

```csharp
using Xunit;
using Xunit.Sdk;

[assembly: TestCollectionOrderer(typeof(NameOrderer))]

public class NameOrderer
{
    public IReadOnlyCollection<T> OrderTestCollections<T>(IReadOnlyCollection<T> testCollections)
        where T : ITestCollection =>
        [.. testCollections.OrderBy(collection => collection.TestCollectionDisplayName)];
}
```

**Fixed**

```csharp
using Xunit;
using Xunit.Sdk;
using Xunit.v3;

[assembly: TestCollectionOrderer(typeof(NameOrderer))]

public class NameOrderer : ITestCollectionOrderer
{
    public IReadOnlyCollection<T> OrderTestCollections<T>(IReadOnlyCollection<T> testCollections)
        where T : ITestCollection =>
        [.. testCollections.OrderBy(collection => collection.TestCollectionDisplayName)];
}
```

## xUnit3005: Type must have an appropriate non-obsolete public constructor

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit3005)

The framework creates types named in assembly attributes itself, so each needs a public constructor with the parameters it expects, often none. v3 only.

**Breaks the rule**

```csharp
using Xunit;

[assembly: AssemblyFixture(typeof(DatabaseFixture))]

public class DatabaseFixture(string name)
{
    public string ConnectionString => $"Data Source={name}";
}
```

**Fixed**

```csharp
using Xunit;

[assembly: AssemblyFixture(typeof(DatabaseFixture))]

public class DatabaseFixture
{
    public string ConnectionString => "Data Source=:memory:";
}
```

## xUnit3006: Test case implementation must be serializable

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit3006)

Test Explorer stores test cases so that they can be run one at a time, so a sealed test case type that cannot be serialized breaks that. v3 only, and only for code that writes its own test case type.

**Breaks the rule**

```csharp
using Xunit.Sdk;

public sealed class ScriptTestCase : ITestCase
{
    public required ITestCollection TestCollection { get; init; }
    public ITestClass? TestClass => null;
    public ITestMethod? TestMethod => null;
    public required string UniqueID { get; set; }
    public required string TestCaseDisplayName { get; set; }
    public bool Explicit => false;
    public string? SkipReason => null;
    public string? SourceFilePath => null;
    public int? SourceLineNumber => null;
    public int? TestClassMetadataToken => null;
    public string? TestClassName => null;
    public string? TestClassNamespace => null;
    public string? TestClassSimpleName => null;
    public int? TestMethodArity => null;
    public int? TestMethodMetadataToken => null;
    public string? TestMethodName => null;
    public string[]? TestMethodParameterTypesVSTest => null;
    public string? TestMethodReturnTypeVSTest => null;
    public IReadOnlyDictionary<string, IReadOnlyCollection<string>> Traits { get; } = new Dictionary<string, IReadOnlyCollection<string>>();
}
```

**Fixed**

```csharp
using Xunit.Sdk;

public sealed class ScriptTestCase : ITestCase, IXunitSerializable
{
    public required ITestCollection TestCollection { get; init; }
    public ITestClass? TestClass => null;
    public ITestMethod? TestMethod => null;
    public required string UniqueID { get; set; }
    public required string TestCaseDisplayName { get; set; }
    public bool Explicit => false;
    public string? SkipReason => null;
    public string? SourceFilePath => null;
    public int? SourceLineNumber => null;
    public int? TestClassMetadataToken => null;
    public string? TestClassName => null;
    public string? TestClassNamespace => null;
    public string? TestClassSimpleName => null;
    public int? TestMethodArity => null;
    public int? TestMethodMetadataToken => null;
    public string? TestMethodName => null;
    public string[]? TestMethodParameterTypesVSTest => null;
    public string? TestMethodReturnTypeVSTest => null;
    public IReadOnlyDictionary<string, IReadOnlyCollection<string>> Traits { get; } = new Dictionary<string, IReadOnlyCollection<string>>();

    public void Serialize(IXunitSerializationInfo info) => info.AddValue(nameof(UniqueID), UniqueID);

    public void Deserialize(IXunitSerializationInfo info) => UniqueID = info.GetValue<string>(nameof(UniqueID))!;
}
```

## xUnit3007: Test case implementation might not be serializable

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://xunit.net/xunit.analyzers/rules/xUnit3007)

The weaker form of xUnit3006, for unsealed test case types, since a derived class might add the serialization. v3 only, and only for code that writes its own test case type.

**Breaks the rule**

```csharp
using Xunit.Sdk;

public class ScriptTestCase : ITestCase
{
    public required ITestCollection TestCollection { get; init; }
    public ITestClass? TestClass => null;
    public ITestMethod? TestMethod => null;
    public required string UniqueID { get; set; }
    public required string TestCaseDisplayName { get; set; }
    public bool Explicit => false;
    public string? SkipReason => null;
    public string? SourceFilePath => null;
    public int? SourceLineNumber => null;
    public int? TestClassMetadataToken => null;
    public string? TestClassName => null;
    public string? TestClassNamespace => null;
    public string? TestClassSimpleName => null;
    public int? TestMethodArity => null;
    public int? TestMethodMetadataToken => null;
    public string? TestMethodName => null;
    public string[]? TestMethodParameterTypesVSTest => null;
    public string? TestMethodReturnTypeVSTest => null;
    public IReadOnlyDictionary<string, IReadOnlyCollection<string>> Traits { get; } = new Dictionary<string, IReadOnlyCollection<string>>();
}
```

**Fixed**

```csharp
using Xunit.Sdk;

public class ScriptTestCase : ITestCase, IXunitSerializable
{
    public required ITestCollection TestCollection { get; init; }
    public ITestClass? TestClass => null;
    public ITestMethod? TestMethod => null;
    public required string UniqueID { get; set; }
    public required string TestCaseDisplayName { get; set; }
    public bool Explicit => false;
    public string? SkipReason => null;
    public string? SourceFilePath => null;
    public int? SourceLineNumber => null;
    public int? TestClassMetadataToken => null;
    public string? TestClassName => null;
    public string? TestClassNamespace => null;
    public string? TestClassSimpleName => null;
    public int? TestMethodArity => null;
    public int? TestMethodMetadataToken => null;
    public string? TestMethodName => null;
    public string[]? TestMethodParameterTypesVSTest => null;
    public string? TestMethodReturnTypeVSTest => null;
    public IReadOnlyDictionary<string, IReadOnlyCollection<string>> Traits { get; } = new Dictionary<string, IReadOnlyCollection<string>>();

    public void Serialize(IXunitSerializationInfo info) => info.AddValue(nameof(UniqueID), UniqueID);

    public void Deserialize(IXunitSerializationInfo info) => UniqueID = info.GetValue<string>(nameof(UniqueID))!;
}
```

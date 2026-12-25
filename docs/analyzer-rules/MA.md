# MA rules

<!-- source:start -->
Describes **Meziantou.Analyzer 3.0.359**.
<!-- source:end -->

The rules of `Meziantou.Analyzer`, which this package carries. `dotnet format analyzers` applies the fixes.

Meziantou stays silent on a pattern while the `CA` rule for the same pattern is enabled.

[About these documents](README.md)

<!-- index:start -->
135 of 245 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [MA0001](#ma0001-stringcomparison-is-missing) | StringComparison is missing |  | yes | `suggestion` |
| [MA0002](#ma0002-iequalitycomparerstring-or-icomparerstring-is-missing) | IEqualityComparer\<string\> or IComparer\<string\> is missing | ✅ `warning` | yes | `warning` |
| [MA0003](#ma0003-add-parameter-name-to-improve-readability) | Add parameter name to improve readability |  | yes | `suggestion` |
| [MA0004](#ma0004-use-taskconfigureawait) | Use Task.ConfigureAwait |  | yes | `warning` |
| [MA0005](#ma0005-use-arrayemptyt) | Use Array.Empty\<T\>() | ✅ `warning` | yes | `warning` |
| [MA0006](#ma0006-use-stringequals-instead-of-equality-operator) | Use String.Equals instead of equality operator | ✅ `warning` | yes | `warning` |
| [MA0007](#ma0007-add-a-comma-after-the-last-value) | Add a comma after the last value |  | yes | `suggestion` |
| [MA0008](#ma0008-add-structlayoutattribute) | Add StructLayoutAttribute | ✅ `warning` | yes | `warning` |
| [MA0009](#ma0009-add-regex-evaluation-timeout) | Add regex evaluation timeout | ✅ `warning` |  | `warning` |
| [MA0010](#ma0010-mark-attributes-with-attributeusageattribute) | Mark attributes with AttributeUsageAttribute | ✅ `warning` | yes | `warning` |
| [MA0011](#ma0011-iformatprovider-is-missing) | IFormatProvider is missing | ✅ `warning` | yes | `warning` |
| [MA0012](#ma0012-do-not-raise-reserved-exception-type) | Do not raise reserved exception type | ✅ `warning` |  | `warning` |
| [MA0013](#ma0013-types-should-not-extend-systemapplicationexception) | Types should not extend System.ApplicationException | ✅ `warning` |  | `warning` |
| [MA0014](#ma0014-do-not-raise-systemapplicationexception-type) | Do not raise System.ApplicationException type | ✅ `warning` |  | `warning` |
| [MA0015](#ma0015-specify-the-parameter-name-in-argumentexception) | Specify the parameter name in ArgumentException | ✅ `warning` |  | `warning` |
| [MA0016](#ma0016-prefer-using-collection-abstraction-instead-of-implementation) | Prefer using collection abstraction instead of implementation |  |  | `warning` |
| [MA0017](#ma0017-abstract-types-should-not-have-public-or-internal-constructors) | Abstract types should not have public or internal constructors | ✅ `warning` | yes | `warning` |
| [MA0018](#ma0018-do-not-declare-static-members-on-generic-types-deprecated-use-ca1000-instead) | Do not declare static members on generic types (deprecated; use CA1000 instead) |  |  | `suggestion` |
| [MA0019](#ma0019-use-eventargsempty) | Use EventArgs.Empty | ✅ `warning` | yes | `warning` |
| [MA0020](#ma0020-use-direct-methods-instead-of-linq-methods) | Use direct methods instead of LINQ methods | ✅ `warning` | yes | `suggestion` |
| [MA0021](#ma0021-use-stringcomparergethashcode-instead-of-stringgethashcode) | Use StringComparer.GetHashCode instead of string.GetHashCode | ✅ `warning` | yes | `warning` |
| [MA0022](#ma0022-return-taskfromresult-instead-of-returning-null) | Return Task.FromResult instead of returning null | ✅ `warning` | yes | `warning` |
| [MA0023](#ma0023-use-regexoptionsexplicitcapture-or-named-groups) | Use RegexOptions.ExplicitCapture or named groups | ✅ `warning` | yes | `warning` |
| [MA0024](#ma0024-use-an-explicit-stringcomparer-when-possible) | Use an explicit StringComparer when possible | ✅ `warning` | yes | `warning` |
| [MA0025](#ma0025-implement-the-functionality-instead-of-throwing-notimplementedexception) | Implement the functionality instead of throwing NotImplementedException | ✅ `warning` |  | `warning` |
| [MA0026](#ma0026-fix-todo-comment) | Fix TODO comment | ✅ `warning` |  | `warning` |
| [MA0027](#ma0027-prefer-rethrowing-an-exception-implicitly) | Prefer rethrowing an exception implicitly | ✅ `warning` | yes | `warning` |
| [MA0028](#ma0028-optimize-stringbuilder-usage) | Optimize StringBuilder usage | ✅ `warning` | yes | `suggestion` |
| [MA0029](#ma0029-combine-linq-methods) | Combine LINQ methods | ✅ `warning` | yes | `suggestion` |
| [MA0030](#ma0030-remove-useless-orderby-call) | Remove useless OrderBy call | ✅ `warning` | yes | `warning` |
| [MA0031](#ma0031-optimize-enumerablecount-usage) | Optimize Enumerable.Count() usage | ✅ `warning` | yes | `suggestion` |
| [MA0032](#ma0032-use-an-overload-with-a-cancellationtoken-argument-even-when-no-token-is-available-in-scope) | Use an overload with a CancellationToken argument, even when no token is available in scope | ✅ `warning` |  | `none` |
| [MA0033](#ma0033-do-not-tag-instance-fields-with-threadstaticattribute) | Do not tag instance fields with ThreadStaticAttribute | ✅ `warning` |  | `warning` |
| [MA0035](#ma0035-do-not-use-dangerous-threading-methods) | Do not use dangerous threading methods | ✅ `warning` |  | `warning` |
| [MA0036](#ma0036-make-class-static) | Make class static |  | yes | `suggestion` |
| [MA0037](#ma0037-remove-empty-statement) | Remove empty statement | ✅ `error` | yes | `error` |
| [MA0038](#ma0038-make-method-static-deprecated-use-ca1822-instead) | Make method static (deprecated, use CA1822 instead) |  | yes | `suggestion` |
| [MA0039](#ma0039-do-not-write-your-own-certificate-validation-method) | Do not write your own certificate validation method | ✅ `error` |  | `error` |
| [MA0040](#ma0040-forward-the-cancellationtoken-parameter-to-methods-that-take-one) | Forward the CancellationToken parameter to methods that take one |  | yes | `suggestion` |
| [MA0041](#ma0041-make-property-static-deprecated-use-ca1822-instead) | Make property static (deprecated, use CA1822 instead) |  | yes | `suggestion` |
| [MA0042](#ma0042-do-not-use-blocking-calls-when-the-calling-method-is-async) | Do not use blocking calls when the calling method is async |  | yes | `suggestion` |
| [MA0043](#ma0043-use-nameof-operator-in-argumentexception) | Use nameof operator in ArgumentException |  | yes | `suggestion` |
| [MA0044](#ma0044-remove-useless-tostring-call) | Remove useless ToString call | ✅ `warning` | yes | `suggestion` |
| [MA0045](#ma0045-do-not-use-blocking-calls-even-when-the-calling-method-must-become-async) | Do not use blocking calls, even when the calling method must become async |  | yes | `none` |
| [MA0046](#ma0046-use-eventhandlert-to-declare-events) | Use EventHandler\<T\> to declare events | ✅ `warning` |  | `warning` |
| [MA0047](#ma0047-declare-types-in-namespaces) | Declare types in namespaces | ✅ `warning` |  | `warning` |
| [MA0048](#ma0048-file-name-must-match-type-name) | File name must match type name | ✅ `warning` |  | `warning` |
| [MA0049](#ma0049-type-name-should-not-match-containing-namespace) | Type name should not match containing namespace | ✅ `error` |  | `error` |
| [MA0050](#ma0050-validate-arguments-correctly-in-iterator-methods) | Validate arguments correctly in iterator methods | ✅ `warning` | yes | `suggestion` |
| [MA0051](#ma0051-method-is-too-long) | Method is too long | ✅ `warning` |  | `warning` |
| [MA0052](#ma0052-replace-constant-enumtostring-with-nameof) | Replace constant Enum.ToString with nameof | ✅ `warning` | yes | `suggestion` |
| [MA0053](#ma0053-make-class-or-record-sealed) | Make class or record sealed |  | yes | `suggestion` |
| [MA0054](#ma0054-embed-the-caught-exception-as-innerexception) | Embed the caught exception as innerException | ✅ `warning` | yes | `warning` |
| [MA0055](#ma0055-do-not-use-finalizer) | Do not use finalizer | ✅ `warning` |  | `warning` |
| [MA0056](#ma0056-do-not-call-overridable-members-in-constructor) | Do not call overridable members in constructor | ✅ `warning` |  | `warning` |
| [MA0057](#ma0057-class-name-should-end-with-attribute) | Class name should end with 'Attribute' |  |  | `suggestion` |
| [MA0058](#ma0058-class-name-should-end-with-exception) | Class name should end with 'Exception' |  |  | `suggestion` |
| [MA0059](#ma0059-class-name-should-end-with-eventargs) | Class name should end with 'EventArgs' |  |  | `suggestion` |
| [MA0060](#ma0060-the-return-value-of-the-method-should-be-used) | The return value of the method should be used | ✅ `warning` |  | `warning` |
| [MA0061](#ma0061-method-overrides-should-not-change-default-values) | Method overrides should not change default values | ✅ `warning` | yes | `warning` |
| [MA0062](#ma0062-non-flags-enums-should-not-be-marked-with-flagsattribute) | Non-flags enums should not be marked with "FlagsAttribute" | ✅ `warning` | yes | `warning` |
| [MA0063](#ma0063-use-where-before-orderby) | Use Where before OrderBy | ✅ `warning` | yes | `suggestion` |
| [MA0064](#ma0064-avoid-locking-on-publicly-accessible-instance) | Avoid locking on publicly accessible instance | ✅ `warning` |  | `warning` |
| [MA0065](#ma0065-default-valuetypeequals-or-hashcode-is-used-for-struct-equality) | Default ValueType.Equals or HashCode is used for struct equality | ✅ `warning` |  | `warning` |
| [MA0066](#ma0066-hash-table-unfriendly-type-is-used-in-a-hash-table) | Hash table unfriendly type is used in a hash table | ✅ `warning` |  | `warning` |
| [MA0067](#ma0067-use-guidempty) | Use Guid.Empty | ✅ `warning` | yes | `suggestion` |
| [MA0068](#ma0068-invalid-parameter-name-for-nullable-attribute) | Invalid parameter name for nullable attribute | ✅ `warning` |  | `warning` |
| [MA0069](#ma0069-non-constant-static-fields-should-not-be-visible) | Non-constant static fields should not be visible | ✅ `warning` |  | `warning` |
| [MA0070](#ma0070-obsolete-attributes-should-include-explanations) | Obsolete attributes should include explanations | ✅ `warning` |  | `warning` |
| [MA0071](#ma0071-avoid-using-redundant-else) | Avoid using redundant else |  | yes | `suggestion` |
| [MA0072](#ma0072-do-not-throw-from-a-finally-block) | Do not throw from a finally block | ✅ `warning` |  | `warning` |
| [MA0073](#ma0073-avoid-comparison-with-bool-constant) | Avoid comparison with bool constant |  | yes | `suggestion` |
| [MA0074](#ma0074-avoid-implicit-culture-sensitive-methods) | Avoid implicit culture-sensitive methods | ✅ `warning` | yes | `warning` |
| [MA0075](#ma0075-do-not-use-implicit-culture-sensitive-tostring) | Do not use implicit culture-sensitive ToString |  |  | `suggestion` |
| [MA0076](#ma0076-do-not-use-implicit-culture-sensitive-tostring-in-interpolated-strings) | Do not use implicit culture-sensitive ToString in interpolated strings |  | yes | `suggestion` |
| [MA0077](#ma0077-a-class-that-provides-equalst-should-implement-iequatablet) | A class that provides Equals(T) should implement IEquatable\<T\> | ✅ `warning` | yes | `warning` |
| [MA0078](#ma0078-use-cast-instead-of-select-to-cast) | Use 'Cast' instead of 'Select' to cast |  | yes | `suggestion` |
| [MA0079](#ma0079-forward-the-cancellationtoken-using-withcancellation) | Forward the CancellationToken using .WithCancellation() |  | yes | `suggestion` |
| [MA0080](#ma0080-use-a-cancellation-token-using-withcancellation) | Use a cancellation token using .WithCancellation() |  |  | `none` |
| [MA0081](#ma0081-method-overrides-should-not-omit-params-keyword) | Method overrides should not omit params keyword | ✅ `warning` | yes | `warning` |
| [MA0082](#ma0082-nan-should-not-be-used-in-comparisons) | NaN should not be used in comparisons | ✅ `warning` | yes | `warning` |
| [MA0083](#ma0083-constructorargument-parameters-should-exist-in-constructors) | ConstructorArgument parameters should exist in constructors | ✅ `warning` |  | `warning` |
| [MA0084](#ma0084-local-variables-should-not-hide-other-symbols) | Local variables should not hide other symbols | ✅ `warning` |  | `warning` |
| [MA0085](#ma0085-anonymous-delegates-should-not-be-used-to-unsubscribe-from-events) | Anonymous delegates should not be used to unsubscribe from Events | ✅ `warning` |  | `warning` |
| [MA0086](#ma0086-do-not-throw-from-a-finalizer) | Do not throw from a finalizer | ✅ `warning` |  | `warning` |
| [MA0087](#ma0087-parameters-with-defaultparametervalue-attributes-should-also-be-marked-optional) | Parameters with \[DefaultParameterValue\] attributes should also be marked \[Optional\] | ✅ `warning` | yes | `warning` |
| [MA0088](#ma0088-use-defaultparametervalue-instead-of-defaultvalue) | Use \[DefaultParameterValue\] instead of \[DefaultValue\] | ✅ `warning` | yes | `warning` |
| [MA0089](#ma0089-optimize-string-method-usage) | Optimize string method usage | ✅ `warning` | yes | `suggestion` |
| [MA0090](#ma0090-remove-empty-elsefinally-block) | Remove empty else/finally block | ✅ `warning` | yes | `suggestion` |
| [MA0091](#ma0091-sender-should-be-this-for-instance-events) | Sender should be 'this' for instance events | ✅ `warning` | yes | `warning` |
| [MA0092](#ma0092-sender-should-be-null-for-static-events) | Sender should be 'null' for static events | ✅ `warning` |  | `warning` |
| [MA0093](#ma0093-eventargs-should-not-be-null-when-raising-an-event) | EventArgs should not be null when raising an event | ✅ `warning` | yes | `warning` |
| [MA0094](#ma0094-a-class-that-provides-comparetot-should-implement-icomparablet) | A class that provides CompareTo(T) should implement IComparable\<T\> | ✅ `warning` | yes | `warning` |
| [MA0095](#ma0095-a-class-that-implements-iequatablet-should-override-equalsobject) | A class that implements IEquatable\<T\> should override Equals(object) | ✅ `warning` | yes | `warning` |
| [MA0096](#ma0096-a-class-that-implements-icomparablet-should-also-implement-iequatablet) | A class that implements IComparable\<T\> should also implement IEquatable\<T\> | ✅ `warning` | yes | `warning` |
| [MA0097](#ma0097-a-class-that-implements-icomparablet-or-icomparable-should-override-comparison-operators) | A class that implements IComparable\<T\> or IComparable should override comparison operators | ✅ `warning` | yes | `warning` |
| [MA0098](#ma0098-use-indexer-instead-of-linq-methods) | Use indexer instead of LINQ methods | ✅ `warning` | yes | `suggestion` |
| [MA0099](#ma0099-use-explicit-enum-value-instead-of-0) | Use Explicit enum value instead of 0 | ✅ `warning` | yes | `warning` |
| [MA0100](#ma0100-await-task-before-disposing-of-resources) | Await task before disposing of resources | ✅ `warning` |  | `warning` |
| [MA0101](#ma0101-string-contains-an-implicit-end-of-line-character) | String contains an implicit end of line character |  | yes | `silent` |
| [MA0102](#ma0102-make-member-readonly) | Make member readonly |  | yes | `suggestion` |
| [MA0103](#ma0103-use-sequenceequal-instead-of-equality-operator) | Use SequenceEqual instead of equality operator | ✅ `warning` | yes | `warning` |
| [MA0104](#ma0104-do-not-create-a-type-with-a-name-from-the-bcl) | Do not create a type with a name from the BCL |  |  | `none` |
| [MA0105](#ma0105-use-the-lambda-parameters-instead-of-using-a-closure) | Use the lambda parameters instead of using a closure | ✅ `warning` | yes | `suggestion` |
| [MA0106](#ma0106-avoid-closure-by-using-an-overload-with-the-factoryargument-parameter) | Avoid closure by using an overload with the 'factoryArgument' parameter | ✅ `warning` | yes | `suggestion` |
| [MA0107](#ma0107-do-not-use-objecttostring) | Do not use object.ToString |  |  | `none` |
| [MA0108](#ma0108-remove-redundant-argument-value) | Remove redundant argument value |  | yes | `suggestion` |
| [MA0109](#ma0109-consider-adding-an-overload-with-a-spant-or-memoryt) | Consider adding an overload with a Span\<T\> or Memory\<T\> |  |  | `none` |
| [MA0110](#ma0110-use-the-regex-source-generator) | Use the Regex source generator | ✅ `warning` | yes | `suggestion` |
| [MA0111](#ma0111-use-stringcreate-instead-of-formattablestring) | Use string.Create instead of FormattableString | ✅ `warning` | yes | `suggestion` |
| [MA0112](#ma0112-use-count--0-instead-of-any) | Use 'Count \> 0' instead of 'Any()' | ✅ `warning` | yes | `none` |
| [MA0113](#ma0113-use-datetimeunixepoch) | Use DateTime.UnixEpoch | ✅ `warning` | yes | `suggestion` |
| [MA0114](#ma0114-use-datetimeoffsetunixepoch) | Use DateTimeOffset.UnixEpoch | ✅ `warning` | yes | `suggestion` |
| [MA0115](#ma0115-unknown-component-parameter) | Unknown component parameter | ✅ `warning` |  | `warning` |
| [MA0116](#ma0116-parameters-with-supplyparameterfromquery-attributes-should-also-be-marked-as-parameter) | Parameters with \[SupplyParameterFromQuery\] attributes should also be marked as \[Parameter\] | ✅ `warning` | yes | `warning` |
| [MA0117](#ma0117-parameters-with-editorrequired-attributes-should-also-be-marked-as-parameter) | Parameters with \[EditorRequired\] attributes should also be marked as \[Parameter\] | ✅ `warning` | yes | `warning` |
| [MA0118](#ma0118-jsinvokable-methods-must-be-public) | \[JSInvokable\] methods must be public | ✅ `warning` | yes | `warning` |
| [MA0119](#ma0119-jsruntime-must-not-be-used-in-oninitialized-or-oninitializedasync) | JSRuntime must not be used in OnInitialized or OnInitializedAsync | ✅ `warning` |  | `warning` |
| [MA0120](#ma0120-use-invokevoidasync-when-the-returned-value-is-not-used) | Use InvokeVoidAsync when the returned value is not used | ✅ `warning` | yes | `suggestion` |
| [MA0121](#ma0121-do-not-overwrite-parameter-value) | Do not overwrite parameter value |  |  | `none` |
| [MA0122](#ma0122-parameters-with-supplyparameterfromquery-attributes-are-only-valid-in-routable-components-page) | Parameters with \[SupplyParameterFromQuery\] attributes are only valid in routable components (@page) |  |  | `suggestion` |
| [MA0123](#ma0123-sequence-number-must-be-a-constant) | Sequence number must be a constant | ✅ `warning` |  | `warning` |
| [MA0124](#ma0124-microsoftextensionslogging-parameter-type-is-not-valid) | Microsoft.Extensions.Logging parameter type is not valid | ✅ `warning` |  | `warning` |
| [MA0125](#ma0125-the-list-of-log-parameter-types-contains-an-invalid-type) | The list of log parameter types contains an invalid type | ✅ `warning` |  | `warning` |
| [MA0126](#ma0126-the-list-of-log-parameter-types-contains-a-duplicate) | The list of log parameter types contains a duplicate | ✅ `warning` |  | `warning` |
| [MA0127](#ma0127-use-stringequals-instead-of-is-pattern) | Use String.Equals instead of is pattern |  | yes | `silent` |
| [MA0128](#ma0128-use-is-operator-instead-of-sequenceequal) | Use 'is' operator instead of SequenceEqual |  | yes | `suggestion` |
| [MA0129](#ma0129-await-task-in-using-statement) | Await task in using statement | ✅ `warning` | yes | `warning` |
| [MA0130](#ma0130-gettype-should-not-be-used-on-systemtype-instances) | GetType() should not be used on System.Type instances | ✅ `warning` |  | `warning` |
| [MA0131](#ma0131-argumentnullexceptionthrowifnull-should-not-be-used-with-non-nullable-types) | ArgumentNullException.ThrowIfNull should not be used with non-nullable types | ✅ `warning` | yes | `warning` |
| [MA0132](#ma0132-do-not-convert-implicitly-to-datetimeoffset) | Do not convert implicitly to DateTimeOffset | ✅ `warning` |  | `warning` |
| [MA0133](#ma0133-use-datetimeoffset-instead-of-relying-on-the-implicit-conversion) | Use DateTimeOffset instead of relying on the implicit conversion |  |  | `suggestion` |
| [MA0134](#ma0134-observe-result-of-async-calls) | Observe result of async calls | ✅ `warning` |  | `warning` |
| [MA0135](#ma0135-the-log-parameter-has-no-configured-type) | The log parameter has no configured type |  |  | `none` |
| [MA0136](#ma0136-raw-string-contains-an-implicit-end-of-line-character) | Raw String contains an implicit end of line character |  |  | `silent` |
| [MA0137](#ma0137-use-async-suffix-when-a-method-returns-an-awaitable-type) | Use 'Async' suffix when a method returns an awaitable type |  |  | `none` |
| [MA0138](#ma0138-do-not-use-async-suffix-when-a-method-does-not-return-an-awaitable-type) | Do not use 'Async' suffix when a method does not return an awaitable type |  |  | `none` |
| [MA0139](#ma0139-serilog-parameter-type-is-not-valid) | Serilog parameter type is not valid | ✅ `warning` |  | `warning` |
| [MA0140](#ma0140-both-if-and-else-branch-have-identical-code) | Both if and else branch have identical code | ✅ `warning` |  | `warning` |
| [MA0141](#ma0141-use-is-not-null-instead-of--null) | Use 'is not null' instead of '!= null' |  | yes | `none` |
| [MA0142](#ma0142-use-is-null-instead-of--null) | Use 'is null' instead of '== null' |  | yes | `none` |
| [MA0143](#ma0143-primary-constructor-parameters-should-be-readonly) | Primary constructor parameters should be readonly | ✅ `warning` |  | `warning` |
| [MA0144](#ma0144-use-systemoperatingsystem-to-check-the-current-os) | Use System.OperatingSystem to check the current OS | ✅ `warning` | yes | `warning` |
| [MA0145](#ma0145-signature-for-unsafeaccessorattribute-method-is-not-valid) | Signature for \[UnsafeAccessorAttribute\] method is not valid | ✅ `warning` |  | `warning` |
| [MA0146](#ma0146-name-must-be-set-explicitly-on-local-functions) | Name must be set explicitly on local functions | ✅ `warning` | yes | `warning` |
| [MA0147](#ma0147-avoid-async-void-method-for-delegate) | Avoid async void method for delegate | ✅ `warning` |  | `warning` |
| [MA0148](#ma0148-use-is-patterns-instead-of--for-constant-values) | Use 'is' patterns instead of '==' for constant values |  | yes | `none` |
| [MA0149](#ma0149-use-is-not-patterns-instead-of--for-constant-values) | Use 'is not' patterns instead of '!=' for constant values |  | yes | `none` |
| [MA0150](#ma0150-do-not-call-tostring-when-the-type-falls-back-to-objecttostring) | Do not call ToString() when the type falls back to object.ToString() | ✅ `warning` |  | `warning` |
| [MA0151](#ma0151-debuggerdisplay-must-contain-valid-members) | DebuggerDisplay must contain valid members | ✅ `warning` |  | `warning` |
| [MA0152](#ma0152-use-unwrap-instead-of-using-await-twice) | Use Unwrap instead of using await twice | ✅ `warning` | yes | `suggestion` |
| [MA0153](#ma0153-do-not-log-symbols-decorated-with-dataclassificationattribute-directly) | Do not log symbols decorated with DataClassificationAttribute directly | ✅ `warning` |  | `warning` |
| [MA0154](#ma0154-use-langword-in-xml-comment) | Use langword in XML comment |  | yes | `suggestion` |
| [MA0155](#ma0155-do-not-use-async-void-methods) | Do not use async void methods |  |  | `none` |
| [MA0156](#ma0156-use-async-suffix-when-a-method-returns-iasyncenumerablet) | Use 'Async' suffix when a method returns IAsyncEnumerable\<T\> |  |  | `none` |
| [MA0157](#ma0157-do-not-use-async-suffix-when-a-method-returns-iasyncenumerablet) | Do not use 'Async' suffix when a method returns IAsyncEnumerable\<T\> |  |  | `none` |
| [MA0158](#ma0158-use-systemthreadinglock) | Use System.Threading.Lock | ✅ `warning` | yes | `warning` |
| [MA0159](#ma0159-use-order-instead-of-orderby) | Use 'Order' instead of 'OrderBy' | ✅ `warning` | yes | `suggestion` |
| [MA0160](#ma0160-use-containskey-instead-of-trygetvalue) | Use ContainsKey instead of TryGetValue | ✅ `warning` | yes | `suggestion` |
| [MA0161](#ma0161-useshellexecute-must-be-explicitly-set) | UseShellExecute must be explicitly set |  | yes | `none` |
| [MA0162](#ma0162-use-processstart-overload-with-processstartinfo) | Use Process.Start overload with ProcessStartInfo |  |  | `none` |
| [MA0163](#ma0163-useshellexecute-must-be-false-when-redirecting-standard-input-or-output) | UseShellExecute must be false when redirecting standard input or output | ✅ `warning` |  | `warning` |
| [MA0164](#ma0164-use-parentheses-to-make-not-pattern-clearer) | Use parentheses to make not pattern clearer | ✅ `warning` | yes | `warning` |
| [MA0166](#ma0166-forward-the-timeprovider-to-methods-that-take-one) | Forward the TimeProvider to methods that take one |  | yes | `suggestion` |
| [MA0167](#ma0167-use-an-overload-with-a-timeprovider-argument) | Use an overload with a TimeProvider argument |  |  | `none` |
| [MA0168](#ma0168-use-readonly-struct-for-in-or-ref-readonly-parameter) | Use readonly struct for in or ref readonly parameter |  |  | `none` |
| [MA0169](#ma0169-use-equals-method-instead-of-operator) | Use Equals method instead of operator | ✅ `warning` | yes | `warning` |
| [MA0170](#ma0170-type-cannot-be-used-as-an-attribute-argument) | Type cannot be used as an attribute argument |  |  | `none` |
| [MA0171](#ma0171-use-is-null--is-not-null-instead-of-nullablethasvalue) | Use 'is null' / 'is not null' instead of Nullable\<T\>.HasValue |  | yes | `none` |
| [MA0172](#ma0172-both-sides-of-the-logical-operation-are-identical) | Both sides of the logical operation are identical | ✅ `warning` |  | `none` |
| [MA0173](#ma0173-use-lazyinitializerensureinitialize) | Use LazyInitializer.EnsureInitialize |  | yes | `suggestion` |
| [MA0174](#ma0174-record-should-use-explicit-class-keyword) | Record should use explicit 'class' keyword |  | yes | `none` |
| [MA0175](#ma0175-record-should-not-use-explicit-class-keyword) | Record should not use explicit 'class' keyword |  | yes | `none` |
| [MA0176](#ma0176-optimize-guid-creation) | Optimize guid creation | ✅ `warning` | yes | `suggestion` |
| [MA0177](#ma0177-use-single-line-xml-comment-syntax-when-possible) | Use single-line XML comment syntax when possible |  | yes | `none` |
| [MA0178](#ma0178-use-timespanzero-instead-of-timespanfromxxx0) | Use TimeSpan.Zero instead of TimeSpan.FromXXX(0) |  | yes | `suggestion` |
| [MA0179](#ma0179-use-attributeisdefined-instead-of-getcustomattributes) | Use Attribute.IsDefined instead of GetCustomAttribute(s) | ✅ `warning` | yes | `suggestion` |
| [MA0180](#ma0180-ilogger-type-parameter-should-match-containing-type) | ILogger type parameter should match containing type |  | yes | `none` |
| [MA0181](#ma0181-do-not-use-cast) | Do not use cast |  |  | `none` |
| [MA0182](#ma0182-avoid-unused-internal-types) | Avoid unused internal types |  | yes | `suggestion` |
| [MA0183](#ma0183-the-format-string-should-use-placeholders) | The format string should use placeholders | ✅ `warning` |  | `warning` |
| [MA0184](#ma0184-do-not-use-interpolated-string-without-parameters) | Do not use interpolated string without parameters |  | yes | `silent` |
| [MA0185](#ma0185-simplify-stringcreate-when-all-parameters-are-culture-invariant) | Simplify string.Create when all parameters are culture invariant | ✅ `warning` | yes | `suggestion` |
| [MA0186](#ma0186-equals-method-should-use-notnullwhentrue-on-the-parameter) | Equals method should use \[NotNullWhen(true)\] on the parameter |  | yes | `none` |
| [MA0187](#ma0187-use-constructor-injection-instead-of-inject-attribute) | Use constructor injection instead of \[Inject\] attribute |  | yes | `none` |
| [MA0188](#ma0188-use-systemtimeprovider-instead-of-a-custom-time-abstraction) | Use System.TimeProvider instead of a custom time abstraction |  |  | `suggestion` |
| [MA0189](#ma0189-use-inlinearray-instead-of-fixed-size-buffers) | Use InlineArray instead of fixed-size buffers |  | yes | `suggestion` |
| [MA0190](#ma0190-use-partial-property-instead-of-partial-method-for-generatedregex) | Use partial property instead of partial method for GeneratedRegex |  |  | `suggestion` |
| [MA0191](#ma0191-do-not-use-the-null-forgiving-operator) | Do not use the null-forgiving operator |  |  | `none` |
| [MA0192](#ma0192-use-hasflag-instead-of-bitwise-checks) | Use HasFlag instead of bitwise checks |  | yes | `suggestion` |
| [MA0193](#ma0193-use-an-overload-with-a-midpointrounding-argument) | Use an overload with a MidpointRounding argument |  | yes | `suggestion` |
| [MA0194](#ma0194-merge-is-expressions-on-the-same-value) | Merge is expressions on the same value |  | yes | `suggestion` |
| [MA0195](#ma0195-do-not-use-static-fields-before-they-are-initialized) | Do not use static fields before they are initialized | ✅ `warning` |  | `warning` |
| [MA0196](#ma0196-do-not-use-inheritdoc-on-non-inheriting-members) | Do not use inheritdoc on non-inheriting members | ✅ `warning` |  | `warning` |
| [MA0197](#ma0197-add-dedicated-documentation-on-types) | Add dedicated documentation on types |  |  | `suggestion` |
| [MA0198](#ma0198-specify-cref-for-ambiguous-inheritdoc-on-types) | Specify cref for ambiguous inheritdoc on types | ✅ `warning` | yes | `warning` |
| [MA0199](#ma0199-do-not-use-inheritdoc-on-types-without-inheritance-source) | Do not use inheritdoc on types without inheritance source | ✅ `warning` |  | `warning` |
| [MA0200](#ma0200-do-not-use-empty-property-patterns-with-non-nullable-value-types) | Do not use empty property patterns with non-nullable value types |  | yes | `suggestion` |
| [MA0201](#ma0201-do-not-use-zero-valued-enum-flags-in-flag-checks) | Do not use zero-valued enum flags in flag checks | ✅ `warning` |  | `warning` |
| [MA0202](#ma0202-conditional-compilation-branches-have-identical-code) | Conditional compilation branches have identical code | ✅ `warning` | yes | `warning` |
| [MA0203](#ma0203-do-not-use-return-tag-for-void-method) | Do not use return tag for void method | ✅ `warning` |  | `warning` |
| [MA0204](#ma0204-remove-unnecessary-partial-modifier) | Remove unnecessary partial modifier |  | yes | `suggestion` |
| [MA0205](#ma0205-use-exclusive-or-operator) | Use exclusive or operator |  | yes | `suggestion` |
| [MA0206](#ma0206-remove-unnecessary-braces-in-type-declaration) | Remove unnecessary braces in type declaration |  | yes | `suggestion` |
| [MA0207](#ma0207-fixedaddressvaluetype-fields-must-be-static) | \[FixedAddressValueType\] fields must be static | ✅ `warning` |  | `warning` |
| [MA0208](#ma0208-fixedaddressvaluetype-fields-must-be-value-types) | \[FixedAddressValueType\] fields must be value types | ✅ `warning` |  | `warning` |
| [MA0209](#ma0209-use-in-keyword-for-in-parameter) | Use in keyword for in parameter |  | yes | `none` |
| [MA0210](#ma0210-use-in-keyword-to-call-the-in-overload) | Use in keyword to call the in overload |  | yes | `none` |
| [MA0211](#ma0211-use-multi-line-syntax-for-xml-summary-comments) | Use multi-line syntax for XML summary comments |  | yes | `none` |
| [MA0213](#ma0213-simplify-negated-boolean-expression) | Simplify negated boolean expression |  | yes | `none` |
| [MA0214](#ma0214-use-await-instead-of-returning-the-task) | Use 'await' instead of returning the task |  | yes | `none` |
| [MA0215](#ma0215-return-the-task-instead-of-awaiting-it) | Return the task instead of awaiting it |  | yes | `none` |
| [MA0216](#ma0216-remove-unnecessary-closed-modifier) | Remove unnecessary closed modifier |  |  | `suggestion` |
| [MA0217](#ma0217-use-a-static-lambda) | Use a static lambda |  | yes | `none` |
| [MA0218](#ma0218-the-language-attribute-is-empty) | The language attribute is empty |  |  | `suggestion` |
| [MA0219](#ma0219-set-the-language-attribute-in-xml-comment) | Set the language attribute in XML comment |  |  | `silent` |
| [MA0220](#ma0220-the-configured-regular-expression-is-not-valid) | The configured regular expression is not valid | ✅ `warning` |  | `warning` |
| [MA0221](#ma0221-trygetvalue-method-should-use-maybenullwhenfalse-on-the-value-parameter) | TryGetValue method should use \[MaybeNullWhen(false)\] on the value parameter |  | yes | `none` |
| [MA0222](#ma0222-jsonsourcegenerationoptions-should-set-respectnullableannotations) | JsonSourceGenerationOptions should set RespectNullableAnnotations |  | yes | `none` |
| [MA0223](#ma0223-jsonsourcegenerationoptions-should-set-respectrequiredconstructorparameters) | JsonSourceGenerationOptions should set RespectRequiredConstructorParameters |  | yes | `none` |
| [MA0224](#ma0224-jsonserializeroptions-should-set-respectnullableannotations) | JsonSerializerOptions should set RespectNullableAnnotations |  | yes | `none` |
| [MA0225](#ma0225-jsonserializeroptions-should-set-respectrequiredconstructorparameters) | JsonSerializerOptions should set RespectRequiredConstructorParameters |  | yes | `none` |
| [MA0226](#ma0226-eventsource-class-should-be-sealed) | EventSource class should be sealed |  | yes | `none` |
| [MA0227](#ma0227-avoid-using-enumerablecontains-on-a-set) | Avoid using 'Enumerable.Contains' on a set | ✅ `warning` |  | `none` |
| [MA0228](#ma0228-the-event-id-of-an-eventsource-must-be-greater-than-zero) | The event id of an EventSource must be greater than zero |  |  | `none` |
| [MA0229](#ma0229-the-event-id-of-an-eventsource-is-already-used-by-another-event) | The event id of an EventSource is already used by another event |  |  | `none` |
| [MA0230](#ma0230-the-event-name-of-an-eventsource-is-already-used-by-another-event) | The event name of an EventSource is already used by another event |  |  | `none` |
| [MA0231](#ma0231-an-eventsource-event-method-must-not-be-static) | An EventSource event method must not be static |  |  | `none` |
| [MA0232](#ma0232-an-eventsource-event-method-must-not-be-an-explicit-interface-implementation) | An EventSource event method must not be an explicit interface implementation |  |  | `none` |
| [MA0233](#ma0233-an-abstract-eventsource-must-not-declare-event-methods) | An abstract EventSource must not declare event methods |  |  | `none` |
| [MA0234](#ma0234-the-event-id-written-by-an-eventsource-event-method-must-match-its-event-attribute) | The event id written by an EventSource event method must match its \[Event\] attribute |  |  | `none` |
| [MA0235](#ma0235-the-payload-written-by-an-eventsource-event-method-must-match-its-parameters) | The payload written by an EventSource event method must match its parameters |  |  | `none` |
| [MA0236](#ma0236-the-payload-written-by-an-eventsource-event-method-must-use-the-order-of-its-parameters) | The payload written by an EventSource event method must use the order of its parameters |  |  | `none` |
| [MA0237](#ma0237-an-eventsource-event-method-writing-a-related-activity-id-must-declare-it-as-its-first-parameter) | An EventSource event method writing a related activity id must declare it as its first parameter |  |  | `none` |
| [MA0238](#ma0238-the-parameter-type-of-an-eventsource-event-method-is-not-supported) | The parameter type of an EventSource event method is not supported |  |  | `none` |
| [MA0239](#ma0239-use-typeof-instead-of-gettype-when-the-type-is-sealed) | Use 'typeof' instead of 'GetType()' when the type is sealed |  | yes | `none` |
| [MA0240](#ma0240-do-not-use-banned-syntax) | Do not use banned syntax | ✅ `warning` |  | `warning` |
| [MA0241](#ma0241-the-banned-syntax-entry-is-not-valid) | The banned syntax entry is not valid | ✅ `warning` |  | `warning` |
| [MA0242](#ma0242-use-a-value-factory-to-compute-the-value-only-when-the-key-is-not-in-the-concurrentdictionary) | Use a value factory to compute the value only when the key is not in the ConcurrentDictionary | ✅ `warning` | yes | `suggestion` |
| [MA0243](#ma0243-use-an-escape-sequence-for-invisible-characters) | Use an escape sequence for invisible characters | ✅ `warning` | yes | `none` |
| [MA0244](#ma0244-use-a-decimal-literal-instead-of-converting-a-floating-point-constant-to-decimal) | Use a decimal literal instead of converting a floating-point constant to decimal |  | yes | `warning` |
| [MA0245](#ma0245-review-the-conversion-of-a-floating-point-value-to-decimal) | Review the conversion of a floating-point value to decimal |  |  | `none` |
| [MA0246](#ma0246-conditional-nullable-attribute-requires-a-member-that-returns-bool) | Conditional nullable attribute requires a member that returns bool |  |  | `warning` |
| [MA0247](#ma0247-membernotnull-attribute-has-no-effect) | MemberNotNull attribute has no effect |  |  | `warning` |
| [MA0248](#ma0248-doesnotreturnif-attribute-requires-a-bool-parameter) | DoesNotReturnIf attribute requires a bool parameter |  |  | `warning` |
<!-- index:end -->

## MA0001: StringComparison is missing

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0001.md)

Reports string calls that leave out `StringComparison` when the default is already ordinal, so the choice is not visible to the reader. The fix does not change behaviour; MA0074 covers the calls whose default is culture-sensitive, and CA1307 is the equivalent CA rule.

**Breaks the rule**

```csharp
var currency = "GBP";
var isSterling = currency.Equals("GBP");
Console.WriteLine(isSterling);
```

**Fixed**

```csharp
var currency = "GBP";
var isSterling = currency.Equals("GBP", StringComparison.Ordinal);
Console.WriteLine(isSterling);
```

## MA0002: IEqualityComparer\<string\> or IComparer\<string\> is missing

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0002.md)

Reports string-keyed collections and LINQ calls created without an explicit comparer. Noisy by default because it also reports collections that are already ordinal, such as `Dictionary` and `HashSet`; `MA0002.report_only_non_ordinal = true` limits it to the culture-sensitive ones.

**Breaks the rule**

```csharp
var stockBySku = new Dictionary<string, int>();
stockBySku["TEA-01"] = 12;
```

**Fixed**

```csharp
var stockBySku = new Dictionary<string, int>(StringComparer.Ordinal);
stockBySku["TEA-01"] = 12;
```

## MA0003: Add parameter name to improve readability

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0003.md)

Reports bare literal arguments, whose meaning cannot be read at the call site. Only `null` and booleans are reported by default; `MA0003.expression_kinds` adds numbers, strings and `default`.

**Breaks the rule**

```csharp
SendInvoice("INV-1001", true);

static void SendInvoice(string number, bool isReminder)
{
    Console.WriteLine($"{number} reminder: {isReminder}");
}
```

**Fixed**

```csharp
SendInvoice("INV-1001", isReminder: true);

static void SendInvoice(string number, bool isReminder)
{
    Console.WriteLine($"{number} reminder: {isReminder}");
}
```

## MA0004: Use Task.ConfigureAwait

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0004.md)

Reports awaits without `ConfigureAwait`, which resume on the captured synchronization context even when it is not needed. Mostly relevant to libraries: by default it tries to skip code that needs the context (WPF, WinForms, Blazor and similar), unlike the otherwise similar CA2007.

**Breaks the rule**

```csharp
public static class InvoiceReader
{
    public static async Task<string> ReadAsync(string path, CancellationToken cancellationToken)
    {
        return await File.ReadAllTextAsync(path, cancellationToken);
    }
}
```

**Fixed**

```csharp
public static class InvoiceReader
{
    public static async Task<string> ReadAsync(string path, CancellationToken cancellationToken)
    {
        return await File.ReadAllTextAsync(path, cancellationToken).ConfigureAwait(false);
    }
}
```

## MA0005: Use Array.Empty\<T\>()

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0005.md)

Reports zero-length array creation, which allocates a new array each time instead of reusing the shared empty one. Equivalent to CA1825.

**Breaks the rule**

```csharp
string[] tags = new string[0];
Console.WriteLine(tags.Length);
```

**Fixed**

```csharp
string[] tags = Array.Empty<string>();
Console.WriteLine(tags.Length);
```

## MA0006: Use String.Equals instead of equality operator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0006.md)

Reports `==` and `!=` on strings because the operators do not show which comparison rules apply. Very noisy: the operators are already ordinal, so the fix changes how the comparison reads and not what it does.

**Breaks the rule**

```csharp
var status = Console.ReadLine();
if (status == "paid")
{
    Console.WriteLine("Invoice settled");
}
```

**Fixed**

```csharp
var status = Console.ReadLine();
if (string.Equals(status, "paid", StringComparison.Ordinal))
{
    Console.WriteLine("Invoice settled");
}
```

## MA0007: Add a comma after the last value

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0007.md)

Reports multi-line initializers and lists whose last item has no trailing comma, so adding an item later changes two lines in the diff. Equivalent to SA1413.

**Breaks the rule**

```csharp
var order = new Order
{
    Sku = "TEA-01",
    Quantity = 3
};
Console.WriteLine(order);

record Order
{
    public required string Sku { get; init; }
    public int Quantity { get; init; }
}
```

**Fixed**

```csharp
var order = new Order
{
    Sku = "TEA-01",
    Quantity = 3,
};
Console.WriteLine(order);

record Order
{
    public required string Sku { get; init; }
    public int Quantity { get; init; }
}
```

## MA0008: Add StructLayoutAttribute

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0008.md)

Reports structs with two or more fields, all blittable, that do not state their memory layout. `Auto` lets the runtime reorder fields to save space, while structs passed to native code need `Sequential`.

**Breaks the rule**

```csharp
public struct StockLevel
{
    public int OnHand;
    public int Reserved;
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

[StructLayout(LayoutKind.Auto)]
public struct StockLevel
{
    public int OnHand;
    public int Reserved;
}
```

## MA0009: Add regex evaluation timeout

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0009.md)

Reports regular expressions with no match timeout, because hostile input can make a backtracking pattern run for a very long time. It covers both `new Regex` and `[GeneratedRegex]`.

**Breaks the rule**

```csharp
using System.Text.RegularExpressions;

var email = new Regex("^([a-z]+)+@example.com$", RegexOptions.ExplicitCapture);
Console.WriteLine(email.IsMatch("orders@example.com"));
```

**Fixed**

```csharp
using System.Text.RegularExpressions;

var email = new Regex("^([a-z]+)+@example.com$", RegexOptions.ExplicitCapture, TimeSpan.FromSeconds(1));
Console.WriteLine(email.IsMatch("orders@example.com"));
```

## MA0010: Mark attributes with AttributeUsageAttribute

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0010.md)

Reports custom attributes that do not declare where they can be applied, so the compiler accepts them on any target. The code fix writes `AttributeTargets.All`, so narrow it by hand; equivalent to CA1018.

**Breaks the rule**

```csharp
public sealed class AuditedAttribute : Attribute
{
}
```

**Fixed**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public sealed class AuditedAttribute : Attribute
{
}
```

## MA0011: IFormatProvider is missing

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0011.md)

Reports parsing and formatting calls that leave out the `IFormatProvider`, so the result depends on the machine's culture. Can be noisy on `ToString`, which `MA0011.exclude_tostring_methods = true` turns off; equivalent to CA1304, CA1305 and CA1311.

**Breaks the rule**

```csharp
var total = decimal.Parse("19.99");
Console.WriteLine(total);
```

**Fixed**

```csharp
using System.Globalization;

var total = decimal.Parse("19.99", CultureInfo.InvariantCulture);
Console.WriteLine(total);
```

## MA0012: Do not raise reserved exception type

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0012.md)

Reports throwing exception types that only the runtime should raise, such as `NullReferenceException` and `IndexOutOfRangeException`. Equivalent to CA2201.

**Breaks the rule**

```csharp
static string FirstLine(string[] lines)
{
    if (lines.Length == 0)
    {
        throw new IndexOutOfRangeException("The invoice has no lines.");
    }

    return lines[0];
}

Console.WriteLine(FirstLine(args));
```

**Fixed**

```csharp
static string FirstLine(string[] lines)
{
    if (lines.Length == 0)
    {
        throw new ArgumentException("The invoice has no lines.", nameof(lines));
    }

    return lines[0];
}

Console.WriteLine(FirstLine(args));
```

## MA0013: Types should not extend System.ApplicationException

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0013.md)

Reports exceptions derived from `ApplicationException`, which the .NET documentation says not to use as a base class. Equivalent to CA1058.

**Breaks the rule**

```csharp
public class PaymentDeclinedException(string message) : ApplicationException(message)
{
}
```

**Fixed**

```csharp
public class PaymentDeclinedException(string message) : Exception(message)
{
}
```

## MA0014: Do not raise System.ApplicationException type

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0014.md)

Reports `throw new ApplicationException(...)`, a type the .NET documentation says not to throw. Equivalent to CA2201, which also covers the types in MA0012.

**Breaks the rule**

```csharp
if (args.Length == 0)
{
    throw new ApplicationException("No order number was supplied.");
}
```

**Fixed**

```csharp
if (args.Length == 0)
{
    throw new InvalidOperationException("No order number was supplied.");
}
```

## MA0015: Specify the parameter name in ArgumentException

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0015.md)

Reports an `ArgumentException` that does not name the parameter at fault, or names something that is not a parameter. Similar to CA2208 but reports more cases; `MA0015.consider_member_access_as_parameter = true` allows names such as `request.Sku`.

**Breaks the rule**

```csharp
public class Order
{
    public void SetQuantity(int quantity)
    {
        if (quantity < 1)
        {
            throw new ArgumentException("Quantity must be at least 1.");
        }
    }
}
```

**Fixed**

```csharp
public class Order
{
    public void SetQuantity(int quantity)
    {
        if (quantity < 1)
        {
            throw new ArgumentException("Quantity must be at least 1.", nameof(quantity));
        }
    }
}
```

## MA0016: Prefer using collection abstraction instead of implementation

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0016.md)

Reports `List<T>`, `Dictionary<TKey, TValue>` and other concrete collections in public or protected signatures, which tie callers to one implementation. Mostly relevant to libraries; similar to CA1002, which covers only `List<T>`.

**Breaks the rule**

```csharp
public class Order
{
    public List<string> Lines { get; } = [];
}
```

**Fixed**

```csharp
public class Order
{
    public IList<string> Lines { get; } = [];
}
```

## MA0017: Abstract types should not have public or internal constructors

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0017.md)

Reports public or internal constructors on abstract types, which only derived types can call. Similar to CA1012, which reports only public constructors.

**Breaks the rule**

```csharp
public abstract class PaymentMethod
{
    public PaymentMethod(string name)
    {
        Name = name;
    }

    public string Name { get; }
}
```

**Fixed**

```csharp
public abstract class PaymentMethod
{
    protected PaymentMethod(string name)
    {
        Name = name;
    }

    public string Name { get; }
}
```

## MA0018: Do not declare static members on generic types (deprecated; use CA1000 instead)

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0018.md)

Reports public static members on generic types, which force callers to write the type argument, as in `Page<Order>.Empty()`. Deprecated: use CA1000 instead.

**Breaks the rule**

```csharp
public class Page<T>(IReadOnlyList<T> items)
{
    public IReadOnlyList<T> Items { get; } = items;

    public static Page<T> Empty() => new([]);
}
```

**Fixed**

```csharp
public class Page<T>(IReadOnlyList<T> items)
{
    public IReadOnlyList<T> Items { get; } = items;
}

public static class Page
{
    public static Page<T> Empty<T>() => new([]);
}
```

## MA0019: Use EventArgs.Empty

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0019.md)

Reports `new EventArgs()`, which allocates an object that carries no data when a shared instance already exists.

**Breaks the rule**

```csharp
public class Order
{
    public event EventHandler? Shipped;

    public void Ship() => Shipped?.Invoke(this, new EventArgs());
}
```

**Fixed**

```csharp
public class Order
{
    public event EventHandler? Shipped;

    public void Ship() => Shipped?.Invoke(this, EventArgs.Empty);
}
```

## MA0020: Use direct methods instead of LINQ methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0020.md)

Reports LINQ calls where the collection has its own faster member, such as `Count`. Overlaps CA1826 and CA1829; calls that take a lambda, such as `List<T>.Find` for `FirstOrDefault`, need `MA0020.report_when_conversion_needed = true`.

**Breaks the rule**

```csharp
var totals = new List<int> { 10, 25, 40 };
Console.WriteLine(totals.Count());
```

**Fixed**

```csharp
var totals = new List<int> { 10, 25, 40 };
Console.WriteLine(totals.Count);
```

## MA0021: Use StringComparer.GetHashCode instead of string.GetHashCode

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0021.md)

Reports `string.GetHashCode()`, which does not show the comparison rules the hash belongs to. A hash must agree with the equality it is used with, so naming the comparer makes a mismatch visible.

**Breaks the rule**

```csharp
public sealed class Sku(string code)
{
    public string Code { get; } = code;

    public override bool Equals(object? obj) => obj is Sku other && string.Equals(Code, other.Code, StringComparison.Ordinal);

    public override int GetHashCode() => Code.GetHashCode();
}
```

**Fixed**

```csharp
public sealed class Sku(string code)
{
    public string Code { get; } = code;

    public override bool Equals(object? obj) => obj is Sku other && string.Equals(Code, other.Code, StringComparison.Ordinal);

    public override int GetHashCode() => StringComparer.Ordinal.GetHashCode(Code);
}
```

## MA0022: Return Task.FromResult instead of returning null

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0022.md)

Reports returning `null` from a non-async method whose return type is a task, because awaiting a null task throws `NullReferenceException`.

**Breaks the rule**

```csharp
public class OrderCache
{
    public Task<string?> FindAsync(int id)
    {
        return null;
    }
}
```

**Fixed**

```csharp
public class OrderCache
{
    public Task<string?> FindAsync(int id)
    {
        return Task.FromResult<string?>(null);
    }
}
```

## MA0023: Use RegexOptions.ExplicitCapture or named groups

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0023.md)

Reports regular expressions with unnamed groups, which are captured even when nothing reads them. Adding `ExplicitCapture` stops numbered access such as `Groups[1]` from working, so name any group whose value is used.

**Breaks the rule**

```csharp
using System.Text.RegularExpressions;

var sku = new Regex("^(TEA|COFFEE)-[0-9]+$", RegexOptions.None, TimeSpan.FromSeconds(1));
Console.WriteLine(sku.IsMatch("TEA-01"));
```

**Fixed**

```csharp
using System.Text.RegularExpressions;

var sku = new Regex("^(TEA|COFFEE)-[0-9]+$", RegexOptions.ExplicitCapture, TimeSpan.FromSeconds(1));
Console.WriteLine(sku.IsMatch("TEA-01"));
```

## MA0024: Use an explicit StringComparer when possible

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0024.md)

Reports `EqualityComparer<string>.Default` and `Comparer<string>.Default`, which hide the comparison rules. The first is ordinal but the second uses the current culture, so sort order can vary between machines.

**Breaks the rule**

```csharp
var names = new List<string> { "tea", "Coffee" };
names.Sort(Comparer<string>.Default);
```

**Fixed**

```csharp
var names = new List<string> { "tea", "Coffee" };
names.Sort(StringComparer.Ordinal);
```

## MA0025: Implement the functionality instead of throwing NotImplementedException

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0025.md)

Reports `throw new NotImplementedException()`, which marks unfinished code. Members that are left out on purpose should throw `NotSupportedException`; as a build error the rule also blocks work-in-progress stubs.

**Breaks the rule**

```csharp
public class ReadOnlyOrderStore
{
    public void Delete(int id) => throw new NotImplementedException();
}
```

**Fixed**

```csharp
public class ReadOnlyOrderStore
{
    public void Delete(int id) => throw new NotSupportedException("Orders cannot be deleted.");
}
```

## MA0026: Fix TODO comment

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0026.md)

Reports every `TODO` comment, so unfinished work shows up in the build. As a build error it stops anyone from committing a TODO, so it suits teams that track such work elsewhere.

**Breaks the rule**

```csharp
static decimal Total(decimal net, decimal vatRate)
{
    // TODO add VAT
    return net;
}

Console.WriteLine(Total(100m, 0.2m));
```

**Fixed**

```csharp
static decimal Total(decimal net, decimal vatRate)
{
    return net * (1 + vatRate);
}

Console.WriteLine(Total(100m, 0.2m));
```

## MA0027: Prefer rethrowing an exception implicitly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0027.md)

Reports `throw ex;` inside a catch block, which replaces the original stack trace with a new one. Equivalent to CA2200.

**Breaks the rule**

```csharp
try
{
    File.Delete("invoice.pdf");
}
catch (IOException ex)
{
    Console.WriteLine(ex.Message);
    throw ex;
}
```

**Fixed**

```csharp
try
{
    File.Delete("invoice.pdf");
}
catch (IOException ex)
{
    Console.WriteLine(ex.Message);
    throw;
}
```

## MA0028: Optimize StringBuilder usage

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0028.md)

Reports `StringBuilder` calls that build a temporary string first, such as appending an interpolated string, a `ToString()` result or a `string.Join`. Overlaps CA1830 and CA1834, and only matters for performance.

**Breaks the rule**

```csharp
using System.Text;

var quantities = new[] { 3, 5 };
var summary = new StringBuilder();
summary.Append(string.Join(", ", quantities));
Console.WriteLine(summary);
```

**Fixed**

```csharp
using System.Text;

var quantities = new[] { 3, 5 };
var summary = new StringBuilder();
summary.AppendJoin(", ", quantities);
Console.WriteLine(summary);
```

## MA0029: Combine LINQ methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0029.md)

Reports a `Where` followed by a method that accepts the same predicate, such as `Any`, `First` or `Count`, where one call would do.

**Breaks the rule**

```csharp
int[] totals = [10, 25, 40];
var hasLarge = totals.Where(total => total > 20).Any();
Console.WriteLine(hasLarge);
```

**Fixed**

```csharp
int[] totals = [10, 25, 40];
var hasLarge = totals.Any(total => total > 20);
Console.WriteLine(hasLarge);
```

## MA0030: Remove useless OrderBy call

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0030.md)

Reports a second `OrderBy` straight after the first, which re-sorts everything and makes the first sort pointless as a primary order. The usual intent is `ThenBy`, but that changes the resulting order, so check which key should come first.

**Breaks the rule**

```csharp
string[] names = ["tea", "coffee", "milk"];
var sorted = names.OrderBy(name => name.Length).OrderBy(name => name[0]);
Console.WriteLine(string.Join(", ", sorted));
```

**Fixed**

```csharp
string[] names = ["tea", "coffee", "milk"];
var sorted = names.OrderBy(name => name.Length).ThenBy(name => name[0]);
Console.WriteLine(string.Join(", ", sorted));
```

## MA0031: Optimize Enumerable.Count() usage

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0031.md)

Reports comparing `Count()` with a number, which enumerates the whole sequence when a few items would settle the answer. Similar to CA1827 but reports more cases.

**Breaks the rule**

```csharp
static bool NeedsPaging(IEnumerable<string> orders) => orders.Count() > 10;

Console.WriteLine(NeedsPaging(args));
```

**Fixed**

```csharp
static bool NeedsPaging(IEnumerable<string> orders) => orders.Skip(10).Any();

Console.WriteLine(NeedsPaging(args));
```

## MA0032: Use an overload with a CancellationToken argument, even when no token is available in scope

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0032.md)

Reports calls that could take a `CancellationToken` even when the caller has none to pass, so fixing it usually means adding a parameter. Off by default, and it skips overrides and interface implementations; MA0040 reports only the calls where a token is already available.

**Breaks the rule**

```csharp
public class InvoiceReader
{
    public Task<string> ReadAsync(string path)
    {
        return File.ReadAllTextAsync(path);
    }
}
```

**Fixed**

```csharp
public class InvoiceReader
{
    public Task<string> ReadAsync(string path, CancellationToken cancellationToken)
    {
        return File.ReadAllTextAsync(path, cancellationToken);
    }
}
```

## MA0033: Do not tag instance fields with ThreadStaticAttribute

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0033.md)

Reports `[ThreadStatic]` on an instance field, where the attribute has no effect and the field is shared between threads as usual. Equivalent to CA2259.

**Breaks the rule**

```csharp
public class OrderContext
{
    [ThreadStatic]
    private int _depth;

    public int Enter() => ++_depth;
}
```

**Fixed**

```csharp
public class OrderContext
{
    [ThreadStatic]
    private static int _depth;

    public int Enter() => ++_depth;
}
```

## MA0035: Do not use dangerous threading methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0035.md)

Reports `Thread.Abort`, `Suspend` and `Resume`, which stop a thread at an arbitrary point. Mostly relevant to .NET Framework: on modern .NET these methods are obsolete and throw `PlatformNotSupportedException`.

**Breaks the rule**

```csharp
public class OrderPoller(Thread worker)
{
    public void Stop() => worker.Abort();
}
```

**Fixed**

```csharp
public class OrderPoller(CancellationTokenSource cancellation)
{
    public void Stop() => cancellation.Cancel();
}
```

## MA0036: Make class static

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0036.md)

Reports classes with only static members that are not marked `static`, so they can still be instantiated by mistake. Similar to CA1052.

**Breaks the rule**

```csharp
public class VatRates
{
    public const decimal Standard = 0.2m;

    public static decimal Apply(decimal net) => net * (1 + Standard);
}
```

**Fixed**

```csharp
public static class VatRates
{
    public const decimal Standard = 0.2m;

    public static decimal Apply(decimal net) => net * (1 + Standard);
}
```

## MA0037: Remove empty statement

✅ **Enabled** at `error`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `error`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0037.md)

Reports a stray semicolon that forms an empty statement. After an `if` or `while` it silently detaches the block that follows, so the body runs every time; the code fix keeps that behaviour and leaves an empty `if`, so correct it by hand.

**Breaks the rule**

```csharp
var isPaid = args.Length > 0;
if (isPaid);
{
    Console.WriteLine("Shipping order");
}
```

**Fixed**

```csharp
var isPaid = args.Length > 0;
if (isPaid)
{
    Console.WriteLine("Shipping order");
}
```

## MA0038: Make method static (deprecated, use CA1822 instead)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0038.md)

Reports methods that use no instance state and could be static. Deprecated: use CA1822 instead, which supports more cases.

**Breaks the rule**

```csharp
public class Checkout(decimal delivery)
{
    public decimal Total(decimal net) => AddVat(net) + delivery;

    private decimal AddVat(decimal net) => net * 1.2m;
}
```

**Fixed**

```csharp
public class Checkout(decimal delivery)
{
    public decimal Total(decimal net) => AddVat(net) + delivery;

    private static decimal AddVat(decimal net) => net * 1.2m;
}
```

## MA0039: Do not write your own certificate validation method

✅ **Enabled** at `error`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0039.md)

Reports assigning a custom certificate validation callback, which is often used to switch validation off altogether. Similar in intent to CA5359, but it reports any callback, including ones that do validate properly.

**Breaks the rule**

```csharp
using var handler = new HttpClientHandler();
handler.ServerCertificateCustomValidationCallback = (_, _, _, _) => true;
using var client = new HttpClient(handler);
```

**Fixed**

```csharp
using var handler = new HttpClientHandler();
using var client = new HttpClient(handler);
```

## MA0040: Forward the CancellationToken parameter to methods that take one

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0040.md)

Reports calls that ignore a `CancellationToken` already in scope, so cancelling the caller does not stop the inner work. Similar to CA2016 but finds tokens in more places.

**Breaks the rule**

```csharp
public class InvoiceReader
{
    public Task<string> ReadAsync(string path, CancellationToken cancellationToken)
    {
        return File.ReadAllTextAsync(path);
    }
}
```

**Fixed**

```csharp
public class InvoiceReader
{
    public Task<string> ReadAsync(string path, CancellationToken cancellationToken)
    {
        return File.ReadAllTextAsync(path, cancellationToken);
    }
}
```

## MA0041: Make property static (deprecated, use CA1822 instead)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0041.md)

Reports properties that use no instance state and could be static. Deprecated: use CA1822 instead, which supports more cases.

**Breaks the rule**

```csharp
public class Checkout(decimal delivery)
{
    public decimal Total(decimal net) => net * (1 + VatRate) + delivery;

    private decimal VatRate => 0.2m;
}
```

**Fixed**

```csharp
public class Checkout(decimal delivery)
{
    public decimal Total(decimal net) => net * (1 + VatRate) + delivery;

    private static decimal VatRate => 0.2m;
}
```

## MA0042: Do not use blocking calls when the calling method is async

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0042.md)

Reports blocking calls such as `.Result`, `.Wait()` and `Thread.Sleep` in methods that are async or could be without changing their return type. Similar to CA1849 with fewer false positives, according to its docs.

**Breaks the rule**

```csharp
public class OrderImporter
{
    public async Task ImportAsync(string path, CancellationToken cancellationToken)
    {
        Thread.Sleep(500);
        var orders = await File.ReadAllLinesAsync(path, cancellationToken);
        Console.WriteLine(orders.Length);
    }
}
```

**Fixed**

```csharp
public class OrderImporter
{
    public async Task ImportAsync(string path, CancellationToken cancellationToken)
    {
        await Task.Delay(500, cancellationToken);
        var orders = await File.ReadAllLinesAsync(path, cancellationToken);
        Console.WriteLine(orders.Length);
    }
}
```

## MA0043: Use nameof operator in ArgumentException

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0043.md)

Reports argument exceptions that spell the parameter name as a string, which goes stale when the parameter is renamed. Equivalent to CA1507.

**Breaks the rule**

```csharp
public class Order
{
    public void SetQuantity(int quantity)
    {
        if (quantity < 1)
        {
            throw new ArgumentOutOfRangeException("quantity");
        }
    }
}
```

**Fixed**

```csharp
public class Order
{
    public void SetQuantity(int quantity)
    {
        if (quantity < 1)
        {
            throw new ArgumentOutOfRangeException(nameof(quantity));
        }
    }
}
```

## MA0044: Remove useless ToString call

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0044.md)

Reports `ToString()` on a value that is already a string, where the call does nothing.

**Breaks the rule**

```csharp
var sku = "TEA-01";
Console.WriteLine(sku.ToString());
```

**Fixed**

```csharp
var sku = "TEA-01";
Console.WriteLine(sku);
```

## MA0045: Do not use blocking calls, even when the calling method must become async

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0045.md)

Reports blocking calls even in synchronous methods, so the fix changes the return type and every caller. Off by default and skips members visible outside the assembly; MA0042 reports only the calls that can be fixed in place.

**Breaks the rule**

```csharp
internal class InvoiceReader
{
    public string Read(string path)
    {
        return File.ReadAllText(path);
    }
}
```

**Fixed**

```csharp
internal class InvoiceReader
{
    public async Task<string> Read(string path)
    {
        return await File.ReadAllTextAsync(path);
    }
}
```

## MA0046: Use EventHandler\<T\> to declare events

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0046.md)

Reports events declared with `Action` or a custom delegate instead of `EventHandler<T>`, whose data type must derive from `EventArgs`. Similar to CA1003, which by default covers only public types.

**Breaks the rule**

```csharp
public class Order
{
    public event Action<int>? Shipped;

    public void Ship(int id) => Shipped?.Invoke(id);
}
```

**Fixed**

```csharp
public class Order
{
    public event EventHandler<ShippedEventArgs>? Shipped;

    public void Ship(int id) => Shipped?.Invoke(this, new ShippedEventArgs(id));
}

public class ShippedEventArgs(int id) : EventArgs
{
    public int Id { get; } = id;
}
```

## MA0047: Declare types in namespaces

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0047.md)

Reports types declared outside any namespace, where their names can collide with others. Equivalent to CA1050.

**Breaks the rule**

```csharp
public class Invoice
{
    public decimal Total { get; init; }
}
```

**Fixed**

```csharp
namespace Shop.Billing;

public class Invoice
{
    public decimal Total { get; init; }
}
```

## MA0048: File name must match type name

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0048.md)

Reports a type whose name differs from its file name, which makes it hard to find outside an IDE. It also reports extra types in a shared file unless `MA0048.mode` or an exclusion allows them; similar to SA1649.

**Breaks the rule**

```csharp
// OrderLine.cs
namespace Shop;

public class Line
{
    public int Quantity { get; init; }
}
```

**Fixed**

```csharp
// OrderLine.cs
namespace Shop;

public class OrderLine
{
    public int Quantity { get; init; }
}
```

## MA0049: Type name should not match containing namespace

✅ **Enabled** at `error`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0049.md)

Reports a type with the same name as its namespace, which forces callers to write `Billing.Billing`. Similar to CA1724, which compares against every referenced namespace.

**Breaks the rule**

```csharp
namespace Shop.Billing;

public class Billing
{
    public decimal Total { get; init; }
}
```

**Fixed**

```csharp
namespace Shop.Billing;

public class Invoice
{
    public decimal Total { get; init; }
}
```

## MA0050: Validate arguments correctly in iterator methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0050.md)

Reports argument checks inside a method that uses `yield`, because they do not run until the result is first enumerated. The fix checks straight away and moves the iterator into a local function.

**Breaks the rule**

```csharp
public class OrderNumbers
{
    public static IEnumerable<int> Take(int count)
    {
        ArgumentOutOfRangeException.ThrowIfNegative(count);
        for (var i = 1; i <= count; i++)
        {
            yield return i;
        }
    }
}
```

**Fixed**

```csharp
public class OrderNumbers
{
    public static IEnumerable<int> Take(int count)
    {
        ArgumentOutOfRangeException.ThrowIfNegative(count);
        return Iterate();

        IEnumerable<int> Iterate()
        {
            for (var i = 1; i <= count; i++)
            {
                yield return i;
            }
        }
    }
}
```

## MA0051: Method is too long

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0051.md)

Reports methods longer than 60 lines or 40 statements by default. The example lowers the statement limit to stay short; there is no code fix, so enforcing this on existing code means refactoring by hand.

With this in `.editorconfig`:

```ini
[*.cs]
MA0051.maximum_statements_per_method = 3
```

**Breaks the rule**

```csharp
public class Checkout
{
    public decimal Total(decimal price, int quantity)
    {
        var net = price * quantity;
        var discount = net > 100 ? net * 0.1m : 0;
        var vat = (net - discount) * 0.2m;
        return net - discount + vat;
    }
}
```

**Fixed**

```csharp
public class Checkout
{
    public decimal Total(decimal price, int quantity)
    {
        var net = ApplyDiscount(price * quantity);
        var vat = net * 0.2m;
        return net + vat;
    }

    private static decimal ApplyDiscount(decimal net) => net > 100 ? net * 0.9m : net;
}
```

## MA0052: Replace constant Enum.ToString with nameof

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0052.md)

Reports `ToString()` on a named enum member, which looks the name up at run time when `nameof` gives it at compile time. If two members share a value the two can return different names.

**Breaks the rule**

```csharp
Console.WriteLine(OrderStatus.Shipped.ToString());

enum OrderStatus
{
    Pending,
    Shipped,
}
```

**Fixed**

```csharp
Console.WriteLine(nameof(OrderStatus.Shipped));

enum OrderStatus
{
    Pending,
    Shipped,
}
```

## MA0053: Make class or record sealed

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0053.md)

Reports classes and records that nothing inherits from and that are not sealed. By default it skips public types, exceptions and types with virtual members, each of which has its own option; similar to CA1852.

**Breaks the rule**

```csharp
internal class InvoiceFormatter
{
    public string Format(int number) => $"INV-{number}";
}
```

**Fixed**

```csharp
internal sealed class InvoiceFormatter
{
    public string Format(int number) => $"INV-{number}";
}
```

## MA0054: Embed the caught exception as innerException

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0054.md)

Reports throwing a new exception from a catch block without passing on the caught one, which loses the original cause and stack trace.

**Breaks the rule**

```csharp
try
{
    File.ReadAllText("invoice.txt");
}
catch (IOException ex)
{
    throw new InvalidOperationException("Could not load the invoice.");
}
```

**Fixed**

```csharp
try
{
    File.ReadAllText("invoice.txt");
}
catch (IOException ex)
{
    throw new InvalidOperationException("Could not load the invoice.", ex);
}
```

## MA0055: Do not use finalizer

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0055.md)

Reports every finalizer, because they are hard to write correctly and a `SafeHandle` normally does the job. It also rejects the finalizer in the standard dispose pattern that CA1063 checks.

**Breaks the rule**

```csharp
public sealed class ReceiptFile(string path) : IDisposable
{
    private readonly FileStream _stream = File.Create(path);

    ~ReceiptFile() => Dispose();

    public void Dispose() => _stream.Dispose();
}
```

**Fixed**

```csharp
public sealed class ReceiptFile(string path) : IDisposable
{
    private readonly FileStream _stream = File.Create(path);

    public void Dispose() => _stream.Dispose();
}
```

## MA0056: Do not call overridable members in constructor

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0056.md)

Reports constructors that call virtual members, because an override runs before the derived constructor has finished. Similar to CA2214 but also covers virtual properties and inherited members.

**Breaks the rule**

```csharp
public class Report
{
    public Report()
    {
        Title = BuildTitle();
    }

    public string Title { get; }

    protected virtual string BuildTitle() => "Report";
}
```

**Fixed**

```csharp
public class Report
{
    public string Title => BuildTitle();

    protected virtual string BuildTitle() => "Report";
}
```

## MA0057: Class name should end with 'Attribute'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0057.md)

Reports attribute classes whose name does not end in `Attribute`. Equivalent to CA1710, which covers other suffixes too.

**Breaks the rule**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public sealed class Audited : Attribute
{
}
```

**Fixed**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public sealed class AuditedAttribute : Attribute
{
}
```

## MA0058: Class name should end with 'Exception'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0058.md)

Reports exception classes whose name does not end in `Exception`. Equivalent to CA1710, which covers other suffixes too.

**Breaks the rule**

```csharp
public class PaymentDeclined(string message) : Exception(message)
{
}
```

**Fixed**

```csharp
public class PaymentDeclinedException(string message) : Exception(message)
{
}
```

## MA0059: Class name should end with 'EventArgs'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0059.md)

Reports event data classes whose name does not end in `EventArgs`. Equivalent to CA1710, which covers other suffixes too.

**Breaks the rule**

```csharp
public class OrderShipped(int orderId) : EventArgs
{
    public int OrderId { get; } = orderId;
}
```

**Fixed**

```csharp
public class OrderShippedEventArgs(int orderId) : EventArgs
{
    public int OrderId { get; } = orderId;
}
```

## MA0060: The return value of the method should be used

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0060.md)

Reports ignoring a return value that matters, such as `Stream.Read`, which may read fewer bytes than asked, or a string method that returns a new string. Overlaps CA1806 and CA2022 but covers more methods, including `TryParse`.

**Breaks the rule**

```csharp
using var stream = File.OpenRead("invoice.pdf");
var header = new byte[4];
stream.Read(header, 0, header.Length);
Console.WriteLine(header[0]);
```

**Fixed**

```csharp
using var stream = File.OpenRead("invoice.pdf");
var header = new byte[4];
stream.ReadExactly(header, 0, header.Length);
Console.WriteLine(header[0]);
```

## MA0061: Method overrides should not change default values

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0061.md)

Reports an override whose default argument differs from the base method. The compiler picks the default from the variable's type, so the same object behaves differently when called through the base class.

**Breaks the rule**

```csharp
public class Exporter
{
    public virtual void Export(int pageSize = 50) => Console.WriteLine(pageSize);
}

public class CsvExporter : Exporter
{
    public override void Export(int pageSize = 500) => Console.WriteLine($"csv {pageSize}");
}
```

**Fixed**

```csharp
public class Exporter
{
    public virtual void Export(int pageSize = 50) => Console.WriteLine(pageSize);
}

public class CsvExporter : Exporter
{
    public override void Export(int pageSize = 50) => Console.WriteLine($"csv {pageSize}");
}
```

## MA0062: Non-flags enums should not be marked with "FlagsAttribute"

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0062.md)

Reports `[Flags]` enums with a value that is neither a power of two nor a combination of other members. Equivalent to CA2217; `MA0062.allow_all_bits_set_value = true` allows `All = ~None`, and the code fix removes `[Flags]` instead of correcting the value.

**Breaks the rule**

```csharp
[Flags]
public enum DeliveryOptions
{
    None = 0,
    Signed = 1,
    Tracked = 2,
    Insured = 5,
}
```

**Fixed**

```csharp
[Flags]
public enum DeliveryOptions
{
    None = 0,
    Signed = 1,
    Tracked = 2,
    Insured = 4,
}
```

## MA0063: Use Where before OrderBy

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0063.md)

Reports `OrderBy` followed by `Where`, which sorts items that are then thrown away.

**Breaks the rule**

```csharp
int[] totals = [40, 10, 25];
var large = totals.OrderBy(total => total).Where(total => total > 20);
Console.WriteLine(string.Join(", ", large));
```

**Fixed**

```csharp
int[] totals = [40, 10, 25];
var large = totals.Where(total => total > 20).OrderBy(total => total);
Console.WriteLine(string.Join(", ", large));
```

## MA0064: Avoid locking on publicly accessible instance

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0064.md)

Reports locking on `this`, a `Type` or a public field, because unrelated code can lock the same object and cause a deadlock.

**Breaks the rule**

```csharp
public class StockCounter
{
    private int _count;

    public void Add(int quantity)
    {
        lock (this)
        {
            _count += quantity;
        }
    }
}
```

**Fixed**

```csharp
public class StockCounter
{
    private readonly Lock _lock = new();
    private int _count;

    public void Add(int quantity)
    {
        lock (_lock)
        {
            _count += quantity;
        }
    }
}
```

## MA0065: Default ValueType.Equals or HashCode is used for struct equality

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0065.md)

Reports calling `Equals` or `GetHashCode` on a struct that does not override them, because the inherited versions are often slow. Similar to CA1815, which reports the struct itself whether or not it is compared.

**Breaks the rule**

```csharp
var paid = new Money { Pence = 500 };
var due = new Money { Pence = 500 };
Console.WriteLine(paid.Equals(due));

struct Money
{
    public int Pence;
}
```

**Fixed**

```csharp
var paid = new Money { Pence = 500 };
var due = new Money { Pence = 500 };
Console.WriteLine(paid.Equals(due));

record struct Money
{
    public int Pence;
}
```

## MA0066: Hash table unfriendly type is used in a hash table

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0066.md)

Reports a struct with default equality used as a key in a `Dictionary`, `HashSet` or similar, where every lookup pays for the slow comparison. Similar to CA1815, which reports the struct whether or not it is used as a key.

**Breaks the rule**

```csharp
var stock = new Dictionary<ShelfPosition, int>();
Console.WriteLine(stock.Count);

struct ShelfPosition
{
    public int Aisle;
    public int Bay;
}
```

**Fixed**

```csharp
var stock = new Dictionary<ShelfPosition, int>();
Console.WriteLine(stock.Count);

record struct ShelfPosition
{
    public int Aisle;
    public int Bay;
}
```

## MA0067: Use Guid.Empty

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0067.md)

Reports `new Guid()`, which gives the all-zero value and is easily mistaken for generating a new id.

**Breaks the rule**

```csharp
var customerId = new Guid();
Console.WriteLine(customerId);
```

**Fixed**

```csharp
var customerId = Guid.Empty;
Console.WriteLine(customerId);
```

## MA0068: Invalid parameter name for nullable attribute

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0068.md)

Reports `[NotNullIfNotNull]` naming a parameter that does not exist, which happens when the parameter is renamed. The compiler gives no error, so the attribute silently stops informing its null analysis.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class SkuParser
{
    [return: NotNullIfNotNull("input")]
    public static string? Normalise(string? sku) => sku?.Trim();
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class SkuParser
{
    [return: NotNullIfNotNull(nameof(sku))]
    public static string? Normalise(string? sku) => sku?.Trim();
}
```

## MA0069: Non-constant static fields should not be visible

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0069.md)

Reports static fields that are visible outside the assembly and are neither `const` nor `readonly`, because any code can change them for everyone. Equivalent to CA2211.

**Breaks the rule**

```csharp
public static class VatRates
{
    public static decimal Standard = 0.2m;
}
```

**Fixed**

```csharp
public static class VatRates
{
    public static readonly decimal Standard = 0.2m;
}
```

## MA0070: Obsolete attributes should include explanations

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0070.md)

Reports `[Obsolete]` without a message, which tells callers to stop using a member but not what to use instead. Equivalent to CA1041.

**Breaks the rule**

```csharp
public class OrderService
{
    [Obsolete]
    public void Submit(int id) => Place(id);

    public void Place(int id) => Console.WriteLine(id);
}
```

**Fixed**

```csharp
public class OrderService
{
    [Obsolete("Use Place instead.")]
    public void Submit(int id) => Place(id);

    public void Place(int id) => Console.WriteLine(id);
}
```

## MA0071: Avoid using redundant else

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0071.md)

Reports an `else` after a branch that already returns, throws, breaks or continues, because it only adds nesting.

**Breaks the rule**

```csharp
static decimal DeliveryCharge(decimal total)
{
    if (total > 50)
    {
        return 0;
    }
    else
    {
        return 3.95m;
    }
}

Console.WriteLine(DeliveryCharge(20));
```

**Fixed**

```csharp
static decimal DeliveryCharge(decimal total)
{
    if (total > 50)
    {
        return 0;
    }

    return 3.95m;
}

Console.WriteLine(DeliveryCharge(20));
```

## MA0072: Do not throw from a finally block

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0072.md)

Reports throwing from a `finally` block, which hides any exception already on its way out of the `try`. Equivalent to CA2219.

**Breaks the rule**

```csharp
try
{
    File.AppendAllText("orders.log", "order placed");
}
finally
{
    if (!File.Exists("orders.log"))
    {
        throw new FileNotFoundException("The order log is missing.");
    }
}
```

**Fixed**

```csharp
File.AppendAllText("orders.log", "order placed");
if (!File.Exists("orders.log"))
{
    throw new FileNotFoundException("The order log is missing.");
}
```

## MA0073: Avoid comparison with bool constant

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0073.md)

Reports comparing a `bool` with `true` or `false`, which adds nothing to the condition.

**Breaks the rule**

```csharp
var isPaid = args.Length > 0;
if (isPaid == false)
{
    Console.WriteLine("Payment due");
}
```

**Fixed**

```csharp
var isPaid = args.Length > 0;
if (!isPaid)
{
    Console.WriteLine("Payment due");
}
```

## MA0074: Avoid implicit culture-sensitive methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0074.md)

Reports string calls that use the current culture unless told otherwise, such as `StartsWith` and `IndexOf`, so results can differ between machines. Equivalent to CA1310; choosing `Ordinal` can change behaviour, which is usually the point.

**Breaks the rule**

```csharp
var sku = "TEA-01";
Console.WriteLine(sku.StartsWith("TEA"));
```

**Fixed**

```csharp
var sku = "TEA-01";
Console.WriteLine(sku.StartsWith("TEA", StringComparison.Ordinal));
```

## MA0075: Do not use implicit culture-sensitive ToString

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0075.md)

Reports joining a number, date or similar value to a string with `+`, which formats it using the current culture. MA0076 does the same for interpolated strings.

**Breaks the rule**

```csharp
var total = 19.99m;
var line = "Total: " + total;
Console.WriteLine(line);
```

**Fixed**

```csharp
using System.Globalization;

var total = 19.99m;
var line = "Total: " + total.ToString(CultureInfo.InvariantCulture);
Console.WriteLine(line);
```

## MA0076: Do not use implicit culture-sensitive ToString in interpolated strings

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0076.md)

Reports interpolated strings containing a number, date or similar value, which are formatted using the current culture. Likely to be noisy in log and console text, where culture rarely matters.

**Breaks the rule**

```csharp
var total = 19.99m;
var line = $"Total: {total}";
Console.WriteLine(line);
```

**Fixed**

```csharp
using System.Globalization;

var total = 19.99m;
var line = string.Create(CultureInfo.InvariantCulture, $"Total: {total}");
Console.WriteLine(line);
```

## MA0077: A class that provides Equals(T) should implement IEquatable\<T\>

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0077.md)

Reports a type with an `Equals(T)` method that does not implement `IEquatable<T>`, so collections and generic code never call it. Similar to CA1066, which looks at value types that override `Equals(object)`.

**Breaks the rule**

```csharp
public sealed class Sku(string code)
{
    public string Code { get; } = code;

    public bool Equals(Sku? other) => string.Equals(Code, other?.Code, StringComparison.Ordinal);
}
```

**Fixed**

```csharp
public sealed class Sku(string code) : IEquatable<Sku>
{
    public string Code { get; } = code;

    public bool Equals(Sku? other) => string.Equals(Code, other?.Code, StringComparison.Ordinal);
}
```

## MA0078: Use 'Cast' instead of 'Select' to cast

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0078.md)

Reports a `Select` whose only job is to cast each item, which `Cast<T>` states directly.

**Breaks the rule**

```csharp
string[] skus = ["TEA-01", "TEA-02"];
var values = skus.Select(sku => (object)sku);
Console.WriteLine(values.Count());
```

**Fixed**

```csharp
string[] skus = ["TEA-01", "TEA-02"];
var values = skus.Cast<object>();
Console.WriteLine(values.Count());
```

## MA0079: Forward the CancellationToken using .WithCancellation()

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0079.md)

Reports `await foreach` that ignores a `CancellationToken` already in scope, so the loop cannot be cancelled. Similar to CA2016, which does not cover `await foreach`.

**Breaks the rule**

```csharp
public class OrderPrinter
{
    public async Task PrintAsync(IAsyncEnumerable<string> orders, CancellationToken cancellationToken)
    {
        await foreach (var order in orders)
        {
            Console.WriteLine(order);
        }
    }
}
```

**Fixed**

```csharp
public class OrderPrinter
{
    public async Task PrintAsync(IAsyncEnumerable<string> orders, CancellationToken cancellationToken)
    {
        await foreach (var order in orders.WithCancellation(cancellationToken))
        {
            Console.WriteLine(order);
        }
    }
}
```

## MA0080: Use a cancellation token using .WithCancellation()

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0080.md)

Reports `await foreach` without a `CancellationToken` even when the method has none to pass, so fixing it usually means adding a parameter. Off by default; MA0079 reports only the loops where a token is already available.

**Breaks the rule**

```csharp
public class OrderPrinter
{
    public async Task PrintAsync(IAsyncEnumerable<string> orders)
    {
        await foreach (var order in orders)
        {
            Console.WriteLine(order);
        }
    }
}
```

**Fixed**

```csharp
public class OrderPrinter
{
    public async Task PrintAsync(IAsyncEnumerable<string> orders, CancellationToken cancellationToken)
    {
        await foreach (var order in orders.WithCancellation(cancellationToken))
        {
            Console.WriteLine(order);
        }
    }
}
```

## MA0081: Method overrides should not omit params keyword

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0081.md)

Reports an override that drops the `params` keyword its base method has, which hides from readers that callers may pass separate arguments.

**Breaks the rule**

```csharp
public class Notifier
{
    public virtual void Send(params string[] recipients) => Console.WriteLine(recipients.Length);
}

public class EmailNotifier : Notifier
{
    public override void Send(string[] recipients) => Console.WriteLine($"email {recipients.Length}");
}
```

**Fixed**

```csharp
public class Notifier
{
    public virtual void Send(params string[] recipients) => Console.WriteLine(recipients.Length);
}

public class EmailNotifier : Notifier
{
    public override void Send(params string[] recipients) => Console.WriteLine($"email {recipients.Length}");
}
```

## MA0082: NaN should not be used in comparisons

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0082.md)

Reports comparing a value with `NaN` using an operator, which never finds a match because `NaN` is not equal to anything, itself included. Equivalent to CA2242.

**Breaks the rule**

```csharp
var average = double.Parse(args[0]);
if (average == double.NaN)
{
    Console.WriteLine("No ratings yet");
}
```

**Fixed**

```csharp
var average = double.Parse(args[0]);
if (double.IsNaN(average))
{
    Console.WriteLine("No ratings yet");
}
```

## MA0083: ConstructorArgument parameters should exist in constructors

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0083.md)

Reports a XAML `[ConstructorArgument]` naming a parameter that no constructor has. Only relevant to WPF markup extensions.

**Breaks the rule**

```csharp
using System.Windows.Markup;

public class CurrencyExtension : MarkupExtension
{
    public CurrencyExtension(string code) => Code = code;

    [ConstructorArgument("currency")]
    public string Code { get; set; }

    public override object ProvideValue(IServiceProvider serviceProvider) => Code;
}
```

**Fixed**

```csharp
using System.Windows.Markup;

public class CurrencyExtension : MarkupExtension
{
    public CurrencyExtension(string code) => Code = code;

    [ConstructorArgument("code")]
    public string Code { get; set; }

    public override object ProvideValue(IServiceProvider serviceProvider) => Code;
}
```

## MA0084: Local variables should not hide other symbols

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0084.md)

A local with the same name as a field or property (or an outer local) silently takes over the name, so an assignment meant for the member changes only the local. The catch is that it also reports harmless reuse of a member's name.

**Breaks the rule**

```csharp
public class Basket
{
    private decimal total;

    public decimal Total => total;

    public void Add(decimal price)
    {
        var total = Total + price;
    }
}
```

**Fixed**

```csharp
public class Basket
{
    private decimal total;

    public decimal Total => total;

    public void Add(decimal price)
    {
        total = Total + price;
    }
}
```

## MA0085: Anonymous delegates should not be used to unsubscribe from Events

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0085.md)

Each anonymous delegate is a new instance, so unsubscribing with one does not remove the handler that was added.

**Breaks the rule**

```csharp
public class OrderScreen
{
    public void Watch(OrderFeed feed) => feed.Updated += (sender, e) => Refresh();

    public void Unwatch(OrderFeed feed) => feed.Updated -= (sender, e) => Refresh();

    private void Refresh() => Console.WriteLine("Refreshed");
}

public class OrderFeed
{
    public event EventHandler? Updated;

    public void Publish() => Updated?.Invoke(this, EventArgs.Empty);
}
```

**Fixed**

```csharp
public class OrderScreen
{
    public void Watch(OrderFeed feed) => feed.Updated += OnUpdated;

    public void Unwatch(OrderFeed feed) => feed.Updated -= OnUpdated;

    private void OnUpdated(object? sender, EventArgs e) => Console.WriteLine("Refreshed");
}

public class OrderFeed
{
    public event EventHandler? Updated;

    public void Publish() => Updated?.Invoke(this, EventArgs.Empty);
}
```

## MA0086: Do not throw from a finalizer

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0086.md)

An exception thrown by a finalizer runs on the finalizer thread, where no caller can catch it, and ends the process. CA1065 also reports it.

**Breaks the rule**

```csharp
public class TempFile
{
    private readonly string _path = Path.GetTempFileName();

    ~TempFile()
    {
        if (!File.Exists(_path))
        {
            throw new FileNotFoundException("Already deleted", _path);
        }

        File.Delete(_path);
    }
}
```

**Fixed**

```csharp
public class TempFile
{
    private readonly string _path = Path.GetTempFileName();

    ~TempFile()
    {
        if (!File.Exists(_path))
        {
            return;
        }

        File.Delete(_path);
    }
}
```

## MA0087: Parameters with \[DefaultParameterValue\] attributes should also be marked \[Optional\]

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0087.md)

`[DefaultParameterValue]` only supplies the value; without `[Optional]` the caller still has to pass the argument. It matters only to code that uses these interop attributes instead of the `= value` syntax.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public class RetryPolicy
{
    public int Delay([DefaultParameterValue(3)] int attempts) => attempts * 100;
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public class RetryPolicy
{
    public int Delay([Optional, DefaultParameterValue(3)] int attempts) => attempts * 100;
}
```

## MA0088: Use \[DefaultParameterValue\] instead of \[DefaultValue\]

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0088.md)

`[DefaultValue]` is designer metadata and does not give a parameter a default; `[DefaultParameterValue]` does. The fixed code also needs `[Optional]`, or MA0087 reports it.

**Breaks the rule**

```csharp
using System.ComponentModel;
using System.Runtime.InteropServices;

public class RetryPolicy
{
    public int Delay([Optional, DefaultValue(3)] int attempts) => attempts * 100;
}
```

**Fixed**

```csharp
using System.ComponentModel;
using System.Runtime.InteropServices;

public class RetryPolicy
{
    public int Delay([Optional, DefaultParameterValue(3)] int attempts) => attempts * 100;
}
```

## MA0089: Optimize string method usage

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0089.md)

Passing a one-character string where a `char` overload exists does more work than needed. Culture-sensitive calls such as `StartsWith("a")` are left alone, because the `char` overload would change the result.

**Breaks the rule**

```csharp
var sku = "AB-1234";
var compact = sku.Replace("-", "_");
Console.WriteLine(compact);
```

**Fixed**

```csharp
var sku = "AB-1234";
var compact = sku.Replace('-', '_');
Console.WriteLine(compact);
```

## MA0090: Remove empty else/finally block

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0090.md)

An empty `else` or `finally` block does nothing and adds noise. Blocks holding a comment or a preprocessor directive are not reported.

**Breaks the rule**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
else
{
}
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
```

## MA0091: Sender should be 'this' for instance events

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0091.md)

Handlers rely on `sender` to know which instance raised an event, so an instance event should pass `this`.

**Breaks the rule**

```csharp
public class Order
{
    public event EventHandler? Shipped;

    public void Ship() => Shipped?.Invoke(null, EventArgs.Empty);
}
```

**Fixed**

```csharp
public class Order
{
    public event EventHandler? Shipped;

    public void Ship() => Shipped?.Invoke(this, EventArgs.Empty);
}
```

## MA0092: Sender should be 'null' for static events

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0092.md)

A static event belongs to no instance, so passing `this` as the sender suggests an owner that subscribers did not subscribe to.

**Breaks the rule**

```csharp
public class Order
{
    public static event EventHandler? AnyShipped;

    public void Ship() => AnyShipped?.Invoke(this, EventArgs.Empty);
}
```

**Fixed**

```csharp
public class Order
{
    public static event EventHandler? AnyShipped;

    public void Ship() => AnyShipped?.Invoke(null, EventArgs.Empty);
}
```

## MA0093: EventArgs should not be null when raising an event

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0093.md)

Handlers expect a non-null `EventArgs` and may dereference it; `EventArgs.Empty` says "no data" without allocating.

**Breaks the rule**

```csharp
public class Order
{
    public event EventHandler? Shipped;

    public void Ship() => Shipped?.Invoke(this, null!);
}
```

**Fixed**

```csharp
public class Order
{
    public event EventHandler? Shipped;

    public void Ship() => Shipped?.Invoke(this, EventArgs.Empty);
}
```

## MA0094: A class that provides CompareTo(T) should implement IComparable\<T\>

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0094.md)

`Sort`, `Order` and `Comparer<T>.Default` find a comparison through `IComparable<T>`, so a bare `CompareTo(T)` method is ignored by them. Fixing it brings MA0096 and MA0097 into play for the same type.

**Breaks the rule**

```csharp
public sealed class Priority
{
    public int Level { get; init; }

    public int CompareTo(Priority? other) => Level.CompareTo(other?.Level);
}
```

**Fixed**

```csharp
public sealed class Priority : IComparable<Priority>
{
    public int Level { get; init; }

    public int CompareTo(Priority? other) => Level.CompareTo(other?.Level);
}
```

## MA0095: A class that implements IEquatable\<T\> should override Equals(object)

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0095.md)

Without an `Equals(object)` override, code that compares through `object` falls back to different equality from `IEquatable<T>`. CA1067 reports the same thing.

**Breaks the rule**

```csharp
public sealed class Sku : IEquatable<Sku>
{
    public string Code { get; init; } = "";

    public bool Equals(Sku? other) => other?.Code == Code;
}
```

**Fixed**

```csharp
public sealed class Sku : IEquatable<Sku>
{
    public string Code { get; init; } = "";

    public bool Equals(Sku? other) => other?.Code == Code;

    public override bool Equals(object? obj) => Equals(obj as Sku);

    public override int GetHashCode() => StringComparer.Ordinal.GetHashCode(Code);
}
```

## MA0096: A class that implements IComparable\<T\> should also implement IEquatable\<T\>

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0096.md)

A type that can be ordered should also define equality, so that "compares as 0" and "equals" agree.

**Breaks the rule**

```csharp
public sealed class Priority : IComparable<Priority>
{
    public int Level { get; init; }

    public int CompareTo(Priority? other) => Level.CompareTo(other?.Level);
}
```

**Fixed**

```csharp
public sealed class Priority : IComparable<Priority>, IEquatable<Priority>
{
    public int Level { get; init; }

    public int CompareTo(Priority? other) => Level.CompareTo(other?.Level);

    public bool Equals(Priority? other) => other?.Level == Level;

    public override bool Equals(object? obj) => Equals(obj as Priority);

    public override int GetHashCode() => Level;
}
```

## MA0097: A class that implements IComparable\<T\> or IComparable should override comparison operators

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0097.md)

Callers expect a comparable type to work with `<`, `>`, `==` and the rest, consistently with `CompareTo`. It costs a lot of boilerplate, since all six operators are required, and overlaps with CA1036.

**Breaks the rule**

```csharp
public readonly struct Priority : IComparable<Priority>
{
    public int Level { get; init; }

    public int CompareTo(Priority other) => Level.CompareTo(other.Level);
}
```

**Fixed**

```csharp
public readonly struct Priority : IComparable<Priority>
{
    public int Level { get; init; }

    public int CompareTo(Priority other) => Level.CompareTo(other.Level);

    public override bool Equals(object? obj) => obj is Priority other && CompareTo(other) == 0;

    public override int GetHashCode() => Level;

    public static bool operator <(Priority left, Priority right) => left.CompareTo(right) < 0;

    public static bool operator <=(Priority left, Priority right) => left.CompareTo(right) <= 0;

    public static bool operator >(Priority left, Priority right) => left.CompareTo(right) > 0;

    public static bool operator >=(Priority left, Priority right) => left.CompareTo(right) >= 0;

    public static bool operator ==(Priority left, Priority right) => left.CompareTo(right) == 0;

    public static bool operator !=(Priority left, Priority right) => left.CompareTo(right) != 0;
}
```

## MA0098: Use indexer instead of LINQ methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0098.md)

On arrays and lists the indexer reads the element directly, without going through the LINQ extension method. An empty collection then throws an out-of-range exception instead of `InvalidOperationException`.

**Breaks the rule**

```csharp
var totals = new List<decimal> { 12.5m, 40m, 7m };
Console.WriteLine(totals.First());
Console.WriteLine(totals.Last());
```

**Fixed**

```csharp
var totals = new List<decimal> { 12.5m, 40m, 7m };
Console.WriteLine(totals[0]);
Console.WriteLine(totals[^1]);
```

## MA0099: Use Explicit enum value instead of 0

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0099.md)

The literal `0` converts to any enum implicitly, so it hides which member is meant and can pick an unintended overload. `MA0099.report_on = argument` limits the rule to arguments, where the overload risk is.

**Breaks the rule**

```csharp
OrderStatus status = 0;
Console.WriteLine(status);

public enum OrderStatus
{
    Draft = 0,
    Shipped = 1,
}
```

**Fixed**

```csharp
OrderStatus status = OrderStatus.Draft;
Console.WriteLine(status);

public enum OrderStatus
{
    Draft = 0,
    Shipped = 1,
}
```

## MA0100: Await task before disposing of resources

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0100.md)

Returning a task from inside a `using` disposes the resource as soon as the method returns, while the task may still be using it.

**Breaks the rule**

```csharp
public class InvoiceReader
{
    public Task<string> ReadAsync(string path)
    {
        using var reader = new StreamReader(path);
        return reader.ReadToEndAsync();
    }
}
```

**Fixed**

```csharp
public class InvoiceReader
{
    public async Task<string> ReadAsync(string path)
    {
        using var reader = new StreamReader(path);
        return await reader.ReadToEndAsync();
    }
}
```

## MA0101: String contains an implicit end of line character

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0101.md)

A line break inside a verbatim string takes whatever line ending the source file has, so the value can differ between machines and git settings. A repository that pins line endings in `.gitattributes` gains little from it.

**Breaks the rule**

```csharp
var receipt = @"Order 42
Total 12.50";
Console.WriteLine(receipt);
```

**Fixed**

```csharp
var receipt = "Order 42\n" +
    "Total 12.50";
Console.WriteLine(receipt);
```

## MA0102: Make member readonly

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0102.md)

A `readonly` struct member promises not to change the struct, which lets the compiler skip defensive copies when it is called through `in` or `readonly`. IDE0251 reports the same thing.

**Breaks the rule**

```csharp
public struct Money
{
    public decimal Amount;

    public decimal WithTax(decimal rate) => Amount * (1 + rate);
}
```

**Fixed**

```csharp
public struct Money
{
    public decimal Amount;

    public readonly decimal WithTax(decimal rate) => Amount * (1 + rate);
}
```

## MA0103: Use SequenceEqual instead of equality operator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0103.md)

`==` on spans checks whether they point at the same memory and length, not whether the characters match.

**Breaks the rule**

```csharp
ReadOnlySpan<char> prefix = args[0].AsSpan(0, 3);
ReadOnlySpan<char> expected = args[1].AsSpan(0, 3);
Console.WriteLine(prefix == expected);
```

**Fixed**

```csharp
ReadOnlySpan<char> prefix = args[0].AsSpan(0, 3);
ReadOnlySpan<char> expected = args[1].AsSpan(0, 3);
Console.WriteLine(prefix.SequenceEqual(expected));
```

## MA0104: Do not create a type with a name from the BCL

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0104.md)

A public type sharing a name with a `System` type causes ambiguous references wherever both namespaces are imported. By default it checks public types against every `System.*` namespace, so ordinary domain names can be reported.

**Breaks the rule**

```csharp
namespace Shop.Orders;

public class Range
{
    public decimal Lowest { get; init; }

    public decimal Highest { get; init; }
}
```

**Fixed**

```csharp
namespace Shop.Orders;

public class PriceRange
{
    public decimal Lowest { get; init; }

    public decimal Highest { get; init; }
}
```

## MA0105: Use the lambda parameters instead of using a closure

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0105.md)

Capturing the key allocates a closure on every call, even when the entry already exists; the factory already receives the key as a parameter.

**Breaks the rule**

```csharp
using System.Collections.Concurrent;

var labels = new ConcurrentDictionary<int, string>();
var orderId = args.Length;
var label = labels.GetOrAdd(orderId, _ => $"Order {orderId}");
Console.WriteLine(label);
```

**Fixed**

```csharp
using System.Collections.Concurrent;

var labels = new ConcurrentDictionary<int, string>();
var orderId = args.Length;
var label = labels.GetOrAdd(orderId, key => $"Order {key}");
Console.WriteLine(label);
```

## MA0106: Avoid closure by using an overload with the 'factoryArgument' parameter

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0106.md)

Capturing a local in the factory allocates a closure on every call; the `factoryArgument` overload passes the value in instead.

**Breaks the rule**

```csharp
using System.Collections.Concurrent;

var labels = new ConcurrentDictionary<int, string>();
var prefix = args[0];
var label = labels.GetOrAdd(42, key => prefix + key);
Console.WriteLine(label);
```

**Fixed**

```csharp
using System.Collections.Concurrent;

var labels = new ConcurrentDictionary<int, string>();
var prefix = args[0];
var label = labels.GetOrAdd(42, (key, text) => text + key, prefix);
Console.WriteLine(label);
```

## MA0107: Do not use object.ToString

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0107.md)

`object.ToString()` usually returns just the type name, which is rarely what a message or key needs. It reports any call resolved to `object.ToString`, even if the runtime type overrides it; MA0150 covers only the certain cases.

**Breaks the rule**

```csharp
public static class Audit
{
    public static string Describe(object order) => $"Changed {order.ToString()}";
}

public record Order(int Id);
```

**Fixed**

```csharp
public static class Audit
{
    public static string Describe(Order order) => $"Changed {order.ToString()}";
}

public record Order(int Id);
```

## MA0108: Remove redundant argument value

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0108.md)

The compiler already fills in a `[CallerArgumentExpression]` parameter, so passing the same name by hand is redundant.

**Breaks the rule**

```csharp
public class Checkout
{
    public void Submit(string orderId)
    {
        ArgumentNullException.ThrowIfNull(orderId, nameof(orderId));
        Console.WriteLine(orderId);
    }
}
```

**Fixed**

```csharp
public class Checkout
{
    public void Submit(string orderId)
    {
        ArgumentNullException.ThrowIfNull(orderId);
        Console.WriteLine(orderId);
    }
}
```

## MA0109: Consider adding an overload with a Span\<T\> or Memory\<T\>

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0109.md)

A method that takes an array makes callers holding a slice or stack buffer copy it first; a span or memory overload avoids that. It reports every externally visible method without one, so it mainly suits performance-focused libraries.

**Breaks the rule**

```csharp
public static class Checksum
{
    public static int Compute(byte[] data) => data.Sum(b => b);
}
```

**Fixed**

```csharp
public static class Checksum
{
    public static int Compute(byte[] data) => Compute(data.AsSpan());

    public static int Compute(ReadOnlySpan<byte> data)
    {
        var sum = 0;
        foreach (var b in data)
        {
            sum += b;
        }

        return sum;
    }
}
```

## MA0110: Use the Regex source generator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0110.md)

A regex with a constant pattern can be compiled at build time by `[GeneratedRegex]`, which saves start-up cost and works with trimming and AOT. SYSLIB1045 reports the same thing.

**Breaks the rule**

```csharp
using System.Text.RegularExpressions;

public class SkuParser
{
    private static readonly Regex Pattern = new Regex("^[A-Z]{2}-[0-9]+$");

    public bool IsValid(string sku) => Pattern.IsMatch(sku);
}
```

**Fixed**

```csharp
using System.Text.RegularExpressions;

public partial class SkuParser
{
    [GeneratedRegex("^[A-Z]{2}-[0-9]+$")]
    private static partial Regex Pattern();

    public bool IsValid(string sku) => Pattern().IsMatch(sku);
}
```

## MA0111: Use string.Create instead of FormattableString

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0111.md)

`string.Create` formats an interpolated string with a given culture without building a `FormattableString` first; the vendor's benchmark shows less than half the allocation.

**Breaks the rule**

```csharp
var total = 12.5m;
var line = FormattableString.Invariant($"Total: {total}");
Console.WriteLine(line);
```

**Fixed**

```csharp
using System.Globalization;

var total = 12.5m;
var line = string.Create(CultureInfo.InvariantCulture, $"Total: {total}");
Console.WriteLine(line);
```

## MA0112: Use 'Count \> 0' instead of 'Any()'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0112.md)

Reading `Count` or `Length` is a property access, while `Any()` goes through a LINQ call. CA1860 reports the same thing.

**Breaks the rule**

```csharp
var orders = new List<string> { "A1", "A2" };
if (orders.Any())
{
    Console.WriteLine("Orders waiting");
}
```

**Fixed**

```csharp
var orders = new List<string> { "A1", "A2" };
if (orders.Count > 0)
{
    Console.WriteLine("Orders waiting");
}
```

## MA0113: Use DateTime.UnixEpoch

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0113.md)

`DateTime.UnixEpoch` names the value and removes the chance of a mistyped constant. Only UTC constructions are reported, since the property is UTC.

**Breaks the rule**

```csharp
var seconds = 1_700_000_000;
var createdAt = new DateTime(1970, 1, 1, 0, 0, 0, DateTimeKind.Utc).AddSeconds(seconds);
Console.WriteLine(createdAt);
```

**Fixed**

```csharp
var seconds = 1_700_000_000;
var createdAt = DateTime.UnixEpoch.AddSeconds(seconds);
Console.WriteLine(createdAt);
```

## MA0114: Use DateTimeOffset.UnixEpoch

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0114.md)

`DateTimeOffset.UnixEpoch` names the value and removes the chance of a mistyped constant.

**Breaks the rule**

```csharp
var seconds = 1_700_000_000;
var createdAt = new DateTimeOffset(1970, 1, 1, 0, 0, 0, TimeSpan.Zero).AddSeconds(seconds);
Console.WriteLine(createdAt);
```

**Fixed**

```csharp
var seconds = 1_700_000_000;
var createdAt = DateTimeOffset.UnixEpoch.AddSeconds(seconds);
Console.WriteLine(createdAt);
```

## MA0115: Unknown component parameter

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0115.md)

A misspelled or removed component parameter compiles, then throws when the component renders. Blazor only; the example shows the C# that the Razor compiler generates for `<OrderCard Titel="Order 42" />`.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Rendering;

public class OrderCard : ComponentBase
{
    [Parameter]
    public string Title { get; set; } = "";
}

public class OrderPage : ComponentBase
{
    protected override void BuildRenderTree(RenderTreeBuilder builder)
    {
        builder.OpenComponent<OrderCard>(0);
        builder.AddAttribute(1, "Titel", "Order 42");
        builder.CloseComponent();
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Rendering;

public class OrderCard : ComponentBase
{
    [Parameter]
    public string Title { get; set; } = "";
}

public class OrderPage : ComponentBase
{
    protected override void BuildRenderTree(RenderTreeBuilder builder)
    {
        builder.OpenComponent<OrderCard>(0);
        builder.AddAttribute(1, "Title", "Order 42");
        builder.CloseComponent();
    }
}
```

## MA0116: Parameters with \[SupplyParameterFromQuery\] attributes should also be marked as \[Parameter\]

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0116.md)

Before .NET 8, `[SupplyParameterFromQuery]` had no effect on a property that was not also a `[Parameter]`. Blazor only.

**Note:** The rule turns itself off on ASP.NET Core 8 and later, so it never reports in a project on a current framework.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

[Route("/orders")]
public class OrdersPage : ComponentBase
{
    [SupplyParameterFromQuery]
    public int PageNumber { get; set; }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

[Route("/orders")]
public class OrdersPage : ComponentBase
{
    [Parameter, SupplyParameterFromQuery]
    public int PageNumber { get; set; }
}
```

## MA0117: Parameters with \[EditorRequired\] attributes should also be marked as \[Parameter\]

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0117.md)

`[EditorRequired]` asks callers to set a component parameter, which they cannot do unless the property is also a `[Parameter]`. Blazor only.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    [EditorRequired]
    public string Title { get; set; } = "";
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderCard : ComponentBase
{
    [Parameter, EditorRequired]
    public string Title { get; set; } = "";
}
```

## MA0118: \[JSInvokable\] methods must be public

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0118.md)

JavaScript interop only finds public `[JSInvokable]` methods, so calling a non-public one fails at run time. Blazor only.

**Breaks the rule**

```csharp
using Microsoft.JSInterop;

public class CartInterop
{
    [JSInvokable]
    internal void Clear() => Console.WriteLine("Cart cleared");
}
```

**Fixed**

```csharp
using Microsoft.JSInterop;

public class CartInterop
{
    [JSInvokable]
    public void Clear() => Console.WriteLine("Cart cleared");
}
```

## MA0119: JSRuntime must not be used in OnInitialized or OnInitializedAsync

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0119.md)

JavaScript interop is not available while a server-side component initialises, so the call throws during prerendering; `OnAfterRenderAsync` is the first safe place. Blazor only, and off when the analyzer detects WebAssembly.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.JSInterop;

public class OrderChart : ComponentBase
{
    [Inject]
    public IJSRuntime JS { get; set; } = default!;

    protected override async Task OnInitializedAsync()
    {
        await JS.InvokeVoidAsync("drawChart");
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.JSInterop;

public class OrderChart : ComponentBase
{
    [Inject]
    public IJSRuntime JS { get; set; } = default!;

    protected override async Task OnAfterRenderAsync(bool firstRender)
    {
        if (firstRender)
        {
            await JS.InvokeVoidAsync("drawChart");
        }
    }
}
```

## MA0120: Use InvokeVoidAsync when the returned value is not used

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0120.md)

`InvokeVoidAsync` says that no result is wanted, so nothing has to be named as a throwaway return type. Blazor and other JavaScript interop only.

**Breaks the rule**

```csharp
using Microsoft.JSInterop;

public class CartStorage(IJSRuntime js)
{
    public async Task ClearAsync()
    {
        await js.InvokeAsync<object>("localStorage.removeItem", "cart");
    }
}
```

**Fixed**

```csharp
using Microsoft.JSInterop;

public class CartStorage(IJSRuntime js)
{
    public async Task ClearAsync()
    {
        await js.InvokeVoidAsync("localStorage.removeItem", "cart");
    }
}
```

## MA0121: Do not overwrite parameter value

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0121.md)

A component that writes to its own `[Parameter]` can lose the change the next time its parent renders; state belongs in a private field. Blazor only.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class Expander : ComponentBase
{
    [Parameter]
    public bool Expanded { get; set; }

    private void Toggle()
    {
        Expanded = !Expanded;
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class Expander : ComponentBase
{
    private bool _expanded;

    [Parameter]
    public bool Expanded { get; set; }

    protected override void OnInitialized() => _expanded = Expanded;

    private void Toggle()
    {
        _expanded = !_expanded;
    }
}
```

## MA0122: Parameters with \[SupplyParameterFromQuery\] attributes are only valid in routable components (@page)

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0122.md)

Before .NET 8, only routable components (`@page`, which compiles to `[Route]`) received query values, so elsewhere the parameter was never filled. Blazor only.

**Note:** The rule turns itself off on ASP.NET Core 8 and later, so it never reports in a project on a current framework.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class OrderFilter : ComponentBase
{
    [Parameter, SupplyParameterFromQuery]
    public string? Status { get; set; }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

[Route("/orders")]
public class OrderFilter : ComponentBase
{
    [Parameter, SupplyParameterFromQuery]
    public string? Status { get; set; }
}
```

## MA0123: Sequence number must be a constant

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0123.md)

Blazor's diffing matches sequence numbers to lines of source, so a computed number makes it rebuild more of the page than necessary. Only relevant to hand-written `RenderTreeBuilder` code.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;
using Microsoft.AspNetCore.Components.Rendering;

public class OrderTitle : ComponentBase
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

public class OrderTitle : ComponentBase
{
    protected override void BuildRenderTree(RenderTreeBuilder builder)
    {
        builder.OpenElement(0, "h1");
        builder.AddContent(1, "Orders");
        builder.CloseElement();
    }
}
```

## MA0124: Microsoft.Extensions.Logging parameter type is not valid

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0124.md)

Logging one property name with different types breaks queries and index mappings in structured log stores. It checks only the names listed in `LoggerParameterTypes.txt` (or declared by assembly attribute), so it needs that file to be useful.

With this `LoggerParameterTypes.txt`:

```text
OrderId;System.Int32
```

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class Checkout(ILogger<Checkout> logger)
{
    public void Submit(int orderId)
    {
        logger.LogInformation("Submitted {OrderId}", orderId.ToString());
    }
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class Checkout(ILogger<Checkout> logger)
{
    public void Submit(int orderId)
    {
        logger.LogInformation("Submitted {OrderId}", orderId);
    }
}
```

## MA0125: The list of log parameter types contains an invalid type

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0125.md)

A type name in `LoggerParameterTypes.txt` that matches no type, through a typo or a rename like this one, is dropped from the entry's allowed types. It checks the configuration file that MA0124, MA0135 and MA0139 read, so it is silent without one.

With this `LoggerParameterTypes.txt`:

```text
OrderId;Shop.OrderId
```

**Breaks the rule**

```csharp
namespace Shop;

public readonly record struct OrderNumber(int Value);
```

**Fixed**

```csharp
namespace Shop;

public readonly record struct OrderId(int Value);
```

## MA0126: The list of log parameter types contains a duplicate

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0126.md)

When `LoggerParameterTypes.txt` lists a name twice, the last line silently replaces the earlier one. It checks the configuration file that MA0124, MA0135 and MA0139 read, so it is silent without one.

**Note:** Example not verified as a pair, because it changes a configuration file and not C# code; checked separately, the first version is reported and the second is not.

Both blocks are `LoggerParameterTypes.txt`.

**Breaks the rule**

```text
OrderId;System.Int32
OrderId;System.Int64
```

**Fixed**

```text
OrderId;System.Int32;System.Int64
```

## MA0127: Use String.Equals instead of is pattern

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0127.md)

`string.Equals` with a `StringComparison` makes the kind of comparison explicit, where `is` is silently ordinal. It is a matter of taste, since the behaviour is the same.

**Breaks the rule**

```csharp
var status = Console.ReadLine();
if (status is "shipped")
{
    Console.WriteLine("On its way");
}
```

**Fixed**

```csharp
var status = Console.ReadLine();
if (string.Equals(status, "shipped", StringComparison.Ordinal))
{
    Console.WriteLine("On its way");
}
```

## MA0128: Use 'is' operator instead of SequenceEqual

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0128.md)

From C# 11 a character span can be matched against a constant string with `is`, which is shorter than `SequenceEqual`.

**Breaks the rule**

```csharp
ReadOnlySpan<char> prefix = args[0].AsSpan(0, 3);
if (prefix.SequenceEqual("INV"))
{
    Console.WriteLine("Invoice");
}
```

**Fixed**

```csharp
ReadOnlySpan<char> prefix = args[0].AsSpan(0, 3);
if (prefix is "INV")
{
    Console.WriteLine("Invoice");
}
```

## MA0129: Await task in using statement

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0129.md)

`Task` is itself disposable, so a forgotten `await` compiles but disposes the task instead of the resource it produces.

**Breaks the rule**

```csharp
using (var response = OpenAsync())
{
    Console.WriteLine("Opened");
}

static async Task<Stream> OpenAsync()
{
    await Task.Yield();
    return File.OpenRead("orders.csv");
}
```

**Fixed**

```csharp
using (var response = await OpenAsync())
{
    Console.WriteLine("Opened");
}

static async Task<Stream> OpenAsync()
{
    await Task.Yield();
    return File.OpenRead("orders.csv");
}
```

## MA0130: GetType() should not be used on System.Type instances

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0130.md)

Calling `GetType()` on a `Type` returns the runtime's own type class, not the type it describes, which is almost always a mistake.

**Breaks the rule**

```csharp
public static class TypeNames
{
    public static string Describe(Type handler) => handler.GetType().Name;
}
```

**Fixed**

```csharp
public static class TypeNames
{
    public static string Describe(Type handler) => handler.Name;
}
```

## MA0131: ArgumentNullException.ThrowIfNull should not be used with non-nullable types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0131.md)

A non-nullable value type can never be null, so the check does nothing and boxes the value. CA2264 reports the same thing.

**Breaks the rule**

```csharp
public class Basket
{
    public void Add(string sku, int quantity)
    {
        ArgumentNullException.ThrowIfNull(sku);
        ArgumentNullException.ThrowIfNull(quantity);
        Console.WriteLine($"{quantity} x {sku}");
    }
}
```

**Fixed**

```csharp
public class Basket
{
    public void Add(string sku, int quantity)
    {
        ArgumentNullException.ThrowIfNull(sku);
        Console.WriteLine($"{quantity} x {sku}");
    }
}
```

## MA0132: Do not convert implicitly to DateTimeOffset

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0132.md)

The implicit conversion treats a `DateTime` of unspecified kind as local time, so the resulting instant depends on the machine's time zone.

**Breaks the rule**

```csharp
public class Order
{
    public DateTimeOffset PlacedAt { get; private set; }

    public void Import(DateTime placedAtUtc) => PlacedAt = placedAtUtc;
}
```

**Fixed**

```csharp
public class Order
{
    public DateTimeOffset PlacedAt { get; private set; }

    public void Import(DateTime placedAtUtc) => PlacedAt = new DateTimeOffset(placedAtUtc, TimeSpan.Zero);
}
```

## MA0133: Use DateTimeOffset instead of relying on the implicit conversion

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0133.md)

`DateTime.UtcNow` or `DateTime.Now` used where a `DateTimeOffset` is expected goes through an implicit conversion that `DateTimeOffset` avoids. MA0132 covers other `DateTime` values.

**Breaks the rule**

```csharp
public class Order
{
    public DateTimeOffset PlacedAt { get; private set; }

    public void Place() => PlacedAt = DateTime.UtcNow;
}
```

**Fixed**

```csharp
public class Order
{
    public DateTimeOffset PlacedAt { get; private set; }

    public void Place() => PlacedAt = DateTimeOffset.UtcNow;
}
```

## MA0134: Observe result of async calls

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0134.md)

Exceptions from a call nobody awaits are lost, and the caller carries on before the work is done. It covers non-async methods, which the compiler's CS4014 does not, and by default accepts an explicit `_ =` discard.

**Breaks the rule**

```csharp
public class OrderStore
{
    public void Save(string order)
    {
        File.WriteAllTextAsync("order.txt", order);
    }
}
```

**Fixed**

```csharp
public class OrderStore
{
    public async Task Save(string order)
    {
        await File.WriteAllTextAsync("order.txt", order);
    }
}
```

## MA0135: The log parameter has no configured type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0135.md)

Every named log parameter must be listed in `LoggerParameterTypes.txt`, which stops new names slipping past MA0124. Only worth enabling if the team keeps that file as a complete registry.

With this `LoggerParameterTypes.txt`:

```text
OrderId;System.Int32
```

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class Checkout(ILogger<Checkout> logger)
{
    public void Submit(int orderId)
    {
        logger.LogInformation("Submitted {Order}", orderId);
    }
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class Checkout(ILogger<Checkout> logger)
{
    public void Submit(int orderId)
    {
        logger.LogInformation("Submitted {OrderId}", orderId);
    }
}
```

## MA0136: Raw String contains an implicit end of line character

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0136.md)

Line breaks inside a raw string take the source file's line ending, so the value can differ between machines and git settings. It reports every multi-line raw string with two or more lines of content, so it is noisy where they hold SQL or JSON.

**Breaks the rule**

```csharp
var receipt = """
    Order 42
    Total 12.50
    """;
Console.WriteLine(receipt);
```

**Fixed**

```csharp
var receipt = "Order 42\n" +
    "Total 12.50";
Console.WriteLine(receipt);
```

## MA0137: Use 'Async' suffix when a method returns an awaitable type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0137.md)

The `Async` suffix tells callers to await the result. Overrides, interface implementations and (by default) test methods are exempt, but methods named by convention, such as controller actions, are not.

**Breaks the rule**

```csharp
public class OrderStore
{
    public Task Save(string order) => File.WriteAllTextAsync("order.txt", order);
}
```

**Fixed**

```csharp
public class OrderStore
{
    public Task SaveAsync(string order) => File.WriteAllTextAsync("order.txt", order);
}
```

## MA0138: Do not use 'Async' suffix when a method does not return an awaitable type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0138.md)

An `Async` suffix on a method that returns nothing awaitable misleads callers into expecting a task.

**Breaks the rule**

```csharp
public class OrderStore
{
    public void SaveAsync(string order) => File.WriteAllText("order.txt", order);
}
```

**Fixed**

```csharp
public class OrderStore
{
    public void Save(string order) => File.WriteAllText("order.txt", order);
}
```

## MA0139: Serilog parameter type is not valid

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0139.md)

The Serilog version of MA0124: a property name listed in `LoggerParameterTypes.txt` must always be logged with one of its listed types. It needs that file (or the assembly attribute) to be useful.

With this `LoggerParameterTypes.txt`:

```text
OrderId;System.Int32
```

**Breaks the rule**

```csharp
using Serilog;

public class Checkout
{
    public void Submit(int orderId)
    {
        Log.Information("Submitted {OrderId}", orderId.ToString());
    }
}
```

**Fixed**

```csharp
using Serilog;

public class Checkout
{
    public void Submit(int orderId)
    {
        Log.Information("Submitted {OrderId}", orderId);
    }
}
```

## MA0140: Both if and else branch have identical code

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0140.md)

When both branches do the same thing, either the condition is pointless or one branch was pasted and never changed.

**Breaks the rule**

```csharp
public static class Shipping
{
    public static decimal Cost(bool express, decimal weight)
    {
        if (express)
        {
            return weight * 2;
        }
        else
        {
            return weight * 2;
        }
    }
}
```

**Fixed**

```csharp
public static class Shipping
{
    public static decimal Cost(bool express, decimal weight)
    {
        if (express)
        {
            return weight * 4;
        }
        else
        {
            return weight * 2;
        }
    }
}
```

## MA0141: Use 'is not null' instead of '!= null'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0141.md)

`is not null` always tests the reference, while `!=` can call an overloaded operator. Expression trees cannot contain patterns, so LINQ provider queries have to keep `!=`.

**Breaks the rule**

```csharp
var status = Console.ReadLine();
if (status != null)
{
    Console.WriteLine(status);
}
```

**Fixed**

```csharp
var status = Console.ReadLine();
if (status is not null)
{
    Console.WriteLine(status);
}
```

## MA0142: Use 'is null' instead of '== null'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0142.md)

`is null` always tests the reference, while `==` can call an overloaded operator. Expression trees cannot contain patterns, so LINQ provider queries have to keep `==`.

**Breaks the rule**

```csharp
var status = Console.ReadLine();
if (status == null)
{
    Console.WriteLine("No status");
}
```

**Fixed**

```csharp
var status = Console.ReadLine();
if (status is null)
{
    Console.WriteLine("No status");
}
```

## MA0143: Primary constructor parameters should be readonly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0143.md)

A primary constructor parameter looks like constructor input but is a mutable captured variable, so assigning to it changes what every other member sees. C# has no way to mark one `readonly`.

**Breaks the rule**

```csharp
public class RetryCounter(int remaining)
{
    public bool TryNext()
    {
        remaining--;
        return remaining >= 0;
    }
}
```

**Fixed**

```csharp
public class RetryCounter(int remaining)
{
    private int _remaining = remaining;

    public bool TryNext()
    {
        _remaining--;
        return _remaining >= 0;
    }
}
```

## MA0144: Use System.OperatingSystem to check the current OS

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0144.md)

`OperatingSystem.IsWindows()` and its siblings are shorter than `RuntimeInformation.IsOSPlatform`.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

if (RuntimeInformation.IsOSPlatform(OSPlatform.Windows))
{
    Console.WriteLine("Using the Windows printer");
}
```

**Fixed**

```csharp
if (OperatingSystem.IsWindows())
{
    Console.WriteLine("Using the Windows printer");
}
```

## MA0145: Signature for \[UnsafeAccessorAttribute\] method is not valid

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0145.md)

An `[UnsafeAccessor]` method with the wrong shape compiles but fails when it is called; accessors must be `static extern`, and a struct target must be passed by `ref`. Not every mistake is caught, because private members of referenced assemblies may not be visible to the analyzer.

**Breaks the rule**

```csharp
using System.Runtime.CompilerServices;

public struct Money
{
    private decimal _amount;

    public Money(decimal amount) => _amount = amount;
}

public static class MoneyAccess
{
    [UnsafeAccessor(UnsafeAccessorKind.Field, Name = "_amount")]
    public static extern ref decimal Amount(Money money);
}
```

**Fixed**

```csharp
using System.Runtime.CompilerServices;

public struct Money
{
    private decimal _amount;

    public Money(decimal amount) => _amount = amount;
}

public static class MoneyAccess
{
    [UnsafeAccessor(UnsafeAccessorKind.Field, Name = "_amount")]
    public static extern ref decimal Amount(ref Money money);
}
```

## MA0146: Name must be set explicitly on local functions

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0146.md)

The compiler mangles local function names, so an `[UnsafeAccessor]` local function without `Name` looks for a member that does not exist.

**Breaks the rule**

```csharp
using System.Runtime.CompilerServices;

var version = new Version(1, 2);
Console.WriteLine(_Major(version));

[UnsafeAccessor(UnsafeAccessorKind.Field)]
static extern ref int _Major(Version version);
```

**Fixed**

```csharp
using System.Runtime.CompilerServices;

var version = new Version(1, 2);
Console.WriteLine(_Major(version));

[UnsafeAccessor(UnsafeAccessorKind.Field, Name = "_Major")]
static extern ref int _Major(Version version);
```

## MA0147: Avoid async void method for delegate

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0147.md)

An async lambda passed as an `Action` becomes `async void`: the caller cannot wait for it, and an exception in it can end the process.

**Breaks the rule**

```csharp
public static class Retry
{
    public static void Run(Action action) => action();

    public static void Save() => Run(async () => await File.WriteAllTextAsync("order.txt", "42"));
}
```

**Fixed**

```csharp
public static class Retry
{
    public static Task Run(Func<Task> action) => action();

    public static Task Save() => Run(async () => await File.WriteAllTextAsync("order.txt", "42"));
}
```

## MA0148: Use 'is' patterns instead of '==' for constant values

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0148.md)

`is` with a constant lets several comparisons of one value merge into a single pattern. Purely a style choice that overlaps with IDE0078, and for strings `is` then triggers MA0127.

**Breaks the rule**

```csharp
var quantity = args.Length;
if (quantity == 0 || quantity == 1)
{
    Console.WriteLine("Small order");
}
```

**Fixed**

```csharp
var quantity = args.Length;
if (quantity is 0 or 1)
{
    Console.WriteLine("Small order");
}
```

## MA0149: Use 'is not' patterns instead of '!=' for constant values

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0149.md)

`is not` with a constant lets several comparisons of one value merge into a single pattern. Purely a style choice that overlaps with IDE0078.

**Breaks the rule**

```csharp
var quantity = args.Length;
if (quantity != 0 && quantity != 1)
{
    Console.WriteLine("Large order");
}
```

**Fixed**

```csharp
var quantity = args.Length;
if (quantity is not (0 or 1))
{
    Console.WriteLine("Large order");
}
```

## MA0150: Do not call ToString() when the type falls back to object.ToString()

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0150.md)

When no possible runtime type overrides `ToString`, the call can only return the type name. Unlike MA0107 it stays quiet when an override is possible, so its reports are rarely wrong.

**Breaks the rule**

```csharp
var order = new Order { Id = 42 };
Console.WriteLine(order.ToString());

public sealed class Order
{
    public int Id { get; init; }
}
```

**Fixed**

```csharp
var order = new Order { Id = 42 };
Console.WriteLine(order.ToString());

public sealed class Order
{
    public int Id { get; init; }

    public override string ToString() => $"Order {Id}";
}
```

## MA0151: DebuggerDisplay must contain valid members

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0151.md)

A name in `[DebuggerDisplay]` is only resolved by the debugger, so a typo or a renamed member shows an error there instead of failing the build.

**Breaks the rule**

```csharp
using System.Diagnostics;

[DebuggerDisplay("Order {Number}")]
public class Order
{
    public int Id { get; init; }
}
```

**Fixed**

```csharp
using System.Diagnostics;

[DebuggerDisplay("Order {Id}")]
public class Order
{
    public int Id { get; init; }
}
```

## MA0152: Use Unwrap instead of using await twice

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0152.md)

`Unwrap()` turns a `Task<Task>` into one task, so a single `await` covers both and the doubled keyword no longer looks like a typo.

**Breaks the rule**

```csharp
Task<Task> save = Task.Factory.StartNew(() => File.WriteAllTextAsync("order.txt", "42"));
await await save;
```

**Fixed**

```csharp
Task<Task> save = Task.Factory.StartNew(() => File.WriteAllTextAsync("order.txt", "42"));
await save.Unwrap();
```

## MA0153: Do not log symbols decorated with DataClassificationAttribute directly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0153.md)

A value marked with a `DataClassificationAttribute` is sensitive, and passing it straight to the logger writes it out unredacted. Only relevant to projects that classify data with Microsoft.Extensions.Compliance.

**Breaks the rule**

```csharp
using Microsoft.Extensions.Compliance.Classification;
using Microsoft.Extensions.Logging;

public sealed class PersonalDataAttribute() : DataClassificationAttribute(new DataClassification("Shop", "Personal"));

public class Customer
{
    public int Id { get; init; }

    [PersonalData]
    public string Email { get; init; } = "";
}

public class Newsletter(ILogger<Newsletter> logger)
{
    public void Subscribe(Customer customer) =>
        logger.LogInformation("Subscribed {Customer}", customer.Email);
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Compliance.Classification;
using Microsoft.Extensions.Logging;

public sealed class PersonalDataAttribute() : DataClassificationAttribute(new DataClassification("Shop", "Personal"));

public class Customer
{
    public int Id { get; init; }

    [PersonalData]
    public string Email { get; init; } = "";
}

public class Newsletter(ILogger<Newsletter> logger)
{
    public void Subscribe(Customer customer) =>
        logger.LogInformation("Subscribed {Customer}", customer.Id);
}
```

## MA0154: Use langword in XML comment

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0154.md)

`<see langword="..."/>` marks a C# keyword as a keyword, where `<c>` only marks it as code. Matters only where XML documentation is written. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
public class OrderStore
{
    /// <summary>Returns <c>true</c> when the order exists.</summary>
    public bool Exists(string path) => File.Exists(path);
}
```

**Fixed**

```csharp
public class OrderStore
{
    /// <summary>Returns <see langword="true"/> when the order exists.</summary>
    public bool Exists(string path) => File.Exists(path);
}
```

## MA0155: Do not use async void methods

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0155.md)

Callers cannot await an `async void` method, and an exception in it can end the process. UI event handlers have to be `async void`, so desktop projects may need to suppress it there.

**Breaks the rule**

```csharp
public class OrderStore
{
    public async void SaveAsync(string order)
    {
        await File.WriteAllTextAsync("order.txt", order);
    }
}
```

**Fixed**

```csharp
public class OrderStore
{
    public async Task SaveAsync(string order)
    {
        await File.WriteAllTextAsync("order.txt", order);
    }
}
```

## MA0156: Use 'Async' suffix when a method returns IAsyncEnumerable\<T\>

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- **Mutually exclusive with:** [MA0157: Do not use 'Async' suffix when a method returns IAsyncEnumerable\<T\>](#ma0157-do-not-use-async-suffix-when-a-method-returns-iasyncenumerablet), because one requires the `Async` suffix the other forbids
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0156.md)

Extends the `Async` suffix convention of MA0137 to methods returning `IAsyncEnumerable<T>`. Contradicts MA0157, so enable at most one of them.

**Breaks the rule**

```csharp
public class OrderReader
{
    public IAsyncEnumerable<string> ReadLines(string path) => File.ReadLinesAsync(path);
}
```

**Fixed**

```csharp
public class OrderReader
{
    public IAsyncEnumerable<string> ReadLinesAsync(string path) => File.ReadLinesAsync(path);
}
```

## MA0157: Do not use 'Async' suffix when a method returns IAsyncEnumerable\<T\>

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- **Mutually exclusive with:** [MA0156: Use 'Async' suffix when a method returns IAsyncEnumerable\<T\>](#ma0156-use-async-suffix-when-a-method-returns-iasyncenumerablet), because one requires the `Async` suffix the other forbids
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0157.md)

Keeps the `Async` suffix for methods whose result is awaited, not for those enumerated with `await foreach`. Contradicts MA0156, so enable at most one of them.

**Breaks the rule**

```csharp
public class OrderReader
{
    public IAsyncEnumerable<string> ReadLinesAsync(string path) => File.ReadLinesAsync(path);
}
```

**Fixed**

```csharp
public class OrderReader
{
    public IAsyncEnumerable<string> ReadLines(string path) => File.ReadLinesAsync(path);
}
```

## MA0158: Use System.Threading.Lock

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0158.md)

`System.Threading.Lock` states the field's purpose and gives the `lock` statement a dedicated type to work with. Needs .NET 9 and C# 13; IDE0330 reports the same thing.

**Breaks the rule**

```csharp
public class StockCounter
{
    private readonly object _gate = new();
    private int _count;

    public void Add(int quantity)
    {
        lock (_gate)
        {
            _count += quantity;
        }
    }
}
```

**Fixed**

```csharp
public class StockCounter
{
    private readonly Lock _gate = new();
    private int _count;

    public void Add(int quantity)
    {
        lock (_gate)
        {
            _count += quantity;
        }
    }
}
```

## MA0159: Use 'Order' instead of 'OrderBy'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0159.md)

`Order()` sorts by the elements themselves, without an identity lambda. Needs .NET 7 or later.

**Breaks the rule**

```csharp
var totals = new[] { 40m, 7m, 12.5m };
foreach (var total in totals.OrderBy(t => t))
{
    Console.WriteLine(total);
}
```

**Fixed**

```csharp
var totals = new[] { 40m, 7m, 12.5m };
foreach (var total in totals.Order())
{
    Console.WriteLine(total);
}
```

## MA0160: Use ContainsKey instead of TryGetValue

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0160.md)

`ContainsKey` says that only the key's presence matters, where `TryGetValue` with a discard fetches a value nobody uses.

**Breaks the rule**

```csharp
var stock = new Dictionary<string, int> { ["AB-1"] = 3 };
if (stock.TryGetValue("AB-1", out _))
{
    Console.WriteLine("Stocked");
}
```

**Fixed**

```csharp
var stock = new Dictionary<string, int> { ["AB-1"] = 3 };
if (stock.ContainsKey("AB-1"))
{
    Console.WriteLine("Stocked");
}
```

## MA0161: UseShellExecute must be explicitly set

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0161.md)

`UseShellExecute` defaults to `true` on .NET Framework and `false` on .NET, so leaving it unset hides which behaviour is wanted; opening a URL without it fails on .NET.

**Breaks the rule**

```csharp
using System.Diagnostics;

Process.Start(new ProcessStartInfo("https://example.com/orders/42"));
```

**Fixed**

```csharp
using System.Diagnostics;

Process.Start(new ProcessStartInfo("https://example.com/orders/42")
{
    UseShellExecute = true,
});
```

## MA0162: Use Process.Start overload with ProcessStartInfo

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0162.md)

The `Process.Start` overloads without a `ProcessStartInfo` give no way to state `UseShellExecute`, whose default differs between .NET Framework and .NET.

**Breaks the rule**

```csharp
using System.Diagnostics;

Process.Start("https://example.com/orders/42");
```

**Fixed**

```csharp
using System.Diagnostics;

Process.Start(new ProcessStartInfo("https://example.com/orders/42")
{
    UseShellExecute = true,
});
```

## MA0163: UseShellExecute must be false when redirecting standard input or output

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0163.md)

Redirecting input or output while `UseShellExecute` is true throws when the process starts. Leaving it unset is reported too, because it defaults to true on .NET Framework.

**Breaks the rule**

```csharp
using System.Diagnostics;

using var git = Process.Start(new ProcessStartInfo("git", "status")
{
    RedirectStandardOutput = true,
    UseShellExecute = true,
});
```

**Fixed**

```csharp
using System.Diagnostics;

using var git = Process.Start(new ProcessStartInfo("git", "status")
{
    RedirectStandardOutput = true,
    UseShellExecute = false,
});
```

## MA0164: Use parentheses to make not pattern clearer

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0164.md)

`not A or B` means `(not A) or B`, which is rarely what was intended. The code fix only adds parentheses around the current meaning, so the bug survives unless the pattern is corrected by hand as shown.

**Breaks the rule**

```csharp
var today = DateTime.Today.DayOfWeek;
if (today is not DayOfWeek.Saturday or DayOfWeek.Sunday)
{
    Console.WriteLine("Orders ship today");
}
```

**Fixed**

```csharp
var today = DateTime.Today.DayOfWeek;
if (today is not (DayOfWeek.Saturday or DayOfWeek.Sunday))
{
    Console.WriteLine("Orders ship today");
}
```

## MA0166: Forward the TimeProvider to methods that take one

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0166.md)

When a `TimeProvider` is in scope, a call that ignores it uses the system clock, so tests with a fake clock cannot control it. MA0167 also reports calls where no `TimeProvider` is available.

**Breaks the rule**

```csharp
public class RetryLoop(TimeProvider clock)
{
    public async Task<DateTimeOffset> WaitAsync(CancellationToken cancellationToken)
    {
        await Task.Delay(TimeSpan.FromSeconds(5), cancellationToken);
        return clock.GetUtcNow();
    }
}
```

**Fixed**

```csharp
public class RetryLoop(TimeProvider clock)
{
    public async Task<DateTimeOffset> WaitAsync(CancellationToken cancellationToken)
    {
        await Task.Delay(TimeSpan.FromSeconds(5), clock, cancellationToken);
        return clock.GetUtcNow();
    }
}
```

## MA0167: Use an overload with a TimeProvider argument

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0167.md)

Reports a call that has an overload taking a `TimeProvider` when no `TimeProvider` is in scope to pass (MA0166 covers the case where one is). Time taken from a `TimeProvider` can be faked in tests, but expect many reports in code not yet designed around it.

**Breaks the rule**

```csharp
public class RetryPolicy(TimeSpan interval)
{
    public Task WaitAsync(CancellationToken cancellationToken) =>
        Task.Delay(interval, cancellationToken);
}
```

**Fixed**

```csharp
public class RetryPolicy(TimeSpan interval, TimeProvider clock)
{
    public Task WaitAsync(CancellationToken cancellationToken) =>
        Task.Delay(interval, clock, cancellationToken);
}
```

## MA0168: Use readonly struct for in or ref readonly parameter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0168.md)

Reports an `in` or `ref readonly` parameter whose struct type is not `readonly`. The compiler copies such a struct before calling members that might change it, which defeats passing it by reference.

**Breaks the rule**

```csharp
public struct Money(decimal amount)
{
    public decimal Amount { get; } = amount;
}

public static class Tax
{
    public static decimal For(in Money price) => price.Amount * 0.2m;
}
```

**Fixed**

```csharp
public readonly struct Money(decimal amount)
{
    public decimal Amount { get; } = amount;
}

public static class Tax
{
    public static decimal For(in Money price) => price.Amount * 0.2m;
}
```

## MA0169: Use Equals method instead of operator

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0169.md)

Reports `==` or `!=` on a type that overrides `Equals` but defines no equality operators, so the comparison is by reference and ignores the override. Comparisons with `this` are exempt.

**Breaks the rule**

```csharp
var billing = new Address("AB1 2CD");
var delivery = new Address("AB1 2CD");
Console.WriteLine(billing == delivery);

public sealed class Address(string postcode)
{
    public string Postcode { get; } = postcode;
    public override bool Equals(object? obj) => obj is Address other && other.Postcode == Postcode;
    public override int GetHashCode() => Postcode.GetHashCode(StringComparison.Ordinal);
}
```

**Fixed**

```csharp
var billing = new Address("AB1 2CD");
var delivery = new Address("AB1 2CD");
Console.WriteLine(Equals(billing, delivery));

public sealed class Address(string postcode)
{
    public string Postcode { get; } = postcode;
    public override bool Equals(object? obj) => obj is Address other && other.Postcode == Postcode;
    public override int GetHashCode() => Postcode.GetHashCode(StringComparison.Ordinal);
}
```

## MA0170: Type cannot be used as an attribute argument

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0170.md)

Reports a constructor parameter, settable property or field of an attribute whose type C# does not allow as an attribute argument. No caller could ever supply a value for it.

**Breaks the rule**

```csharp
[AttributeUsage(AttributeTargets.Property)]
public sealed class MaximumAttribute(decimal value) : Attribute
{
    public decimal Value { get; } = value;
}
```

**Fixed**

```csharp
[AttributeUsage(AttributeTargets.Property)]
public sealed class MaximumAttribute(double value) : Attribute
{
    public double Value { get; } = value;
}
```

## MA0171: Use 'is null' / 'is not null' instead of Nullable\<T\>.HasValue

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0171.md)

Reports `HasValue` on a nullable value type, preferring a null pattern so value and reference types are checked the same way. This is purely a style preference.

**Breaks the rule**

```csharp
DateOnly? shippedOn = null;
Console.WriteLine(shippedOn.HasValue ? "Shipped" : "Pending");
```

**Fixed**

```csharp
DateOnly? shippedOn = null;
Console.WriteLine(shippedOn is not null ? "Shipped" : "Pending");
```

## MA0172: Both sides of the logical operation are identical

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0172.md)

Reports a logical or comparison operator with the same expression on both sides, which is usually a copy-and-paste mistake. Operands that contain calls, assignments, object creations or awaits are exempt because they may differ on each evaluation.

**Breaks the rule**

```csharp
public record Parcel(int Width, int Height)
{
    public bool IsEmpty => Width == 0 || Width == 0;
}
```

**Fixed**

```csharp
public record Parcel(int Width, int Height)
{
    public bool IsEmpty => Width == 0 || Height == 0;
}
```

## MA0173: Use LazyInitializer.EnsureInitialize

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0173.md)

Reports `Interlocked.CompareExchange` used to fill a null field, because it builds the new object even when the field is already set. `LazyInitializer.EnsureInitialized` runs the factory only when it is needed.

**Breaks the rule**

```csharp
public class PriceCache
{
    private Dictionary<string, decimal>? _prices;

    public Dictionary<string, decimal> GetPrices()
    {
        Interlocked.CompareExchange(ref _prices, new Dictionary<string, decimal>(), null);
        return _prices;
    }
}
```

**Fixed**

```csharp
public class PriceCache
{
    private Dictionary<string, decimal>? _prices;

    public Dictionary<string, decimal> GetPrices()
    {
        LazyInitializer.EnsureInitialized(ref _prices, () => new Dictionary<string, decimal>());
        return _prices;
    }
}
```

## MA0174: Record should use explicit 'class' keyword

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [MA0175: Record should not use explicit 'class' keyword](#ma0175-record-should-not-use-explicit-class-keyword), because one requires the `class` keyword the other forbids
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0174.md)

Asks for `record class` rather than plain `record`, so it is clear beside `record struct` that the type is a reference type. MA0175 enforces the opposite, so enable only one of them.

**Breaks the rule**

```csharp
public record Customer(string Name, string Email);
```

**Fixed**

```csharp
public record class Customer(string Name, string Email);
```

## MA0175: Record should not use explicit 'class' keyword

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [MA0174: Record should use explicit 'class' keyword](#ma0174-record-should-use-explicit-class-keyword), because one requires the `class` keyword the other forbids
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0175.md)

Asks for plain `record` rather than `record class`, because the keyword `class` is the default and adds nothing. MA0174 enforces the opposite, so enable only one of them.

**Breaks the rule**

```csharp
public record class Customer(string Name, string Email);
```

**Fixed**

```csharp
public record Customer(string Name, string Email);
```

## MA0176: Optimize guid creation

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0176.md)

Reports a constant GUID string that is parsed at run time, where the constructor taking the individual components needs no parsing. The code fix keeps the original string in a comment so it can still be read.

**Breaks the rule**

```csharp
public static class Tenants
{
    public static readonly Guid Default = new Guid("d3c4d2f1-5f6a-4b7c-8e9f-0a1b2c3d4e5f");
}
```

**Fixed**

```csharp
public static class Tenants
{
    public static readonly Guid Default = new Guid(0xd3c4d2f1, 0x5f6a, 0x4b7c, 0x8e, 0x9f, 0xa, 0x1b, 0x2c, 0x3d, 0x4e, 0x5f) /* d3c4d2f1-5f6a-4b7c-8e9f-0a1b2c3d4e5f */;
}
```

## MA0177: Use single-line XML comment syntax when possible

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [MA0211: Use multi-line syntax for XML summary comments](#ma0211-use-multi-line-syntax-for-xml-summary-comments), because one wants a short `<summary>` on a single line and the other wants it on several
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0177.md)

Reports an XML documentation element spread over several lines when its content fits on one, respecting `max_line_length` if that is set. MA0211 enforces the opposite for `<summary>`, so enable only one of them. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
/// <summary>
/// A customer's order.
/// </summary>
public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
/// <summary>A customer's order.</summary>
public class Order
{
    public int Id { get; set; }
}
```

## MA0178: Use TimeSpan.Zero instead of TimeSpan.FromXXX(0)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0178.md)

Reports `TimeSpan.FromSeconds(0)` and the other `From` methods called with zero. `TimeSpan.Zero` states the intent directly.

**Breaks the rule**

```csharp
var retryDelay = TimeSpan.FromSeconds(0);
Console.WriteLine(retryDelay);
```

**Fixed**

```csharp
var retryDelay = TimeSpan.Zero;
Console.WriteLine(retryDelay);
```

## MA0179: Use Attribute.IsDefined instead of GetCustomAttribute(s)

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0179.md)

Reports fetching an attribute only to check that it exists. `Attribute.IsDefined` answers the same question without creating the attribute instance.

**Breaks the rule**

```csharp
using System.Reflection;

public static class TypeChecks
{
    public static bool IsObsolete(Type type) => type.GetCustomAttribute<ObsoleteAttribute>() is not null;
}
```

**Fixed**

```csharp
using System.Reflection;

public static class TypeChecks
{
    public static bool IsObsolete(Type type) => Attribute.IsDefined(type, typeof(ObsoleteAttribute));
}
```

## MA0180: ILogger type parameter should match containing type

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0180.md)

Reports a constructor that takes `ILogger<T>` for a type other than the class it is in, usually after copying a constructor. Its messages would be logged under the wrong category and be missed by filters.

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<InvoiceService> logger)
{
    public void Place(int orderId) => logger.LogInformation("Placed order {OrderId}", orderId);
}

public class InvoiceService;
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Place(int orderId) => logger.LogInformation("Placed order {OrderId}", orderId);
}

public class InvoiceService;
```

## MA0181: Do not use cast

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0181.md)

Reports every explicit cast, including numeric and enum conversions; `as`, `is` patterns and implicit conversions are allowed. It is very noisy, because casts are often the only way to convert.

**Breaks the rule**

```csharp
public static class Labels
{
    public static string Describe(object value)
    {
        var text = (string)value;
        return text.Trim();
    }
}
```

**Fixed**

```csharp
public static class Labels
{
    public static string Describe(object value)
    {
        return value is string text ? text.Trim() : string.Empty;
    }
}
```

## MA0182: Avoid unused internal types

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0182.md)

Reports an internal type that nothing in the assembly uses, which is normally dead code. Types reached only by reflection are reported too, and one of the code fixes keeps the type by marking it `[DynamicallyAccessedMembers]` instead of removing it.

**Breaks the rule**

```csharp
public class PriceCalculator
{
    public decimal Total(decimal net) => net * 1.2m;
}

internal class LegacyPriceCalculator
{
    public decimal Total(decimal net) => net * 1.175m;
}
```

**Fixed**

```csharp
public class PriceCalculator
{
    public decimal Total(decimal net) => net * 1.2m;
}
```

## MA0183: The format string should use placeholders

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0183.md)

Reports a formatting call whose format string has no placeholders, so its arguments are dropped or the call does nothing useful. It often reveals a forgotten `{0}`.

**Breaks the rule**

```csharp
var orderId = 42;
Console.WriteLine("Order shipped", orderId);
```

**Fixed**

```csharp
var orderId = 42;
Console.WriteLine("Order {0} shipped", orderId);
```

## MA0184: Do not use interpolated string without parameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0184.md)

Reports an interpolated string with nothing interpolated, where the `$` is redundant. Strings converted to `FormattableString`, `IFormattable` or a custom handler are exempt.

**Breaks the rule**

```csharp
var message = $"The order was not found.";
Console.WriteLine(message);
```

**Fixed**

```csharp
var message = "The order was not found.";
Console.WriteLine(message);
```

## MA0185: Simplify string.Create when all parameters are culture invariant

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0185.md)

Reports `string.Create` with the invariant culture when every interpolated value formats the same in all cultures, so a plain interpolated string gives the same result.

**Breaks the rule**

```csharp
using System.Globalization;

var orderedAt = DateTime.UtcNow;
var line = string.Create(CultureInfo.InvariantCulture, $"Ordered at {orderedAt:O}");
Console.WriteLine(line);
```

**Fixed**

```csharp
var orderedAt = DateTime.UtcNow;
var line = $"Ordered at {orderedAt:O}";
Console.WriteLine(line);
```

## MA0186: Equals method should use \[NotNullWhen(true)\] on the parameter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0186.md)

Reports an `Equals` override or `IEquatable<T>.Equals` whose parameter lacks `[NotNullWhen(true)]`. With it, the compiler knows the argument is not null after a successful comparison.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public sealed class Sku(string code)
{
    private readonly string _code = code;

    public override bool Equals(object? obj) => obj is Sku other && other._code == _code;

    public override int GetHashCode() => _code.GetHashCode(StringComparison.Ordinal);
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public sealed class Sku(string code)
{
    private readonly string _code = code;

    public override bool Equals([NotNullWhen(true)] object? obj) => obj is Sku other && other._code == _code;

    public override int GetHashCode() => _code.GetHashCode(StringComparison.Ordinal);
}
```

## MA0187: Use constructor injection instead of \[Inject\] attribute

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0187.md)

Reports `[Inject]` properties in Blazor components, which need a `default!` initializer and hide the dependency. Only relevant to Blazor on ASP.NET Core 9 or later, where components support constructor injection.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Components;

public class CheckoutButton : ComponentBase
{
    [Inject]
    private NavigationManager Navigation { get; set; } = default!;

    private void OnClick() => Navigation.NavigateTo("/checkout");
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Components;

public class CheckoutButton(NavigationManager navigation) : ComponentBase
{
    private void OnClick() => navigation.NavigateTo("/checkout");
}
```

## MA0188: Use System.TimeProvider instead of a custom time abstraction

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0188.md)

Reports an interface whose only members return the current time, because `System.TimeProvider` is the standard abstraction for that. It is built in from .NET 8 and available to older frameworks as a package.

**Breaks the rule**

```csharp
public interface IClock
{
    DateTimeOffset UtcNow { get; }
}

public class Invoice(IClock clock)
{
    public DateTimeOffset IssuedAt { get; } = clock.UtcNow;
}
```

**Fixed**

```csharp
public class Invoice(TimeProvider clock)
{
    public DateTimeOffset IssuedAt { get; } = clock.GetUtcNow();
}
```

## MA0189: Use InlineArray instead of fixed-size buffers

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0189.md)

Reports `fixed` buffers in structs, which need `unsafe` code. An inline array stores the same data in place without it.

**Breaks the rule**

```csharp
public unsafe struct PacketHeader
{
    public fixed byte Address[16];
}
```

**Fixed**

```csharp
using System.Runtime.CompilerServices;

public struct PacketHeader
{
    public InlineArray16<byte> Address;
}
```

## MA0190: Use partial property instead of partial method for GeneratedRegex

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0190.md)

Reports `[GeneratedRegex]` on a partial method where a partial property would work, so callers read a property instead of calling a method. Needs C# 13 and .NET 9 or later.

**Breaks the rule**

```csharp
using System.Text.RegularExpressions;

public static partial class Postcode
{
    [GeneratedRegex("^[A-Z]{1,2}[0-9]")]
    private static partial Regex Prefix();

    public static bool IsValid(string value) => Prefix().IsMatch(value);
}
```

**Fixed**

```csharp
using System.Text.RegularExpressions;

public static partial class Postcode
{
    [GeneratedRegex("^[A-Z]{1,2}[0-9]")]
    private static partial Regex Prefix { get; }

    public static bool IsValid(string value) => Prefix.IsMatch(value);
}
```

## MA0191: Do not use the null-forgiving operator

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0191.md)

Reports `null!` and `default!`, which silence the compiler while leaving a null in a non-nullable member. Despite the title, `!` on any other expression is allowed.

**Breaks the rule**

```csharp
public class Customer
{
    public string Name { get; set; } = null!;
}
```

**Fixed**

```csharp
public class Customer
{
    public required string Name { get; set; }
}
```

## MA0192: Use HasFlag instead of bitwise checks

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0192.md)

Reports a flags enum tested with `&` and a comparison, where `HasFlag` says the same thing directly. Comparisons with zero are reported only when the flag is a single bit.

**Breaks the rule**

```csharp
var access = FileAccess.ReadWrite;
var canWrite = (access & FileAccess.Write) == FileAccess.Write;
Console.WriteLine(canWrite);
```

**Fixed**

```csharp
var access = FileAccess.ReadWrite;
var canWrite = access.HasFlag(FileAccess.Write);
Console.WriteLine(canWrite);
```

## MA0193: Use an overload with a MidpointRounding argument

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0193.md)

Reports rounding calls that do not say how to treat midpoints, because the default rounds them to the nearest even digit: `2.5` becomes `2`. The code fix writes `ToEven`, which keeps the current result; use `AwayFromZero` where halves should round up.

**Breaks the rule**

```csharp
var price = 2.345m;
Console.WriteLine(Math.Round(price, 2));
```

**Fixed**

```csharp
var price = 2.345m;
Console.WriteLine(Math.Round(price, 2, MidpointRounding.ToEven));
```

## MA0194: Merge is expressions on the same value

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0194.md)

Reports several `is` checks on the same value joined with `&&` or `||`. One combined pattern names the value once.

**Breaks the rule**

```csharp
public static class Shipping
{
    public static bool IsWeekend(DayOfWeek day) => day is DayOfWeek.Saturday || day is DayOfWeek.Sunday;
}
```

**Fixed**

```csharp
public static class Shipping
{
    public static bool IsWeekend(DayOfWeek day) => day is DayOfWeek.Saturday or DayOfWeek.Sunday;
}
```

## MA0195: Do not use static fields before they are initialized

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0195.md)

Reports a static field initializer that reads another static field which has not been initialized yet, so it sees `null` or zero. Static fields are initialized in the order they are declared.

**Breaks the rule**

```csharp
public static class ShippingRates
{
    public static readonly decimal Express = Standard * 2;
    public static readonly decimal Standard = decimal.Parse("4.99");
}
```

**Fixed**

```csharp
public static class ShippingRates
{
    public static readonly decimal Standard = decimal.Parse("4.99");
    public static readonly decimal Express = Standard * 2;
}
```

## MA0196: Do not use inheritdoc on non-inheriting members

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0196.md)

Reports `<inheritdoc />` on a member that neither overrides nor implements anything, so there is no documentation to inherit. A `cref` naming the source is allowed. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
public class Basket
{
    /// <inheritdoc />
    public void Clear()
    {
    }
}
```

**Fixed**

```csharp
public class Basket
{
    /// <summary>Removes every item from the basket.</summary>
    public void Clear()
    {
    }
}
```

## MA0197: Add dedicated documentation on types

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0197.md)

Reports `<inheritdoc />` on a type that has one clear source to inherit from, because the copied text describes the other type rather than this one. MA0198 and MA0199 cover ambiguous and missing sources. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
/// <summary>Sends a message to a customer.</summary>
public abstract class Notifier;

/// <inheritdoc />
public class EmailNotifier : Notifier;
```

**Fixed**

```csharp
/// <summary>Sends a message to a customer.</summary>
public abstract class Notifier;

/// <summary>Sends a message to a customer by email.</summary>
public class EmailNotifier : Notifier;
```

## MA0198: Specify cref for ambiguous inheritdoc on types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0198.md)

Reports `<inheritdoc />` on a type with several interfaces and no base type, where it is unclear which documentation is meant. Name the source with `cref`. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
/// <summary>Reads orders.</summary>
public interface IOrderReader;

/// <summary>Writes orders.</summary>
public interface IOrderWriter;

/// <inheritdoc />
public class OrderStore : IOrderReader, IOrderWriter;
```

**Fixed**

```csharp
/// <summary>Reads orders.</summary>
public interface IOrderReader;

/// <summary>Writes orders.</summary>
public interface IOrderWriter;

/// <inheritdoc cref="IOrderReader" />
public class OrderStore : IOrderReader, IOrderWriter;
```

## MA0199: Do not use inheritdoc on types without inheritance source

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0199.md)

Reports `<inheritdoc />` on a type with no base type and no interfaces, so nothing is inherited and the documentation is empty. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
/// <inheritdoc />
public class Basket
{
    public int Count { get; set; }
}
```

**Fixed**

```csharp
/// <summary>Holds the items a customer intends to buy.</summary>
public class Basket
{
    public int Count { get; set; }
}
```

## MA0200: Do not use empty property patterns with non-nullable value types

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0200.md)

Reports `is { }` or `is not { }` on a value type that cannot be null, where the answer is always the same. The code fix only handles the form that names a variable, turning `is { } count` into `is var count`.

**Breaks the rule**

```csharp
public record Order(int Quantity)
{
    public decimal Total(decimal price) => Quantity is { } count ? count * price : 0m;
}
```

**Fixed**

```csharp
public record Order(int Quantity)
{
    public decimal Total(decimal price) => Quantity * price;
}
```

## MA0201: Do not use zero-valued enum flags in flag checks

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0201.md)

Reports testing for an enum member whose value is zero, such as `None`. No bits are being checked, so the result never depends on the value.

**Breaks the rule**

```csharp
public static class FileChecks
{
    public static bool IsPlain(FileOptions options) => options.HasFlag(FileOptions.None);
}
```

**Fixed**

```csharp
public static class FileChecks
{
    public static bool IsPlain(FileOptions options) => options == FileOptions.None;
}
```

## MA0202: Conditional compilation branches have identical code

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0202.md)

Reports an `#elif` or `#else` branch whose code is the same as an earlier branch, ignoring comments and spacing. Either the condition is redundant or one branch was never updated.

**Breaks the rule**

```csharp
#if NET10_0_OR_GREATER
Console.WriteLine("Modern runtime");
#else
Console.WriteLine("Modern runtime");
#endif
```

**Fixed**

```csharp
Console.WriteLine("Modern runtime");
```

## MA0203: Do not use return tag for void method

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0203.md)

Reports a `<returns>` tag on a method that returns `void`. The tag is usually left over from an earlier signature. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
public class Basket
{
    /// <summary>Removes every item.</summary>
    /// <returns>The number of items removed.</returns>
    public void Clear()
    {
    }
}
```

**Fixed**

```csharp
public class Basket
{
    /// <summary>Removes every item.</summary>
    public void Clear()
    {
    }
}
```

## MA0204: Remove unnecessary partial modifier

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0204.md)

Reports `partial` on a type with a single declaration and no partial members. Common WPF base types are exempt because their other half is generated.

**Breaks the rule**

```csharp
public partial class Invoice
{
    public decimal Total { get; set; }
}
```

**Fixed**

```csharp
public class Invoice
{
    public decimal Total { get; set; }
}
```

## MA0205: Use exclusive or operator

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0205.md)

Reports a boolean expression that spells out "one or the other but not both". The `^` operator says it once.

**Breaks the rule**

```csharp
public static class Contact
{
    public static bool HasExactlyOne(bool email, bool phone) => (email && !phone) || (!email && phone);
}
```

**Fixed**

```csharp
public static class Contact
{
    public static bool HasExactlyOne(bool email, bool phone) => email ^ phone;
}
```

## MA0206: Remove unnecessary braces in type declaration

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0206.md)

Reports an empty type body that a semicolon can replace. Records allow this from the start, but classes, structs and interfaces need C# 12.

**Breaks the rule**

```csharp
public record OrderPlaced(int OrderId) { }
```

**Fixed**

```csharp
public record OrderPlaced(int OrderId);
```

## MA0207: \[FixedAddressValueType\] fields must be static

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0207.md)

Reports `[FixedAddressValueType]` on an instance field, where it has no meaning because it can only apply to static fields. Only relevant to low-level interop code.

**Breaks the rule**

```csharp
using System.Runtime.CompilerServices;

public class NativeCounter
{
    [FixedAddressValueType]
    private int _count;

    public int Next() => ++_count;
}
```

**Fixed**

```csharp
using System.Runtime.CompilerServices;

public class NativeCounter
{
    [FixedAddressValueType]
    private static int _count;

    public int Next() => ++_count;
}
```

## MA0208: \[FixedAddressValueType\] fields must be value types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0208.md)

Reports `[FixedAddressValueType]` on a field of a reference type, because it can only apply to value types. Only relevant to low-level interop code.

**Breaks the rule**

```csharp
using System.Runtime.CompilerServices;

public static class NativeBuffer
{
    [FixedAddressValueType]
    private static byte[] _header = new byte[4];

    public static int Length => _header.Length;
}
```

**Fixed**

```csharp
using System.Runtime.CompilerServices;

public static class NativeBuffer
{
    [FixedAddressValueType]
    private static InlineArray4<byte> _header;

    public static int Length => ((ReadOnlySpan<byte>)_header).Length;
}
```

## MA0209: Use in keyword for in parameter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0209.md)

Reports a variable passed to an `in` parameter without writing `in` at the call. Adding it shows the reader that the value is passed by reference.

**Breaks the rule**

```csharp
var weight = 2.5m;
Console.WriteLine(Shipping.Cost(weight));

public static class Shipping
{
    public static decimal Cost(in decimal weight) => weight * 1.5m;
}
```

**Fixed**

```csharp
var weight = 2.5m;
Console.WriteLine(Shipping.Cost(in weight));

public static class Shipping
{
    public static decimal Cost(in decimal weight) => weight * 1.5m;
}
```

## MA0210: Use in keyword to call the in overload

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0210.md)

Reports a call that picks the by-value overload when the type also has an `in` overload. Without `in` at the call, the compiler silently chooses the one that copies.

**Breaks the rule**

```csharp
var weight = 2.5m;
Console.WriteLine(Shipping.Cost(weight));

public static class Shipping
{
    public static decimal Cost(decimal weight) => weight * 1.5m;
    public static decimal Cost(in decimal weight) => weight * 1.5m;
}
```

**Fixed**

```csharp
var weight = 2.5m;
Console.WriteLine(Shipping.Cost(in weight));

public static class Shipping
{
    public static decimal Cost(decimal weight) => weight * 1.5m;
    public static decimal Cost(in decimal weight) => weight * 1.5m;
}
```

## MA0211: Use multi-line syntax for XML summary comments

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [MA0177: Use single-line XML comment syntax when possible](#ma0177-use-single-line-xml-comment-syntax-when-possible), because one wants a short `<summary>` on a single line and the other wants it on several
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0211.md)

Reports a `<summary>` written on one line, asking for the opening and closing tags on their own lines. MA0177 enforces the opposite, so enable only one of them. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
/// <summary>A customer's order.</summary>
public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
/// <summary>
/// A customer's order.
/// </summary>
public class Order
{
    public int Id { get; set; }
}
```

## MA0213: Simplify negated boolean expression

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0213.md)

Reports a negated group that reads more simply with the negation moved inside. Plain groups such as `!(a && b)` are left alone, because expanding them does not reliably help.

**Breaks the rule**

```csharp
public record Order(string Status, bool IsPaid)
{
    public bool NeedsAttention => !(Status == "Shipped" && !IsPaid);
}
```

**Fixed**

```csharp
public record Order(string Status, bool IsPaid)
{
    public bool NeedsAttention => Status != "Shipped" || IsPaid;
}
```

## MA0214: Use 'await' instead of returning the task

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [MA0215: Return the task instead of awaiting it](#ma0215-return-the-task-instead-of-awaiting-it), because one wants a returned task awaited and the other wants it returned as it is
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0214.md)

Reports a method that returns a task without awaiting it. Awaiting keeps the method in stack traces at the cost of a state machine; MA0215 enforces the opposite, so enable only one of them.

**Breaks the rule**

```csharp
public class OrderStore
{
    public Task<string> LoadAsync(string path, CancellationToken cancellationToken) =>
        File.ReadAllTextAsync(path, cancellationToken);
}
```

**Fixed**

```csharp
public class OrderStore
{
    public async Task<string> LoadAsync(string path, CancellationToken cancellationToken) =>
        await File.ReadAllTextAsync(path, cancellationToken);
}
```

## MA0215: Return the task instead of awaiting it

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [MA0214: Use 'await' instead of returning the task](#ma0214-use-await-instead-of-returning-the-task), because one wants a returned task awaited and the other wants it returned as it is
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0215.md)

Reports a method that only awaits one task and returns its result, where returning the task avoids a state machine. The method then disappears from stack traces; MA0214 enforces the opposite, so enable only one of them.

**Breaks the rule**

```csharp
public class OrderStore
{
    public async Task<string> LoadAsync(string path, CancellationToken cancellationToken) =>
        await File.ReadAllTextAsync(path, cancellationToken);
}
```

**Fixed**

```csharp
public class OrderStore
{
    public Task<string> LoadAsync(string path, CancellationToken cancellationToken) =>
        File.ReadAllTextAsync(path, cancellationToken);
}
```

## MA0216: Remove unnecessary closed modifier

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0216.md)

Reports a `closed` class that nothing derives from, which is implicitly abstract and so can never be instantiated. Only relevant once you use closed classes, which need a language version newer than C# 14.

**Breaks the rule**

```csharp
public closed class PaymentResult
{
    public string Reference { get; init; } = "";
}
```

**Fixed**

```csharp
public closed class PaymentResult
{
    public string Reference { get; init; } = "";
}

public sealed class PaymentAccepted : PaymentResult;
```

## MA0217: Use a static lambda

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0217.md)

Reports a lambda that captures nothing and is not marked `static`. The keyword makes any later capture a compile error, but adding it to every lambda is noisy.

**Breaks the rule**

```csharp
List<string> names = ["Ola", "Bo", "Christine"];
names.Sort((a, b) => a.Length.CompareTo(b.Length));
```

**Fixed**

```csharp
List<string> names = ["Ola", "Bo", "Christine"];
names.Sort(static (a, b) => a.Length.CompareTo(b.Length));
```

## MA0218: The language attribute is empty

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0218.md)

Reports a `language` or `lang` attribute with no value on a `<c>` or `<code>` element. The attribute is only a convention, so some tools ignore it. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
/// <summary>Reads a payload such as <c language="">{ "id": 1 }</c>.</summary>
public class PayloadReader
{
    public string Source { get; set; } = "";
}
```

**Fixed**

```csharp
/// <summary>Reads a payload such as <c language="json">{ "id": 1 }</c>.</summary>
public class PayloadReader
{
    public string Source { get; set; } = "";
}
```

## MA0219: Set the language attribute in XML comment

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0219.md)

Reports a `<c>` or `<code>` element with no `language` attribute, which some tools use for highlighting. The attribute is only a convention, and most existing comments omit it, so expect a lot of reports. A build reports it only when `GenerateDocumentationFile` is on.

**Breaks the rule**

```csharp
/// <summary>Reads a payload such as <c>{ "id": 1 }</c>.</summary>
public class PayloadReader
{
    public string Source { get; set; } = "";
}
```

**Fixed**

```csharp
/// <summary>Reads a payload such as <c language="json">{ "id": 1 }</c>.</summary>
public class PayloadReader
{
    public string Source { get; set; } = "";
}
```

## MA0220: The configured regular expression is not valid

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0220.md)

Reports an analyzer option in `.editorconfig` whose value should be a regular expression but does not parse, in which case the option is silently ignored. It checks only the regex options of MA0003, MA0048 and MA0104.

Both blocks are `.editorconfig`.

**Breaks the rule**

```ini
[*.cs]
MA0003.excluded_methods_regex = ^(SetVisible|SetEnabled$
```

**Fixed**

```ini
[*.cs]
MA0003.excluded_methods_regex = ^(SetVisible|SetEnabled)$
```

## MA0221: TryGetValue method should use \[MaybeNullWhen(false)\] on the value parameter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0221.md)

Reports an `IDictionary<TKey, TValue>.TryGetValue` implementation whose `value` parameter lacks `[MaybeNullWhen(false)]`. With it, the compiler knows the value is only missing when the method returns `false`.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public class ProductNames : Dictionary<string, string>, IDictionary<string, string>
{
    public new bool TryGetValue(string key, out string? value) =>
        base.TryGetValue(key.Trim(), out value);
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public class ProductNames : Dictionary<string, string>, IDictionary<string, string>
{
    public new bool TryGetValue(string key, [MaybeNullWhen(false)] out string value) =>
        base.TryGetValue(key.Trim(), out value);
}
```

## MA0222: JsonSourceGenerationOptions should set RespectNullableAnnotations

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0222.md)

Reports a `JsonSerializerContext` that does not say whether to respect nullable annotations, because by default a JSON `null` is accepted into a non-nullable property. Setting the option to `false` also satisfies the rule, which applies from .NET 9.

**Breaks the rule**

```csharp
using System.Text.Json.Serialization;

[JsonSerializable(typeof(Customer))]
public partial class CustomerJsonContext : JsonSerializerContext;

public record Customer(string Name);
```

**Fixed**

```csharp
using System.Text.Json.Serialization;

[JsonSourceGenerationOptions(RespectNullableAnnotations = true)]
[JsonSerializable(typeof(Customer))]
public partial class CustomerJsonContext : JsonSerializerContext;

public record Customer(string Name);
```

## MA0223: JsonSourceGenerationOptions should set RespectRequiredConstructorParameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0223.md)

Reports a `JsonSerializerContext` that does not say whether constructor parameters are required, because by default one missing from the JSON is filled with its default value. Setting the option to `false` also satisfies the rule, which applies from .NET 9.

**Breaks the rule**

```csharp
using System.Text.Json.Serialization;

[JsonSerializable(typeof(OrderLine))]
public partial class OrderJsonContext : JsonSerializerContext;

public record OrderLine(int ProductId, int Quantity);
```

**Fixed**

```csharp
using System.Text.Json.Serialization;

[JsonSourceGenerationOptions(RespectRequiredConstructorParameters = true)]
[JsonSerializable(typeof(OrderLine))]
public partial class OrderJsonContext : JsonSerializerContext;

public record OrderLine(int ProductId, int Quantity);
```

## MA0224: JsonSerializerOptions should set RespectNullableAnnotations

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0224.md)

Reports a new `JsonSerializerOptions` that does not say whether to respect nullable annotations, because by default a JSON `null` is accepted into a non-nullable property. Options configured through `ConfigureHttpJsonOptions` or `AddJsonOptions` are not checked.

**Breaks the rule**

```csharp
using System.Text.Json;

public static class Json
{
    public static readonly JsonSerializerOptions Options = new() { WriteIndented = true };
}
```

**Fixed**

```csharp
using System.Text.Json;

public static class Json
{
    public static readonly JsonSerializerOptions Options = new() { WriteIndented = true, RespectNullableAnnotations = true };
}
```

## MA0225: JsonSerializerOptions should set RespectRequiredConstructorParameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0225.md)

Reports a new `JsonSerializerOptions` that does not say whether constructor parameters are required, because by default one missing from the JSON is filled with its default value. Options configured through `ConfigureHttpJsonOptions` or `AddJsonOptions` are not checked.

**Breaks the rule**

```csharp
using System.Text.Json;

public static class Json
{
    public static readonly JsonSerializerOptions Options = new() { WriteIndented = true };
}
```

**Fixed**

```csharp
using System.Text.Json;

public static class Json
{
    public static readonly JsonSerializerOptions Options = new() { WriteIndented = true, RespectRequiredConstructorParameters = true };
}
```

## MA0226: EventSource class should be sealed

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0226.md)

Reports an `EventSource` class that is neither `sealed` nor `abstract`. Events declared on a concrete event source are not registered for classes derived from it.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);
}
```

## MA0227: Avoid using 'Enumerable.Contains' on a set

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0227.md)

Reports LINQ's `Contains` on a set when it searches every item instead of using the set's lookup, as it does whenever a comparer is passed. Give the comparer to the set when creating it.

**Breaks the rule**

```csharp
var postcodes = new HashSet<string> { "AB1", "CD2" };
Console.WriteLine(postcodes.Contains("ab1", StringComparer.OrdinalIgnoreCase));
```

**Fixed**

```csharp
var postcodes = new HashSet<string>(StringComparer.OrdinalIgnoreCase) { "AB1", "CD2" };
Console.WriteLine(postcodes.Contains("ab1"));
```

## MA0228: The event id of an EventSource must be greater than zero

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0228.md)

Reports an `EventSource` event whose id is zero or negative. The runtime rejects such an id and drops the event.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(0)]
    public void Placed(int orderId) => WriteEvent(0, orderId);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);
}
```

## MA0229: The event id of an EventSource is already used by another event

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0229.md)

Reports two events in one `EventSource` with the same id. The runtime rejects the duplicate and the whole event source stops working.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);

    [Event(1)]
    public void Shipped(int orderId) => WriteEvent(1, orderId);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);

    [Event(2)]
    public void Shipped(int orderId) => WriteEvent(2, orderId);
}
```

## MA0230: The event name of an EventSource is already used by another event

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0230.md)

Reports overloaded event methods in an `EventSource`. The method name is the event name, which the runtime requires to be unique.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);

    [Event(2)]
    public void Placed(string reference) => WriteEvent(2, reference);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);

    [Event(2)]
    public void PlacedByReference(string reference) => WriteEvent(2, reference);
}
```

## MA0231: An EventSource event method must not be static

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0231.md)

Reports a static method marked `[Event]` in an `EventSource`. The runtime looks only at instance methods, so the event is silently never registered.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    public static readonly OrderEvents Log = new();

    [Event(1)]
    public static void Placed(int orderId) => Log.WriteEvent(1, orderId);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    public static readonly OrderEvents Log = new();

    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);
}
```

## MA0232: An EventSource event method must not be an explicit interface implementation

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0232.md)

Reports an `EventSource` event written as an explicit interface implementation. Its name would include the interface, which is not a valid event name.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public interface IOrderEvents
{
    void Placed(int orderId);
}

public sealed class OrderEvents : EventSource, IOrderEvents
{
    [Event(1)]
    void IOrderEvents.Placed(int orderId) => WriteEvent(1, orderId);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public interface IOrderEvents
{
    void Placed(int orderId);
}

public sealed class OrderEvents : EventSource, IOrderEvents
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);
}
```

## MA0233: An abstract EventSource must not declare event methods

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0233.md)

Reports an event declared in an abstract `EventSource`. The runtime reads events only from the concrete type itself, so derived event sources would not have it.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public abstract class AuditEvents : EventSource
{
    [Event(1)]
    public void Started() => WriteEvent(1);
}

public sealed class OrderEvents : AuditEvents;
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public abstract class AuditEvents : EventSource;

public sealed class OrderEvents : AuditEvents
{
    [Event(1)]
    public void Started() => WriteEvent(1);
}
```

## MA0234: The event id written by an EventSource event method must match its \[Event\] attribute

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0234.md)

Reports an event method that writes a different id from the one in its `[Event]` attribute. This usually happens when a method is copied and only one of the two ids is changed.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);

    [Event(2)]
    public void Shipped(int orderId) => WriteEvent(1, orderId);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(int orderId) => WriteEvent(1, orderId);

    [Event(2)]
    public void Shipped(int orderId) => WriteEvent(2, orderId);
}
```

## MA0235: The payload written by an EventSource event method must match its parameters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0235.md)

Reports an event method that writes more or fewer values than it has parameters. The payload then does not match the manifest that consumers read it with.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(string reference, int quantity) => WriteEvent(1, reference);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(string reference, int quantity) => WriteEvent(1, reference, quantity);
}
```

## MA0236: The payload written by an EventSource event method must use the order of its parameters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0236.md)

Reports an event method that writes its parameters in a different order from their declaration. It compiles, but consumers read each value under the wrong name.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(string reference, string customer) => WriteEvent(1, customer, reference);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(string reference, string customer) => WriteEvent(1, reference, customer);
}
```

## MA0237: An EventSource event method writing a related activity id must declare it as its first parameter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0237.md)

Reports an event method that writes a related activity id without taking it as a first `Guid` parameter named `relatedActivityId`. The runtime recognises the parameter by that name and throws when it is missing.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(Guid basketId, int orderId) =>
        WriteEventWithRelatedActivityId(1, basketId, orderId);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(Guid relatedActivityId, int orderId) =>
        WriteEventWithRelatedActivityId(1, relatedActivityId, orderId);
}
```

## MA0238: The parameter type of an EventSource event method is not supported

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0238.md)

Reports an event parameter whose type the `EventSource` manifest cannot hold, which makes the whole event source unusable. Public helper methods count as events too unless marked `[NonEvent]`.

**Breaks the rule**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(decimal total) => WriteEvent(1, total);
}
```

**Fixed**

```csharp
using System.Diagnostics.Tracing;

public sealed class OrderEvents : EventSource
{
    [Event(1)]
    public void Placed(double total) => WriteEvent(1, total);
}
```

## MA0239: Use 'typeof' instead of 'GetType()' when the type is sealed

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0239.md)

Reports `GetType()` on a value whose type is sealed, where `typeof` gives the same answer without reading the value. The one difference is that `typeof` does not throw when the value is null.

**Breaks the rule**

```csharp
public static class OrderLog
{
    public static string Describe(DateTime placedAt) => $"{placedAt.GetType().Name}: {placedAt:O}";
}
```

**Fixed**

```csharp
public static class OrderLog
{
    public static string Describe(DateTime placedAt) => $"{typeof(DateTime).Name}: {placedAt:O}";
}
```

## MA0240: Do not use banned syntax

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0240.md)

Reports any syntax listed in `BannedSyntaxes.txt`, by syntax kind or XPath query, with the message and optional severity given there. It does nothing until that file exists, and it can enforce a house rule without a custom analyzer.

With this `BannedSyntaxes.txt`:

```text
GotoStatement; Use a loop instead
```

**Breaks the rule**

```csharp
var attempts = 0;
retry:
attempts++;
if (attempts < 3)
{
    goto retry;
}

Console.WriteLine(attempts);
```

**Fixed**

```csharp
var attempts = 0;
do
{
    attempts++;
}
while (attempts < 3);

Console.WriteLine(attempts);
```

## MA0241: The banned syntax entry is not valid

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0241.md)

Reports a line in `BannedSyntaxes.txt` that MA0240 cannot apply, such as a misspelt syntax kind. Without it, a typo would silently leave the syntax allowed.

Both blocks are `BannedSyntaxes.txt`.

**Breaks the rule**

```text
LockStatment; Use SemaphoreSlim instead
```

**Fixed**

```text
LockStatement; Use SemaphoreSlim instead
```

## MA0242: Use a value factory to compute the value only when the key is not in the ConcurrentDictionary

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0242.md)

Reports a computed value passed to `GetOrAdd` or `AddOrUpdate` on a `ConcurrentDictionary`, which is evaluated even when the key already exists. A factory runs only when the key is missing.

**Breaks the rule**

```csharp
using System.Collections.Concurrent;

public class TemplateCache
{
    private readonly ConcurrentDictionary<string, string> _templates = new();

    public string Get(string path) => _templates.GetOrAdd(path, File.ReadAllText(path));
}
```

**Fixed**

```csharp
using System.Collections.Concurrent;

public class TemplateCache
{
    private readonly ConcurrentDictionary<string, string> _templates = new();

    public string Get(string path) => _templates.GetOrAdd(path, _ => File.ReadAllText(path));
}
```

## MA0243: Use an escape sequence for invisible characters

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0243.md)

Reports invisible or look-alike characters typed directly into a string or character literal, such as the no-break space between `10` and `kg` in this example. Escaped, they can be seen in review; raw string literals are reported but have no code fix.

**Breaks the rule**

```csharp
var label = "10 kg";
Console.WriteLine(label);
```

**Fixed**

```csharp
var label = "10\u00A0kg";
Console.WriteLine(label);
```

## MA0244: Use a decimal literal instead of converting a floating-point constant to decimal

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0244.md)

Reports a constant `double` or `float` converted to `decimal`, including `decimal` test parameters fed by `[InlineData(2.3)]`. From .NET 11 the exact binary value is converted, so `(decimal)2.3` is no longer exactly `2.3`.

**Breaks the rule**

```csharp
var taxRate = (decimal)2.3;
Console.WriteLine(taxRate);
```

**Fixed**

```csharp
var taxRate = 2.3m;
Console.WriteLine(taxRate);
```

## MA0245: Review the conversion of a floating-point value to decimal

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0245.md)

Reports a `double` or `float` variable converted to `decimal`, because .NET 11 converts the exact binary value where earlier versions rounded it first. It is an audit aid when upgrading: a conversion you mean to keep has to be suppressed.

**Breaks the rule**

```csharp
using System.Text.Json;

public static class PriceReader
{
    public static decimal Read(JsonElement price) => (decimal)price.GetDouble();
}
```

**Fixed**

```csharp
using System.Text.Json;

public static class PriceReader
{
    public static decimal Read(JsonElement price) => price.GetDecimal();
}
```

## MA0246: Conditional nullable attribute requires a member that returns bool

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0246.md)

Reports `[NotNullWhen]`, `[MaybeNullWhen]` or `[MemberNotNullWhen]` on a member that does not return `bool`. The compiler ignores the attribute there, so callers get no null checking from it.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class Email
{
    public static bool? IsValid([NotNullWhen(true)] string? address) => address?.Contains('@');
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class Email
{
    public static bool IsValid([NotNullWhen(true)] string? address) => address?.Contains('@') == true;
}
```

## MA0247: MemberNotNull attribute has no effect

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0247.md)

Reports a `[MemberNotNull]` or `[MemberNotNullWhen]` attribute the compiler cannot apply, because it names no member or is on a static member and names an instance one.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public class ReportWriter
{
    private string? _path;

    [MemberNotNull]
    private void EnsurePath() => _path ??= Path.GetTempFileName();

    public int Measure()
    {
        EnsurePath();
        return _path!.Length;
    }
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public class ReportWriter
{
    private string? _path;

    [MemberNotNull(nameof(_path))]
    private void EnsurePath() => _path ??= Path.GetTempFileName();

    public int Measure()
    {
        EnsurePath();
        return _path.Length;
    }
}
```

## MA0248: DoesNotReturnIf attribute requires a bool parameter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://github.com/meziantou/Meziantou.Analyzer/blob/main/docs/Rules/MA0248.md)

Reports `[DoesNotReturnIf]` on a parameter that is not a `bool`, where the compiler ignores it. Callers then get none of the null checking the author intended.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class Guard
{
    public static void Found([DoesNotReturnIf(false)] object? value)
    {
        if (value is null)
        {
            throw new InvalidOperationException("Not found.");
        }
    }
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class Guard
{
    public static void Found([DoesNotReturnIf(false)] bool found)
    {
        if (!found)
        {
            throw new InvalidOperationException("Not found.");
        }
    }
}
```

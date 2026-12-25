# CA rules

<!-- source:start -->
Describes **.NET SDK 10.0.405**.
<!-- source:end -->

The .NET SDK's code-quality rules. `dotnet format analyzers` applies the fixes.

Many design and naming rules check only public types unless `dotnet_code_quality.<ID>.api_surface = all` widens them. Many `CA3xxx` and `CA5xxx` security rules know only .NET Framework types.

[About these documents](README.md)

<!-- index:start -->
139 of 318 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [CA1000](#ca1000-do-not-declare-static-members-on-generic-types) | Do not declare static members on generic types |  |  | `silent` |
| [CA1001](#ca1001-types-that-own-disposable-fields-should-be-disposable) | Types that own disposable fields should be disposable | ✅ `warning` | yes | `silent` |
| [CA1002](#ca1002-do-not-expose-generic-lists) | Do not expose generic lists |  |  | `none` |
| [CA1003](#ca1003-use-generic-event-handler-instances) | Use generic event handler instances |  |  | `none` |
| [CA1005](#ca1005-avoid-excessive-parameters-on-generic-types) | Avoid excessive parameters on generic types |  |  | `none` |
| [CA1008](#ca1008-enums-should-have-zero-value) | Enums should have zero value |  |  | `none` |
| [CA1010](#ca1010-generic-interface-should-also-be-implemented) | Generic interface should also be implemented |  |  | `silent` |
| [CA1012](#ca1012-abstract-types-should-not-have-public-constructors) | Abstract types should not have public constructors | ✅ `warning` | yes | `none` |
| [CA1014](#ca1014-mark-assemblies-with-clscompliant) | Mark assemblies with CLSCompliant |  |  | `none` |
| [CA1016](#ca1016-mark-assemblies-with-assembly-version) | Mark assemblies with assembly version |  |  | `suggestion` |
| [CA1017](#ca1017-mark-assemblies-with-comvisible) | Mark assemblies with ComVisible |  |  | `none` |
| [CA1018](#ca1018-mark-attributes-with-attributeusageattribute) | Mark attributes with AttributeUsageAttribute |  |  | `suggestion` |
| [CA1019](#ca1019-define-accessors-for-attribute-arguments) | Define accessors for attribute arguments |  | yes | `none` |
| [CA1021](#ca1021-avoid-out-parameters) | Avoid out parameters |  |  | `none` |
| [CA1024](#ca1024-use-properties-where-appropriate) | Use properties where appropriate |  |  | `none` |
| [CA1027](#ca1027-mark-enums-with-flagsattribute) | Mark enums with FlagsAttribute | ✅ `warning` | yes | `none` |
| [CA1028](#ca1028-enum-storage-should-be-int32) | Enum Storage should be Int32 |  | yes | `none` |
| [CA1030](#ca1030-use-events-where-appropriate) | Use events where appropriate |  |  | `none` |
| [CA1031](#ca1031-do-not-catch-general-exception-types) | Do not catch general exception types |  |  | `none` |
| [CA1032](#ca1032-implement-standard-exception-constructors) | Implement standard exception constructors |  | yes | `none` |
| [CA1033](#ca1033-interface-methods-should-be-callable-by-child-types) | Interface methods should be callable by child types | ✅ `warning` | yes | `none` |
| [CA1034](#ca1034-nested-types-should-not-be-visible) | Nested types should not be visible |  |  | `none` |
| [CA1036](#ca1036-override-methods-on-comparable-types) | Override methods on comparable types | ✅ `warning` | yes | `silent` |
| [CA1040](#ca1040-avoid-empty-interfaces) | Avoid empty interfaces |  |  | `none` |
| [CA1041](#ca1041-provide-obsoleteattribute-message) | Provide ObsoleteAttribute message |  |  | `suggestion` |
| [CA1043](#ca1043-use-integral-or-string-argument-for-indexers) | Use Integral Or String Argument For Indexers |  |  | `none` |
| [CA1044](#ca1044-properties-should-not-be-write-only) | Properties should not be write only | ✅ `warning` |  | `none` |
| [CA1045](#ca1045-do-not-pass-types-by-reference) | Do not pass types by reference |  |  | `none` |
| [CA1046](#ca1046-do-not-overload-equality-operator-on-reference-types) | Do not overload equality operator on reference types |  |  | `none` |
| [CA1047](#ca1047-do-not-declare-protected-member-in-sealed-type) | Do not declare protected member in sealed type |  |  | `suggestion` |
| [CA1050](#ca1050-declare-types-in-namespaces) | Declare types in namespaces |  |  | `suggestion` |
| [CA1051](#ca1051-do-not-declare-visible-instance-fields) | Do not declare visible instance fields | ✅ `warning` |  | `silent` |
| [CA1052](#ca1052-static-holder-types-should-be-static-or-notinheritable) | Static holder types should be Static or NotInheritable | ✅ `warning` | yes | `none` |
| [CA1054](#ca1054-uri-like-parameters-should-not-be-strings) | URI-like parameters should not be strings | ✅ `warning` | yes | `none` |
| [CA1055](#ca1055-uri-like-return-values-should-not-be-strings) | URI-like return values should not be strings | ✅ `warning` |  | `none` |
| [CA1056](#ca1056-uri-like-properties-should-not-be-strings) | URI-like properties should not be strings | ✅ `warning` |  | `none` |
| [CA1058](#ca1058-types-should-not-extend-certain-base-types) | Types should not extend certain base types | ✅ `warning` |  | `none` |
| [CA1060](#ca1060-move-pinvokes-to-native-methods-class) | Move pinvokes to native methods class |  |  | `none` |
| [CA1061](#ca1061-do-not-hide-base-class-methods) | Do not hide base class methods | ✅ `warning` |  | `suggestion` |
| [CA1062](#ca1062-validate-arguments-of-public-methods) | Validate arguments of public methods |  |  | `none` |
| [CA1063](#ca1063-implement-idisposable-correctly) | Implement IDisposable Correctly | ✅ `warning` |  | `none` |
| [CA1064](#ca1064-exceptions-should-be-public) | Exceptions should be public | ✅ `warning` | yes | `none` |
| [CA1065](#ca1065-do-not-raise-exceptions-in-unexpected-locations) | Do not raise exceptions in unexpected locations | ✅ `warning` |  | `none` |
| [CA1066](#ca1066-implement-iequatable-when-overriding-objectequals) | Implement IEquatable when overriding Object.Equals | ✅ `warning` | yes | `none` |
| [CA1067](#ca1067-override-objectequalsobject-when-implementing-iequatablet) | Override Object.Equals(object) when implementing IEquatable\<T\> | ✅ `warning` | yes | `suggestion` |
| [CA1068](#ca1068-cancellationtoken-parameters-must-come-last) | CancellationToken parameters must come last | ✅ `warning` |  | `suggestion` |
| [CA1069](#ca1069-enums-values-should-not-be-duplicated) | Enums values should not be duplicated | ✅ `warning` |  | `suggestion` |
| [CA1070](#ca1070-do-not-declare-event-fields-as-virtual) | Do not declare event fields as virtual | ✅ `warning` |  | `suggestion` |
| [CA1200](#ca1200-avoid-using-cref-tags-with-a-prefix) | Avoid using cref tags with a prefix |  |  | `silent` |
| [CA1303](#ca1303-do-not-pass-literals-as-localized-parameters) | Do not pass literals as localized parameters |  |  | `none` |
| [CA1304](#ca1304-specify-cultureinfo) | Specify CultureInfo | ✅ `warning` |  | `silent` |
| [CA1305](#ca1305-specify-iformatprovider) | Specify IFormatProvider | ✅ `warning` |  | `silent` |
| [CA1307](#ca1307-specify-stringcomparison-for-clarity) | Specify StringComparison for clarity | ✅ `warning` |  | `none` |
| [CA1308](#ca1308-normalize-strings-to-uppercase) | Normalize strings to uppercase |  |  | `none` |
| [CA1309](#ca1309-use-ordinal-string-comparison) | Use ordinal string comparison | ✅ `warning` | yes | `silent` |
| [CA1310](#ca1310-specify-stringcomparison-for-correctness) | Specify StringComparison for correctness | ✅ `warning` |  | `silent` |
| [CA1311](#ca1311-specify-a-culture-or-use-an-invariant-version) | Specify a culture or use an invariant version | ✅ `warning` | yes | `silent` |
| [CA1401](#ca1401-pinvokes-should-not-be-visible) | P/Invokes should not be visible |  |  | `suggestion` |
| [CA1416](#ca1416-validate-platform-compatibility) | Validate platform compatibility | ✅ `warning` |  | `warning` |
| [CA1417](#ca1417-do-not-use-outattribute-on-string-parameters-for-pinvokes) | Do not use 'OutAttribute' on string parameters for P/Invokes | ✅ `warning` |  | `warning` |
| [CA1418](#ca1418-use-valid-platform-string) | Use valid platform string | ✅ `warning` |  | `warning` |
| [CA1419](#ca1419-provide-a-parameterless-constructor-that-is-as-visible-as-the-containing-type-for-concrete-types-derived-from-systemruntimeinteropservicessafehandle) | Provide a parameterless constructor that is as visible as the containing type for concrete types derived from 'System.Runtime.InteropServices.SafeHandle' | ✅ `warning` | yes | `suggestion` |
| [CA1420](#ca1420-property-type-or-attribute-requires-runtime-marshalling) | Property, type, or attribute requires runtime marshalling | ✅ `warning` |  | `warning` |
| [CA1421](#ca1421-this-method-uses-runtime-marshalling-even-when-the-disableruntimemarshallingattribute-is-applied) | This method uses runtime marshalling even when the 'DisableRuntimeMarshallingAttribute' is applied |  | yes | `suggestion` |
| [CA1422](#ca1422-validate-platform-compatibility) | Validate platform compatibility | ✅ `warning` |  | `warning` |
| [CA1501](#ca1501-avoid-excessive-inheritance) | Avoid excessive inheritance |  |  | `none` |
| [CA1502](#ca1502-avoid-excessive-complexity) | Avoid excessive complexity |  |  | `none` |
| [CA1505](#ca1505-avoid-unmaintainable-code) | Avoid unmaintainable code |  |  | `none` |
| [CA1506](#ca1506-avoid-excessive-class-coupling) | Avoid excessive class coupling |  |  | `none` |
| [CA1507](#ca1507-use-nameof-to-express-symbol-names) | Use nameof to express symbol names | ✅ `warning` | yes | `suggestion` |
| [CA1508](#ca1508-avoid-dead-conditional-code) | Avoid dead conditional code | ✅ `warning` |  | `none` |
| [CA1509](#ca1509-invalid-entry-in-code-metrics-rule-specification-file) | Invalid entry in code metrics rule specification file | ✅ `warning` |  | `none` |
| [CA1510](#ca1510-use-argumentnullexception-throw-helper) | Use ArgumentNullException throw helper | ✅ `warning` | yes | `suggestion` |
| [CA1511](#ca1511-use-argumentexception-throw-helper) | Use ArgumentException throw helper | ✅ `warning` | yes | `suggestion` |
| [CA1512](#ca1512-use-argumentoutofrangeexception-throw-helper) | Use ArgumentOutOfRangeException throw helper | ✅ `warning` | yes | `suggestion` |
| [CA1513](#ca1513-use-objectdisposedexception-throw-helper) | Use ObjectDisposedException throw helper | ✅ `warning` | yes | `suggestion` |
| [CA1514](#ca1514-avoid-redundant-length-argument) | Avoid redundant length argument | ✅ `warning` | yes | `suggestion` |
| [CA1515](#ca1515-consider-making-public-types-internal) | Consider making public types internal |  | yes | `none` |
| [CA1516](#ca1516-use-cross-platform-intrinsics) | Use cross-platform intrinsics |  | yes | `suggestion` |
| [CA1700](#ca1700-do-not-name-enum-values-reserved) | Do not name enum values 'Reserved' |  |  | `none` |
| [CA1707](#ca1707-identifiers-should-not-contain-underscores) | Identifiers should not contain underscores |  | yes | `silent` |
| [CA1708](#ca1708-identifiers-should-differ-by-more-than-case) | Identifiers should differ by more than case | ✅ `warning` |  | `silent` |
| [CA1710](#ca1710-identifiers-should-have-correct-suffix) | Identifiers should have correct suffix | ✅ `warning` |  | `silent` |
| [CA1711](#ca1711-identifiers-should-not-have-incorrect-suffix) | Identifiers should not have incorrect suffix | ✅ `warning` |  | `silent` |
| [CA1712](#ca1712-do-not-prefix-enum-values-with-type-name) | Do not prefix enum values with type name | ✅ `warning` |  | `silent` |
| [CA1713](#ca1713-events-should-not-have-before-or-after-prefix) | Events should not have 'Before' or 'After' prefix | ✅ `warning` |  | `none` |
| [CA1715](#ca1715-identifiers-should-have-correct-prefix) | Identifiers should have correct prefix | ✅ `warning` |  | `silent` |
| [CA1716](#ca1716-identifiers-should-not-match-keywords) | Identifiers should not match keywords |  |  | `silent` |
| [CA1720](#ca1720-identifier-contains-type-name) | Identifier contains type name | ✅ `warning` |  | `silent` |
| [CA1721](#ca1721-property-names-should-not-match-get-methods) | Property names should not match get methods | ✅ `warning` |  | `none` |
| [CA1724](#ca1724-type-names-should-not-match-namespaces) | Type names should not match namespaces | ✅ `warning` |  | `none` |
| [CA1725](#ca1725-parameter-names-should-match-base-declaration) | Parameter names should match base declaration | ✅ `warning` | yes | `silent` |
| [CA1727](#ca1727-use-pascalcase-for-named-placeholders) | Use PascalCase for named placeholders | ✅ `warning` |  | `silent` |
| [CA1802](#ca1802-use-literals-where-appropriate) | Use literals where appropriate | ✅ `warning` | yes | `none` |
| [CA1805](#ca1805-do-not-initialize-unnecessarily) | Do not initialize unnecessarily | ✅ `warning` | yes | `silent` |
| [CA1806](#ca1806-do-not-ignore-method-results) | Do not ignore method results | ✅ `warning` |  | `suggestion` |
| [CA1810](#ca1810-initialize-reference-type-static-fields-inline) | Initialize reference type static fields inline | ✅ `warning` |  | `none` |
| [CA1812](#ca1812-avoid-uninstantiated-internal-classes) | Avoid uninstantiated internal classes |  |  | `none` |
| [CA1813](#ca1813-avoid-unsealed-attributes) | Avoid unsealed attributes | ✅ `warning` | yes | `none` |
| [CA1814](#ca1814-prefer-jagged-arrays-over-multidimensional) | Prefer jagged arrays over multidimensional |  |  | `none` |
| [CA1815](#ca1815-override-equals-and-operator-equals-on-value-types) | Override equals and operator equals on value types |  | yes | `none` |
| [CA1816](#ca1816-dispose-methods-should-call-suppressfinalize) | Dispose methods should call SuppressFinalize | ✅ `warning` |  | `suggestion` |
| [CA1819](#ca1819-properties-should-not-return-arrays) | Properties should not return arrays | ✅ `warning` |  | `none` |
| [CA1820](#ca1820-test-for-empty-strings-using-string-length) | Test for empty strings using string length | ✅ `warning` | yes | `none` |
| [CA1821](#ca1821-remove-empty-finalizers) | Remove empty Finalizers | ✅ `warning` | yes | `suggestion` |
| [CA1822](#ca1822-mark-members-as-static) | Mark members as static | ✅ `warning` | yes | `suggestion` |
| [CA1823](#ca1823-avoid-unused-private-fields) | Avoid unused private fields | ✅ `warning` | yes | `none` |
| [CA1824](#ca1824-mark-assemblies-with-neutralresourceslanguageattribute) | Mark assemblies with NeutralResourcesLanguageAttribute | ✅ `warning` |  | `suggestion` |
| [CA1825](#ca1825-avoid-zero-length-array-allocations) | Avoid zero-length array allocations | ✅ `warning` | yes | `suggestion` |
| [CA1826](#ca1826-do-not-use-enumerable-methods-on-indexable-collections) | Do not use Enumerable methods on indexable collections | ✅ `warning` | yes | `suggestion` |
| [CA1827](#ca1827-do-not-use-count-or-longcount-when-any-can-be-used) | Do not use Count() or LongCount() when Any() can be used | ✅ `warning` | yes | `suggestion` |
| [CA1828](#ca1828-do-not-use-countasync-or-longcountasync-when-anyasync-can-be-used) | Do not use CountAsync() or LongCountAsync() when AnyAsync() can be used | ✅ `warning` | yes | `suggestion` |
| [CA1829](#ca1829-use-lengthcount-property-instead-of-count-when-available) | Use Length/Count property instead of Count() when available | ✅ `warning` | yes | `suggestion` |
| [CA1830](#ca1830-prefer-strongly-typed-append-and-insert-method-overloads-on-stringbuilder) | Prefer strongly-typed Append and Insert method overloads on StringBuilder | ✅ `warning` | yes | `suggestion` |
| [CA1831](#ca1831-use-asspan-or-asmemory-instead-of-range-based-indexers-when-appropriate) | Use AsSpan or AsMemory instead of Range-based indexers when appropriate | ✅ `warning` | yes | `warning` |
| [CA1832](#ca1832-use-asspan-or-asmemory-instead-of-range-based-indexers-when-appropriate) | Use AsSpan or AsMemory instead of Range-based indexers when appropriate | ✅ `warning` | yes | `suggestion` |
| [CA1833](#ca1833-use-asspan-or-asmemory-instead-of-range-based-indexers-when-appropriate) | Use AsSpan or AsMemory instead of Range-based indexers when appropriate | ✅ `warning` | yes | `suggestion` |
| [CA1834](#ca1834-consider-using-stringbuilderappendchar-when-applicable) | Consider using 'StringBuilder.Append(char)' when applicable |  | yes | `suggestion` |
| [CA1835](#ca1835-prefer-the-memory-based-overloads-for-readasync-and-writeasync) | Prefer the 'Memory'-based overloads for 'ReadAsync' and 'WriteAsync' | ✅ `warning` | yes | `suggestion` |
| [CA1836](#ca1836-prefer-isempty-over-count) | Prefer IsEmpty over Count | ✅ `warning` | yes | `suggestion` |
| [CA1837](#ca1837-use-environmentprocessid) | Use 'Environment.ProcessId' | ✅ `warning` | yes | `suggestion` |
| [CA1838](#ca1838-avoid-stringbuilder-parameters-for-pinvokes) | Avoid 'StringBuilder' parameters for P/Invokes |  |  | `silent` |
| [CA1839](#ca1839-use-environmentprocesspath) | Use 'Environment.ProcessPath' | ✅ `warning` | yes | `suggestion` |
| [CA1840](#ca1840-use-environmentcurrentmanagedthreadid) | Use 'Environment.CurrentManagedThreadId' | ✅ `warning` | yes | `suggestion` |
| [CA1841](#ca1841-prefer-dictionarycontains-methods) | Prefer Dictionary.Contains methods | ✅ `warning` | yes | `suggestion` |
| [CA1842](#ca1842-do-not-use-whenall-with-a-single-task) | Do not use 'WhenAll' with a single task | ✅ `warning` | yes | `suggestion` |
| [CA1843](#ca1843-do-not-use-waitall-with-a-single-task) | Do not use 'WaitAll' with a single task | ✅ `warning` | yes | `suggestion` |
| [CA1844](#ca1844-provide-memory-based-overrides-of-async-methods-when-subclassing-stream) | Provide memory-based overrides of async methods when subclassing 'Stream' |  |  | `suggestion` |
| [CA1845](#ca1845-use-span-based-stringconcat) | Use span-based 'string.Concat' | ✅ `warning` | yes | `suggestion` |
| [CA1846](#ca1846-prefer-asspan-over-substring) | Prefer 'AsSpan' over 'Substring' | ✅ `warning` | yes | `suggestion` |
| [CA1847](#ca1847-use-char-literal-for-a-single-character-lookup) | Use char literal for a single character lookup | ✅ `warning` | yes | `suggestion` |
| [CA1848](#ca1848-use-the-loggermessage-delegates) | Use the LoggerMessage delegates |  |  | `silent` |
| [CA1849](#ca1849-call-async-methods-when-in-an-async-method) | Call async methods when in an async method | ✅ `warning` |  | `none` |
| [CA1850](#ca1850-prefer-static-hashdata-method-over-computehash) | Prefer static 'HashData' method over 'ComputeHash' | ✅ `warning` | yes | `suggestion` |
| [CA1851](#ca1851-possible-multiple-enumerations-of-ienumerable-collection) | Possible multiple enumerations of 'IEnumerable' collection |  |  | `none` |
| [CA1852](#ca1852-seal-internal-types) | Seal internal types | ✅ `warning` | yes | `silent` |
| [CA1853](#ca1853-unnecessary-call-to-dictionarycontainskeykey) | Unnecessary call to 'Dictionary.ContainsKey(key)' | ✅ `warning` | yes | `suggestion` |
| [CA1854](#ca1854-prefer-the-idictionarytrygetvaluetkey-out-tvalue-method) | Prefer the 'IDictionary.TryGetValue(TKey, out TValue)' method | ✅ `warning` | yes | `suggestion` |
| [CA1855](#ca1855-prefer-clear-over-fill) | Prefer 'Clear' over 'Fill' | ✅ `warning` | yes | `suggestion` |
| [CA1856](#ca1856-incorrect-usage-of-constantexpected-attribute) | Incorrect usage of ConstantExpected attribute | ✅ `error` |  | `error` |
| [CA1857](#ca1857-a-constant-is-expected-for-the-parameter) | A constant is expected for the parameter | ✅ `warning` |  | `warning` |
| [CA1858](#ca1858-use-startswith-instead-of-indexof) | Use 'StartsWith' instead of 'IndexOf' | ✅ `warning` | yes | `suggestion` |
| [CA1859](#ca1859-use-concrete-types-when-possible-for-improved-performance) | Use concrete types when possible for improved performance |  |  | `suggestion` |
| [CA1860](#ca1860-avoid-using-enumerableany-extension-method) | Avoid using 'Enumerable.Any()' extension method |  | yes | `suggestion` |
| [CA1861](#ca1861-avoid-constant-arrays-as-arguments) | Avoid constant arrays as arguments |  | yes | `suggestion` |
| [CA1862](#ca1862-use-the-stringcomparison-method-overloads-to-perform-case-insensitive-string-comparisons) | Use the 'StringComparison' method overloads to perform case-insensitive string comparisons | ✅ `warning` | yes | `suggestion` |
| [CA1863](#ca1863-use-compositeformat) | Use 'CompositeFormat' |  |  | `silent` |
| [CA1864](#ca1864-prefer-the-idictionarytryaddtkey-tvalue-method) | Prefer the 'IDictionary.TryAdd(TKey, TValue)' method | ✅ `warning` | yes | `suggestion` |
| [CA1865](#ca1865-use-char-overload) | Use char overload |  | yes | `suggestion` |
| [CA1866](#ca1866-use-char-overload) | Use char overload |  |  | `suggestion` |
| [CA1867](#ca1867-use-char-overload) | Use char overload |  |  | `none` |
| [CA1868](#ca1868-unnecessary-call-to-containsitem) | Unnecessary call to 'Contains(item)' | ✅ `warning` | yes | `suggestion` |
| [CA1869](#ca1869-cache-and-reuse-jsonserializeroptions-instances) | Cache and reuse 'JsonSerializerOptions' instances | ✅ `warning` |  | `suggestion` |
| [CA1870](#ca1870-use-a-cached-searchvalues-instance) | Use a cached 'SearchValues' instance | ✅ `warning` | yes | `suggestion` |
| [CA1871](#ca1871-do-not-pass-a-nullable-struct-to-argumentnullexceptionthrowifnull) | Do not pass a nullable struct to 'ArgumentNullException.ThrowIfNull' | ✅ `warning` | yes | `suggestion` |
| [CA1872](#ca1872-prefer-converttohexstring-and-converttohexstringlower-over-call-chains-based-on-bitconvertertostring) | Prefer 'Convert.ToHexString' and 'Convert.ToHexStringLower' over call chains based on 'BitConverter.ToString' | ✅ `warning` | yes | `suggestion` |
| [CA1873](#ca1873-avoid-potentially-expensive-logging) | Avoid potentially expensive logging |  |  | `suggestion` |
| [CA1874](#ca1874-use-regexismatch) | Use 'Regex.IsMatch' | ✅ `warning` | yes | `suggestion` |
| [CA1875](#ca1875-use-regexcount) | Use 'Regex.Count' | ✅ `warning` | yes | `suggestion` |
| [CA2000](#ca2000-dispose-objects-before-losing-scope) | Dispose objects before losing scope |  |  | `none` |
| [CA2002](#ca2002-do-not-lock-on-objects-with-weak-identity) | Do not lock on objects with weak identity | ✅ `warning` |  | `none` |
| [CA2007](#ca2007-consider-calling-configureawait-on-the-awaited-task) | Consider calling ConfigureAwait on the awaited task |  | yes | `none` |
| [CA2008](#ca2008-do-not-create-tasks-without-passing-a-taskscheduler) | Do not create tasks without passing a TaskScheduler |  |  | `none` |
| [CA2009](#ca2009-do-not-call-toimmutablecollection-on-an-immutablecollection-value) | Do not call ToImmutableCollection on an ImmutableCollection value |  | yes | `suggestion` |
| [CA2011](#ca2011-avoid-infinite-recursion) | Avoid infinite recursion | ✅ `warning` |  | `suggestion` |
| [CA2012](#ca2012-use-valuetasks-correctly) | Use ValueTasks correctly | ✅ `warning` |  | `suggestion` |
| [CA2013](#ca2013-do-not-use-referenceequals-with-value-types) | Do not use ReferenceEquals with value types | ✅ `warning` |  | `warning` |
| [CA2014](#ca2014-do-not-use-stackalloc-in-loops) | Do not use stackalloc in loops | ✅ `warning` |  | `warning` |
| [CA2015](#ca2015-do-not-define-finalizers-for-types-derived-from-memorymanagert) | Do not define finalizers for types derived from MemoryManager\<T\> | ✅ `warning` |  | `warning` |
| [CA2016](#ca2016-forward-the-cancellationtoken-parameter-to-methods) | Forward the 'CancellationToken' parameter to methods |  | yes | `suggestion` |
| [CA2017](#ca2017-parameter-count-mismatch) | Parameter count mismatch | ✅ `warning` |  | `warning` |
| [CA2018](#ca2018-bufferblockcopy-expects-the-number-of-bytes-to-be-copied-for-the-count-argument) | 'Buffer.BlockCopy' expects the number of bytes to be copied for the 'count' argument | ✅ `warning` |  | `warning` |
| [CA2019](#ca2019-improper-threadstatic-field-initialization) | Improper 'ThreadStatic' field initialization | ✅ `warning` |  | `suggestion` |
| [CA2020](#ca2020-prevent-behavioral-change) | Prevent behavioral change |  |  | `suggestion` |
| [CA2021](#ca2021-do-not-call-enumerablecastt-or-enumerableoftypet-with-incompatible-types) | Do not call Enumerable.Cast\<T\> or Enumerable.OfType\<T\> with incompatible types | ✅ `warning` |  | `warning` |
| [CA2022](#ca2022-avoid-inexact-read-with-streamread) | Avoid inexact read with 'Stream.Read' | ✅ `warning` | yes | `warning` |
| [CA2023](#ca2023-invalid-braces-in-message-template) | Invalid braces in message template | ✅ `warning` |  | `warning` |
| [CA2024](#ca2024-do-not-use-streamreaderendofstream-in-async-methods) | Do not use 'StreamReader.EndOfStream' in async methods | ✅ `warning` |  | `warning` |
| [CA2025](#ca2025-do-not-pass-idisposable-instances-into-unawaited-tasks) | Do not pass 'IDisposable' instances into unawaited tasks |  |  | `none` |
| [CA2100](#ca2100-review-sql-queries-for-security-vulnerabilities) | Review SQL queries for security vulnerabilities |  |  | `none` |
| [CA2101](#ca2101-specify-marshaling-for-pinvoke-string-arguments) | Specify marshaling for P/Invoke string arguments |  | yes | `suggestion` |
| [CA2119](#ca2119-seal-methods-that-satisfy-private-interfaces) | Seal methods that satisfy private interfaces |  | yes | `none` |
| [CA2153](#ca2153-do-not-catch-corrupted-state-exceptions) | Do Not Catch Corrupted State Exceptions |  |  | `none` |
| [CA2200](#ca2200-rethrow-to-preserve-stack-details) | Rethrow to preserve stack details | ✅ `warning` | yes | `warning` |
| [CA2201](#ca2201-do-not-raise-reserved-exception-types) | Do not raise reserved exception types | ✅ `warning` |  | `silent` |
| [CA2207](#ca2207-initialize-value-type-static-fields-inline) | Initialize value type static fields inline |  |  | `none` |
| [CA2208](#ca2208-instantiate-argument-exceptions-correctly) | Instantiate argument exceptions correctly |  | yes | `suggestion` |
| [CA2211](#ca2211-non-constant-fields-should-not-be-visible) | Non-constant fields should not be visible |  |  | `suggestion` |
| [CA2213](#ca2213-disposable-fields-should-be-disposed) | Disposable fields should be disposed |  |  | `none` |
| [CA2214](#ca2214-do-not-call-overridable-methods-in-constructors) | Do not call overridable methods in constructors |  |  | `none` |
| [CA2215](#ca2215-dispose-methods-should-call-base-class-dispose) | Dispose methods should call base class dispose |  |  | `silent` |
| [CA2216](#ca2216-disposable-types-should-declare-finalizer) | Disposable types should declare finalizer |  |  | `none` |
| [CA2217](#ca2217-do-not-mark-enums-with-flagsattribute) | Do not mark enums with FlagsAttribute |  | yes | `none` |
| [CA2219](#ca2219-do-not-raise-exceptions-in-finally-clauses) | Do not raise exceptions in finally clauses |  |  | `suggestion` |
| [CA2225](#ca2225-operator-overloads-have-named-alternates) | Operator overloads have named alternates |  | yes | `none` |
| [CA2226](#ca2226-operators-should-have-symmetrical-overloads) | Operators should have symmetrical overloads |  | yes | `none` |
| [CA2227](#ca2227-collection-properties-should-be-read-only) | Collection properties should be read only |  |  | `none` |
| [CA2231](#ca2231-overload-operator-equals-on-overriding-value-type-equals) | Overload operator equals on overriding value type Equals |  | yes | `suggestion` |
| [CA2234](#ca2234-pass-system-uri-objects-instead-of-strings) | Pass system uri objects instead of strings |  |  | `none` |
| [CA2235](#ca2235-mark-all-non-serializable-fields) | Mark all non-serializable fields |  | yes | `none` |
| [CA2237](#ca2237-mark-iserializable-types-with-serializable) | Mark ISerializable types with serializable |  | yes | `none` |
| [CA2241](#ca2241-provide-correct-arguments-to-formatting-methods) | Provide correct arguments to formatting methods | ✅ `warning` |  | `suggestion` |
| [CA2242](#ca2242-test-for-nan-correctly) | Test for NaN correctly |  | yes | `suggestion` |
| [CA2243](#ca2243-attribute-string-literals-should-parse-correctly) | Attribute string literals should parse correctly |  |  | `none` |
| [CA2244](#ca2244-do-not-duplicate-indexed-element-initializations) | Do not duplicate indexed element initializations | ✅ `warning` | yes | `suggestion` |
| [CA2245](#ca2245-do-not-assign-a-property-to-itself) | Do not assign a property to itself | ✅ `warning` |  | `suggestion` |
| [CA2246](#ca2246-assigning-symbol-and-its-member-in-the-same-statement) | Assigning symbol and its member in the same statement |  |  | `suggestion` |
| [CA2247](#ca2247-argument-passed-to-taskcompletionsource-constructor-should-be-taskcreationoptions-enum-instead-of-taskcontinuationoptions-enum) | Argument passed to TaskCompletionSource constructor should be TaskCreationOptions enum instead of TaskContinuationOptions enum | ✅ `warning` | yes | `warning` |
| [CA2248](#ca2248-provide-correct-enum-argument-to-enumhasflag) | Provide correct 'enum' argument to 'Enum.HasFlag' |  |  | `suggestion` |
| [CA2249](#ca2249-consider-using-stringcontains-instead-of-stringindexof) | Consider using 'string.Contains' instead of 'string.IndexOf' |  | yes | `suggestion` |
| [CA2250](#ca2250-use-throwifcancellationrequested) | Use 'ThrowIfCancellationRequested' |  | yes | `suggestion` |
| [CA2251](#ca2251-use-stringequals) | Use 'string.Equals' |  | yes | `silent` |
| [CA2252](#ca2252-this-api-requires-opting-into-preview-features) | This API requires opting into preview features | ✅ `error` |  | `error` |
| [CA2253](#ca2253-named-placeholders-should-not-be-numeric-values) | Named placeholders should not be numeric values |  |  | `suggestion` |
| [CA2254](#ca2254-template-should-be-a-static-expression) | Template should be a static expression | ✅ `warning` |  | `suggestion` |
| [CA2255](#ca2255-the-moduleinitializer-attribute-should-not-be-used-in-libraries) | The 'ModuleInitializer' attribute should not be used in libraries | ✅ `warning` |  | `warning` |
| [CA2256](#ca2256-all-members-declared-in-parent-interfaces-must-have-an-implementation-in-a-dynamicinterfacecastableimplementation-attributed-interface) | All members declared in parent interfaces must have an implementation in a DynamicInterfaceCastableImplementation-attributed interface | ✅ `warning` | yes | `warning` |
| [CA2257](#ca2257-members-defined-on-an-interface-with-the-dynamicinterfacecastableimplementationattribute-should-be-static) | Members defined on an interface with the 'DynamicInterfaceCastableImplementationAttribute' should be 'static' | ✅ `warning` | yes | `warning` |
| [CA2258](#ca2258-providing-a-dynamicinterfacecastableimplementation-interface-in-visual-basic-is-unsupported) | Providing a 'DynamicInterfaceCastableImplementation' interface in Visual Basic is unsupported | ✅ `warning` |  | `warning` |
| [CA2259](#ca2259-threadstatic-only-affects-static-fields) | 'ThreadStatic' only affects static fields | ✅ `warning` |  | `warning` |
| [CA2260](#ca2260-use-correct-type-parameter) | Use correct type parameter | ✅ `warning` |  | `warning` |
| [CA2261](#ca2261-do-not-use-configureawaitoptionssuppressthrowing-with-tasktresult) | Do not use ConfigureAwaitOptions.SuppressThrowing with Task\<TResult\> | ✅ `warning` |  | `warning` |
| [CA2262](#ca2262-set-maxresponseheaderslength-properly) | Set 'MaxResponseHeadersLength' properly |  |  | `suggestion` |
| [CA2263](#ca2263-prefer-generic-overload-when-type-is-known) | Prefer generic overload when type is known |  | yes | `suggestion` |
| [CA2264](#ca2264-do-not-pass-a-non-nullable-value-to-argumentnullexceptionthrowifnull) | Do not pass a non-nullable value to 'ArgumentNullException.ThrowIfNull' | ✅ `warning` | yes | `warning` |
| [CA2265](#ca2265-do-not-compare-spant-to-null-or-default) | Do not compare Span\<T\> to 'null' or 'default' | ✅ `warning` | yes | `warning` |
| [CA2266](#ca2266-file-based-program-entry-point-should-start-with-) | File-based program entry point should start with '#!' |  |  | `warning` |
| [CA2300](#ca2300-do-not-use-insecure-deserializer-binaryformatter) | Do not use insecure deserializer BinaryFormatter |  |  | `none` |
| [CA2301](#ca2301-do-not-call-binaryformatterdeserialize-without-first-setting-binaryformatterbinder) | Do not call BinaryFormatter.Deserialize without first setting BinaryFormatter.Binder |  |  | `none` |
| [CA2302](#ca2302-ensure-binaryformatterbinder-is-set-before-calling-binaryformatterdeserialize) | Ensure BinaryFormatter.Binder is set before calling BinaryFormatter.Deserialize |  |  | `none` |
| [CA2305](#ca2305-do-not-use-insecure-deserializer-losformatter) | Do not use insecure deserializer LosFormatter |  |  | `none` |
| [CA2310](#ca2310-do-not-use-insecure-deserializer-netdatacontractserializer) | Do not use insecure deserializer NetDataContractSerializer |  |  | `none` |
| [CA2311](#ca2311-do-not-deserialize-without-first-setting-netdatacontractserializerbinder) | Do not deserialize without first setting NetDataContractSerializer.Binder |  |  | `none` |
| [CA2312](#ca2312-ensure-netdatacontractserializerbinder-is-set-before-deserializing) | Ensure NetDataContractSerializer.Binder is set before deserializing |  |  | `none` |
| [CA2315](#ca2315-do-not-use-insecure-deserializer-objectstateformatter) | Do not use insecure deserializer ObjectStateFormatter |  |  | `none` |
| [CA2321](#ca2321-do-not-deserialize-with-javascriptserializer-using-a-simpletyperesolver) | Do not deserialize with JavaScriptSerializer using a SimpleTypeResolver |  |  | `none` |
| [CA2322](#ca2322-ensure-javascriptserializer-is-not-initialized-with-simpletyperesolver-before-deserializing) | Ensure JavaScriptSerializer is not initialized with SimpleTypeResolver before deserializing |  |  | `none` |
| [CA2326](#ca2326-do-not-use-typenamehandling-values-other-than-none) | Do not use TypeNameHandling values other than None |  |  | `none` |
| [CA2327](#ca2327-do-not-use-insecure-jsonserializersettings) | Do not use insecure JsonSerializerSettings |  |  | `none` |
| [CA2328](#ca2328-ensure-that-jsonserializersettings-are-secure) | Ensure that JsonSerializerSettings are secure |  |  | `none` |
| [CA2329](#ca2329-do-not-deserialize-with-jsonserializer-using-an-insecure-configuration) | Do not deserialize with JsonSerializer using an insecure configuration |  |  | `none` |
| [CA2330](#ca2330-ensure-that-jsonserializer-has-a-secure-configuration-when-deserializing) | Ensure that JsonSerializer has a secure configuration when deserializing |  |  | `none` |
| [CA2350](#ca2350-do-not-use-datatablereadxml-with-untrusted-data) | Do not use DataTable.ReadXml() with untrusted data |  |  | `none` |
| [CA2351](#ca2351-do-not-use-datasetreadxml-with-untrusted-data) | Do not use DataSet.ReadXml() with untrusted data |  |  | `none` |
| [CA2352](#ca2352-unsafe-dataset-or-datatable-in-serializable-type-can-be-vulnerable-to-remote-code-execution-attacks) | Unsafe DataSet or DataTable in serializable type can be vulnerable to remote code execution attacks |  |  | `none` |
| [CA2353](#ca2353-unsafe-dataset-or-datatable-in-serializable-type) | Unsafe DataSet or DataTable in serializable type |  |  | `none` |
| [CA2354](#ca2354-unsafe-dataset-or-datatable-in-deserialized-object-graph-can-be-vulnerable-to-remote-code-execution-attacks) | Unsafe DataSet or DataTable in deserialized object graph can be vulnerable to remote code execution attacks |  |  | `none` |
| [CA2355](#ca2355-unsafe-dataset-or-datatable-type-found-in-deserializable-object-graph) | Unsafe DataSet or DataTable type found in deserializable object graph |  |  | `none` |
| [CA2356](#ca2356-unsafe-dataset-or-datatable-type-in-web-deserializable-object-graph) | Unsafe DataSet or DataTable type in web deserializable object graph |  |  | `none` |
| [CA2361](#ca2361-ensure-auto-generated-class-containing-datasetreadxml-is-not-used-with-untrusted-data) | Ensure auto-generated class containing DataSet.ReadXml() is not used with untrusted data |  |  | `none` |
| [CA2362](#ca2362-unsafe-dataset-or-datatable-in-auto-generated-serializable-type-can-be-vulnerable-to-remote-code-execution-attacks) | Unsafe DataSet or DataTable in auto-generated serializable type can be vulnerable to remote code execution attacks |  |  | `none` |
| [CA3001](#ca3001-review-code-for-sql-injection-vulnerabilities) | Review code for SQL injection vulnerabilities |  |  | `none` |
| [CA3002](#ca3002-review-code-for-xss-vulnerabilities) | Review code for XSS vulnerabilities |  |  | `none` |
| [CA3003](#ca3003-review-code-for-file-path-injection-vulnerabilities) | Review code for file path injection vulnerabilities |  |  | `none` |
| [CA3004](#ca3004-review-code-for-information-disclosure-vulnerabilities) | Review code for information disclosure vulnerabilities |  |  | `none` |
| [CA3005](#ca3005-review-code-for-ldap-injection-vulnerabilities) | Review code for LDAP injection vulnerabilities |  |  | `none` |
| [CA3006](#ca3006-review-code-for-process-command-injection-vulnerabilities) | Review code for process command injection vulnerabilities |  |  | `none` |
| [CA3007](#ca3007-review-code-for-open-redirect-vulnerabilities) | Review code for open redirect vulnerabilities |  |  | `none` |
| [CA3008](#ca3008-review-code-for-xpath-injection-vulnerabilities) | Review code for XPath injection vulnerabilities |  |  | `none` |
| [CA3009](#ca3009-review-code-for-xml-injection-vulnerabilities) | Review code for XML injection vulnerabilities |  |  | `none` |
| [CA3010](#ca3010-review-code-for-xaml-injection-vulnerabilities) | Review code for XAML injection vulnerabilities |  |  | `none` |
| [CA3011](#ca3011-review-code-for-dll-injection-vulnerabilities) | Review code for DLL injection vulnerabilities |  |  | `none` |
| [CA3012](#ca3012-review-code-for-regex-injection-vulnerabilities) | Review code for regex injection vulnerabilities |  |  | `none` |
| [CA3061](#ca3061-do-not-add-schema-by-url) | Do Not Add Schema By URL |  |  | `silent` |
| [CA3075](#ca3075-insecure-dtd-processing-in-xml) | Insecure DTD processing in XML |  |  | `silent` |
| [CA3076](#ca3076-insecure-xslt-script-processing) | Insecure XSLT script processing |  |  | `silent` |
| [CA3077](#ca3077-insecure-processing-in-api-design-xmldocument-and-xmltextreader) | Insecure Processing in API Design, XmlDocument and XmlTextReader |  |  | `silent` |
| [CA3147](#ca3147-mark-verb-handlers-with-validate-antiforgery-token) | Mark Verb Handlers With Validate Antiforgery Token |  |  | `silent` |
| [CA5350](#ca5350-do-not-use-weak-cryptographic-algorithms) | Do Not Use Weak Cryptographic Algorithms | ✅ `warning` |  | `silent` |
| [CA5351](#ca5351-do-not-use-broken-cryptographic-algorithms) | Do Not Use Broken Cryptographic Algorithms | ✅ `warning` |  | `silent` |
| [CA5358](#ca5358-review-cipher-mode-usage-with-cryptography-experts) | Review cipher mode usage with cryptography experts | ✅ `warning` |  | `none` |
| [CA5359](#ca5359-do-not-disable-certificate-validation) | Do Not Disable Certificate Validation |  |  | `silent` |
| [CA5360](#ca5360-do-not-call-dangerous-methods-in-deserialization) | Do Not Call Dangerous Methods In Deserialization |  |  | `silent` |
| [CA5361](#ca5361-do-not-disable-schannel-use-of-strong-crypto) | Do Not Disable SChannel Use of Strong Crypto |  |  | `none` |
| [CA5362](#ca5362-potential-reference-cycle-in-deserialized-object-graph) | Potential reference cycle in deserialized object graph |  |  | `none` |
| [CA5363](#ca5363-do-not-disable-request-validation) | Do Not Disable Request Validation |  |  | `silent` |
| [CA5364](#ca5364-do-not-use-deprecated-security-protocols) | Do Not Use Deprecated Security Protocols | ✅ `warning` |  | `silent` |
| [CA5365](#ca5365-do-not-disable-http-header-checking) | Do Not Disable HTTP Header Checking |  |  | `silent` |
| [CA5366](#ca5366-use-xmlreader-for-datasetreadxml) | Use XmlReader for 'DataSet.ReadXml()' |  |  | `silent` |
| [CA5367](#ca5367-do-not-serialize-types-with-pointer-fields) | Do Not Serialize Types With Pointer Fields |  |  | `none` |
| [CA5368](#ca5368-set-viewstateuserkey-for-classes-derived-from-page) | Set ViewStateUserKey For Classes Derived From Page |  |  | `silent` |
| [CA5369](#ca5369-use-xmlreader-for-xmlserializerdeserialize) | Use XmlReader for 'XmlSerializer.Deserialize()' |  |  | `silent` |
| [CA5370](#ca5370-use-xmlreader-for-xmlvalidatingreader-constructor) | Use XmlReader for XmlValidatingReader constructor |  |  | `silent` |
| [CA5371](#ca5371-use-xmlreader-for-xmlschemaread) | Use XmlReader for 'XmlSchema.Read()' |  |  | `silent` |
| [CA5372](#ca5372-use-xmlreader-for-xpathdocument-constructor) | Use XmlReader for XPathDocument constructor |  |  | `silent` |
| [CA5373](#ca5373-do-not-use-obsolete-key-derivation-function) | Do not use obsolete key derivation function |  |  | `silent` |
| [CA5374](#ca5374-do-not-use-xsltransform) | Do Not Use XslTransform |  |  | `silent` |
| [CA5375](#ca5375-do-not-use-account-shared-access-signature) | Do Not Use Account Shared Access Signature |  |  | `none` |
| [CA5376](#ca5376-use-sharedaccessprotocol-httpsonly) | Use SharedAccessProtocol HttpsOnly |  |  | `none` |
| [CA5377](#ca5377-use-container-level-access-policy) | Use Container Level Access Policy |  |  | `none` |
| [CA5378](#ca5378-do-not-disable-servicepointmanagersecurityprotocols) | Do not disable ServicePointManagerSecurityProtocols |  |  | `none` |
| [CA5379](#ca5379-ensure-key-derivation-function-algorithm-is-sufficiently-strong) | Ensure Key Derivation Function algorithm is sufficiently strong | ✅ `warning` |  | `silent` |
| [CA5380](#ca5380-do-not-add-certificates-to-root-store) | Do Not Add Certificates To Root Store |  |  | `none` |
| [CA5381](#ca5381-ensure-certificates-are-not-added-to-root-store) | Ensure Certificates Are Not Added To Root Store |  |  | `none` |
| [CA5382](#ca5382-use-secure-cookies-in-aspnet-core) | Use Secure Cookies In ASP.NET Core |  |  | `none` |
| [CA5383](#ca5383-ensure-use-secure-cookies-in-aspnet-core) | Ensure Use Secure Cookies In ASP.NET Core |  |  | `none` |
| [CA5384](#ca5384-do-not-use-digital-signature-algorithm-dsa) | Do Not Use Digital Signature Algorithm (DSA) |  |  | `silent` |
| [CA5385](#ca5385-use-rivest-shamir-adleman-rsa-algorithm-with-sufficient-key-size) | Use Rivest-Shamir-Adleman (RSA) Algorithm With Sufficient Key Size | ✅ `warning` |  | `silent` |
| [CA5386](#ca5386-avoid-hardcoding-securityprotocoltype-value) | Avoid hardcoding SecurityProtocolType value |  |  | `none` |
| [CA5387](#ca5387-do-not-use-weak-key-derivation-function-with-insufficient-iteration-count) | Do Not Use Weak Key Derivation Function With Insufficient Iteration Count |  |  | `none` |
| [CA5388](#ca5388-ensure-sufficient-iteration-count-when-using-weak-key-derivation-function) | Ensure Sufficient Iteration Count When Using Weak Key Derivation Function |  |  | `none` |
| [CA5389](#ca5389-do-not-add-archive-items-path-to-the-target-file-system-path) | Do Not Add Archive Item's Path To The Target File System Path |  |  | `none` |
| [CA5390](#ca5390-do-not-hard-code-encryption-key) | Do not hard-code encryption key |  |  | `none` |
| [CA5391](#ca5391-use-antiforgery-tokens-in-aspnet-core-mvc-controllers) | Use antiforgery tokens in ASP.NET Core MVC controllers |  |  | `none` |
| [CA5392](#ca5392-use-defaultdllimportsearchpaths-attribute-for-pinvokes) | Use DefaultDllImportSearchPaths attribute for P/Invokes |  |  | `none` |
| [CA5393](#ca5393-do-not-use-unsafe-dllimportsearchpath-value) | Do not use unsafe DllImportSearchPath value |  |  | `none` |
| [CA5394](#ca5394-do-not-use-insecure-randomness) | Do not use insecure randomness |  |  | `none` |
| [CA5395](#ca5395-miss-httpverb-attribute-for-action-methods) | Miss HttpVerb attribute for action methods |  |  | `none` |
| [CA5396](#ca5396-set-httponly-to-true-for-httpcookie) | Set HttpOnly to true for HttpCookie |  |  | `none` |
| [CA5397](#ca5397-do-not-use-deprecated-sslprotocols-values) | Do not use deprecated SslProtocols values | ✅ `warning` |  | `silent` |
| [CA5398](#ca5398-avoid-hardcoded-sslprotocols-values) | Avoid hardcoded SslProtocols values |  |  | `none` |
| [CA5399](#ca5399-httpclients-should-enable-certificate-revocation-list-checks) | HttpClients should enable certificate revocation list checks |  |  | `none` |
| [CA5400](#ca5400-ensure-httpclient-certificate-revocation-list-check-is-not-disabled) | Ensure HttpClient certificate revocation list check is not disabled |  |  | `none` |
| [CA5401](#ca5401-do-not-use-createencryptor-with-non-default-iv) | Do not use CreateEncryptor with non-default IV |  |  | `none` |
| [CA5402](#ca5402-use-createencryptor-with-the-default-iv) | Use CreateEncryptor with the default IV |  |  | `none` |
| [CA5403](#ca5403-do-not-hard-code-certificate) | Do not hard-code certificate |  |  | `none` |
| [CA5404](#ca5404-do-not-disable-token-validation-checks) | Do not disable token validation checks |  |  | `none` |
| [CA5405](#ca5405-do-not-always-skip-token-validation-in-delegates) | Do not always skip token validation in delegates |  |  | `none` |
<!-- index:end -->

## CA1000: Do not declare static members on generic types

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1000)

Callers of a static member on a generic type must spell out the type argument, as in `Cache<Order>.Create()`, even when it could be inferred. Checks public API only by default; set `dotnet_code_quality.CA1000.api_surface = all` to cover internal types.

**Breaks the rule**

```csharp
public class Page<T>(IReadOnlyList<T> items)
{
    public IReadOnlyList<T> Items { get; } = items;

    public static Page<T> Create(IReadOnlyList<T> items) => new(items);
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
    public static Page<T> Create<T>(IReadOnlyList<T> items) => new(items);
}
```

## CA1001: Types that own disposable fields should be disposable

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1001)

A class that creates and stores a disposable in a field owns it, and without `IDisposable` nobody can release it.

**Breaks the rule**

```csharp
public sealed class RetryScheduler
{
    private readonly SemaphoreSlim _gate = new(1);

    public Task WaitAsync() => _gate.WaitAsync();
}
```

**Fixed**

```csharp
public sealed class RetryScheduler : IDisposable
{
    private readonly SemaphoreSlim _gate = new(1);

    public Task WaitAsync() => _gate.WaitAsync();

    public void Dispose() => _gate.Dispose();
}
```

## CA1002: Do not expose generic lists

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1002)

`List<T>` in a public signature cannot be customised by a derived collection, so the library cannot later react to changes. Checks public API only by default, so it mainly matters to libraries; `dotnet_code_quality.CA1002.api_surface = all` widens it.

**Breaks the rule**

```csharp
public class Order
{
    public List<string> Lines { get; } = [];
}
```

**Fixed**

```csharp
using System.Collections.ObjectModel;

public class Order
{
    public Collection<string> Lines { get; } = [];
}
```

## CA1003: Use generic event handler instances

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1003)

A custom delegate with the standard `(object, EventArgs)` shape duplicates `EventHandler<TEventArgs>`. Checks public API only by default (`dotnet_code_quality.CA1003.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class OrderShippedEventArgs : EventArgs;

public delegate void OrderShippedHandler(object? sender, OrderShippedEventArgs e);

public class Warehouse
{
    public event OrderShippedHandler? OrderShipped;

    public void Ship() => OrderShipped?.Invoke(this, new OrderShippedEventArgs());
}
```

**Fixed**

```csharp
public class OrderShippedEventArgs : EventArgs;

public class Warehouse
{
    public event EventHandler<OrderShippedEventArgs>? OrderShipped;

    public void Ship() => OrderShipped?.Invoke(this, new OrderShippedEventArgs());
}
```

## CA1005: Avoid excessive parameters on generic types

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1005)

Reports generic types with more than two type parameters, because it is hard to remember what each one stands for. Checks public API only by default (`dotnet_code_quality.CA1005.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class Lookup<TRegion, TCustomer, TOrder>
    where TRegion : notnull
    where TCustomer : notnull
{
    public Dictionary<(TRegion Region, TCustomer Customer), TOrder> Entries { get; } = [];
}
```

**Fixed**

```csharp
public class Lookup<TKey, TOrder>
    where TKey : notnull
{
    public Dictionary<TKey, TOrder> Entries { get; } = [];
}
```

## CA1008: Enums should have zero value

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1008)

`default` of any enum is zero, so an enum with no zero member has a default value with no name. Checks public API only by default (`dotnet_code_quality.CA1008.api_surface = all` widens it).

**Breaks the rule**

```csharp
public enum OrderStatus
{
    Open = 1,
    Shipped = 2,
}
```

**Fixed**

```csharp
public enum OrderStatus
{
    None = 0,
    Open = 1,
    Shipped = 2,
}
```

## CA1010: Generic interface should also be implemented

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1010)

A collection that implements only the non-generic interface hands callers `object` and does not work with LINQ or generic APIs. Checks public API only by default (`dotnet_code_quality.CA1010.api_surface = all` widens it).

**Breaks the rule**

```csharp
using System.Collections;

public class OrderCollection(string[] orders) : IEnumerable
{
    public IEnumerator GetEnumerator() => orders.GetEnumerator();
}
```

**Fixed**

```csharp
using System.Collections;

public class OrderCollection(string[] orders) : IEnumerable<string>
{
    public IEnumerator<string> GetEnumerator() => orders.AsEnumerable().GetEnumerator();

    IEnumerator IEnumerable.GetEnumerator() => GetEnumerator();
}
```

## CA1012: Abstract types should not have public constructors

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1012)

Only derived types can call a constructor on an abstract type, so `public` promises something callers cannot do. Checks public API only by default (`dotnet_code_quality.CA1012.api_surface = all` widens it).

**Breaks the rule**

```csharp
public abstract class Shipment
{
    public Shipment(string trackingNumber) => TrackingNumber = trackingNumber;

    public string TrackingNumber { get; }
}
```

**Fixed**

```csharp
public abstract class Shipment
{
    protected Shipment(string trackingNumber) => TrackingNumber = trackingNumber;

    public string TrackingNumber { get; }
}
```

## CA1014: Mark assemblies with CLSCompliant

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1014)

Reports an assembly that does not state whether it is usable from every CLS language. It is one report per assembly with no source location, and only matters to libraries consumed from other .NET languages.

**Breaks the rule**

```csharp
namespace Shop;

public class Order
{
    public int Id { get; init; }
}
```

**Fixed**

```csharp
[assembly: CLSCompliant(true)]

namespace Shop;

public class Order
{
    public int Id { get; init; }
}
```

## CA1016: Mark assemblies with assembly version

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1016)

An assembly without a version is 0.0.0.0, so builds cannot be told apart. SDK-style projects generate the attribute, so this only reports when `GenerateAssemblyInfo` or its version attribute is turned off. An SDK-style project generates the attribute, so a build of one never reports this.

**Breaks the rule**

```csharp
namespace Shop;

public class Order
{
    public int Id { get; init; }
}
```

**Fixed**

```csharp
using System.Reflection;

[assembly: AssemblyVersion("1.0.0.0")]

namespace Shop;

public class Order
{
    public int Id { get; init; }
}
```

## CA1017: Mark assemblies with ComVisible

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1017)

Without `ComVisible(false)` on the assembly, its public types are visible to COM clients. It is one report per assembly with no source location, only looks for public types in the global namespace, and only matters to code used through COM.

**Breaks the rule**

```csharp
public class Order
{
    public int Id { get; init; }
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

[assembly: ComVisible(false)]

public class Order
{
    public int Id { get; init; }
}
```

## CA1018: Mark attributes with AttributeUsageAttribute

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1018)

Without `AttributeUsage`, a custom attribute can be put on any kind of declaration, including ones where it does nothing.

**Breaks the rule**

```csharp
public sealed class AuditedAttribute : Attribute;
```

**Fixed**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public sealed class AuditedAttribute : Attribute;
```

## CA1019: Define accessors for attribute arguments

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1019)

A positional attribute argument with no matching public read-only property cannot be read back by code that inspects the attribute.

**Breaks the rule**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public sealed class TableAttribute : Attribute
{
    private readonly string _name;

    public TableAttribute(string name) => _name = name;

    public override string ToString() => _name;
}
```

**Fixed**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public sealed class TableAttribute : Attribute
{
    public TableAttribute(string name) => Name = name;

    public string Name { get; }

    public override string ToString() => Name;
}
```

## CA1021: Avoid out parameters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1021)

An `out` parameter forces callers to declare a variable and cannot be used in an async method; a return type carries several values more plainly. `Try...` methods are exempt, and only public API is checked by default (`dotnet_code_quality.CA1021.api_surface = all` widens it).

**Breaks the rule**

```csharp
public static class AddressParser
{
    public static void Split(string address, out string street, out string city)
    {
        string[] parts = address.Split(',');
        street = parts[0];
        city = parts[1];
    }
}
```

**Fixed**

```csharp
public static class AddressParser
{
    public static (string Street, string City) Split(string address)
    {
        string[] parts = address.Split(',');
        return (parts[0], parts[1]);
    }
}
```

## CA1024: Use properties where appropriate

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1024)

A parameterless `Get...` method that only returns a value reads better as a property. Checks public API only by default (`dotnet_code_quality.CA1024.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class Invoice(decimal net, decimal tax)
{
    public decimal GetTotal() => net + tax;
}
```

**Fixed**

```csharp
public class Invoice(decimal net, decimal tax)
{
    public decimal Total => net + tax;
}
```

## CA1027: Mark enums with FlagsAttribute

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1027)

Reports an enum whose values are powers of two but which lacks `[Flags]`, so combined values print as numbers. It guesses from the values, and checks public API only by default (`dotnet_code_quality.CA1027.api_surface = all` widens it).

**Breaks the rule**

```csharp
public enum DeliveryOptions
{
    None = 0,
    Express = 1,
    Signed = 2,
    Insured = 4,
}
```

**Fixed**

```csharp
[Flags]
public enum DeliveryOptions
{
    None = 0,
    Express = 1,
    Signed = 2,
    Insured = 4,
}
```

## CA1028: Enum Storage should be Int32

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1028)

A smaller or larger enum type than `int` is rarely needed. It also reports deliberate choices such as `byte` for a wire format, and checks public API only by default (`dotnet_code_quality.CA1028.api_surface = all` widens it).

**Breaks the rule**

```csharp
public enum Priority : byte
{
    Normal,
    Urgent,
}
```

**Fixed**

```csharp
public enum Priority
{
    Normal,
    Urgent,
}
```

## CA1030: Use events where appropriate

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1030)

Reports methods named `Raise...`, `Fire...`, `AddOn...` or `RemoveOn...`, which suggest an event written by hand. It goes by name alone, and checks public API only by default (`dotnet_code_quality.CA1030.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class StockLevel
{
    private readonly List<Action> _handlers = [];

    public void AddOnDepleted(Action handler) => _handlers.Add(handler);

    public void Deplete() => _handlers.ForEach(handler => handler());
}
```

**Fixed**

```csharp
public class StockLevel
{
    public event EventHandler? Depleted;

    public void Deplete() => Depleted?.Invoke(this, EventArgs.Empty);
}
```

## CA1031: Do not catch general exception types

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1031)

Catching `Exception` also swallows failures the code was never written to handle. Top-level handlers that must catch everything need a suppression; rethrowing satisfies the rule.

**Breaks the rule**

```csharp
try
{
    File.Delete("orders.tmp");
}
catch (Exception e)
{
    Console.WriteLine(e.Message);
}
```

**Fixed**

```csharp
try
{
    File.Delete("orders.tmp");
}
catch (IOException e)
{
    Console.WriteLine(e.Message);
}
```

## CA1032: Implement standard exception constructors

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1032)

Reports exceptions missing the parameterless, message, or message-and-inner constructors that callers expect. It is noisy for exceptions that deliberately require structured data.

**Breaks the rule**

```csharp
public class PaymentDeclinedException : Exception
{
    public PaymentDeclinedException(string message)
        : base(message)
    {
    }
}
```

**Fixed**

```csharp
public class PaymentDeclinedException : Exception
{
    public PaymentDeclinedException()
    {
    }

    public PaymentDeclinedException(string message)
        : base(message)
    {
    }

    public PaymentDeclinedException(string message, Exception innerException)
        : base(message, innerException)
    {
    }
}
```

## CA1033: Interface methods should be callable by child types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1033)

A derived class cannot call a base class's explicit interface implementation through `base`, so it cannot extend the behaviour. Only unsealed, externally visible types are reported.

**Breaks the rule**

```csharp
public interface IRefreshable
{
    void Refresh();
}

public class Dashboard : IRefreshable
{
    public DateTime RefreshedAt { get; private set; }

    void IRefreshable.Refresh() => RefreshedAt = DateTime.UtcNow;
}
```

**Fixed**

```csharp
public interface IRefreshable
{
    void Refresh();
}

public class Dashboard : IRefreshable
{
    public DateTime RefreshedAt { get; private set; }

    public void Refresh() => RefreshedAt = DateTime.UtcNow;
}
```

## CA1034: Nested types should not be visible

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1034)

A public type nested in another is harder for callers to find and refer to. It reports only externally visible nested types.

**Breaks the rule**

```csharp
public class Order
{
    public class Line
    {
        public int Quantity { get; init; }
    }
}
```

**Fixed**

```csharp
public class Order;

public class OrderLine
{
    public int Quantity { get; init; }
}
```

## CA1036: Override methods on comparable types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1036)

A type that implements `IComparable` but lacks the comparison operators or `Equals` compares differently depending on how it is written. Checks public API only by default (`dotnet_code_quality.CA1036.api_surface = all` widens it).

**Breaks the rule**

```csharp
public readonly record struct Weight(int Grams) : IComparable<Weight>
{
    public int CompareTo(Weight other) => Grams.CompareTo(other.Grams);
}
```

**Fixed**

```csharp
public readonly record struct Weight(int Grams) : IComparable<Weight>
{
    public int CompareTo(Weight other) => Grams.CompareTo(other.Grams);

    public static bool operator <(Weight left, Weight right) => left.CompareTo(right) < 0;

    public static bool operator >(Weight left, Weight right) => left.CompareTo(right) > 0;

    public static bool operator <=(Weight left, Weight right) => left.CompareTo(right) <= 0;

    public static bool operator >=(Weight left, Weight right) => left.CompareTo(right) >= 0;
}
```

## CA1040: Avoid empty interfaces

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1040)

An interface with no members gives callers nothing to call; as a marker, an attribute does the job. It reports deliberate marker interfaces too, and checks public API only by default (`dotnet_code_quality.CA1040.api_surface = all` widens it).

**Breaks the rule**

```csharp
public interface IAuditable
{
}

public class Order : IAuditable;
```

**Fixed**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public sealed class AuditableAttribute : Attribute;

[Auditable]
public class Order;
```

## CA1041: Provide ObsoleteAttribute message

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1041)

`[Obsolete]` without a message warns callers but does not say what to use instead. Checks public API only by default (`dotnet_code_quality.CA1041.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class OrderClient
{
    [Obsolete]
    public void Send() => SendAsync().Wait();

    public Task SendAsync() => Task.CompletedTask;
}
```

**Fixed**

```csharp
public class OrderClient
{
    [Obsolete("Use SendAsync instead.")]
    public void Send() => SendAsync().Wait();

    public Task SendAsync() => Task.CompletedTask;
}
```

## CA1043: Use Integral Or String Argument For Indexers

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1043)

Callers expect an indexer to take an integer or string; other key types usually belong in a named method. Checks public API only by default (`dotnet_code_quality.CA1043.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class Rota
{
    private readonly Dictionary<DateTime, string> _shifts = [];

    public string this[DateTime day] => _shifts[day];
}
```

**Fixed**

```csharp
public class Rota
{
    private readonly Dictionary<DateTime, string> _shifts = [];

    public string FindShift(DateTime day) => _shifts[day];
}
```

## CA1044: Properties should not be write only

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1044)

A property callers can set but not read hides the object's state; a method states the intent. Checks public API only by default (`dotnet_code_quality.CA1044.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class MailClient
{
    private string _password = "";

    public string Password
    {
        set => _password = value;
    }

    public bool IsConfigured => _password.Length > 0;
}
```

**Fixed**

```csharp
public class MailClient
{
    private string _password = "";

    public void SetPassword(string password) => _password = password;

    public bool IsConfigured => _password.Length > 0;
}
```

## CA1045: Do not pass types by reference

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1045)

A `ref` parameter changes the caller's variable, which returning a new value does more plainly. Checks public API only by default (`dotnet_code_quality.CA1045.api_surface = all` widens it).

**Breaks the rule**

```csharp
public static class Discounts
{
    public static void Apply(ref decimal price) => price *= 0.9m;
}
```

**Fixed**

```csharp
public static class Discounts
{
    public static decimal Apply(decimal price) => price * 0.9m;
}
```

## CA1046: Do not overload equality operator on reference types

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1046)

Readers expect `==` on a class to compare references, so overloading it surprises them. It reports only classes that do not override `Equals` or implement `IEquatable<T>` or `IComparable`, so most classes that define `==` are exempt.

**Breaks the rule**

```csharp
public sealed class Customer(int id)
{
    public int Id { get; } = id;

    public static bool operator ==(Customer? left, Customer? right) => left?.Id == right?.Id;

    public static bool operator !=(Customer? left, Customer? right) => !(left == right);
}
```

**Fixed**

```csharp
public sealed class Customer(int id)
{
    public int Id { get; } = id;
}
```

## CA1047: Do not declare protected member in sealed type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1047)

Nothing can inherit from a sealed class, so `protected` on a new member there means the same as `private`. The compiler reports the same code as CS0628. A real build of this example reported the compiler's own CS0628 and not this rule.

**Breaks the rule**

```csharp
public sealed class Invoice(decimal net)
{
    public decimal Total => AddTax(net);

    protected static decimal AddTax(decimal amount) => amount * 1.2m;
}
```

**Fixed**

```csharp
public sealed class Invoice(decimal net)
{
    public decimal Total => AddTax(net);

    private static decimal AddTax(decimal amount) => amount * 1.2m;
}
```

## CA1050: Declare types in namespaces

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1050)

A type outside any namespace can collide with same-named types from other assemblies and cannot be brought in with a `using`. Only public types are reported.

**Breaks the rule**

```csharp
public class Order
{
    public int Id { get; init; }
}
```

**Fixed**

```csharp
namespace Shop;

public class Order
{
    public int Id { get; init; }
}
```

## CA1051: Do not declare visible instance fields

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1051)

A public field cannot later gain validation or a computed value without breaking callers. Checks public API only by default (`dotnet_code_quality.CA1051.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class Order
{
    public decimal Total;
}
```

**Fixed**

```csharp
public class Order
{
    public decimal Total { get; set; }
}
```

## CA1052: Static holder types should be Static or NotInheritable

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1052)

A class with only static members can still be instantiated or inherited, which serves no purpose. Checks public API only by default (`dotnet_code_quality.CA1052.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class TaxRates
{
    public static decimal Standard => 0.2m;
}
```

**Fixed**

```csharp
public static class TaxRates
{
    public static decimal Standard => 0.2m;
}
```

## CA1054: URI-like parameters should not be strings

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1054)

A string URL can be malformed and its errors surface late; `Uri` is parsed once at the edge. It goes by parameter names containing "uri", "url" or "urn", and checks public API only by default (`dotnet_code_quality.CA1054.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class InvoiceClient(HttpClient http)
{
    public Task<string> DownloadAsync(string invoiceUrl) => http.GetStringAsync(invoiceUrl);
}
```

**Fixed**

```csharp
public class InvoiceClient(HttpClient http)
{
    public Task<string> DownloadAsync(Uri invoiceUrl) => http.GetStringAsync(invoiceUrl);
}
```

## CA1055: URI-like return values should not be strings

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1055)

Returning a URL as a string makes every caller parse and validate it again. It goes by method names containing "uri", "url" or "urn", and checks public API only by default (`dotnet_code_quality.CA1055.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class TrackingLinks
{
    public string BuildTrackingUrl(int orderId) => $"https://example.com/track/{orderId}";
}
```

**Fixed**

```csharp
public class TrackingLinks
{
    public Uri BuildTrackingUrl(int orderId) => new($"https://example.com/track/{orderId}");
}
```

## CA1056: URI-like properties should not be strings

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1056)

A string URL property can hold a value that is not a valid URL. It goes by property names containing "uri", "url" or "urn", and checks public API only by default (`dotnet_code_quality.CA1056.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class WebhookOptions
{
    public string CallbackUrl { get; set; } = "https://example.com/hook";
}
```

**Fixed**

```csharp
public class WebhookOptions
{
    public Uri CallbackUrl { get; set; } = new("https://example.com/hook");
}
```

## CA1058: Types should not extend certain base types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1058)

Some base types are obsolete to derive from: `ApplicationException`, `XmlDocument`, and the non-generic `CollectionBase`, `DictionaryBase`, `Queue`, `Stack`, `SortedList` and `ReadOnlyCollectionBase`. Checks public API only by default (`dotnet_code_quality.CA1058.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class PaymentDeclinedException : ApplicationException
{
    public PaymentDeclinedException(string message)
        : base(message)
    {
    }
}
```

**Fixed**

```csharp
public class PaymentDeclinedException : Exception
{
    public PaymentDeclinedException(string message)
        : base(message)
    {
    }
}
```

## CA1060: Move pinvokes to native methods class

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1060)

Keeping P/Invoke declarations in a class named `NativeMethods`, `SafeNativeMethods` or `UnsafeNativeMethods` makes unmanaged calls easy to find. It is a naming convention only.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

internal static class Clock
{
    [DllImport("kernel32.dll")]
    internal static extern uint GetTickCount();
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

internal static class NativeMethods
{
    [DllImport("kernel32.dll")]
    internal static extern uint GetTickCount();
}
```

## CA1061: Do not hide base class methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1061)

A derived method with the same name and a looser parameter type takes over calls meant for the base method. It reports only when the parameter names also match.

**Breaks the rule**

```csharp
public class OrderQueue
{
    public void Add(string orderId) => Console.WriteLine($"Queued {orderId}");
}

public class RushOrderQueue : OrderQueue
{
    public void Add(object orderId) => Console.WriteLine($"Rushed {orderId}");
}
```

**Fixed**

```csharp
public class OrderQueue
{
    public void Add(string orderId) => Console.WriteLine($"Queued {orderId}");
}

public class RushOrderQueue : OrderQueue
{
    public void AddRush(object orderId) => Console.WriteLine($"Rushed {orderId}");
}
```

## CA1062: Validate arguments of public methods

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1062)

A public method that dereferences an argument unchecked throws `NullReferenceException` instead of naming the bad argument. It reports non-nullable parameters too, so it is noisy in code that relies on nullable reference types; it covers public API only unless `dotnet_code_quality.CA1062.api_surface = all` is set.

**Breaks the rule**

```csharp
public static class OrderLabels
{
    public static string Format(string customer) => customer.Trim();
}
```

**Fixed**

```csharp
public static class OrderLabels
{
    public static string Format(string customer)
    {
        ArgumentNullException.ThrowIfNull(customer);
        return customer.Trim();
    }
}
```

## CA1063: Implement IDisposable Correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1063)

An unsealed disposable type needs a `Dispose(bool)` that derived types can override to release their own resources. Sealing the class also satisfies the rule, and only public API is checked by default (`dotnet_code_quality.CA1063.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class ReportWriter : IDisposable
{
    private readonly StreamWriter _output = new("report.txt");

    public void Dispose()
    {
        _output.Dispose();
        GC.SuppressFinalize(this);
    }
}
```

**Fixed**

```csharp
public class ReportWriter : IDisposable
{
    private readonly StreamWriter _output = new("report.txt");

    public void Dispose()
    {
        Dispose(true);
        GC.SuppressFinalize(this);
    }

    protected virtual void Dispose(bool disposing)
    {
        if (disposing)
        {
            _output.Dispose();
        }
    }
}
```

## CA1064: Exceptions should be public

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1064)

Code outside the assembly can only catch a non-public exception by its base type. It reports only types deriving directly from `Exception`, `SystemException` or `ApplicationException`.

**Breaks the rule**

```csharp
internal class PaymentDeclinedException(string message) : Exception(message);
```

**Fixed**

```csharp
public class PaymentDeclinedException(string message) : Exception(message);
```

## CA1065: Do not raise exceptions in unexpected locations

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1065)

Callers do not expect property getters, `Equals`, `GetHashCode`, `ToString`, static constructors or `Dispose` to throw. Getters may throw `InvalidOperationException`, `NotSupportedException` and types derived from them.

**Breaks the rule**

```csharp
public class Invoice
{
    private readonly List<decimal> _lines = [];

    public decimal Total => _lines.Count > 0 ? _lines.Sum() : throw new Exception("No lines.");
}
```

**Fixed**

```csharp
public class Invoice
{
    private readonly List<decimal> _lines = [];

    public decimal Total =>
        _lines.Count > 0 ? _lines.Sum() : throw new InvalidOperationException("No lines.");
}
```

## CA1066: Implement IEquatable when overriding Object.Equals

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1066)

Without `IEquatable<T>`, comparing two structs goes through `Equals(object)` and boxes the argument. Only structs are reported.

**Breaks the rule**

```csharp
public readonly struct Weight(int grams)
{
    public int Grams { get; } = grams;

    public override bool Equals(object? obj) => obj is Weight other && Grams == other.Grams;

    public override int GetHashCode() => Grams;
}
```

**Fixed**

```csharp
public readonly struct Weight(int grams) : IEquatable<Weight>
{
    public int Grams { get; } = grams;

    public bool Equals(Weight other) => Grams == other.Grams;

    public override bool Equals(object? obj) => obj is Weight other && Equals(other);

    public override int GetHashCode() => Grams;
}
```

## CA1067: Override Object.Equals(object) when implementing IEquatable\<T\>

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1067)

A type with `IEquatable<T>` but no `Equals(object)` override gives different answers depending on whether the caller uses the typed or untyped comparison.

**Breaks the rule**

```csharp
public sealed class Customer(int id) : IEquatable<Customer>
{
    public int Id { get; } = id;

    public bool Equals(Customer? other) => other?.Id == Id;
}
```

**Fixed**

```csharp
public sealed class Customer(int id) : IEquatable<Customer>
{
    public int Id { get; } = id;

    public bool Equals(Customer? other) => other?.Id == Id;

    public override bool Equals(object? obj) => Equals(obj as Customer);

    public override int GetHashCode() => Id;
}
```

## CA1068: CancellationToken parameters must come last

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1068)

By .NET convention the cancellation token is the last parameter, so callers know where to pass it.

**Breaks the rule**

```csharp
public class OrderStore
{
    public Task SaveAsync(CancellationToken cancellationToken, string order) =>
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

## CA1069: Enums values should not be duplicated

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1069)

Two enum members with the same explicit value are usually a copy-paste slip and cannot be told apart at run time. Assigning one member to another, as in `Closed = Cancelled`, states a deliberate alias and is not reported.

**Breaks the rule**

```csharp
public enum OrderStatus
{
    Open = 0,
    Shipped = 1,
    Cancelled = 1,
}
```

**Fixed**

```csharp
public enum OrderStatus
{
    Open = 0,
    Shipped = 1,
    Cancelled = 2,
}
```

## CA1070: Do not declare event fields as virtual

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1070)

Overriding a virtual field-like event gives the derived class its own backing field, so subscribers and the base class's raise can use different ones. Checks public API only by default (`dotnet_code_quality.CA1070.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class Warehouse
{
    public virtual event EventHandler? OrderShipped;

    public void Ship() => OrderShipped?.Invoke(this, EventArgs.Empty);
}
```

**Fixed**

```csharp
public class Warehouse
{
    public event EventHandler? OrderShipped;

    public void Ship() => OrderShipped?.Invoke(this, EventArgs.Empty);
}
```

## CA1200: Avoid using cref tags with a prefix

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1200)

A prefix such as `T:` in a `cref` stops the compiler checking the reference and stops renames updating it.

**Breaks the rule**

```csharp
public class Order;

/// <summary>Prints an <see cref="T:Order"/>.</summary>
public class OrderPrinter;
```

**Fixed**

```csharp
public class Order;

/// <summary>Prints an <see cref="Order"/>.</summary>
public class OrderPrinter;
```

## CA1303: Do not pass literals as localized parameters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1303)

Reports string literals passed where user-facing text is expected, such as `Console.WriteLine`, so they can move to resource files. It is noise in an application that is never translated.

**Breaks the rule**

```csharp
Console.WriteLine("Your order has shipped.");
```

**Fixed**

```csharp
using System.Resources;

var messages = new ResourceManager("Shop.Messages", typeof(Program).Assembly);
Console.WriteLine(messages.GetString("OrderShipped"));
```

## CA1304: Specify CultureInfo

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1304)

Without a `CultureInfo`, the call uses the current machine's or user's culture, so results vary between environments.

**Breaks the rule**

```csharp
using System.Resources;

var messages = new ResourceManager("Shop.Messages", typeof(Program).Assembly);
Console.WriteLine(messages.GetString("OrderShipped"));
```

**Fixed**

```csharp
using System.Globalization;
using System.Resources;

var messages = new ResourceManager("Shop.Messages", typeof(Program).Assembly);
Console.WriteLine(messages.GetString("OrderShipped", CultureInfo.CurrentUICulture));
```

## CA1305: Specify IFormatProvider

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1305)

Numbers and dates format and parse differently per culture, so text written on one machine may not read back on another.

**Breaks the rule**

```csharp
decimal price = 1234.5m;
File.WriteAllText("price.txt", price.ToString("N2"));
```

**Fixed**

```csharp
using System.Globalization;

decimal price = 1234.5m;
File.WriteAllText("price.txt", price.ToString("N2", CultureInfo.InvariantCulture));
```

## CA1307: Specify StringComparison for clarity

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1307)

Asks for an explicit `StringComparison` even where the default is already ordinal, purely to show intent. CA1310 covers only the calls whose result depends on culture, so it is the narrower choice.

**Breaks the rule**

```csharp
string subject = "Order shipped";
Console.WriteLine(subject.Contains("order"));
```

**Fixed**

```csharp
string subject = "Order shipped";
Console.WriteLine(subject.Contains("order", StringComparison.Ordinal));
```

## CA1308: Normalize strings to uppercase

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1308)

A few characters do not survive a round trip through lowercase, so uppercase is the safer form for comparing. It also reports lowercasing done for display or for formats that require it, such as URL slugs.

**Breaks the rule**

```csharp
string email = "Ada@Example.com";
string key = email.ToLowerInvariant();
Console.WriteLine(key);
```

**Fixed**

```csharp
string email = "Ada@Example.com";
string key = email.ToUpperInvariant();
Console.WriteLine(key);
```

## CA1309: Use ordinal string comparison

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1309)

Identifiers, paths and keys need an exact comparison; the invariant culture still applies linguistic rules and is slower.

**Breaks the rule**

```csharp
string sku = "AB-1";
Console.WriteLine(string.Equals(sku, "ab-1", StringComparison.InvariantCultureIgnoreCase));
```

**Fixed**

```csharp
string sku = "AB-1";
Console.WriteLine(string.Equals(sku, "ab-1", StringComparison.OrdinalIgnoreCase));
```

## CA1310: Specify StringComparison for correctness

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1310)

`StartsWith`, `EndsWith`, `IndexOf` and `Compare` on strings use the current culture by default, so the same input can match on one machine and not another.

**Breaks the rule**

```csharp
string sku = "AB-1";
Console.WriteLine(sku.StartsWith("AB"));
```

**Fixed**

```csharp
string sku = "AB-1";
Console.WriteLine(sku.StartsWith("AB", StringComparison.Ordinal));
```

## CA1311: Specify a culture or use an invariant version

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1311)

`ToUpper()` and `ToLower()` follow the current culture; under Turkish, "i" does not become "I".

**Breaks the rule**

```csharp
string country = "ie";
Console.WriteLine(country.ToUpper());
```

**Fixed**

```csharp
string country = "ie";
Console.WriteLine(country.ToUpperInvariant());
```

## CA1401: P/Invokes should not be visible

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1401)

A public P/Invoke lets any caller reach unmanaged code without the checks a wrapper would do.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public static class NativeMethods
{
    [DllImport("kernel32.dll")]
    public static extern uint GetTickCount();
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public static class NativeMethods
{
    [DllImport("kernel32.dll")]
    internal static extern uint GetTickCount();
}
```

## CA1416: Validate platform compatibility

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1416)

Calling an API that exists only on some platforms throws `PlatformNotSupportedException` on the others. A guard or a `[SupportedOSPlatform]` attribute on the caller satisfies the rule.

**Breaks the rule**

```csharp
Console.Beep(440, 200);
```

**Fixed**

```csharp
if (OperatingSystem.IsWindows())
{
    Console.Beep(440, 200);
}
```

## CA1417: Do not use 'OutAttribute' on string parameters for P/Invokes

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1417)

Native code writing into a by-value string changes an immutable and possibly interned object, which can destabilise the runtime.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

internal static class NativeMethods
{
    [DllImport("printer")]
    internal static extern void ReadStatus([Out] string status, int length);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

internal static class NativeMethods
{
    [DllImport("printer")]
    internal static extern void ReadStatus([Out] char[] status, int length);
}
```

## CA1418: Use valid platform string

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1418)

A misspelt platform name in a platform attribute is accepted by the compiler, but the platform check then has nothing real to match.

**Breaks the rule**

```csharp
using System.Runtime.Versioning;

public static class Chime
{
    [SupportedOSPlatform("win")]
    public static void Play() => Console.WriteLine("ding");
}
```

**Fixed**

```csharp
using System.Runtime.Versioning;

public static class Chime
{
    [SupportedOSPlatform("windows")]
    public static void Play() => Console.WriteLine("ding");
}
```

## CA1419: Provide a parameterless constructor that is as visible as the containing type for concrete types derived from 'System.Runtime.InteropServices.SafeHandle'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1419)

Source-generated interop creates the `SafeHandle` itself, so it needs a parameterless constructor as visible as the type.

**Breaks the rule**

```csharp
using Microsoft.Win32.SafeHandles;

public class PrinterHandle : SafeHandleZeroOrMinusOneIsInvalid
{
    private PrinterHandle()
        : base(ownsHandle: true)
    {
    }

    protected override bool ReleaseHandle() => true;
}
```

**Fixed**

```csharp
using Microsoft.Win32.SafeHandles;

public class PrinterHandle : SafeHandleZeroOrMinusOneIsInvalid
{
    public PrinterHandle()
        : base(ownsHandle: true)
    {
    }

    protected override bool ReleaseHandle() => true;
}
```

## CA1420: Property, type, or attribute requires runtime marshalling

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1420)

With `DisableRuntimeMarshalling` on the assembly, features such as `SetLastError`, `ref` parameters and managed types in a P/Invoke fail at run time. Only relevant to assemblies that apply that attribute.

**Breaks the rule**

```csharp
using System.Runtime.CompilerServices;
using System.Runtime.InteropServices;

[assembly: DisableRuntimeMarshalling]

internal static class NativeMethods
{
    [DllImport("kernel32.dll", SetLastError = true)]
    internal static extern int CloseHandle(nint handle);
}
```

**Fixed**

```csharp
using System.Runtime.CompilerServices;
using System.Runtime.InteropServices;

[assembly: DisableRuntimeMarshalling]

internal static class NativeMethods
{
    [DllImport("kernel32.dll")]
    internal static extern int CloseHandle(nint handle);
}
```

## CA1421: This method uses runtime marshalling even when the 'DisableRuntimeMarshallingAttribute' is applied

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1421)

`Marshal.SizeOf` and similar methods still use the marshalled layout when the assembly has `DisableRuntimeMarshalling`, so the result can differ from the real one. The fix needs `AllowUnsafeBlocks`.

**Breaks the rule**

```csharp
using System.Runtime.CompilerServices;
using System.Runtime.InteropServices;

[assembly: DisableRuntimeMarshalling]

public struct Point
{
    public int X;
    public int Y;

    public static int ByteCount() => Marshal.SizeOf<Point>();
}
```

**Fixed**

```csharp
using System.Runtime.CompilerServices;

[assembly: DisableRuntimeMarshalling]

public struct Point
{
    public int X;
    public int Y;

    public static unsafe int ByteCount() => sizeof(Point);
}
```

## CA1422: Validate platform compatibility

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1422)

The API still works but the platform has marked it obsolete from a given version, so it may stop working later. It is the obsolete-API counterpart of CA1416.

**Breaks the rule**

```csharp
using System.Runtime.Versioning;

Printer.PrintDirect("A1");

internal static class Printer
{
    [ObsoletedOSPlatform("windows10.0", "Use PrintQueued.")]
    public static void PrintDirect(string orderId) => Console.WriteLine(orderId);

    public static void PrintQueued(string orderId) => Console.WriteLine(orderId);
}
```

**Fixed**

```csharp
using System.Runtime.Versioning;

Printer.PrintQueued("A1");

internal static class Printer
{
    [ObsoletedOSPlatform("windows10.0", "Use PrintQueued.")]
    public static void PrintDirect(string orderId) => Console.WriteLine(orderId);

    public static void PrintQueued(string orderId) => Console.WriteLine(orderId);
}
```

## CA1501: Avoid excessive inheritance

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1501)

Behaviour spread over a deep inheritance chain is hard to follow. The default limit is five levels within the project; `CodeMetricsConfig.txt` changes it, here to two.

With this `CodeMetricsConfig.txt`:

```text
CA1501: 2
```

**Breaks the rule**

```csharp
public class Document;

public class Invoice : Document;

public class CreditNote : Invoice;

public class PartialCreditNote : CreditNote;
```

**Fixed**

```csharp
public class Document;

public class Invoice : Document;

public class CreditNote : Document;

public class PartialCreditNote : CreditNote;
```

## CA1502: Avoid excessive complexity

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1502)

Many branches in one method make it hard to understand and test. The default limit is 25; `CodeMetricsConfig.txt` changes it, here to three.

With this `CodeMetricsConfig.txt`:

```text
CA1502(Method): 3
```

**Breaks the rule**

```csharp
public static class Shipping
{
    public static decimal Cost(string country, bool express)
    {
        if (country == "GB")
        {
            return express ? 8 : 4;
        }

        return country == "IE" ? 6 : 12;
    }
}
```

**Fixed**

```csharp
public static class Shipping
{
    private static readonly Dictionary<string, decimal> Rates = new() { ["GB"] = 4, ["IE"] = 6 };

    public static decimal Cost(string country, bool express)
    {
        decimal rate = Rates.GetValueOrDefault(country, 12);
        return express ? rate + 4 : rate;
    }
}
```

## CA1505: Avoid unmaintainable code

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1505)

Combines length, complexity and operator count into an index from 0 to 100, where low is worse. The default limit is 10; `CodeMetricsConfig.txt` changes it, here to 75.

With this `CodeMetricsConfig.txt`:

```text
CA1505(Method): 75
```

**Breaks the rule**

```csharp
public static class InvoiceMath
{
    public static decimal Total(decimal net, decimal discount, decimal taxRate)
    {
        decimal reduced = net - (net * discount);
        decimal tax = reduced * taxRate;
        decimal total = reduced + tax;
        return Math.Round(total, 2);
    }
}
```

**Fixed**

```csharp
public static class InvoiceMath
{
    public static decimal Total(decimal net, decimal discount, decimal taxRate) =>
        Math.Round(AddTax(Reduce(net, discount), taxRate), 2);

    private static decimal Reduce(decimal net, decimal discount) => net - (net * discount);

    private static decimal AddTax(decimal amount, decimal taxRate) => amount + (amount * taxRate);
}
```

## CA1506: Avoid excessive class coupling

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1506)

A type or method that uses many other types breaks when any of them changes. The default limits are 95 for a type and 40 for other symbols; `CodeMetricsConfig.txt` changes them, here to three per method.

With this `CodeMetricsConfig.txt`:

```text
CA1506(Method): 3
```

**Breaks the rule**

```csharp
using System.Net.Mail;
using System.Text.Json;

public static class Receipts
{
    public static void Send(object order)
    {
        string json = JsonSerializer.Serialize(order);
        File.WriteAllText("receipt.json", json);
        using var client = new SmtpClient("mail.example.com");
        client.Send(new MailMessage("shop@example.com", "ada@example.com", "Receipt", json));
    }
}
```

**Fixed**

```csharp
using System.Text.Json;

public interface IReceiptChannel
{
    void Send(string receipt);
}

public static class Receipts
{
    public static void Send(object order, IReceiptChannel channel) =>
        channel.Send(JsonSerializer.Serialize(order));
}
```

## CA1507: Use nameof to express symbol names

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1507)

A string holding a parameter or property name goes stale when the symbol is renamed; `nameof` follows the rename.

**Breaks the rule**

```csharp
public static class OrderLabels
{
    public static string Format(string customer) =>
        customer.Length > 0 ? customer : throw new ArgumentException("Empty.", "customer");
}
```

**Fixed**

```csharp
public static class OrderLabels
{
    public static string Format(string customer) =>
        customer.Length > 0 ? customer : throw new ArgumentException("Empty.", nameof(customer));
}
```

## CA1508: Avoid dead conditional code

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1508)

A condition that is always true or always false is dead code, and often a sign the wrong variable was tested.

**Breaks the rule**

```csharp
string? customer = Console.ReadLine();
if (customer == null)
{
    return;
}

Console.WriteLine(customer != null ? customer : "unknown");
```

**Fixed**

```csharp
string? customer = Console.ReadLine();
if (customer == null)
{
    return;
}

Console.WriteLine(customer);
```

## CA1509: Invalid entry in code metrics rule specification file

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1509)

A bad line in `CodeMetricsConfig.txt` means the limit it was meant to set for CA1501, CA1502, CA1505 or CA1506 is not applied. It does nothing in a project without that file.

**Note:** The violation is in `CodeMetricsConfig.txt`, not in C# code, so both versions of that file are shown as comments; run separately, the analyzer reported the first and not the second.

Both blocks are `CodeMetricsConfig.txt`.

**Breaks the rule**

```text
CA1502: twenty
```

**Fixed**

```text
CA1502: 20
```

## CA1510: Use ArgumentNullException throw helper

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1510)

`ArgumentNullException.ThrowIfNull` says the same in one line and fills in the parameter name. Needs .NET 6 or later.

**Breaks the rule**

```csharp
static void Print(string customer)
{
    if (customer == null)
    {
        throw new ArgumentNullException(nameof(customer));
    }

    Console.WriteLine(customer);
}

Print("Ada");
```

**Fixed**

```csharp
static void Print(string customer)
{
    ArgumentNullException.ThrowIfNull(customer);

    Console.WriteLine(customer);
}

Print("Ada");
```

## CA1511: Use ArgumentException throw helper

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1511)

`ArgumentException.ThrowIfNullOrEmpty` replaces the check and throw with one line. Checks that supply their own message are left alone, and it needs .NET 7 or later.

**Breaks the rule**

```csharp
static void Print(string customer)
{
    if (string.IsNullOrEmpty(customer))
    {
        throw new ArgumentException(null, nameof(customer));
    }

    Console.WriteLine(customer);
}

Print("Ada");
```

**Fixed**

```csharp
static void Print(string customer)
{
    ArgumentException.ThrowIfNullOrEmpty(customer);

    Console.WriteLine(customer);
}

Print("Ada");
```

## CA1512: Use ArgumentOutOfRangeException throw helper

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1512)

The `ArgumentOutOfRangeException` helpers replace the check and throw with one line and include the bad value in the message. Needs .NET 8 or later.

**Breaks the rule**

```csharp
static void Reserve(int quantity)
{
    if (quantity < 0)
    {
        throw new ArgumentOutOfRangeException(nameof(quantity));
    }

    Console.WriteLine($"Reserved {quantity}");
}

Reserve(3);
```

**Fixed**

```csharp
static void Reserve(int quantity)
{
    ArgumentOutOfRangeException.ThrowIfNegative(quantity);

    Console.WriteLine($"Reserved {quantity}");
}

Reserve(3);
```

## CA1513: Use ObjectDisposedException throw helper

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1513)

`ObjectDisposedException.ThrowIf` replaces the check and throw with one line and fills in the type name. Needs .NET 7 or later.

**Breaks the rule**

```csharp
public sealed class Connection : IDisposable
{
    private bool _disposed;

    public void Send(string message)
    {
        if (_disposed)
        {
            throw new ObjectDisposedException(GetType().FullName);
        }

        Console.WriteLine(message);
    }

    public void Dispose() => _disposed = true;
}
```

**Fixed**

```csharp
public sealed class Connection : IDisposable
{
    private bool _disposed;

    public void Send(string message)
    {
        ObjectDisposedException.ThrowIf(_disposed, this);

        Console.WriteLine(message);
    }

    public void Dispose() => _disposed = true;
}
```

## CA1514: Avoid redundant length argument

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1514)

Working out the remaining length by hand when slicing to the end is redundant and easy to get wrong by one.

**Breaks the rule**

```csharp
string reference = "INV-1042";
string number = reference.Substring(4, reference.Length - 4);
Console.WriteLine(number);
```

**Fixed**

```csharp
string reference = "INV-1042";
string number = reference.Substring(4);
Console.WriteLine(number);
```

## CA1515: Consider making public types internal

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [xUnit1027: Collection definition classes must be public](xUnit.md#xunit1027-collection-definition-classes-must-be-public), because in a test project that builds an executable, one wants a collection definition class internal and the other wants it public
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1515)

Nothing normally references an application's assembly, so its types can be internal, which lets other rules find unused ones. It reports only projects that build an executable, and skips xUnit test classes, though it still reports the fixtures and collection definitions beside them.

**Breaks the rule**

```csharp
public static class Program
{
    public static void Main() => Console.WriteLine("Ready");
}
```

**Fixed**

```csharp
internal static class Program
{
    public static void Main() => Console.WriteLine("Ready");
}
```

## CA1516: Use cross-platform intrinsics

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1516)

An x86-only intrinsic needs a separate path for each processor, while the `Vector128` operators do the same work on all of them.

**Breaks the rule**

```csharp
using System.Runtime.Intrinsics;
using System.Runtime.Intrinsics.X86;

public static class Totals
{
    public static Vector128<int> Add(Vector128<int> left, Vector128<int> right) => Sse2.Add(left, right);
}
```

**Fixed**

```csharp
using System.Runtime.Intrinsics;

public static class Totals
{
    public static Vector128<int> Add(Vector128<int> left, Vector128<int> right) => left + right;
}
```

## CA1700: Do not name enum values 'Reserved'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1700)

A member named `Reserved` is a placeholder with no meaning, and renaming it later breaks callers. Checks public API only by default (`dotnet_code_quality.CA1700.api_surface = all` widens it).

**Breaks the rule**

```csharp
public enum PaymentMethod
{
    None,
    Card,
    Reserved,
}
```

**Fixed**

```csharp
public enum PaymentMethod
{
    None,
    Card,
}
```

## CA1707: Identifiers should not contain underscores

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1707)

Underscores are not part of .NET naming conventions. It reports test methods named `Method_Condition_Result`, and checks public API only by default (`dotnet_code_quality.CA1707.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class Order
{
    public int Line_Count { get; init; }
}
```

**Fixed**

```csharp
public class Order
{
    public int LineCount { get; init; }
}
```

## CA1708: Identifiers should differ by more than case

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1708)

Languages that ignore case, such as Visual Basic, cannot tell two such members apart. Checks public API only by default (`dotnet_code_quality.CA1708.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class Parcel
{
    public decimal NetWeight { get; init; }

    public decimal Netweight { get; init; }
}
```

**Fixed**

```csharp
public class Parcel
{
    public decimal NetWeight { get; init; }

    public decimal GrossWeight { get; init; }
}
```

## CA1710: Identifiers should have correct suffix

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1710)

Types derived from certain bases, such as `Exception`, `Attribute`, `EventArgs` and collections, are expected to carry that suffix. Checks public API only by default (`dotnet_code_quality.CA1710.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class PaymentDeclined(string message) : Exception(message);
```

**Fixed**

```csharp
public class PaymentDeclinedException(string message) : Exception(message);
```

## CA1711: Identifiers should not have incorrect suffix

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1711)

Reports suffixes that promise something the type is not, such as `Collection`, `EventArgs` or `Stream`, and redundant ones such as `Enum`. Checks public API only by default (`dotnet_code_quality.CA1711.api_surface = all` widens it).

**Breaks the rule**

```csharp
public enum OrderStatusEnum
{
    Open,
    Shipped,
}
```

**Fixed**

```csharp
public enum OrderStatus
{
    Open,
    Shipped,
}
```

## CA1712: Do not prefix enum values with type name

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1712)

Callers already write the enum name, so a prefixed value reads as `OrderStatus.OrderStatusOpen`.

**Breaks the rule**

```csharp
public enum OrderStatus
{
    OrderStatusOpen,
    OrderStatusShipped,
}
```

**Fixed**

```csharp
public enum OrderStatus
{
    Open,
    Shipped,
}
```

## CA1713: Events should not have 'Before' or 'After' prefix

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1713)

.NET names paired events by tense, `Closing` then `Closed`, not with `Before` and `After`.

**Breaks the rule**

```csharp
public class Till
{
    public event EventHandler? BeforeClose;

    public event EventHandler? AfterClose;

    public void Close()
    {
        BeforeClose?.Invoke(this, EventArgs.Empty);
        AfterClose?.Invoke(this, EventArgs.Empty);
    }
}
```

**Fixed**

```csharp
public class Till
{
    public event EventHandler? Closing;

    public event EventHandler? Closed;

    public void Close()
    {
        Closing?.Invoke(this, EventArgs.Empty);
        Closed?.Invoke(this, EventArgs.Empty);
    }
}
```

## CA1715: Identifiers should have correct prefix

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1715)

Interfaces start with `I` and type parameters with `T` throughout .NET, so readers rely on it. Only public interfaces are ever reported; `dotnet_code_quality.CA1715.api_surface = all` widens only the type parameter check.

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

## CA1716: Identifiers should not match keywords

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1716)

Overriding or implementing a member named after a keyword of another .NET language needs escaping there. It includes Visual Basic words such as `Stop`, `End` and `Next`, so it is noise if only C# uses the code; `dotnet_code_quality.CA1716.api_surface = all` widens it beyond public API.

**Breaks the rule**

```csharp
public interface ITimer
{
    void Stop();
}
```

**Fixed**

```csharp
public interface ITimer
{
    void Pause();
}
```

## CA1720: Identifier contains type name

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1720)

A name that repeats a data type says nothing about what the value is for. Checks public API only by default (`dotnet_code_quality.CA1720.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class OrderStore
{
    public string PathFor(Guid guid) => $"orders/{guid}.json";
}
```

**Fixed**

```csharp
public class OrderStore
{
    public string PathFor(Guid orderId) => $"orders/{orderId}.json";
}
```

## CA1721: Property names should not match get methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1721)

With both `Total` and `GetTotal()`, callers cannot tell which one to use or how they differ. Checks public API only by default (`dotnet_code_quality.CA1721.api_surface = all` widens it).

**Breaks the rule**

```csharp
public class Invoice(decimal net)
{
    public decimal Total => net * 1.2m;

    public decimal GetTotal(decimal discount) => Total - discount;
}
```

**Fixed**

```csharp
public class Invoice(decimal net)
{
    public decimal Total => net * 1.2m;

    public decimal ApplyDiscount(decimal discount) => Total - discount;
}
```

## CA1724: Type names should not match namespaces

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1724)

A type named like a namespace makes the short name ambiguous wherever both are in scope. Namespaces from referenced assemblies count too.

**Breaks the rule**

```csharp
namespace Shop.Billing;

public class Billing
{
    public decimal Rate { get; init; }
}
```

**Fixed**

```csharp
namespace Shop.Billing;

public class BillingOptions
{
    public decimal Rate { get; init; }
}
```

## CA1725: Parameter names should match base declaration

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1725)

A renamed parameter in an override breaks callers that pass it by name through the other type. Checks public API only by default (`dotnet_code_quality.CA1725.api_surface = all` widens it).

**Breaks the rule**

```csharp
public abstract class Notifier
{
    public abstract void Send(string message);
}

public class EmailNotifier : Notifier
{
    public override void Send(string body) => Console.WriteLine(body);
}
```

**Fixed**

```csharp
public abstract class Notifier
{
    public abstract void Send(string message);
}

public class EmailNotifier : Notifier
{
    public override void Send(string message) => Console.WriteLine(message);
}
```

## CA1727: Use PascalCase for named placeholders

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1727)

Log placeholder names become property names in structured logs, so mixed casing splits one property into two.

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation("Shipped {orderId}", orderId);
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation("Shipped {OrderId}", orderId);
}
```

## CA1802: Use literals where appropriate

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1802)

A `static readonly` field holding a compile-time constant is set at run time for nothing. Only non-public fields are reported by default, since changing a public one affects callers.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    private static readonly int MaxAttempts = 3;

    public bool CanRetry(int attempt) => attempt < MaxAttempts;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    private const int MaxAttempts = 3;

    public bool CanRetry(int attempt) => attempt < MaxAttempts;
}
```

## CA1805: Do not initialize unnecessarily

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1805)

The runtime already sets fields to their default value, so writing it out adds nothing.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    private int _attempts = 0;

    public int Next() => ++_attempts;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    private int _attempts;

    public int Next() => ++_attempts;
}
```

## CA1806: Do not ignore method results

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1806)

Strings are immutable, so discarding the result of `Trim` does nothing. It also reports unused new objects, LINQ results, `TryParse` results and P/Invoke error codes.

**Breaks the rule**

```csharp
string customer = " Ada ";
customer.Trim();
Console.WriteLine(customer);
```

**Fixed**

```csharp
string customer = " Ada ";
customer = customer.Trim();
Console.WriteLine(customer);
```

## CA1810: Initialize reference type static fields inline

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1810)

An explicit static constructor makes the runtime check that it has run before each access to a static member, which inline initialisers avoid.

**Breaks the rule**

```csharp
public class TaxRates
{
    private static readonly Dictionary<string, decimal> Rates;

    static TaxRates()
    {
        Rates = new() { ["GB"] = 0.2m };
    }

    public decimal For(string country) => Rates[country];
}
```

**Fixed**

```csharp
public class TaxRates
{
    private static readonly Dictionary<string, decimal> Rates = new() { ["GB"] = 0.2m };

    public decimal For(string country) => Rates[country];
}
```

## CA1812: Avoid uninstantiated internal classes

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1812)

An internal class that nothing creates is usually dead code. Classes created only by reflection or dependency injection, such as `AddSingleton<Clock>()`, are reported wrongly, and `InternalsVisibleTo` turns the rule off for the assembly unless `dotnet_code_quality.CA1812.ignore_internalsvisibleto = true`.

**Breaks the rule**

```csharp
public class Checkout
{
    public decimal AddTax(decimal net) => net * 1.2m;
}

internal class FlatTax
{
    public decimal Apply(decimal net) => net + 5;
}
```

**Fixed**

```csharp
public class Checkout
{
    public decimal AddTax(decimal net) => net * 1.2m;
}
```

## CA1813: Avoid unsealed attributes

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1813)

Looking up an attribute also searches for types derived from it, which sealing avoids.

**Breaks the rule**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public class AuditedAttribute : Attribute;
```

**Fixed**

```csharp
[AttributeUsage(AttributeTargets.Class)]
public sealed class AuditedAttribute : Attribute;
```

## CA1814: Prefer jagged arrays over multidimensional

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1814)

Rows of a multidimensional array all have the same length, so uneven data wastes space. It also reports genuinely rectangular data, where nothing is wasted.

**Breaks the rule**

```csharp
int[,] seatsByRow =
{
    { 1, 2, 3 },
    { 4, 0, 0 },
};
Console.WriteLine(seatsByRow[1, 0]);
```

**Fixed**

```csharp
int[][] seatsByRow =
[
    [1, 2, 3],
    [4],
];
Console.WriteLine(seatsByRow[1][0]);
```

## CA1815: Override equals and operator equals on value types

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1815)

The inherited `Equals` on a struct can use reflection and box, and `==` does not exist at all. A `record struct` provides all of it, and only public API is checked by default (`dotnet_code_quality.CA1815.api_surface = all` widens it).

**Breaks the rule**

```csharp
public readonly struct Weight(int grams)
{
    public int Grams { get; } = grams;
}
```

**Fixed**

```csharp
public readonly record struct Weight(int Grams);
```

## CA1816: Dispose methods should call SuppressFinalize

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1816)

Without `GC.SuppressFinalize(this)`, a derived type that adds a finalizer still has it run after disposal. Sealed classes without a finalizer are exempt.

**Breaks the rule**

```csharp
public class ReportWriter : IDisposable
{
    private readonly StreamWriter _output = new("report.txt");

    public void Dispose()
    {
        _output.Dispose();
    }
}
```

**Fixed**

```csharp
public class ReportWriter : IDisposable
{
    private readonly StreamWriter _output = new("report.txt");

    public void Dispose()
    {
        _output.Dispose();
        GC.SuppressFinalize(this);
    }
}
```

## CA1819: Properties should not return arrays

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1819)

Callers can change the elements of a returned array even when the property is read-only. Checks public API only by default (`dotnet_code_quality.CA1819.api_surface = all` widens it), and reports DTOs that hold `byte[]`.

**Breaks the rule**

```csharp
public class Order(string[] lines)
{
    public string[] Lines { get; } = lines;
}
```

**Fixed**

```csharp
public class Order(string[] lines)
{
    public IReadOnlyList<string> Lines { get; } = lines;
}
```

## CA1820: Test for empty strings using string length

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1820)

Checking the length is cheaper than comparing with an empty string. The `IsNullOrEmpty` fix also matches `null`, which the comparison did not.

**Breaks the rule**

```csharp
string customer = Console.ReadLine() ?? "Ada";
if (customer == "")
{
    Console.WriteLine("Name required");
}
```

**Fixed**

```csharp
string customer = Console.ReadLine() ?? "Ada";
if (string.IsNullOrEmpty(customer))
{
    Console.WriteLine("Name required");
}
```

## CA1821: Remove empty Finalizers

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1821)

An object with a finalizer costs extra to collect, and an empty one gives nothing in return.

**Breaks the rule**

```csharp
public class ReportWriter
{
    ~ReportWriter()
    {
    }

    public void Write(string line) => Console.WriteLine(line);
}
```

**Fixed**

```csharp
public class ReportWriter
{
    public void Write(string line) => Console.WriteLine(line);
}
```

## CA1822: Mark members as static

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1822)

A method that uses no instance data can be static, which tells readers so and avoids passing `this`. Making a public method static breaks its callers; `dotnet_code_quality.CA1822.api_surface = private, internal` limits the rule to non-public ones.

**Breaks the rule**

```csharp
public class Invoice(decimal net)
{
    public decimal Total => AddTax(net);

    private decimal AddTax(decimal amount) => amount * 1.2m;
}
```

**Fixed**

```csharp
public class Invoice(decimal net)
{
    public decimal Total => AddTax(net);

    private static decimal AddTax(decimal amount) => amount * 1.2m;
}
```

## CA1823: Avoid unused private fields

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1823)

A private field that nothing reads is dead weight, and is sometimes the trace of a missing assignment or a typo. Overlaps with IDE0051 and IDE0052, which also cover private methods and properties.

**Breaks the rule**

```csharp
public class InvoiceNumberer
{
    private readonly int _step = 10;
    private int _last;

    public int Next() => ++_last;
}
```

**Fixed**

```csharp
public class InvoiceNumberer
{
    private int _last;

    public int Next() => ++_last;
}
```

## CA1824: Mark assemblies with NeutralResourcesLanguageAttribute

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1824)

Declaring the language of the assembly's neutral resources lets the ResourceManager skip a satellite-assembly probe on the first lookup. It reports only when the project contains a generated `.Designer.cs` file for a .resx.

**Breaks the rule**

```csharp
using System.CodeDom.Compiler;

[GeneratedCodeAttribute("System.Resources.Tools.StronglyTypedResourceBuilder", "17.0.0.0")]
internal class Messages
{
    internal static string OrderShipped => "Order shipped";
}
```

**Fixed**

```csharp
using System.CodeDom.Compiler;
using System.Resources;

[assembly: NeutralResourcesLanguage("en")]

[GeneratedCodeAttribute("System.Resources.Tools.StronglyTypedResourceBuilder", "17.0.0.0")]
internal class Messages
{
    internal static string OrderShipped => "Order shipped";
}
```

## CA1825: Avoid zero-length array allocations

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1825)

`new T[0]` allocates a new object every time, whereas `Array.Empty<T>()` returns one cached instance. A collection expression (`[]`) satisfies the rule too.

**Breaks the rule**

```csharp
public class Order
{
    public string[] Tags { get; init; } = new string[0];
}
```

**Fixed**

```csharp
public class Order
{
    public string[] Tags { get; init; } = Array.Empty<string>();
}
```

## CA1826: Do not use Enumerable methods on indexable collections

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1826)

LINQ's `First()`, `Last()` and `Count()` go through an enumerator or type checks where an indexable collection offers direct access. `FirstOrDefault` and `LastOrDefault` are reported too unless `dotnet_code_quality.CA1826.exclude_ordefault_methods = true`.

**Breaks the rule**

```csharp
public static class Orders
{
    public static string Newest(IReadOnlyList<string> orders) => orders.First();
}
```

**Fixed**

```csharp
public static class Orders
{
    public static string Newest(IReadOnlyList<string> orders) => orders[0];
}
```

## CA1827: Do not use Count() or LongCount() when Any() can be used

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1827)

`Count()` can walk the whole sequence to answer a yes/no question, whereas `Any()` stops at the first match.

**Breaks the rule**

```csharp
public static class Orders
{
    public static bool HasLarge(IEnumerable<decimal> totals) => totals.Count(total => total > 1000m) > 0;
}
```

**Fixed**

```csharp
public static class Orders
{
    public static bool HasLarge(IEnumerable<decimal> totals) => totals.Any(total => total > 1000m);
}
```

## CA1828: Do not use CountAsync() or LongCountAsync() when AnyAsync() can be used

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1828)

`CountAsync()` makes the database count every matching row just to learn whether one exists, whereas `AnyAsync()` can stop at the first. Only relevant to asynchronous query providers such as Entity Framework.

**Breaks the rule**

```csharp
using Microsoft.EntityFrameworkCore;

public static class Orders
{
    public static async Task<bool> HasAnyAsync(IQueryable<string> orders, CancellationToken token) =>
        await orders.CountAsync(token) > 0;
}
```

**Fixed**

```csharp
using Microsoft.EntityFrameworkCore;

public static class Orders
{
    public static async Task<bool> HasAnyAsync(IQueryable<string> orders, CancellationToken token) =>
        await orders.AnyAsync(token);
}
```

## CA1829: Use Length/Count property instead of Count() when available

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1829)

Calling LINQ's `Count()` on a collection that already has a `Count` or `Length` property adds a needless method call and type check.

**Breaks the rule**

```csharp
var orders = new List<string> { "A-1", "A-2" };
Console.WriteLine(orders.Count());
```

**Fixed**

```csharp
var orders = new List<string> { "A-1", "A-2" };
Console.WriteLine(orders.Count);
```

## CA1830: Prefer strongly-typed Append and Insert method overloads on StringBuilder

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1830)

`StringBuilder.Append` and `Insert` have overloads for the primitive types that format straight into the buffer, so calling `ToString()` first allocates a string for nothing.

**Breaks the rule**

```csharp
using System.Text;

int quantity = 3;
var line = new StringBuilder("Quantity: ");
line.Append(quantity.ToString());
```

**Fixed**

```csharp
using System.Text;

int quantity = 3;
var line = new StringBuilder("Quantity: ");
line.Append(quantity);
```

## CA1831: Use AsSpan or AsMemory instead of Range-based indexers when appropriate

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1831)

A range on a string calls `Substring` and copies the characters, even when the result is only used as a span. Slicing with `AsSpan` avoids the copy.

**Breaks the rule**

```csharp
string reference = "INV-2041";
ReadOnlySpan<char> number = reference[4..];
Console.WriteLine(number.Length);
```

**Fixed**

```csharp
string reference = "INV-2041";
ReadOnlySpan<char> number = reference.AsSpan()[4..];
Console.WriteLine(number.Length);
```

## CA1832: Use AsSpan or AsMemory instead of Range-based indexers when appropriate

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1832)

A range on an array copies the elements into a new array, even when the result is only used as a `ReadOnlySpan` or `ReadOnlyMemory`. Slicing with `AsSpan` or `AsMemory` avoids the copy.

**Breaks the rule**

```csharp
byte[] packet = [1, 0, 42, 43];
ReadOnlySpan<byte> payload = packet[2..];
Console.WriteLine(payload.Length);
```

**Fixed**

```csharp
byte[] packet = [1, 0, 42, 43];
ReadOnlySpan<byte> payload = packet.AsSpan()[2..];
Console.WriteLine(payload.Length);
```

## CA1833: Use AsSpan or AsMemory instead of Range-based indexers when appropriate

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1833)

A range on an array copies the elements, so writes through the resulting `Span` or `Memory` change the copy and not the original array. Slicing with `AsSpan` or `AsMemory` avoids the copy, which also means writes now reach the original.

**Breaks the rule**

```csharp
byte[] packet = [1, 0, 42, 43];
Span<byte> payload = packet[2..];
payload.Clear();
```

**Fixed**

```csharp
byte[] packet = [1, 0, 42, 43];
Span<byte> payload = packet.AsSpan()[2..];
payload.Clear();
```

## CA1834: Consider using 'StringBuilder.Append(char)' when applicable

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1834)

`StringBuilder.Append(char)` is cheaper than appending a one-character string.

**Breaks the rule**

```csharp
using System.Text;

var line = new StringBuilder("A-1");
line.Append(",");
```

**Fixed**

```csharp
using System.Text;

var line = new StringBuilder("A-1");
line.Append(',');
```

## CA1835: Prefer the 'Memory'-based overloads for 'ReadAsync' and 'WriteAsync'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1835)

The `Memory`-based `ReadAsync` and `WriteAsync` overloads return a `ValueTask`, which avoids allocating a task when the operation completes synchronously. The array-based overloads always return a `Task`.

**Breaks the rule**

```csharp
public static class Uploads
{
    public static async Task SendAsync(Stream target, byte[] content, CancellationToken token)
    {
        await target.WriteAsync(content, 0, content.Length, token);
    }
}
```

**Fixed**

```csharp
public static class Uploads
{
    public static async Task SendAsync(Stream target, byte[] content, CancellationToken token)
    {
        await target.WriteAsync(content, token);
    }
}
```

## CA1836: Prefer IsEmpty over Count

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1836)

Some collections, such as the concurrent ones, do more work to compute `Count` than to answer `IsEmpty`. `IsEmpty` also states the intent directly.

**Breaks the rule**

```csharp
using System.Collections.Concurrent;

var pending = new ConcurrentQueue<string>();
Console.WriteLine(pending.Count == 0);
```

**Fixed**

```csharp
using System.Collections.Concurrent;

var pending = new ConcurrentQueue<string>();
Console.WriteLine(pending.IsEmpty);
```

## CA1837: Use 'Environment.ProcessId'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1837)

`Process.GetCurrentProcess()` allocates a disposable `Process` object just to read the ID, which `Environment.ProcessId` returns directly.

**Breaks the rule**

```csharp
using System.Diagnostics;

int processId = Process.GetCurrentProcess().Id;
Console.WriteLine(processId);
```

**Fixed**

```csharp
int processId = Environment.ProcessId;
Console.WriteLine(processId);
```

## CA1838: Avoid 'StringBuilder' parameters for P/Invokes

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1838)

Marshalling a `StringBuilder` always creates a native buffer copy, so one P/Invoke call costs several allocations. Only relevant to projects that declare P/Invokes.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;
using System.Text;

internal static class NativeMethods
{
    [DllImport("kernel32.dll", CharSet = CharSet.Unicode)]
    internal static extern uint GetTempPathW(uint length, StringBuilder buffer);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

internal static class NativeMethods
{
    [DllImport("kernel32.dll", CharSet = CharSet.Unicode)]
    internal static extern uint GetTempPathW(uint length, [Out] char[] buffer);
}
```

## CA1839: Use 'Environment.ProcessPath'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1839)

`Process.GetCurrentProcess().MainModule` allocates `Process` and `ProcessModule` objects just to read the path, which `Environment.ProcessPath` returns directly.

**Breaks the rule**

```csharp
using System.Diagnostics;

string? path = Process.GetCurrentProcess().MainModule!.FileName;
Console.WriteLine(path);
```

**Fixed**

```csharp
string? path = Environment.ProcessPath;
Console.WriteLine(path);
```

## CA1840: Use 'Environment.CurrentManagedThreadId'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1840)

`Environment.CurrentManagedThreadId` returns the ID without first fetching the `Thread` object.

**Breaks the rule**

```csharp
int threadId = Thread.CurrentThread.ManagedThreadId;
Console.WriteLine(threadId);
```

**Fixed**

```csharp
int threadId = Environment.CurrentManagedThreadId;
Console.WriteLine(threadId);
```

## CA1841: Prefer Dictionary.Contains methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1841)

`Keys.Contains` and `Values.Contains` can allocate the key or value collection, and on some dictionary types turn a hash lookup into a linear search. `ContainsKey` and `ContainsValue` do neither.

**Breaks the rule**

```csharp
public static class Stock
{
    public static bool Has(Dictionary<string, int> stock, string item) => stock.Keys.Contains(item);
}
```

**Fixed**

```csharp
public static class Stock
{
    public static bool Has(Dictionary<string, int> stock, string item) => stock.ContainsKey(item);
}
```

## CA1842: Do not use 'WhenAll' with a single task

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1842)

`Task.WhenAll` on one task adds an array and a wrapper task to what a plain `await` already does. Silent from .NET 9 with C# 13, where the call binds to the new span overload the rule does not know.

**Breaks the rule**

```csharp
public static class Uploads
{
    public static async Task SendAsync(Stream target, byte[] content)
    {
        Task write = target.WriteAsync(content, 0, content.Length);
        await Task.WhenAll(write);
    }
}
```

**Fixed**

```csharp
public static class Uploads
{
    public static async Task SendAsync(Stream target, byte[] content)
    {
        Task write = target.WriteAsync(content, 0, content.Length);
        await write;
    }
}
```

## CA1843: Do not use 'WaitAll' with a single task

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1843)

`Task.WaitAll` on one task adds an array and extra bookkeeping to what `Wait()` already does. Silent from .NET 9 with C# 13, where the call binds to the new span overload the rule does not know.

**Breaks the rule**

```csharp
public static class Uploads
{
    public static void Send(Stream target, byte[] content)
    {
        Task write = target.WriteAsync(content, 0, content.Length);
        Task.WaitAll(write);
    }
}
```

**Fixed**

```csharp
public static class Uploads
{
    public static void Send(Stream target, byte[] content)
    {
        Task write = target.WriteAsync(content, 0, content.Length);
        write.Wait();
    }
}
```

## CA1844: Provide memory-based overrides of async methods when subclassing 'Stream'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1844)

The base `Stream` implements the `Memory`-based async methods by renting an array, copying and calling the array-based ones, so a subclass that overrides only the latter pays for that on every call. Only relevant to custom streams.

**Breaks the rule**

```csharp
public abstract class MeteredStream(Stream inner) : Stream
{
    public override Task<int> ReadAsync(byte[] buffer, int offset, int count, CancellationToken cancellationToken) =>
        inner.ReadAsync(buffer, offset, count, cancellationToken);
}
```

**Fixed**

```csharp
public abstract class MeteredStream(Stream inner) : Stream
{
    public override Task<int> ReadAsync(byte[] buffer, int offset, int count, CancellationToken cancellationToken) =>
        ReadAsync(buffer.AsMemory(offset, count), cancellationToken).AsTask();

    public override ValueTask<int> ReadAsync(Memory<byte> buffer, CancellationToken cancellationToken = default) =>
        inner.ReadAsync(buffer, cancellationToken);
}
```

## CA1845: Use span-based 'string.Concat'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1845)

`Substring` inside a concatenation allocates a temporary string that is copied and thrown away. `string.Concat` accepts spans, so only the final string is allocated.

**Breaks the rule**

```csharp
string reference = "INV-2041";
string label = "No. " + reference.Substring(4);
Console.WriteLine(label);
```

**Fixed**

```csharp
string reference = "INV-2041";
string label = string.Concat("No. ", reference.AsSpan(4));
Console.WriteLine(label);
```

## CA1846: Prefer 'AsSpan' over 'Substring'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1846)

Passing a `Substring` to a method that has a span overload allocates a string the method does not need.

**Breaks the rule**

```csharp
using System.Globalization;

string reference = "INV-2041";
int number = int.Parse(reference.Substring(4), CultureInfo.InvariantCulture);
Console.WriteLine(number);
```

**Fixed**

```csharp
using System.Globalization;

string reference = "INV-2041";
int number = int.Parse(reference.AsSpan(4), CultureInfo.InvariantCulture);
Console.WriteLine(number);
```

## CA1847: Use char literal for a single character lookup

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1847)

`string.Contains(char)` is a faster search than looking for a one-character string.

**Breaks the rule**

```csharp
string email = "sam@example.com";
Console.WriteLine(email.Contains("@"));
```

**Fixed**

```csharp
string email = "sam@example.com";
Console.WriteLine(email.Contains('@'));
```

## CA1848: Use the LoggerMessage delegates

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1848)

The `LogInformation`-style extension methods box value-type arguments and parse the message template, which source-generated or cached `LoggerMessage` delegates avoid. Noisy: it reports every ordinary logging call.

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation("Shipped order {OrderId}", orderId);
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public partial class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => LogShipped(orderId);

    [LoggerMessage(Level = LogLevel.Information, Message = "Shipped order {OrderId}")]
    private partial void LogShipped(int orderId);
}
```

## CA1849: Call async methods when in an async method

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1849)

A synchronous call inside an async method blocks the thread that the method was meant to free. It reports any call that has an async counterpart, as well as `Task.Wait()` and `Task.Result`.

**Breaks the rule**

```csharp
public class OrderStore
{
    public async Task<string> LoadAsync(CancellationToken token)
    {
        await Task.Delay(100, token);
        return File.ReadAllText("order.txt");
    }
}
```

**Fixed**

```csharp
public class OrderStore
{
    public async Task<string> LoadAsync(CancellationToken token)
    {
        await Task.Delay(100, token);
        return await File.ReadAllTextAsync("order.txt", token);
    }
}
```

## CA1850: Prefer static 'HashData' method over 'ComputeHash'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1850)

The static `HashData` method needs no `HashAlgorithm` instance to create and dispose.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public static class Checksum
{
    public static byte[] Compute(byte[] content)
    {
        using var sha256 = SHA256.Create();
        return sha256.ComputeHash(content);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public static class Checksum
{
    public static byte[] Compute(byte[] content)
    {
        return SHA256.HashData(content);
    }
}
```

## CA1851: Possible multiple enumerations of 'IEnumerable' collection

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1851)

Enumerating a lazy `IEnumerable` twice repeats its work, such as a database query, and may give different results each time. Methods that take an `IEnumerable` are not assumed to enumerate it unless configured, with `dotnet_code_quality.CA1851.assume_method_enumerates_parameters = true`.

**Breaks the rule**

```csharp
public static class Totals
{
    public static decimal Average(IEnumerable<decimal> totals)
    {
        int count = totals.Count();
        return totals.Sum() / count;
    }
}
```

**Fixed**

```csharp
public static class Totals
{
    public static decimal Average(IEnumerable<decimal> totals)
    {
        List<decimal> loaded = totals.ToList();
        int count = loaded.Count;
        return loaded.Sum() / count;
    }
}
```

## CA1852: Seal internal types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1852)

The JIT can devirtualise calls and simplify type checks on a sealed type. It covers types not visible outside the assembly, and assemblies with `InternalsVisibleTo` are skipped unless `dotnet_code_quality.CA1852.ignore_internalsvisibleto = true`.

**Breaks the rule**

```csharp
internal class OrderParser
{
    public int Parse(string text) => int.Parse(text);
}
```

**Fixed**

```csharp
internal sealed class OrderParser
{
    public int Parse(string text) => int.Parse(text);
}
```

## CA1853: Unnecessary call to 'Dictionary.ContainsKey(key)'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1853)

`Remove` already does nothing when the key is absent, so checking `ContainsKey` first only adds a second lookup.

**Breaks the rule**

```csharp
public static class Stock
{
    public static void Remove(Dictionary<string, int> stock, string item)
    {
        if (stock.ContainsKey(item))
        {
            stock.Remove(item);
        }
    }
}
```

**Fixed**

```csharp
public static class Stock
{
    public static void Remove(Dictionary<string, int> stock, string item)
    {
        stock.Remove(item);
    }
}
```

## CA1854: Prefer the 'IDictionary.TryGetValue(TKey, out TValue)' method

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1854)

Checking `ContainsKey` and then reading the indexer looks the key up twice, whereas `TryGetValue` does it once.

**Breaks the rule**

```csharp
var stock = new Dictionary<string, int> { ["apple"] = 3 };
if (stock.ContainsKey("apple"))
{
    Console.WriteLine(stock["apple"]);
}
```

**Fixed**

```csharp
var stock = new Dictionary<string, int> { ["apple"] = 3 };
if (stock.TryGetValue("apple", out int value))
{
    Console.WriteLine(value);
}
```

## CA1855: Prefer 'Clear' over 'Fill'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1855)

`Clear()` says what `Fill(default)` means and is more efficient.

**Breaks the rule**

```csharp
Span<int> totals = [3, 5, 8];
totals.Fill(0);
```

**Fixed**

```csharp
Span<int> totals = [3, 5, 8];
totals.Clear();
```

## CA1856: Incorrect usage of ConstantExpected attribute

✅ **Enabled** at `error`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1856)

Reports a `[ConstantExpected]` attribute whose type, `Min` or `Max` cannot apply to its parameter, which leaves callers unchecked. Only relevant to code that declares the attribute.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class Bits
{
    public static int Shift(int value, [ConstantExpected(Min = 31, Max = 0)] int count) => value << count;
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public static class Bits
{
    public static int Shift(int value, [ConstantExpected(Min = 0, Max = 31)] int count) => value << count;
}
```

## CA1857: A constant is expected for the parameter

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1857)

A parameter marked `[ConstantExpected]`, such as many hardware intrinsics have, performs well only when the argument is a constant within the declared bounds.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

int count = Environment.ProcessorCount;
Console.WriteLine(Bits.Shift(1, count));

public static class Bits
{
    public static int Shift(int value, [ConstantExpected] int count) => value << count;
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

const int count = 4;
Console.WriteLine(Bits.Shift(1, count));

public static class Bits
{
    public static int Shift(int value, [ConstantExpected] int count) => value << count;
}
```

## CA1858: Use 'StartsWith' instead of 'IndexOf'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1858)

`IndexOf(...) == 0` searches the whole string when the prefix is absent, whereas `StartsWith` looks only at the beginning.

**Breaks the rule**

```csharp
string reference = "INV-2041";
Console.WriteLine(reference.IndexOf("INV") == 0);
```

**Fixed**

```csharp
string reference = "INV-2041";
Console.WriteLine(reference.StartsWith("INV"));
```

## CA1859: Use concrete types when possible for improved performance

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1859)

Calls through an interface or base type cost more than calls on the concrete type and cannot be inlined. It covers locals and non-public members only, but pulls against a style that prefers abstractions everywhere.

**Breaks the rule**

```csharp
public class OrderBook
{
    private readonly IList<string> _orders = new List<string>();

    public void Add(string order) => _orders.Add(order);
}
```

**Fixed**

```csharp
public class OrderBook
{
    private readonly List<string> _orders = new List<string>();

    public void Add(string order) => _orders.Add(order);
}
```

## CA1860: Avoid using 'Enumerable.Any()' extension method

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1860)

Reading `Count`, `Length` or `IsEmpty` is cheaper than calling `Any()`, which has to inspect the collection type. This is a deliberate trade against readability for those who prefer `Any()`.

**Breaks the rule**

```csharp
var orders = new List<string> { "A-1" };
Console.WriteLine(orders.Any());
```

**Fixed**

```csharp
var orders = new List<string> { "A-1" };
Console.WriteLine(orders.Count != 0);
```

## CA1861: Avoid constant arrays as arguments

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1861)

A constant array written as an argument is allocated again on every call. Noisy in test code and other places that run once, where the allocation does not matter.

**Breaks the rule**

```csharp
public static class ReferenceParser
{
    public static string[] Split(string text) => text.Split(new[] { '-', '/' });
}
```

**Fixed**

```csharp
public static class ReferenceParser
{
    private static readonly char[] Separators = new[] { '-', '/' };

    public static string[] Split(string text) => text.Split(Separators);
}
```

## CA1862: Use the 'StringComparison' method overloads to perform case-insensitive string comparisons

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1862)

Changing the case of both strings to compare them allocates two new strings. The fix can change behaviour slightly for culture-sensitive text, and the rule also reports inside Entity Framework queries, which cannot translate the `StringComparison` overloads.

**Breaks the rule**

```csharp
public static class Customers
{
    public static bool IsSame(string left, string right) => left.ToLower() == right.ToLower();
}
```

**Fixed**

```csharp
public static class Customers
{
    public static bool IsSame(string left, string right) => left.Equals(right, StringComparison.CurrentCultureIgnoreCase);
}
```

## CA1863: Use 'CompositeFormat'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1863)

`string.Format` parses its format string on every call, whereas a cached `CompositeFormat` is parsed once. It reports only formats held in a static member that is not a constant.

**Breaks the rule**

```csharp
using System.Globalization;

public static class Greeter
{
    private static readonly string Template = File.ReadAllText("greeting.txt");

    public static string Greet(string name) => string.Format(CultureInfo.InvariantCulture, Template, name);
}
```

**Fixed**

```csharp
using System.Globalization;
using System.Text;

public static class Greeter
{
    private static readonly CompositeFormat Template = CompositeFormat.Parse(File.ReadAllText("greeting.txt"));

    public static string Greet(string name) => string.Format(CultureInfo.InvariantCulture, Template, name);
}
```

## CA1864: Prefer the 'IDictionary.TryAdd(TKey, TValue)' method

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1864)

Checking `ContainsKey` and then calling `Add` looks the key up twice, whereas `TryAdd` does it once and returns false when the key exists.

**Breaks the rule**

```csharp
var stock = new Dictionary<string, int>();
if (!stock.ContainsKey("apple"))
{
    stock.Add("apple", 3);
}
```

**Fixed**

```csharp
var stock = new Dictionary<string, int>();
stock.TryAdd("apple", 3);
```

## CA1865: Use char overload

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1865)

The `char` overload is faster than passing a one-character string. This ID covers calls where the swap is safe because the comparison is explicitly ordinal or invariant; CA1866 and CA1867 cover the others.

**Breaks the rule**

```csharp
string path = "/orders/42";
Console.WriteLine(path.StartsWith("/", StringComparison.Ordinal));
```

**Fixed**

```csharp
string path = "/orders/42";
Console.WriteLine(path.StartsWith('/'));
```

## CA1866: Use char overload

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1866)

The `char` overload is faster than passing a one-character string. This ID covers calls that name no comparison, where a culture-sensitive match becomes an ordinal one.

**Breaks the rule**

```csharp
string path = "/orders/42";
Console.WriteLine(path.StartsWith("/"));
```

**Fixed**

```csharp
string path = "/orders/42";
Console.WriteLine(path.StartsWith('/'));
```

## CA1867: Use char overload

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1867)

The `char` overload is faster than passing a one-character string. This ID covers calls that ask for a culture-sensitive or case-insensitive comparison, so the swap can change the result.

**Breaks the rule**

```csharp
string path = "/orders/42";
Console.WriteLine(path.StartsWith("/", StringComparison.CurrentCulture));
```

**Fixed**

```csharp
string path = "/orders/42";
Console.WriteLine(path.StartsWith('/'));
```

## CA1868: Unnecessary call to 'Contains(item)'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1868)

A set's `Add` and `Remove` already check for the item and return whether anything changed, so calling `Contains` first only adds a second lookup.

**Breaks the rule**

```csharp
public static class Shipments
{
    public static void MarkShipped(HashSet<string> shipped, string order)
    {
        if (!shipped.Contains(order))
        {
            shipped.Add(order);
        }
    }
}
```

**Fixed**

```csharp
public static class Shipments
{
    public static void MarkShipped(HashSet<string> shipped, string order)
    {
        shipped.Add(order);
    }
}
```

## CA1869: Cache and reuse 'JsonSerializerOptions' instances

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1869)

`JsonSerializerOptions` caches the metadata it builds for each type, so creating a new instance per call discards that work and can slow an application substantially.

**Breaks the rule**

```csharp
using System.Text.Json;

public static class OrderJson
{
    public static string Write(object order)
    {
        var options = new JsonSerializerOptions { WriteIndented = true };
        return JsonSerializer.Serialize(order, options);
    }
}
```

**Fixed**

```csharp
using System.Text.Json;

public static class OrderJson
{
    private static readonly JsonSerializerOptions Options = new() { WriteIndented = true };

    public static string Write(object order)
    {
        return JsonSerializer.Serialize(order, Options);
    }
}
```

## CA1870: Use a cached 'SearchValues' instance

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1870)

`SearchValues` works out the best search strategy once, whereas `IndexOfAny` with a list of values repeats that work on each call. Calls with up to five values are not reported, as they are already optimal.

**Breaks the rule**

```csharp
public static class FileNames
{
    public static int FindInvalid(ReadOnlySpan<char> name) => name.IndexOfAny("<>:|?*");
}
```

**Fixed**

```csharp
using System.Buffers;

public static class FileNames
{
    private static readonly SearchValues<char> InvalidCharacters = SearchValues.Create("<>:|?*");

    public static int FindInvalid(ReadOnlySpan<char> name) => name.IndexOfAny(InvalidCharacters);
}
```

## CA1871: Do not pass a nullable struct to 'ArgumentNullException.ThrowIfNull'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1871)

`ThrowIfNull` takes an `object`, so a nullable struct may be boxed just to be checked.

**Breaks the rule**

```csharp
public static class Discounts
{
    public static decimal Apply(decimal total, decimal? discount)
    {
        ArgumentNullException.ThrowIfNull(discount);
        return total - discount.Value;
    }
}
```

**Fixed**

```csharp
public static class Discounts
{
    public static decimal Apply(decimal total, decimal? discount)
    {
        if (!discount.HasValue)
        {
            throw new ArgumentNullException(nameof(discount));
        }

        return total - discount.Value;
    }
}
```

## CA1872: Prefer 'Convert.ToHexString' and 'Convert.ToHexStringLower' over call chains based on 'BitConverter.ToString'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1872)

`BitConverter.ToString` followed by `Replace` builds a dashed string only to strip the dashes, whereas `Convert.ToHexString` produces the result directly.

**Breaks the rule**

```csharp
byte[] hash = [0x1F, 0xA0];
Console.WriteLine(BitConverter.ToString(hash).Replace("-", ""));
```

**Fixed**

```csharp
byte[] hash = [0x1F, 0xA0];
Console.WriteLine(Convert.ToHexString(hash));
```

## CA1873: Avoid potentially expensive logging

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1873)

Logging arguments are evaluated even when the level is disabled, so an expensive one costs time for a message nobody writes. Guard the call with `IsEnabled` or use source-generated logging (CA1848).

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(List<string> orders)
    {
        logger.LogDebug("Shipping {Orders}", string.Join(", ", orders));
    }
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(List<string> orders)
    {
        if (logger.IsEnabled(LogLevel.Debug))
        {
            logger.LogDebug("Shipping {Orders}", string.Join(", ", orders));
        }
    }
}
```

## CA1874: Use 'Regex.IsMatch'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1874)

`Match` builds a `Match` object that is thrown away when only success matters, whereas `IsMatch` answers directly.

**Breaks the rule**

```csharp
using System.Text.RegularExpressions;

string reference = "INV-2041";
Console.WriteLine(Regex.Match(reference, @"^INV-\d+$").Success);
```

**Fixed**

```csharp
using System.Text.RegularExpressions;

string reference = "INV-2041";
Console.WriteLine(Regex.IsMatch(reference, @"^INV-\d+$"));
```

## CA1875: Use 'Regex.Count'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca1875)

`Matches` builds a `Match` object for every hit when only the number matters, whereas `Regex.Count` just counts.

**Breaks the rule**

```csharp
using System.Text.RegularExpressions;

string line = "3 apples, 12 pears";
Console.WriteLine(Regex.Matches(line, @"\d+").Count);
```

**Fixed**

```csharp
using System.Text.RegularExpressions;

string line = "3 apples, 12 pears";
Console.WriteLine(Regex.Count(line, @"\d+"));
```

## CA2000: Dispose objects before losing scope

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2000)

A local disposable that is never disposed holds its resources until the garbage collector finalises it. It relies on dataflow analysis, so expect false positives where ownership passes to another object.

**Breaks the rule**

```csharp
public static class Retry
{
    public static async Task RunAsync(Func<CancellationToken, Task> action)
    {
        var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(5));
        await action(timeout.Token);
    }
}
```

**Fixed**

```csharp
public static class Retry
{
    public static async Task RunAsync(Func<CancellationToken, Task> action)
    {
        using var timeout = new CancellationTokenSource(TimeSpan.FromSeconds(5));
        await action(timeout.Token);
    }
}
```

## CA2002: Do not lock on objects with weak identity

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2002)

Unrelated code can reach objects such as strings, `Type` instances or `this` and lock on them too, which risks blocking or deadlock. Lock on a private object that nothing else can see.

**Breaks the rule**

```csharp
public class OrderCounter
{
    private int _count;

    public void Add()
    {
        lock (typeof(OrderCounter))
        {
            _count++;
        }
    }
}
```

**Fixed**

```csharp
public class OrderCounter
{
    private readonly Lock _gate = new();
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

## CA2007: Consider calling ConfigureAwait on the awaited task

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2007)

Awaiting without `ConfigureAwait(false)` resumes on the caller's synchronisation context, which can deadlock a UI thread that blocks on the result. Useful for libraries, but noise in ASP.NET Core and console applications, which have no such context.

**Breaks the rule**

```csharp
public class OrderStore
{
    public async Task SaveAsync(string order, CancellationToken token)
    {
        await File.WriteAllTextAsync("order.txt", order, token);
    }
}
```

**Fixed**

```csharp
public class OrderStore
{
    public async Task SaveAsync(string order, CancellationToken token)
    {
        await File.WriteAllTextAsync("order.txt", order, token).ConfigureAwait(false);
    }
}
```

## CA2008: Do not create tasks without passing a TaskScheduler

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2008)

`StartNew` and `ContinueWith` default to `TaskScheduler.Current`, so where the work runs depends on the caller and may be a UI thread. `Task.Run` always uses the thread pool and is not reported.

**Breaks the rule**

```csharp
Task print = Task.Factory.StartNew(() => Console.WriteLine("Shipped"));
await print;
```

**Fixed**

```csharp
Task print = Task.Factory.StartNew(
    () => Console.WriteLine("Shipped"),
    CancellationToken.None,
    TaskCreationOptions.None,
    TaskScheduler.Default);
await print;
```

## CA2009: Do not call ToImmutableCollection on an ImmutableCollection value

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2009)

Converting an immutable collection to the type it already has does nothing useful.

**Breaks the rule**

```csharp
using System.Collections.Immutable;

public static class Orders
{
    public static ImmutableList<string> Snapshot(ImmutableList<string> orders) => orders.ToImmutableList();
}
```

**Fixed**

```csharp
using System.Collections.Immutable;

public static class Orders
{
    public static ImmutableList<string> Snapshot(ImmutableList<string> orders) => orders;
}
```

## CA2011: Avoid infinite recursion

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2011)

A setter that assigns its own property calls itself until the stack overflows. It is usually a typo for the backing field.

**Breaks the rule**

```csharp
public class Order
{
    private int _quantity;

    public int Quantity
    {
        get => _quantity;
        set => Quantity = value;
    }
}
```

**Fixed**

```csharp
public class Order
{
    private int _quantity;

    public int Quantity
    {
        get => _quantity;
        set => _quantity = value;
    }
}
```

## CA2012: Use ValueTasks correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2012)

A `ValueTask` may be consumed only once, and its result may not be read before it completes. Storing, ignoring or blocking on one can throw or corrupt a pooled operation, so await it directly.

**Breaks the rule**

```csharp
public static class Uploads
{
    public static async Task CopyAsync(Stream source, Stream target, byte[] buffer)
    {
        int read = source.ReadAsync(buffer.AsMemory()).Result;
        await target.WriteAsync(buffer.AsMemory(0, read));
    }
}
```

**Fixed**

```csharp
public static class Uploads
{
    public static async Task CopyAsync(Stream source, Stream target, byte[] buffer)
    {
        int read = await source.ReadAsync(buffer.AsMemory());
        await target.WriteAsync(buffer.AsMemory(0, read));
    }
}
```

## CA2013: Do not use ReferenceEquals with value types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2013)

`ReferenceEquals` boxes each value-type argument separately, so it returns false even for equal values.

**Breaks the rule**

```csharp
int ordered = 3;
int shipped = 3;
Console.WriteLine(ReferenceEquals(ordered, shipped));
```

**Fixed**

```csharp
int ordered = 3;
int shipped = 3;
Console.WriteLine(ordered == shipped);
```

## CA2014: Do not use stackalloc in loops

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2014)

Stack memory is released only when the method returns, so a `stackalloc` in a loop grows the stack on every pass and can overflow it.

**Breaks the rule**

```csharp
for (int page = 0; page < 1000; page++)
{
    Span<byte> buffer = stackalloc byte[256];
    buffer.Fill((byte)page);
}
```

**Fixed**

```csharp
Span<byte> buffer = stackalloc byte[256];
for (int page = 0; page < 1000; page++)
{
    buffer.Fill((byte)page);
}
```

## CA2015: Do not define finalizers for types derived from MemoryManager\<T\>

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2015)

A `Span` does not keep its `MemoryManager` alive, so a finalizer can free the memory while the span is still in use. Only relevant to types that derive from `MemoryManager<T>`.

**Breaks the rule**

```csharp
using System.Buffers;

public abstract class NativeBuffer : MemoryManager<byte>
{
    ~NativeBuffer() => Dispose(false);
}
```

**Fixed**

```csharp
using System.Buffers;

public abstract class NativeBuffer : MemoryManager<byte>
{
}
```

## CA2016: Forward the 'CancellationToken' parameter to methods

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2016)

A method that receives a token but does not pass it on keeps working after the caller has cancelled. Pass `CancellationToken.None` to show that ignoring it is deliberate.

**Breaks the rule**

```csharp
public class OrderStore
{
    public async Task SaveAsync(string order, CancellationToken token)
    {
        await File.WriteAllTextAsync("order.txt", order);
    }
}
```

**Fixed**

```csharp
public class OrderStore
{
    public async Task SaveAsync(string order, CancellationToken token)
    {
        await File.WriteAllTextAsync("order.txt", order, token);
    }
}
```

## CA2017: Parameter count mismatch

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2017)

When the number of arguments differs from the number of placeholders in a log template, values are lost or left unfilled in the output.

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId, string carrier) =>
        logger.LogInformation("Shipped {OrderId} with {Carrier}", orderId);
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId, string carrier) =>
        logger.LogInformation("Shipped {OrderId} with {Carrier}", orderId, carrier);
}
```

## CA2018: 'Buffer.BlockCopy' expects the number of bytes to be copied for the 'count' argument

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2018)

`Buffer.BlockCopy` counts bytes, so passing the `Length` of an array with larger elements copies only part of it.

**Breaks the rule**

```csharp
int[] totals = [3, 5, 8];
int[] copy = new int[3];
Buffer.BlockCopy(totals, 0, copy, 0, totals.Length);
```

**Fixed**

```csharp
int[] totals = [3, 5, 8];
int[] copy = new int[3];
Buffer.BlockCopy(totals, 0, copy, 0, totals.Length * sizeof(int));
```

## CA2019: Improper 'ThreadStatic' field initialization

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2019)

The initialiser of a `[ThreadStatic]` field runs on one thread only, so every other thread sees the default value.

**Breaks the rule**

```csharp
public static class LineBuffer
{
    [ThreadStatic]
    private static List<string>? t_lines = new();

    public static List<string> Lines => t_lines!;
}
```

**Fixed**

```csharp
public static class LineBuffer
{
    [ThreadStatic]
    private static List<string>? t_lines;

    public static List<string> Lines => t_lines ??= new();
}
```

## CA2020: Prevent behavioral change

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2020)

From .NET 7 `IntPtr` and `UIntPtr` use built-in operators, so some conversions and sums that used to throw on overflow no longer do, and the reverse. Only relevant to pointer-sized arithmetic in code that predates .NET 7.

**Breaks the rule**

```csharp
public static class Handles
{
    public static int ToInt32(IntPtr handle) => (int)handle;
}
```

**Fixed**

```csharp
public static class Handles
{
    public static int ToInt32(IntPtr handle) => checked((int)handle);
}
```

## CA2021: Do not call Enumerable.Cast\<T\> or Enumerable.OfType\<T\> with incompatible types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2021)

`Cast` and `OfType` only unbox or test types, so with incompatible types `Cast` always throws and `OfType` always returns nothing. Neither performs numeric or user-defined conversions.

**Breaks the rule**

```csharp
int[] quantities = [3, 5];
IEnumerable<long> totals = quantities.Cast<long>();
Console.WriteLine(totals.Sum());
```

**Fixed**

```csharp
int[] quantities = [3, 5];
IEnumerable<long> totals = quantities.Select(quantity => (long)quantity);
Console.WriteLine(totals.Sum());
```

## CA2022: Avoid inexact read with 'Stream.Read'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2022)

`Stream.Read` may return fewer bytes than asked for, so ignoring its result leaves part of the buffer unfilled. `ReadExactly` keeps reading until the buffer is full or throws.

**Breaks the rule**

```csharp
public static class PacketReader
{
    public static byte[] ReadHeader(Stream source)
    {
        byte[] header = new byte[8];
        source.Read(header, 0, header.Length);
        return header;
    }
}
```

**Fixed**

```csharp
public static class PacketReader
{
    public static byte[] ReadHeader(Stream source)
    {
        byte[] header = new byte[8];
        source.ReadExactly(header);
        return header;
    }
}
```

## CA2023: Invalid braces in message template

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2023)

An unmatched brace makes a log message template invalid, so the message cannot be formatted. Write `{{` or `}}` for a literal brace.

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation("Shipped {OrderId", orderId);
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation("Shipped {OrderId}", orderId);
}
```

## CA2024: Do not use 'StreamReader.EndOfStream' in async methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2024)

`EndOfStream` reads synchronously when nothing is buffered, which blocks the thread inside an async method. `ReadLineAsync` returns null at the end of the stream, so the check is not needed.

**Breaks the rule**

```csharp
public static class OrderReader
{
    public static async Task PrintAsync(StreamReader reader)
    {
        while (!reader.EndOfStream)
        {
            Console.WriteLine(await reader.ReadLineAsync());
        }
    }
}
```

**Fixed**

```csharp
public static class OrderReader
{
    public static async Task PrintAsync(StreamReader reader)
    {
        while (await reader.ReadLineAsync() is { } line)
        {
            Console.WriteLine(line);
        }
    }
}
```

## CA2025: Do not pass 'IDisposable' instances into unawaited tasks

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2025)

Returning or storing a task without awaiting it lets the `using` dispose an object the task is still working with.

**Breaks the rule**

```csharp
public static class OrderReader
{
    public static Task<string> LoadAsync(string path)
    {
        using var reader = new StreamReader(path);
        return ReadAsync(reader);
    }

    private static async Task<string> ReadAsync(StreamReader reader) => await reader.ReadToEndAsync();
}
```

**Fixed**

```csharp
public static class OrderReader
{
    public static async Task<string> LoadAsync(string path)
    {
        using var reader = new StreamReader(path);
        return await ReadAsync(reader);
    }

    private static async Task<string> ReadAsync(StreamReader reader) => await reader.ReadToEndAsync();
}
```

## CA2100: Review SQL queries for security vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2100)

SQL text built from a method's arguments may carry user input, which allows SQL injection. It cannot tell safe input from unsafe, so every query that is not a compile-time constant needs a review.

**Breaks the rule**

```csharp
using Microsoft.Data.SqlClient;

public static class OrderQueries
{
    public static SqlCommand ForCustomer(SqlConnection connection, string customer)
    {
        return new SqlCommand("SELECT * FROM Orders WHERE Customer = '" + customer + "'", connection);
    }
}
```

**Fixed**

```csharp
using Microsoft.Data.SqlClient;

public static class OrderQueries
{
    public static SqlCommand ForCustomer(SqlConnection connection, string customer)
    {
        var command = new SqlCommand("SELECT * FROM Orders WHERE Customer = @customer", connection);
        command.Parameters.AddWithValue("@customer", customer);
        return command;
    }
}
```

## CA2101: Specify marshaling for P/Invoke string arguments

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2101)

Without explicit marshalling a P/Invoke string is converted to ANSI, which can silently replace characters and change, for example, a path. Only relevant to projects that declare P/Invokes.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

internal static class NativeMethods
{
    [DllImport("kernel32.dll")]
    internal static extern bool DeleteFile(string path);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

internal static class NativeMethods
{
    [DllImport("kernel32.dll", CharSet = CharSet.Unicode)]
    internal static extern bool DeleteFile(string path);
}
```

## CA2119: Seal methods that satisfy private interfaces

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2119)

An internal interface is meant to be implemented only inside its assembly, but a public type that implements it with an overridable method lets outside code replace that behaviour.

**Breaks the rule**

```csharp
internal interface IApproval
{
    bool IsApproved();
}

public class Order : IApproval
{
    public virtual bool IsApproved() => false;
}
```

**Fixed**

```csharp
internal interface IApproval
{
    bool IsApproved();
}

public class Order : IApproval
{
    public bool IsApproved() => false;
}
```

## CA2153: Do Not Catch Corrupted State Exceptions

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2153)

Swallowing a corrupted-state exception, such as an access violation, keeps a process running on damaged memory. Only relevant to .NET Framework, as .NET Core and later never pass these exceptions to managed handlers.

**Breaks the rule**

```csharp
using System.Runtime.ExceptionServices;

public static class NativeRunner
{
    [HandleProcessCorruptedStateExceptions]
    public static void Run(Action action)
    {
        try
        {
            action();
        }
        catch (Exception exception)
        {
            Console.WriteLine(exception.Message);
        }
    }
}
```

**Fixed**

```csharp
public static class NativeRunner
{
    public static void Run(Action action)
    {
        try
        {
            action();
        }
        catch (Exception exception)
        {
            Console.WriteLine(exception.Message);
        }
    }
}
```

## CA2200: Rethrow to preserve stack details

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2200)

`throw exception;` resets the stack trace to the current line and hides where the error started, whereas a bare `throw;` keeps it.

**Breaks the rule**

```csharp
try
{
    File.Delete("order.txt");
}
catch (IOException exception)
{
    Console.WriteLine(exception.Message);
    throw exception;
}
```

**Fixed**

```csharp
try
{
    File.Delete("order.txt");
}
catch (IOException exception)
{
    Console.WriteLine(exception.Message);
    throw;
}
```

## CA2201: Do not raise reserved exception types

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2201)

Throwing `Exception` forces callers to catch everything, and types such as `NullReferenceException` are reserved for the runtime. Throw a type that names the problem.

**Breaks the rule**

```csharp
public class Order
{
    public bool IsShipped { get; private set; }

    public void Ship()
    {
        if (IsShipped)
        {
            throw new Exception("The order has already shipped.");
        }

        IsShipped = true;
    }
}
```

**Fixed**

```csharp
public class Order
{
    public bool IsShipped { get; private set; }

    public void Ship()
    {
        if (IsShipped)
        {
            throw new InvalidOperationException("The order has already shipped.");
        }

        IsShipped = true;
    }
}
```

## CA2207: Initialize value type static fields inline

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2207)

A struct's static constructor does not run in every case where the struct is used, such as `default`, and it makes static access slower. Inline initialisers avoid the explicit constructor.

**Breaks the rule**

```csharp
public struct Money
{
    public static readonly string DefaultCurrency;

    static Money()
    {
        DefaultCurrency = "GBP";
    }
}
```

**Fixed**

```csharp
public struct Money
{
    public static readonly string DefaultCurrency = "GBP";
}
```

## CA2208: Instantiate argument exceptions correctly

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2208)

`ArgumentException` and its subclasses take the message and parameter name in different orders, so they are easy to swap or omit, which gives a misleading error. The name must match a parameter of the method.

**Breaks the rule**

```csharp
public static class Discounts
{
    public static decimal Apply(decimal total, decimal discount)
    {
        if (discount > total)
        {
            throw new ArgumentOutOfRangeException("The discount exceeds the total.", nameof(discount));
        }

        return total - discount;
    }
}
```

**Fixed**

```csharp
public static class Discounts
{
    public static decimal Apply(decimal total, decimal discount)
    {
        if (discount > total)
        {
            throw new ArgumentOutOfRangeException(nameof(discount), "The discount exceeds the total.");
        }

        return total - discount;
    }
}
```

## CA2211: Non-constant fields should not be visible

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2211)

Any code can change a public static field at any time, with no protection between threads. Make it constant or read-only, or expose it through a property.

**Breaks the rule**

```csharp
public static class Tax
{
    public static decimal Rate = 0.2m;
}
```

**Fixed**

```csharp
public static class Tax
{
    public static readonly decimal Rate = 0.2m;
}
```

## CA2213: Disposable fields should be disposed

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2213)

A disposable field that the type creates but never disposes leaks after the owner is disposed. Fields assigned from outside the type are mostly ignored, since the type may not own them.

**Breaks the rule**

```csharp
public sealed class OrderClient : IDisposable
{
    private readonly HttpClient _http = new();

    public void Dispose()
    {
    }
}
```

**Fixed**

```csharp
public sealed class OrderClient : IDisposable
{
    private readonly HttpClient _http = new();

    public void Dispose()
    {
        _http.Dispose();
    }
}
```

## CA2214: Do not call overridable methods in constructors

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2214)

A virtual method called from a constructor runs the derived override before the derived constructor has run, so it can see uninitialised state.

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

## CA2215: Dispose methods should call base class dispose

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2215)

An override of `Dispose` that skips `base.Dispose` leaves the base class's resources unreleased.

**Breaks the rule**

```csharp
public class LoggingStream : MemoryStream
{
    protected override void Dispose(bool disposing)
    {
        Console.WriteLine("Closed");
    }
}
```

**Fixed**

```csharp
public class LoggingStream : MemoryStream
{
    protected override void Dispose(bool disposing)
    {
        Console.WriteLine("Closed");
        base.Dispose(disposing);
    }
}
```

## CA2216: Disposable types should declare finalizer

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2216)

A disposable type that holds a raw `IntPtr`, `UIntPtr` or `HandleRef` leaks it if the caller forgets `Dispose` and there is no finalizer. A `SafeHandle` field avoids the need, and the rule reports only when the field is assigned directly from a P/Invoke.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public class NativeBuffer : IDisposable
{
    private IntPtr _memory;

    public NativeBuffer() => _memory = LocalAlloc(0, 256);

    public void Dispose()
    {
        LocalFree(_memory);
        _memory = IntPtr.Zero;
        GC.SuppressFinalize(this);
    }

    [DllImport("kernel32.dll")]
    private static extern IntPtr LocalAlloc(uint flags, nuint size);

    [DllImport("kernel32.dll")]
    private static extern IntPtr LocalFree(IntPtr memory);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public class NativeBuffer : IDisposable
{
    private IntPtr _memory;

    public NativeBuffer() => _memory = LocalAlloc(0, 256);

    ~NativeBuffer() => LocalFree(_memory);

    public void Dispose()
    {
        LocalFree(_memory);
        _memory = IntPtr.Zero;
        GC.SuppressFinalize(this);
    }

    [DllImport("kernel32.dll")]
    private static extern IntPtr LocalAlloc(uint flags, nuint size);

    [DllImport("kernel32.dll")]
    private static extern IntPtr LocalFree(IntPtr memory);
}
```

## CA2217: Do not mark enums with FlagsAttribute

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2217)

`[Flags]` values that are not powers of two, or combinations of defined ones, overlap when combined and print misleadingly. By default it checks externally visible enums only.

**Breaks the rule**

```csharp
[Flags]
public enum OrderStatus
{
    None = 0,
    Paid = 1,
    Packed = 2,
    Shipped = 5,
}
```

**Fixed**

```csharp
public enum OrderStatus
{
    None = 0,
    Paid = 1,
    Packed = 2,
    Shipped = 5,
}
```

## CA2219: Do not raise exceptions in finally clauses

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2219)

An exception thrown in a `finally` block replaces the one already in flight, which hides the original error.

**Breaks the rule**

```csharp
public static class Uploads
{
    public static void Send(Stream target, byte[] content)
    {
        try
        {
            target.Write(content);
        }
        finally
        {
            if (!target.CanWrite)
            {
                throw new InvalidOperationException("The target closed early.");
            }
        }
    }
}
```

**Fixed**

```csharp
public static class Uploads
{
    public static void Send(Stream target, byte[] content)
    {
        target.Write(content);
        if (!target.CanWrite)
        {
            throw new InvalidOperationException("The target closed early.");
        }
    }
}
```

## CA2225: Operator overloads have named alternates

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2225)

Languages without operator overloading need a named method for the same operation. Only useful to public libraries that support such languages; elsewhere it just adds members.

**Breaks the rule**

```csharp
public readonly record struct Money(decimal Amount)
{
    public static Money operator +(Money left, Money right) => new(left.Amount + right.Amount);
}
```

**Fixed**

```csharp
public readonly record struct Money(decimal Amount)
{
    public static Money operator +(Money left, Money right) => new(left.Amount + right.Amount);

    public static Money Add(Money left, Money right) => left + right;
}
```

## CA2226: Operators should have symmetrical overloads

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2226)

A type that defines one of a pair of operators, such as `<` and `>`, should define the other. The C# compiler already rejects this with error CS0216, so the rule adds nothing in C#.

**Breaks the rule**

```csharp
public readonly record struct Money(decimal Amount)
{
    public static bool operator <(Money left, Money right) => left.Amount < right.Amount;
}
```

**Fixed**

```csharp
public readonly record struct Money(decimal Amount)
{
    public static bool operator <(Money left, Money right) => left.Amount < right.Amount;

    public static bool operator >(Money left, Money right) => left.Amount > right.Amount;
}
```

## CA2227: Collection properties should be read only

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2227)

A collection property with a setter lets callers swap the whole collection rather than change its contents. An `init` setter is accepted, but the rule is noisy for DTOs and Entity Framework entities.

**Breaks the rule**

```csharp
public class Order
{
    public List<string> Lines { get; set; } = [];
}
```

**Fixed**

```csharp
public class Order
{
    public List<string> Lines { get; } = [];
}
```

## CA2231: Overload operator equals on overriding value type Equals

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2231)

A struct that overrides `Equals` without defining `==` and `!=` cannot be compared with the operators callers expect. By default it checks externally visible types only.

**Breaks the rule**

```csharp
public readonly struct Money(decimal amount)
{
    public decimal Amount { get; } = amount;

    public override bool Equals(object? obj) => obj is Money other && other.Amount == Amount;

    public override int GetHashCode() => Amount.GetHashCode();
}
```

**Fixed**

```csharp
public readonly struct Money(decimal amount)
{
    public decimal Amount { get; } = amount;

    public override bool Equals(object? obj) => obj is Money other && other.Amount == Amount;

    public override int GetHashCode() => Amount.GetHashCode();

    public static bool operator ==(Money left, Money right) => left.Equals(right);

    public static bool operator !=(Money left, Money right) => !(left == right);
}
```

## CA2234: Pass system uri objects instead of strings

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2234)

Where a method has both a string and a `Uri` overload, passing a `Uri` means the address has already been parsed and checked. Noisy in code that calls `HttpClient` with relative paths.

**Breaks the rule**

```csharp
public class OrderClient(HttpClient http)
{
    public Task<string> GetAsync() => http.GetStringAsync("https://example.com/orders");
}
```

**Fixed**

```csharp
public class OrderClient(HttpClient http)
{
    public Task<string> GetAsync() => http.GetStringAsync(new Uri("https://example.com/orders"));
}
```

## CA2235: Mark all non-serializable fields

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2235)

Serialising a `[Serializable]` type throws if it holds a field of a type that is not serialisable. Only relevant to the legacy formatter-based serialisation, such as `BinaryFormatter`.

**Breaks the rule**

```csharp
public class Customer
{
    public string Name { get; set; } = "";
}

[Serializable]
public class Order
{
    private readonly Customer _customer = new();

    public string CustomerName => _customer.Name;
}
```

**Fixed**

```csharp
[Serializable]
public class Customer
{
    public string Name { get; set; } = "";
}

[Serializable]
public class Order
{
    private readonly Customer _customer = new();

    public string CustomerName => _customer.Name;
}
```

## CA2237: Mark ISerializable types with serializable

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2237)

The runtime treats a type as serialisable only when it has `[Serializable]`, even if it implements `ISerializable`. It reports only types that list the interface themselves, so ordinary custom exceptions are not affected.

**Breaks the rule**

```csharp
using System.Runtime.Serialization;

public class Order(int id) : ISerializable
{
    public void GetObjectData(SerializationInfo info, StreamingContext context) => info.AddValue("Id", id);
}
```

**Fixed**

```csharp
using System.Runtime.Serialization;

[Serializable]
public class Order(int id) : ISerializable
{
    public void GetObjectData(SerializationInfo info, StreamingContext context) => info.AddValue("Id", id);
}
```

## CA2241: Provide correct arguments to formatting methods

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2241)

A format string whose placeholders do not match the arguments either throws a `FormatException` or silently drops a value.

**Breaks the rule**

```csharp
int orderId = 42;
Console.WriteLine(string.Format("Order {0} went to {1}", orderId));
```

**Fixed**

```csharp
int orderId = 42;
string city = "Leeds";
Console.WriteLine(string.Format("Order {0} went to {1}", orderId, city));
```

## CA2242: Test for NaN correctly

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2242)

NaN is not equal to anything, including itself, so `== double.NaN` is always false.

**Breaks the rule**

```csharp
double average = 0.0 / 0.0;
bool isMissing = average == double.NaN;
Console.WriteLine(isMissing);
```

**Fixed**

```csharp
double average = 0.0 / 0.0;
bool isMissing = double.IsNaN(average);
Console.WriteLine(isMissing);
```

## CA2243: Attribute string literals should parse correctly

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2243)

An attribute argument that should be a GUID or URL is usually only a string to the compiler, so a malformed one goes unnoticed until something parses it. It goes by the parameter name, and versions are not checked despite the documentation.

**Breaks the rule**

```csharp
[HelpPage("https://example.com/my orders")]
public class Order
{
}

[AttributeUsage(AttributeTargets.Class)]
public sealed class HelpPageAttribute(string url) : Attribute
{
    public string Url { get; } = url;
}
```

**Fixed**

```csharp
[HelpPage("https://example.com/my-orders")]
public class Order
{
}

[AttributeUsage(AttributeTargets.Class)]
public sealed class HelpPageAttribute(string url) : Attribute
{
    public string Url { get; } = url;
}
```

## CA2244: Do not duplicate indexed element initializations

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2244)

Setting the same index twice in an initialiser silently discards the first value, which usually means one key is a typo.

**Breaks the rule**

```csharp
var stock = new Dictionary<string, int>
{
    ["apple"] = 3,
    ["pear"] = 5,
    ["apple"] = 8,
};
```

**Fixed**

```csharp
var stock = new Dictionary<string, int>
{
    ["pear"] = 5,
    ["apple"] = 8,
};
```

## CA2245: Do not assign a property to itself

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2245)

Assigning a property to itself does nothing and usually means the parameter was misspelt.

**Breaks the rule**

```csharp
public class Order
{
    public Order(string customer)
    {
        Customer = Customer;
    }

    public string? Customer { get; }
}
```

**Fixed**

```csharp
public class Order
{
    public Order(string customer)
    {
        Customer = customer;
    }

    public string? Customer { get; }
}
```

## CA2246: Assigning symbol and its member in the same statement

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2246)

In `node.Next = node = other` the member is set on the old object, not the new one, which is easy to misread. Separate statements make the target clear.

**Breaks the rule**

```csharp
public class Step
{
    public Step? Next { get; set; }

    public static Step Append(Step last, Step added)
    {
        last.Next = last = added;
        return last;
    }
}
```

**Fixed**

```csharp
public class Step
{
    public Step? Next { get; set; }

    public static Step Append(Step last, Step added)
    {
        last.Next = added;
        last = added;
        return last;
    }
}
```

## CA2247: Argument passed to TaskCompletionSource constructor should be TaskCreationOptions enum instead of TaskContinuationOptions enum

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2247)

`TaskCompletionSource` also accepts any object as state, so passing `TaskContinuationOptions` by mistake compiles and the option is ignored.

**Breaks the rule**

```csharp
var shipped = new TaskCompletionSource<int>(TaskContinuationOptions.RunContinuationsAsynchronously);
shipped.SetResult(42);
```

**Fixed**

```csharp
var shipped = new TaskCompletionSource<int>(TaskCreationOptions.RunContinuationsAsynchronously);
shipped.SetResult(42);
```

## CA2248: Provide correct 'enum' argument to 'Enum.HasFlag'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2248)

`HasFlag` throws at run time when its argument is a different enum type, which the compiler does not catch. It also reports enums that lack `[Flags]`.

**Breaks the rule**

```csharp
FileAccess access = FileAccess.ReadWrite;
Console.WriteLine(access.HasFlag(FileShare.Read));
```

**Fixed**

```csharp
FileAccess access = FileAccess.ReadWrite;
Console.WriteLine(access.HasFlag(FileAccess.Read));
```

## CA2249: Consider using 'string.Contains' instead of 'string.IndexOf'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2249)

Comparing `IndexOf` with -1 or 0 to test for presence is harder to read than `Contains`, and easy to get wrong by one.

**Breaks the rule**

```csharp
string email = "sam@example.com";
bool hasAt = email.IndexOf('@') >= 0;
Console.WriteLine(hasAt);
```

**Fixed**

```csharp
string email = "sam@example.com";
bool hasAt = email.Contains('@');
Console.WriteLine(hasAt);
```

## CA2250: Use 'ThrowIfCancellationRequested'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2250)

`ThrowIfCancellationRequested` does the check and the throw in one call, and puts the token on the exception, which a hand-written version often forgets.

**Breaks the rule**

```csharp
public static class Exporter
{
    public static void Export(CancellationToken token)
    {
        if (token.IsCancellationRequested)
        {
            throw new OperationCanceledException();
        }

        Console.WriteLine("Exported");
    }
}
```

**Fixed**

```csharp
public static class Exporter
{
    public static void Export(CancellationToken token)
    {
        token.ThrowIfCancellationRequested();

        Console.WriteLine("Exported");
    }
}
```

## CA2251: Use 'string.Equals'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2251)

`string.Compare` works out an ordering that is not needed to test equality, so `string.Equals` is clearer and likely faster.

**Breaks the rule**

```csharp
string status = "Shipped";
bool isShipped = string.Compare(status, "shipped", StringComparison.OrdinalIgnoreCase) == 0;
Console.WriteLine(isShipped);
```

**Fixed**

```csharp
string status = "Shipped";
bool isShipped = string.Equals(status, "shipped", StringComparison.OrdinalIgnoreCase);
Console.WriteLine(isShipped);
```

## CA2252: This API requires opting into preview features

✅ **Enabled** at `error`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `error`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2252)

Calling an API marked `[RequiresPreviewFeatures]` without opting in is reported as an error by default, because preview APIs can change or disappear between releases. Opt in with the attribute, or for a whole project with `<EnablePreviewFeatures>true</EnablePreviewFeatures>`.

**Breaks the rule**

```csharp
using System.Runtime.Versioning;

public static class PriceEngine
{
    [RequiresPreviewFeatures]
    public static decimal Quote(decimal cost) => cost * 1.2m;
}

public class Checkout
{
    public decimal Total(decimal cost) => PriceEngine.Quote(cost);
}
```

**Fixed**

```csharp
using System.Runtime.Versioning;

public static class PriceEngine
{
    [RequiresPreviewFeatures]
    public static decimal Quote(decimal cost) => cost * 1.2m;
}

public class Checkout
{
    [RequiresPreviewFeatures]
    public decimal Total(decimal cost) => PriceEngine.Quote(cost);
}
```

## CA2253: Named placeholders should not be numeric values

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2253)

A numeric placeholder such as `{0}` in a log message template becomes a structured property named "0", which says nothing when searching logs. A named placeholder keeps the meaning.

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation("Shipped order {0}", orderId);
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation("Shipped order {OrderId}", orderId);
}
```

## CA2254: Template should be a static expression

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2254)

An interpolated or concatenated log message produces a different template on every call, so the values are not captured as properties and entries cannot be grouped by template.

**Breaks the rule**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation($"Shipped order {orderId}");
}
```

**Fixed**

```csharp
using Microsoft.Extensions.Logging;

public class OrderService(ILogger<OrderService> logger)
{
    public void Ship(int orderId) => logger.LogInformation("Shipped order {OrderId}", orderId);
}
```

## CA2255: The 'ModuleInitializer' attribute should not be used in libraries

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2255)

A module initializer in a library runs in every consuming application without being asked for, and can interfere with its startup and trimming. Only library projects are checked; application code may use the attribute.

**Breaks the rule**

```csharp
using System.Runtime.CompilerServices;

public static class CurrencyTable
{
    public static Dictionary<string, int> Decimals { get; } = [];

    [ModuleInitializer]
    public static void Initialize() => Decimals["GBP"] = 2;
}
```

**Fixed**

```csharp
public static class CurrencyTable
{
    public static Dictionary<string, int> Decimals { get; } = [];

    public static void Initialize() => Decimals["GBP"] = 2;
}
```

## CA2256: All members declared in parent interfaces must have an implementation in a DynamicInterfaceCastableImplementation-attributed interface

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2256)

An interface marked `[DynamicInterfaceCastableImplementation]` stands in as the implementation for an `IDynamicInterfaceCastable` object, so a member it leaves out has no implementation at run time. Only relevant to COM-style interop code.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public interface IPrinter
{
    void Print(string text);
}

[DynamicInterfaceCastableImplementation]
public interface IPrinterImplementation : IPrinter
{
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public interface IPrinter
{
    void Print(string text);
}

[DynamicInterfaceCastableImplementation]
public interface IPrinterImplementation : IPrinter
{
    void IPrinter.Print(string text) => Console.WriteLine(text);
}
```

## CA2257: Members defined on an interface with the 'DynamicInterfaceCastableImplementationAttribute' should be 'static'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2257)

A new instance member on an interface marked `[DynamicInterfaceCastableImplementation]` is likely to fail when called, because the object only pretends to implement the interface. Only relevant to COM-style interop code.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public interface IPrinter
{
    void Print(string text);
}

[DynamicInterfaceCastableImplementation]
public interface IPrinterImplementation : IPrinter
{
    void IPrinter.Print(string text) => WriteLine(text);

    void WriteLine(string text) => Console.WriteLine(text);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public interface IPrinter
{
    void Print(string text);
}

[DynamicInterfaceCastableImplementation]
public interface IPrinterImplementation : IPrinter
{
    void IPrinter.Print(string text) => WriteLine(this, text);

    static void WriteLine(IPrinterImplementation @this, string text) => Console.WriteLine(text);
}
```

## CA2258: Providing a 'DynamicInterfaceCastableImplementation' interface in Visual Basic is unsupported

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2258)

Visual Basic cannot write default interface members, so a Visual Basic interface marked `[DynamicInterfaceCastableImplementation]` can never provide the implementation it promises. Nothing to gain from enforcing it in a C# codebase.

**Note:** This rule only reports on Visual Basic code, so it never reports in C#; the blocks show the C# equivalent of the unsupported Visual Basic interface and the working C# version.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public interface IPrinter
{
    void Print(string text);
}

[DynamicInterfaceCastableImplementation]
public interface IPrinterImplementation : IPrinter
{
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public interface IPrinter
{
    void Print(string text);
}

[DynamicInterfaceCastableImplementation]
public interface IPrinterImplementation : IPrinter
{
    void IPrinter.Print(string text) => Console.WriteLine(text);
}
```

## CA2259: 'ThreadStatic' only affects static fields

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2259)

`[ThreadStatic]` has no effect on an instance field, so code that expects a value per thread silently shares it instead.

**Breaks the rule**

```csharp
public class RequestBuffer
{
    [ThreadStatic]
    private char[]? _characters;

    public char[] Rent() => _characters ??= new char[256];
}
```

**Fixed**

```csharp
public class RequestBuffer
{
    [ThreadStatic]
    private static char[]? _characters;

    public char[] Rent() => _characters ??= new char[256];
}
```

## CA2260: Use correct type parameter

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2260)

Generic math interfaces such as `IParsable<TSelf>` expect the implementing type itself as the type argument. Naming another type compiles, but the type then cannot be used where `T : IParsable<T>` is required.

**Breaks the rule**

```csharp
public readonly struct Metres : IParsable<int>
{
    public static int Parse(string s, IFormatProvider? provider) => int.Parse(s, provider);

    public static bool TryParse(string? s, IFormatProvider? provider, out int result) =>
        int.TryParse(s, provider, out result);
}
```

**Fixed**

```csharp
public readonly record struct Metres(int Value) : IParsable<Metres>
{
    public static Metres Parse(string s, IFormatProvider? provider) => new(int.Parse(s, provider));

    public static bool TryParse(string? s, IFormatProvider? provider, out Metres result)
    {
        bool parsed = int.TryParse(s, provider, out int value);
        result = new(value);
        return parsed;
    }
}
```

## CA2261: Do not use ConfigureAwaitOptions.SuppressThrowing with Task\<TResult\>

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2261)

`ConfigureAwaitOptions.SuppressThrowing` on a `Task<TResult>` throws `ArgumentOutOfRangeException` at run time, because a failed task has no result to return. Cast to `Task` when only completion matters.

**Breaks the rule**

```csharp
Task<string> download = File.ReadAllTextAsync("orders.json");

await download.ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);

Console.WriteLine(download.Status);
```

**Fixed**

```csharp
Task<string> download = File.ReadAllTextAsync("orders.json");

await ((Task)download).ConfigureAwait(ConfigureAwaitOptions.SuppressThrowing);

Console.WriteLine(download.Status);
```

## CA2262: Set 'MaxResponseHeadersLength' properly

- **Fixed by `dotnet format`:** no
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2262)

`MaxResponseHeadersLength` is measured in kilobytes, so a value written as a byte count allows headers 1,024 times larger than intended. Any value above 128 is reported.

**Breaks the rule**

```csharp
using HttpClientHandler handler = new()
{
    MaxResponseHeadersLength = 65536,
};
```

**Fixed**

```csharp
using HttpClientHandler handler = new()
{
    MaxResponseHeadersLength = 64,
};
```

## CA2263: Prefer generic overload when type is known

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `suggestion`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2263)

When the type is known at compile time, the generic overload is checked by the compiler and avoids the casts that a `System.Type` argument needs.

**Breaks the rule**

```csharp
bool known = Enum.IsDefined(typeof(DayOfWeek), DayOfWeek.Friday);

Console.WriteLine(known);
```

**Fixed**

```csharp
bool known = Enum.IsDefined(DayOfWeek.Friday);

Console.WriteLine(known);
```

## CA2264: Do not pass a non-nullable value to 'ArgumentNullException.ThrowIfNull'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2264)

Passing a value that can never be null, such as a non-nullable struct or a `nameof` expression, makes `ArgumentNullException.ThrowIfNull` a no-op. The code fix only deletes the call; when the wrong thing was being checked, as here, correct the argument instead.

**Breaks the rule**

```csharp
public class Invoice
{
    public void Send(string address)
    {
        ArgumentNullException.ThrowIfNull(nameof(address));
        Console.WriteLine(address);
    }
}
```

**Fixed**

```csharp
public class Invoice
{
    public void Send(string address)
    {
        ArgumentNullException.ThrowIfNull(address);
        Console.WriteLine(address);
    }
}
```

## CA2265: Do not compare Span\<T\> to 'null' or 'default'

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2265)

Comparing a span with `null` or `default` checks its address as well as its length, so an empty slice of a real buffer does not match. `IsEmpty` checks only the length.

**Breaks the rule**

```csharp
public static class CsvParser
{
    public static bool HasContent(ReadOnlySpan<char> line) => line != default;
}
```

**Fixed**

```csharp
public static class CsvParser
{
    public static bool HasContent(ReadOnlySpan<char> line) => !line.IsEmpty;
}
```

## CA2266: File-based program entry point should start with '#!'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2266)

In a file-based program (`dotnet run app.cs`) that pulls in other files with `#:include` or `#:ref`, a `#!` line marks which file is the entry point. Ordinary projects are never reported.

**Breaks the rule**

```csharp
#:include OrderImporter.cs

Console.WriteLine("Importing orders");
```

**Fixed**

```csharp
#!/usr/bin/env dotnet
#:include OrderImporter.cs

Console.WriteLine("Importing orders");
```

## CA2300: Do not use insecure deserializer BinaryFormatter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2300)

`BinaryFormatter` can be made to run arbitrary code by a crafted payload, so it must never read untrusted data. On modern .NET the compiler already reports it as obsolete (SYSLIB0011), so this rule mostly helps .NET Framework code.

**Breaks the rule**

```csharp
using System.Runtime.Serialization.Formatters.Binary;

public record Order(int Id);

public class OrderReader
{
    public Order Read(Stream stream) => (Order)new BinaryFormatter().Deserialize(stream);
}
```

**Fixed**

```csharp
using System.Text.Json;

public record Order(int Id);

public class OrderReader
{
    public Order? Read(Stream stream) => JsonSerializer.Deserialize<Order>(stream);
}
```

## CA2301: Do not call BinaryFormatter.Deserialize without first setting BinaryFormatter.Binder

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2301)

Without a `Binder`, `BinaryFormatter` creates whatever types the payload names. This is the softer alternative to CA2300, which bans the class outright: enable CA2300, or CA2301 with CA2302, but not both.

**Breaks the rule**

```csharp
using System.Runtime.Serialization;
using System.Runtime.Serialization.Formatters.Binary;

public class AllowListBinder : SerializationBinder
{
    public override Type BindToType(string assemblyName, string typeName) =>
        typeName == "System.Version" ? typeof(Version) : throw new SerializationException(typeName);
}

public class VersionReader
{
    public object Read(Stream stream)
    {
        BinaryFormatter formatter = new();
        return formatter.Deserialize(stream);
    }
}
```

**Fixed**

```csharp
using System.Runtime.Serialization;
using System.Runtime.Serialization.Formatters.Binary;

public class AllowListBinder : SerializationBinder
{
    public override Type BindToType(string assemblyName, string typeName) =>
        typeName == "System.Version" ? typeof(Version) : throw new SerializationException(typeName);
}

public class VersionReader
{
    public object Read(Stream stream)
    {
        BinaryFormatter formatter = new() { Binder = new AllowListBinder() };
        return formatter.Deserialize(stream);
    }
}
```

## CA2302: Ensure BinaryFormatter.Binder is set before calling BinaryFormatter.Deserialize

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2302)

Companion to CA2301 for the uncertain cases: the `Binder` is set on only some paths, or comes from somewhere the analyzer cannot prove is non-null.

**Breaks the rule**

```csharp
using System.Runtime.Serialization;
using System.Runtime.Serialization.Formatters.Binary;

public class AllowListBinder : SerializationBinder
{
    public override Type BindToType(string assemblyName, string typeName) =>
        typeName == "System.Version" ? typeof(Version) : throw new SerializationException(typeName);
}

public class VersionReader
{
    public object Read(Stream stream, bool restrictTypes)
    {
        BinaryFormatter formatter = new();
        if (restrictTypes)
        {
            formatter.Binder = new AllowListBinder();
        }

        return formatter.Deserialize(stream);
    }
}
```

**Fixed**

```csharp
using System.Runtime.Serialization;
using System.Runtime.Serialization.Formatters.Binary;

public class AllowListBinder : SerializationBinder
{
    public override Type BindToType(string assemblyName, string typeName) =>
        typeName == "System.Version" ? typeof(Version) : throw new SerializationException(typeName);
}

public class VersionReader
{
    public object Read(Stream stream)
    {
        BinaryFormatter formatter = new() { Binder = new AllowListBinder() };
        return formatter.Deserialize(stream);
    }
}
```

## CA2305: Do not use insecure deserializer LosFormatter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2305)

`LosFormatter` uses the same unsafe deserialization as `BinaryFormatter`, so a crafted string can run arbitrary code. Only relevant to .NET Framework, where `System.Web.UI` lives.

**Breaks the rule**

```csharp
using System.Web.UI;

public class PageStateReader
{
    public int ReadPageNumber(string state) => (int)new LosFormatter().Deserialize(state);
}
```

**Fixed**

```csharp
using System.Web.Script.Serialization;

public class PageStateReader
{
    public int ReadPageNumber(string state) => new JavaScriptSerializer().Deserialize<int>(state);
}
```

## CA2310: Do not use insecure deserializer NetDataContractSerializer

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2310)

`NetDataContractSerializer` reads type names from the payload, so untrusted data can choose which types are created. Only relevant to .NET Framework; modern .NET does not include the class.

**Breaks the rule**

```csharp
using System.Runtime.Serialization;

public class VersionReader
{
    public object Read(Stream stream)
    {
        NetDataContractSerializer serializer = new();
        return serializer.Deserialize(stream);
    }
}
```

**Fixed**

```csharp
using System.Runtime.Serialization;

public class VersionReader
{
    public object Read(Stream stream)
    {
        DataContractSerializer serializer = new(typeof(Version));
        return serializer.ReadObject(stream);
    }
}
```

## CA2311: Do not deserialize without first setting NetDataContractSerializer.Binder

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2311)

Without a `Binder`, `NetDataContractSerializer` creates whatever types the payload names. Only relevant to .NET Framework; enable CA2310, which bans the class, or CA2311 with CA2312, but not both.

**Breaks the rule**

```csharp
using System.Runtime.Serialization;

public class AllowListBinder : SerializationBinder
{
    public override Type BindToType(string assemblyName, string typeName) =>
        typeName == "System.Version" ? typeof(Version) : throw new SerializationException(typeName);
}

public class VersionReader
{
    public object Read(Stream stream)
    {
        NetDataContractSerializer serializer = new();
        return serializer.Deserialize(stream);
    }
}
```

**Fixed**

```csharp
using System.Runtime.Serialization;

public class AllowListBinder : SerializationBinder
{
    public override Type BindToType(string assemblyName, string typeName) =>
        typeName == "System.Version" ? typeof(Version) : throw new SerializationException(typeName);
}

public class VersionReader
{
    public object Read(Stream stream)
    {
        NetDataContractSerializer serializer = new() { Binder = new AllowListBinder() };
        return serializer.Deserialize(stream);
    }
}
```

## CA2312: Ensure NetDataContractSerializer.Binder is set before deserializing

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2312)

Companion to CA2311 for the uncertain cases: the `Binder` is set on only some paths, or comes from somewhere the analyzer cannot prove is non-null. Only relevant to .NET Framework.

**Breaks the rule**

```csharp
using System.Runtime.Serialization;

public class AllowListBinder : SerializationBinder
{
    public override Type BindToType(string assemblyName, string typeName) =>
        typeName == "System.Version" ? typeof(Version) : throw new SerializationException(typeName);
}

public class VersionReader
{
    public object Read(Stream stream, bool restrictTypes)
    {
        NetDataContractSerializer serializer = new();
        if (restrictTypes)
        {
            serializer.Binder = new AllowListBinder();
        }

        return serializer.Deserialize(stream);
    }
}
```

**Fixed**

```csharp
using System.Runtime.Serialization;

public class AllowListBinder : SerializationBinder
{
    public override Type BindToType(string assemblyName, string typeName) =>
        typeName == "System.Version" ? typeof(Version) : throw new SerializationException(typeName);
}

public class VersionReader
{
    public object Read(Stream stream)
    {
        NetDataContractSerializer serializer = new() { Binder = new AllowListBinder() };
        return serializer.Deserialize(stream);
    }
}
```

## CA2315: Do not use insecure deserializer ObjectStateFormatter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2315)

`ObjectStateFormatter`, the serializer behind Web Forms view state, can be made to run arbitrary code by a crafted payload. Only relevant to .NET Framework, where `System.Web.UI` lives.

**Breaks the rule**

```csharp
using System.Web.UI;

public class PageStateReader
{
    public int ReadPageNumber(string state) => (int)new ObjectStateFormatter().Deserialize(state);
}
```

**Fixed**

```csharp
using System.Web.Script.Serialization;

public class PageStateReader
{
    public int ReadPageNumber(string state) => new JavaScriptSerializer().Deserialize<int>(state);
}
```

## CA2321: Do not deserialize with JavaScriptSerializer using a SimpleTypeResolver

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2321)

`SimpleTypeResolver` lets the JSON name any .NET type to create, which untrusted input can exploit. Only relevant to .NET Framework; modern .NET does not include `JavaScriptSerializer`.

**Breaks the rule**

```csharp
using System.Web.Script.Serialization;

public class OrderReader
{
    public object Read(string json)
    {
        JavaScriptSerializer serializer = new(new SimpleTypeResolver());
        return serializer.DeserializeObject(json);
    }
}
```

**Fixed**

```csharp
using System.Web.Script.Serialization;

public class OrderReader
{
    public object Read(string json)
    {
        JavaScriptSerializer serializer = new();
        return serializer.DeserializeObject(json);
    }
}
```

## CA2322: Ensure JavaScriptSerializer is not initialized with SimpleTypeResolver before deserializing

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2322)

Companion to CA2321 for the uncertain cases: the resolver might be a `SimpleTypeResolver`, but the analyzer cannot tell. Only relevant to .NET Framework.

**Breaks the rule**

```csharp
using System.Web.Script.Serialization;

public class OrderReader
{
    public object Read(string json, JavaScriptTypeResolver resolver)
    {
        JavaScriptSerializer serializer = new(resolver);
        return serializer.DeserializeObject(json);
    }
}
```

**Fixed**

```csharp
using System.Web.Script.Serialization;

public class OrderReader
{
    public object Read(string json)
    {
        JavaScriptSerializer serializer = new();
        return serializer.DeserializeObject(json);
    }
}
```

## CA2326: Do not use TypeNameHandling values other than None

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2326)

Any Json.NET `TypeNameHandling` other than `None` lets the JSON choose which .NET types are created, which untrusted input can exploit. This is the blunt option; CA2327 to CA2330 instead allow it when a `SerializationBinder` is set.

**Breaks the rule**

```csharp
using Newtonsoft.Json;

JsonSerializerSettings settings = new() { TypeNameHandling = TypeNameHandling.Auto };

Console.WriteLine(JsonConvert.SerializeObject(new { Id = 7 }, settings));
```

**Fixed**

```csharp
using Newtonsoft.Json;

JsonSerializerSettings settings = new() { TypeNameHandling = TypeNameHandling.None };

Console.WriteLine(JsonConvert.SerializeObject(new { Id = 7 }, settings));
```

## CA2327: Do not use insecure JsonSerializerSettings

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2327)

`JsonSerializerSettings` with type names enabled and no `SerializationBinder` lets the JSON create any type. A binder restricts it to the types you expect; use this family instead of CA2326 when type names are needed.

**Breaks the rule**

```csharp
using Newtonsoft.Json;

public class OrderReader
{
    public object? Read(string json)
    {
        JsonSerializerSettings settings = new() { TypeNameHandling = TypeNameHandling.Auto };
        return JsonConvert.DeserializeObject(json, settings);
    }
}
```

**Fixed**

```csharp
using Newtonsoft.Json;
using Newtonsoft.Json.Serialization;

public class OrderReader(ISerializationBinder orderBinder)
{
    public object? Read(string json)
    {
        JsonSerializerSettings settings = new()
        {
            TypeNameHandling = TypeNameHandling.Auto,
            SerializationBinder = orderBinder,
        };
        return JsonConvert.DeserializeObject(json, settings);
    }
}
```

## CA2328: Ensure that JsonSerializerSettings are secure

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2328)

Companion to CA2327 for the uncertain cases, such as type names enabled on only some paths. It also reports a binder the analyzer cannot prove is non-null, including one injected through a constructor.

**Breaks the rule**

```csharp
using Newtonsoft.Json;

public class OrderReader
{
    public object? Read(string json, bool includeTypes)
    {
        JsonSerializerSettings settings = new();
        if (includeTypes)
        {
            settings.TypeNameHandling = TypeNameHandling.Auto;
        }

        return JsonConvert.DeserializeObject(json, settings);
    }
}
```

**Fixed**

```csharp
using Newtonsoft.Json;

public class OrderReader
{
    public object? Read(string json)
    {
        JsonSerializerSettings settings = new();
        return JsonConvert.DeserializeObject(json, settings);
    }
}
```

## CA2329: Do not deserialize with JsonSerializer using an insecure configuration

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2329)

The CA2327 check applied to `JsonSerializer`: type names enabled with no `SerializationBinder` lets the JSON create any type.

**Breaks the rule**

```csharp
using Newtonsoft.Json;

public class OrderReader
{
    public object? Read(JsonReader reader)
    {
        JsonSerializer serializer = new() { TypeNameHandling = TypeNameHandling.Auto };
        return serializer.Deserialize(reader);
    }
}
```

**Fixed**

```csharp
using Newtonsoft.Json;
using Newtonsoft.Json.Serialization;

public class OrderReader(ISerializationBinder orderBinder)
{
    public object? Read(JsonReader reader)
    {
        JsonSerializer serializer = new()
        {
            TypeNameHandling = TypeNameHandling.Auto,
            SerializationBinder = orderBinder,
        };
        return serializer.Deserialize(reader);
    }
}
```

## CA2330: Ensure that JsonSerializer has a secure configuration when deserializing

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2330)

Companion to CA2329 for the uncertain cases, such as type names enabled on only some paths. It also reports a binder the analyzer cannot prove is non-null, including one injected through a constructor.

**Breaks the rule**

```csharp
using Newtonsoft.Json;

public class OrderReader
{
    public object? Read(JsonReader reader, bool includeTypes)
    {
        JsonSerializer serializer = new();
        if (includeTypes)
        {
            serializer.TypeNameHandling = TypeNameHandling.Auto;
        }

        return serializer.Deserialize(reader);
    }
}
```

**Fixed**

```csharp
using Newtonsoft.Json;

public class OrderReader
{
    public object? Read(JsonReader reader)
    {
        JsonSerializer serializer = new();
        return serializer.Deserialize(reader);
    }
}
```

## CA2350: Do not use DataTable.ReadXml() with untrusted data

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2350)

`DataTable.ReadXml` can create types named in the XML, so untrusted input is risky. Every call is reported, including reads of trusted files and calls that pass a safe `XmlReader`.

**Breaks the rule**

```csharp
using System.Data;

public class PriceImporter
{
    public DataTable Import(string path)
    {
        DataTable prices = new("Prices");
        prices.ReadXml(path);
        return prices;
    }
}
```

**Fixed**

```csharp
using System.Xml.Serialization;

public class Price
{
    public decimal Amount { get; set; }
}

public class PriceImporter
{
    public Price[]? Import(string path)
    {
        using StreamReader reader = new(path);
        return (Price[]?)new XmlSerializer(typeof(Price[])).Deserialize(reader);
    }
}
```

## CA2351: Do not use DataSet.ReadXml() with untrusted data

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2351)

`DataSet.ReadXml` can create types named in the XML, so untrusted input is risky. Every call is reported, including reads of trusted files and calls that pass a safe `XmlReader`.

**Breaks the rule**

```csharp
using System.Data;

public class PriceImporter
{
    public DataSet Import(string path)
    {
        DataSet prices = new("Prices");
        prices.ReadXml(path);
        return prices;
    }
}
```

**Fixed**

```csharp
using System.Xml.Serialization;

public class Price
{
    public decimal Amount { get; set; }
}

public class PriceImporter
{
    public Price[]? Import(string path)
    {
        using StreamReader reader = new(path);
        return (Price[]?)new XmlSerializer(typeof(Price[])).Deserialize(reader);
    }
}
```

## CA2352: Unsafe DataSet or DataTable in serializable type can be vulnerable to remote code execution attacks

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2352)

A `[Serializable]` type holding a `DataSet` or `DataTable` can be used for remote code execution when read by `BinaryFormatter` or a similar serializer.

**Breaks the rule**

```csharp
using System.Data;

[Serializable]
public class PriceList
{
    public DataTable Prices = new();
}
```

**Fixed**

```csharp
[Serializable]
public class PriceList
{
    public decimal[] Prices = [];
}
```

## CA2353: Unsafe DataSet or DataTable in serializable type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2353)

A `DataSet` or `DataTable` member on a type marked for data contract or XML serialization is unsafe to read from untrusted input.

**Breaks the rule**

```csharp
using System.Data;
using System.Runtime.Serialization;

[DataContract]
public class PriceList
{
    [DataMember]
    public DataTable Prices { get; set; } = new();
}
```

**Fixed**

```csharp
using System.Runtime.Serialization;

[DataContract]
public class PriceList
{
    [DataMember]
    public decimal[] Prices { get; set; } = [];
}
```

## CA2354: Unsafe DataSet or DataTable in deserialized object graph can be vulnerable to remote code execution attacks

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2354)

Casting an `IFormatter` result to a type whose object graph holds a `DataSet` or `DataTable` can allow remote code execution from untrusted input. It checks the call, where CA2352 checks the type declaration.

**Breaks the rule**

```csharp
using System.Data;
using System.Runtime.Serialization.Formatters.Binary;

[Serializable]
public class PriceList
{
    public DataTable Prices = new();
}

public class PriceReader
{
    public PriceList Read(Stream stream) => (PriceList)new BinaryFormatter().Deserialize(stream);
}
```

**Fixed**

```csharp
using System.Runtime.Serialization;

[DataContract]
public class PriceList
{
    [DataMember]
    public decimal[] Prices = [];
}

public class PriceReader
{
    public PriceList Read(Stream stream) =>
        (PriceList)new DataContractSerializer(typeof(PriceList)).ReadObject(stream);
}
```

## CA2355: Unsafe DataSet or DataTable type found in deserializable object graph

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2355)

Deserializing into a type whose object graph holds a `DataSet` or `DataTable` is unsafe for untrusted input. It covers the data contract, XML, JavaScript and Json.NET serializers, but not `System.Text.Json`.

**Breaks the rule**

```csharp
using System.Data;
using Newtonsoft.Json;

public class PriceList
{
    public DataTable Prices { get; set; } = new();
}

public class PriceReader
{
    public PriceList? Read(string json) => JsonConvert.DeserializeObject<PriceList>(json);
}
```

**Fixed**

```csharp
using Newtonsoft.Json;

public class PriceList
{
    public decimal[] Prices { get; set; } = [];
}

public class PriceReader
{
    public PriceList? Read(string json) => JsonConvert.DeserializeObject<PriceList>(json);
}
```

## CA2356: Unsafe DataSet or DataTable type in web deserializable object graph

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2356)

A `DataSet` or `DataTable` parameter on a `[WebMethod]` or WCF `[OperationContract]` is deserialized straight from the request, which is unsafe for untrusted callers. ASP.NET Core endpoints are not checked.

**Breaks the rule**

```csharp
using System.Data;
using System.ServiceModel;

[ServiceContract]
public interface IPriceService
{
    [OperationContract]
    void Update(DataTable prices);
}
```

**Fixed**

```csharp
using System.ServiceModel;

[ServiceContract]
public interface IPriceService
{
    [OperationContract]
    void Update(decimal[] prices);
}
```

## CA2361: Ensure auto-generated class containing DataSet.ReadXml() is not used with untrusted data

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2361)

The CA2351 check for designer-generated `DataSet` classes, reported separately so it can be reviewed on its own. The generated code cannot be changed, so make sure the class never reads untrusted XML.

**Breaks the rule**

```csharp
using System.ComponentModel;
using System.Data;
using System.Diagnostics;
using System.Xml;

[Serializable]
[DesignerCategory("code")]
public class PriceDataSet : DataSet
{
    [DebuggerNonUserCode]
    protected override void ReadXmlSerializable(XmlReader reader) => ReadXml(reader);
}
```

**Fixed**

```csharp
public class PriceList
{
    public decimal[] Prices { get; set; } = [];
}
```

## CA2362: Unsafe DataSet or DataTable in auto-generated serializable type can be vulnerable to remote code execution attacks

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca2362)

The CA2352 check for designer-generated `DataSet` classes, reported separately so it can be reviewed on its own. The generated code cannot be changed, so make sure the class is never deserialized from untrusted data.

**Breaks the rule**

```csharp
using System.ComponentModel;
using System.Data;

[Serializable]
[DesignerCategory("code")]
public class PriceDataSet : DataSet
{
    private readonly DataTable _prices = new("Prices");

    public DataTable Prices => _prices;
}
```

**Fixed**

```csharp
public class PriceList
{
    public decimal[] Prices { get; set; } = [];
}
```

## CA3001: Review code for SQL injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3001)

Request data that reaches a SQL command's text lets a caller rewrite the query. Values are tracked from ASP.NET and ASP.NET Core requests and controller parameters, but not from minimal API handler parameters or across assemblies.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.Data.SqlClient;

public class OrdersController(SqlConnection connection) : ControllerBase
{
    [HttpGet]
    public object? Status(string id)
    {
        using SqlCommand command = new($"SELECT Status FROM Orders WHERE Id = '{id}'", connection);
        return command.ExecuteScalar();
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;
using Microsoft.Data.SqlClient;

public class OrdersController(SqlConnection connection) : ControllerBase
{
    [HttpGet]
    public object? Status(string id)
    {
        using SqlCommand command = new("SELECT Status FROM Orders WHERE Id = @id", connection);
        command.Parameters.AddWithValue("@id", id);
        return command.ExecuteScalar();
    }
}
```

## CA3002: Review code for XSS vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3002)

Request data written to the page without encoding lets an attacker inject script. The output methods it knows are all in `System.Web`, so it only reports in .NET Framework ASP.NET projects.

**Breaks the rule**

```csharp
using System.Web;

public class GreetingHandler : IHttpHandler
{
    public bool IsReusable => true;

    public void ProcessRequest(HttpContext context)
    {
        string name = context.Request.QueryString["name"];
        context.Response.Write("<p>Hello " + name + "</p>");
    }
}
```

**Fixed**

```csharp
using System.Web;

public class GreetingHandler : IHttpHandler
{
    public bool IsReusable => true;

    public void ProcessRequest(HttpContext context)
    {
        string name = context.Request.QueryString["name"];
        context.Response.Write("<p>Hello " + HttpUtility.HtmlEncode(name) + "</p>");
    }
}
```

## CA3003: Review code for file path injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3003)

Request data used in a file path lets a caller reach files outside the intended folder with `..` segments. Validating the value does not silence it (`Path.GetFileName`, `int.Parse` and even an `int` parameter still report), so expect suppressions.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

public class ReportsController : ControllerBase
{
    [HttpGet]
    public string[] Read(string name) => System.IO.File.ReadAllLines($"reports/{name}.csv");
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

public class ReportsController : ControllerBase
{
    [HttpGet]
    public string[] Read(string name)
    {
        string path = name == "sales" ? "reports/sales.csv" : "reports/stock.csv";
        return System.IO.File.ReadAllLines(path);
    }
}
```

## CA3004: Review code for information disclosure vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3004)

Writing an exception's message or stack trace to the response reveals internals that help an attacker. The output methods it knows are all in `System.Web`, so it only reports in .NET Framework ASP.NET projects.

**Breaks the rule**

```csharp
using System.Web;

public class ReportHandler : IHttpHandler
{
    public bool IsReusable => true;

    public void ProcessRequest(HttpContext context)
    {
        try
        {
            context.Response.WriteFile("report.txt");
        }
        catch (IOException exception)
        {
            context.Response.Write(exception.ToString());
        }
    }
}
```

**Fixed**

```csharp
using System.Web;

public class ReportHandler : IHttpHandler
{
    public bool IsReusable => true;

    public void ProcessRequest(HttpContext context)
    {
        try
        {
            context.Response.WriteFile("report.txt");
        }
        catch (IOException)
        {
            context.Response.Write("The report is unavailable.");
        }
    }
}
```

## CA3005: Review code for LDAP injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3005)

Request data placed in an LDAP filter or path lets a caller change what the directory query matches. The only cleaning it recognises is the AntiXSS library's LDAP encoder, so other validation still reports.

**Breaks the rule**

```csharp
using System.DirectoryServices;
using Microsoft.AspNetCore.Mvc;

public class StaffController : ControllerBase
{
    [HttpGet]
    public int Count(string team)
    {
        using DirectorySearcher searcher = new() { Filter = $"(department={team})" };
        return searcher.FindAll().Count;
    }
}
```

**Fixed**

```csharp
using System.DirectoryServices;
using Microsoft.AspNetCore.Mvc;

public class StaffController : ControllerBase
{
    [HttpGet]
    public int Count(string team)
    {
        string filter = team == "sales" ? "(department=Sales)" : "(department=Support)";
        using DirectorySearcher searcher = new() { Filter = filter };
        return searcher.FindAll().Count;
    }
}
```

## CA3006: Review code for process command injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3006)

Request data in a process name or argument string lets a caller add arguments or run other commands. Items added to `ArgumentList` are passed separately and are not reported.

**Breaks the rule**

```csharp
using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;

public class LabelsController : ControllerBase
{
    [HttpPost]
    public void Print(string title) => Process.Start("lp", $"-t {title} label.pdf");
}
```

**Fixed**

```csharp
using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;

public class LabelsController : ControllerBase
{
    [HttpPost]
    public void Print(string title)
    {
        ProcessStartInfo startInfo = new("lp");
        startInfo.ArgumentList.Add("-t");
        startInfo.ArgumentList.Add(title);
        startInfo.ArgumentList.Add("label.pdf");
        Process.Start(startInfo);
    }
}
```

## CA3007: Review code for open redirect vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3007)

Redirecting to an address taken from the request lets an attacker send users to a phishing site through a trusted link. The redirect methods it knows are all in `System.Web`, so it only reports in .NET Framework ASP.NET projects.

**Breaks the rule**

```csharp
using System.Web;

public class LoginHandler : IHttpHandler
{
    public bool IsReusable => true;

    public void ProcessRequest(HttpContext context)
    {
        string returnUrl = context.Request.QueryString["returnUrl"];
        context.Response.Redirect(returnUrl);
    }
}
```

**Fixed**

```csharp
using System.Web;

public class LoginHandler : IHttpHandler
{
    public bool IsReusable => true;

    public void ProcessRequest(HttpContext context)
    {
        string page = context.Request.QueryString["returnTo"] == "orders" ? "/orders" : "/";
        context.Response.Redirect(page);
    }
}
```

## CA3008: Review code for XPath injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3008)

Request data concatenated into an XPath query lets a caller change which nodes it returns. Parsing to a number clears the value, but an `int` action parameter is still reported.

**Breaks the rule**

```csharp
using System.Xml.XPath;
using Microsoft.AspNetCore.Mvc;

public class OrdersController(XPathNavigator orders) : ControllerBase
{
    [HttpGet]
    public string? Status(string id) =>
        orders.SelectSingleNode($"/orders/order[@id='{id}']/status")?.Value;
}
```

**Fixed**

```csharp
using System.Xml.XPath;
using Microsoft.AspNetCore.Mvc;

public class OrdersController(XPathNavigator orders) : ControllerBase
{
    [HttpGet]
    public string? Status(string id) =>
        orders.SelectSingleNode($"/orders/order[@id='{int.Parse(id)}']/status")?.Value;
}
```

## CA3009: Review code for XML injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3009)

Request data written as raw XML lets a caller add elements of their own. Setting it as text encodes it.

**Breaks the rule**

```csharp
using System.Xml;
using Microsoft.AspNetCore.Mvc;

public class NotesController : ControllerBase
{
    [HttpPost]
    public string Create(string text)
    {
        XmlElement note = new XmlDocument().CreateElement("note");
        note.InnerXml = text;
        return note.OuterXml;
    }
}
```

**Fixed**

```csharp
using System.Xml;
using Microsoft.AspNetCore.Mvc;

public class NotesController : ControllerBase
{
    [HttpPost]
    public string Create(string text)
    {
        XmlElement note = new XmlDocument().CreateElement("note");
        note.InnerText = text;
        return note.OuterXml;
    }
}
```

## CA3010: Review code for XAML injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3010)

Loading XAML from the request lets a caller create arbitrary objects, which can run code. It needs WPF and ASP.NET in the same project, so it rarely applies.

**Note:** Checked with a real .NET Framework 4.8 build instead of the usual verifier, because it needs WPF and ASP.NET references together.

**Breaks the rule**

```csharp
using System.Web;
using System.Windows.Markup;

public class ThemeLoader
{
    public object Load(HttpRequest request) => XamlReader.Load(request.InputStream);
}
```

**Fixed**

```csharp
using System.Web;
using System.Windows.Markup;

public class ThemeLoader
{
    public object Load(HttpRequest request)
    {
        string path = request.QueryString["theme"] == "dark" ? "themes/dark.xaml" : "themes/light.xaml";
        using FileStream theme = File.OpenRead(path);
        return XamlReader.Load(theme);
    }
}
```

## CA3011: Review code for DLL injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3011)

Request data used to choose an assembly lets a caller load and run code of their own.

**Breaks the rule**

```csharp
using System.Reflection;
using Microsoft.AspNetCore.Mvc;

public class PluginsController : ControllerBase
{
    [HttpPost]
    public string? Load(string path) => Assembly.LoadFrom(path).FullName;
}
```

**Fixed**

```csharp
using System.Reflection;
using Microsoft.AspNetCore.Mvc;

public class PluginsController : ControllerBase
{
    [HttpPost]
    public string? Load(string name) =>
        name == "export" ? Assembly.LoadFrom("plugins/Export.dll").FullName : null;
}
```

## CA3012: Review code for regex injection vulnerabilities

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3012)

Request data used as a regular expression lets a caller supply a pattern that takes exponential time and ties up the server. `Regex.Escape` is not recognised as making the value safe, so escaped patterns still report.

**Breaks the rule**

```csharp
using System.Text.RegularExpressions;
using Microsoft.AspNetCore.Mvc;

public class ProductsController : ControllerBase
{
    [HttpGet]
    public bool Matches(string term) => Regex.IsMatch("Blue kettle", term);
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

public class ProductsController : ControllerBase
{
    [HttpGet]
    public bool Matches(string term) => "Blue kettle".Contains(term, StringComparison.OrdinalIgnoreCase);
}
```

## CA3061: Do Not Add Schema By URL

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3061)

This `XmlSchemaCollection.Add` overload fetches the schema from a URL with DTD processing on, which can disclose local files or exhaust the server. The class is obsolete, so new code should not meet this rule.

**Breaks the rule**

```csharp
using System.Xml.Schema;

public class OrderSchemas
{
    public XmlSchemaCollection Load(string path)
    {
        XmlSchemaCollection schemas = new();
        schemas.Add("urn:orders", path);
        return schemas;
    }
}
```

**Fixed**

```csharp
using System.Xml;
using System.Xml.Schema;

public class OrderSchemas
{
    public XmlSchemaCollection Load(string path)
    {
        XmlSchemaCollection schemas = new();
        using XmlReader reader = XmlReader.Create(path);
        schemas.Add("urn:orders", reader);
        return schemas;
    }
}
```

## CA3075: Insecure DTD processing in XML

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3075)

Resolving external references while reading XML lets a document pull in local files or remote content. It only analyses .NET Framework projects, so it never reports on modern .NET.

**Breaks the rule**

```csharp
using System.Xml;

public class OrderReader
{
    public XmlDocument Read(string path)
    {
        XmlDocument order = new() { XmlResolver = new XmlUrlResolver() };
        using XmlReader reader = XmlReader.Create(path);
        order.Load(reader);
        return order;
    }
}
```

**Fixed**

```csharp
using System.Xml;

public class OrderReader
{
    public XmlDocument Read(string path)
    {
        XmlDocument order = new() { XmlResolver = null };
        using XmlReader reader = XmlReader.Create(path);
        order.Load(reader);
        return order;
    }
}
```

## CA3076: Insecure XSLT script processing

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3076)

Trusted XSLT settings combined with a URL resolver let a stylesheet run script and read external documents, so an untrusted stylesheet can run code. Unlike CA3075 and CA3077, it also reports on modern .NET.

**Breaks the rule**

```csharp
using System.Xml;
using System.Xml.Xsl;

XslCompiledTransform transform = new();
transform.Load("invoice.xslt", XsltSettings.TrustedXslt, new XmlUrlResolver());
```

**Fixed**

```csharp
using System.Xml;
using System.Xml.Xsl;

XslCompiledTransform transform = new();
transform.Load("invoice.xslt", XsltSettings.Default, null);
```

## CA3077: Insecure Processing in API Design, XmlDocument and XmlTextReader

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3077)

A class derived from `XmlDocument` or `XmlTextReader` that leaves the resolver unset passes unsafe XML handling on to every user of the class. It only analyses .NET Framework projects, so it never reports on modern .NET.

**Breaks the rule**

```csharp
using System.Xml;

public class OrderDocument : XmlDocument
{
    public string? OrderId => DocumentElement?.GetAttribute("id");
}
```

**Fixed**

```csharp
using System.Xml;

public class OrderDocument : XmlDocument
{
    public OrderDocument() => XmlResolver = null;

    public string? OrderId => DocumentElement?.GetAttribute("id");
}
```

## CA3147: Mark Verb Handlers With Validate Antiforgery Token

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca3147)

A POST action without `[ValidateAntiForgeryToken]` can be triggered by another site using the visitor's login. It only knows .NET Framework ASP.NET MVC; CA5391 is the ASP.NET Core version.

**Breaks the rule**

```csharp
using System.Web.Mvc;

public class OrdersController : Controller
{
    [HttpPost]
    public ActionResult Cancel(int id) => RedirectToAction("Index");
}
```

**Fixed**

```csharp
using System.Web.Mvc;

public class OrdersController : Controller
{
    [HttpPost]
    [ValidateAntiForgeryToken]
    public ActionResult Cancel(int id) => RedirectToAction("Index");
}
```

## CA5350: Do Not Use Weak Cryptographic Algorithms

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5350)

SHA-1, Triple DES and RIPEMD-160 are too weak to protect anything new. Reading old data or matching a legacy protocol may still need them, which calls for a suppression.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public static class InvoiceSigner
{
    public static byte[] Hash(byte[] invoice) => SHA1.HashData(invoice);
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public static class InvoiceSigner
{
    public static byte[] Hash(byte[] invoice) => SHA256.HashData(invoice);
}
```

## CA5351: Do Not Use Broken Cryptographic Algorithms

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5351)

MD5, DES and RC2 are broken, so an attacker can forge hashes or decrypt data. It also reports MD5 used as a plain checksum, where security is not the point.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public static class InvoiceSigner
{
    public static byte[] Hash(byte[] invoice) => MD5.HashData(invoice);
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public static class InvoiceSigner
{
    public static byte[] Hash(byte[] invoice) => SHA256.HashData(invoice);
}
```

## CA5358: Review cipher mode usage with cryptography experts

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5358)

Modes such as ECB and CFB are easy to misuse; ECB encrypts equal blocks to equal output and so reveals patterns. Only the `Mode` value is checked, so a call to `EncryptEcb` is not reported.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

using Aes aes = Aes.Create();
aes.Mode = CipherMode.ECB;
```

**Fixed**

```csharp
using System.Security.Cryptography;

using Aes aes = Aes.Create();
aes.Mode = CipherMode.CBC;
```

## CA5359: Do Not Disable Certificate Validation

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5359)

A certificate callback that always returns true accepts any server, so an attacker on the network can impersonate it. It covers `SslStream` and `ServicePointManager` callbacks, but not the one on `HttpClientHandler`.

**Breaks the rule**

```csharp
using System.Net.Security;
using System.Net.Sockets;

using TcpClient client = new("mail.example.com", 993);
using SslStream stream = new(client.GetStream(), false, (sender, certificate, chain, errors) => true);
```

**Fixed**

```csharp
using System.Net.Security;
using System.Net.Sockets;

using TcpClient client = new("mail.example.com", 993);
using SslStream stream = new(client.GetStream(), false, (sender, certificate, chain, errors) => errors == SslPolicyErrors.None);
```

## CA5360: Do Not Call Dangerous Methods In Deserialization

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5360)

Deserializing a `[Serializable]` type runs its callbacks, finalizer and `Dispose` with values from the payload, so a file or process call reached from there can be abused.

**Breaks the rule**

```csharp
using System.Runtime.Serialization;

[Serializable]
public class ReportCache : IDeserializationCallback
{
    public string Path = "report.tmp";

    public void OnDeserialization(object? sender) => File.Delete(Path);
}
```

**Fixed**

```csharp
[Serializable]
public class ReportCache
{
    public string Path = "report.tmp";

    public void Clear() => File.Delete(Path);
}
```

## CA5361: Do Not Disable SChannel Use of Strong Crypto

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5361)

Setting this switch to true makes .NET Framework use old, weak protocols such as SSL 3.0. The rule also reports on modern .NET, but the switch is a .NET Framework setting.

**Breaks the rule**

```csharp
AppContext.SetSwitch("Switch.System.Net.DontEnableSchUseStrongCrypto", true);
```

**Fixed**

```csharp
AppContext.SetSwitch("Switch.System.Net.DontEnableSchUseStrongCrypto", false);
```

## CA5362: Potential reference cycle in deserialized object graph

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5362)

A `[Serializable]` type that can refer back to itself may be deserialized into a cycle, which can send traversal code into an endless loop. Any tree or linked structure with the attribute is reported, so expect noise.

**Breaks the rule**

```csharp
[Serializable]
public class Category
{
    public string Name = "";
    public Category? Parent;
}
```

**Fixed**

```csharp
[Serializable]
public class Category
{
    public string Name = "";
    public string? ParentName;
}
```

## CA5363: Do Not Disable Request Validation

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5363)

`[ValidateInput(false)]` turns off the ASP.NET check that rejects markup in requests, which removes a defence against script injection. Only relevant to .NET Framework ASP.NET MVC.

**Breaks the rule**

```csharp
using System.Web.Mvc;

public class CommentsController : Controller
{
    [ValidateInput(false)]
    public ActionResult Add(string text) => Content("Saved");
}
```

**Fixed**

```csharp
using System.Web.Mvc;

public class CommentsController : Controller
{
    public ActionResult Add(string text) => Content("Saved");
}
```

## CA5364: Do Not Use Deprecated Security Protocols

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5364)

SSL 3.0, TLS 1.0 and TLS 1.1 have known weaknesses; `SystemDefault` leaves the choice to the operating system. It checks `SecurityProtocolType`, while CA5397 checks `SslProtocols`.

**Breaks the rule**

```csharp
using System.Net;

ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls11;
```

**Fixed**

```csharp
using System.Net;

ServicePointManager.SecurityProtocol = SecurityProtocolType.SystemDefault;
```

## CA5365: Do Not Disable HTTP Header Checking

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5365)

Turning off header checking lets line breaks in untrusted data add headers to a response. Only relevant to .NET Framework ASP.NET.

**Breaks the rule**

```csharp
using System.Web.Configuration;

HttpRuntimeSection section = new() { EnableHeaderChecking = false };
```

**Fixed**

```csharp
using System.Web.Configuration;

HttpRuntimeSection section = new() { EnableHeaderChecking = true };
```

## CA5366: Use XmlReader for 'DataSet.ReadXml()'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5366)

The `DataSet.ReadXml` overloads that take a path, stream or text reader may process DTDs and external references. CA2351 reports every `ReadXml` call, including the fixed one here.

**Breaks the rule**

```csharp
using System.Data;

DataSet prices = new();
prices.ReadXml("prices.xml");
```

**Fixed**

```csharp
using System.Data;
using System.Xml;

DataSet prices = new();
using XmlReader reader = XmlReader.Create("prices.xml");
prices.ReadXml(reader);
```

## CA5367: Do Not Serialize Types With Pointer Fields

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5367)

A pointer field on a `[Serializable]` type lets a crafted payload choose the address it points to.

**Breaks the rule**

```csharp
[Serializable]
public unsafe struct PixelRow
{
    public int Length;
    public byte* Data;
}
```

**Fixed**

```csharp
[Serializable]
public struct PixelRow
{
    public int Length;
    public byte[] Data;
}
```

## CA5368: Set ViewStateUserKey For Classes Derived From Page

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5368)

Without `ViewStateUserKey`, view state from one user's page can be replayed against another user. Only relevant to .NET Framework Web Forms.

**Breaks the rule**

```csharp
using System.Web.UI;

public class CheckoutPage : Page
{
    protected override void OnInit(EventArgs e)
    {
        base.OnInit(e);
    }
}
```

**Fixed**

```csharp
using System.Web.UI;

public class CheckoutPage : Page
{
    protected override void OnInit(EventArgs e)
    {
        ViewStateUserKey = Session.SessionID;
        base.OnInit(e);
    }
}
```

## CA5369: Use XmlReader for 'XmlSerializer.Deserialize()'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5369)

The `XmlSerializer.Deserialize` overloads that take a stream or text reader may process DTDs and external references. An `XmlReader` prohibits DTDs by default.

**Breaks the rule**

```csharp
using System.Xml.Serialization;

public class PriceReader
{
    public object? Read(Stream stream) => new XmlSerializer(typeof(decimal[])).Deserialize(stream);
}
```

**Fixed**

```csharp
using System.Xml;
using System.Xml.Serialization;

public class PriceReader
{
    public object? Read(Stream stream)
    {
        using XmlReader reader = XmlReader.Create(stream);
        return new XmlSerializer(typeof(decimal[])).Deserialize(reader);
    }
}
```

## CA5370: Use XmlReader for XmlValidatingReader constructor

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5370)

The `XmlValidatingReader` constructors that take a stream or string may process DTDs and external references. The class is obsolete, so new code should not meet this rule.

**Breaks the rule**

```csharp
using System.Xml;

public class OrderReader
{
    public XmlReader Open(Stream stream) =>
        new XmlValidatingReader(stream, XmlNodeType.Document, null);
}
```

**Fixed**

```csharp
using System.Xml;

public class OrderReader
{
    public XmlReader Open(Stream stream) =>
        new XmlValidatingReader(XmlReader.Create(stream));
}
```

## CA5371: Use XmlReader for 'XmlSchema.Read()'

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5371)

The `XmlSchema.Read` overloads that take a stream or text reader may process DTDs and external references.

**Breaks the rule**

```csharp
using System.Xml.Schema;

public class SchemaLoader
{
    public XmlSchema? Load(Stream stream) => XmlSchema.Read(stream, null);
}
```

**Fixed**

```csharp
using System.Xml;
using System.Xml.Schema;

public class SchemaLoader
{
    public XmlSchema? Load(Stream stream)
    {
        using XmlReader reader = XmlReader.Create(stream);
        return XmlSchema.Read(reader, null);
    }
}
```

## CA5372: Use XmlReader for XPathDocument constructor

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5372)

The `XPathDocument` constructors that take a path, stream or text reader may process DTDs and external references.

**Breaks the rule**

```csharp
using System.Xml.XPath;

XPathDocument orders = new("orders.xml");
```

**Fixed**

```csharp
using System.Xml;
using System.Xml.XPath;

using XmlReader reader = XmlReader.Create("orders.xml");
XPathDocument orders = new(reader);
```

## CA5373: Do not use obsolete key derivation function

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5373)

`PasswordDeriveBytes` uses the outdated PBKDF1 algorithm, and `Rfc2898DeriveBytes.CryptDeriveKey` ignores the salt and iteration count. PBKDF2 with SHA-2 replaces both.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public static class BackupKey
{
    public static byte[] Derive(string password, byte[] salt)
    {
        using PasswordDeriveBytes derive = new(password, salt);
        return derive.GetBytes(32);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public static class BackupKey
{
    public static byte[] Derive(string password, byte[] salt) =>
        Rfc2898DeriveBytes.Pbkdf2(password, salt, 600_000, HashAlgorithmName.SHA256, 32);
}
```

## CA5374: Do Not Use XslTransform

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5374)

`XslTransform` does not restrict dangerous external references in a stylesheet. It is obsolete, and `XslCompiledTransform` replaces it.

**Breaks the rule**

```csharp
using System.Xml.Xsl;

XslTransform transform = new();
transform.Load("invoice.xslt");
```

**Fixed**

```csharp
using System.Xml.Xsl;

XslCompiledTransform transform = new();
transform.Load("invoice.xslt");
```

## CA5375: Do Not Use Account Shared Access Signature

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5375)

An account-level signature grants broad access to the storage account, while a service-level one can be limited to a single file. It only knows the retired WindowsAzure.Storage package, not `Azure.Storage.Blobs`.

**Note:** Checked with a real build instead of the usual verifier, because it needs the WindowsAzure.Storage package.

**Breaks the rule**

```csharp
using Microsoft.WindowsAzure.Storage;

public class InvoiceLinks
{
    public string Create(CloudStorageAccount account) =>
        account.GetSharedAccessSignature(new SharedAccessAccountPolicy
        {
            Permissions = SharedAccessAccountPermissions.Read,
            Services = SharedAccessAccountServices.Blob,
            Protocols = SharedAccessProtocol.HttpsOnly,
        });
}
```

**Fixed**

```csharp
using Microsoft.WindowsAzure.Storage;
using Microsoft.WindowsAzure.Storage.Blob;

public class InvoiceLinks
{
    public string Create(CloudBlockBlob invoice) =>
        invoice.GetSharedAccessSignature(null, null, "invoice-readers", SharedAccessProtocol.HttpsOnly, null);
}
```

## CA5376: Use SharedAccessProtocol HttpsOnly

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5376)

A signed link that also works over plain HTTP can be read and reused by anyone on the network path. It only knows the retired WindowsAzure.Storage package, not `Azure.Storage.Blobs`.

**Note:** Checked with a real build instead of the usual verifier, because it needs the WindowsAzure.Storage package.

**Breaks the rule**

```csharp
using Microsoft.WindowsAzure.Storage;
using Microsoft.WindowsAzure.Storage.Blob;

public class InvoiceLinks
{
    public string Create(CloudBlockBlob invoice) =>
        invoice.GetSharedAccessSignature(null, null, "invoice-readers", SharedAccessProtocol.HttpsOrHttp, null);
}
```

**Fixed**

```csharp
using Microsoft.WindowsAzure.Storage;
using Microsoft.WindowsAzure.Storage.Blob;

public class InvoiceLinks
{
    public string Create(CloudBlockBlob invoice) =>
        invoice.GetSharedAccessSignature(null, null, "invoice-readers", SharedAccessProtocol.HttpsOnly, null);
}
```

## CA5377: Use Container Level Access Policy

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5377)

A signed link made without a container access policy cannot be revoked on its own before it expires. It only knows the retired WindowsAzure.Storage package, not `Azure.Storage.Blobs`.

**Note:** Checked with a real build instead of the usual verifier, because it needs the WindowsAzure.Storage package.

**Breaks the rule**

```csharp
using Microsoft.WindowsAzure.Storage;
using Microsoft.WindowsAzure.Storage.Blob;

public class InvoiceLinks
{
    public string Create(CloudBlockBlob invoice)
    {
        SharedAccessBlobPolicy policy = new() { Permissions = SharedAccessBlobPermissions.Read };
        return invoice.GetSharedAccessSignature(policy, null, null, SharedAccessProtocol.HttpsOnly, null);
    }
}
```

**Fixed**

```csharp
using Microsoft.WindowsAzure.Storage;
using Microsoft.WindowsAzure.Storage.Blob;

public class InvoiceLinks
{
    public string Create(CloudBlockBlob invoice) =>
        invoice.GetSharedAccessSignature(null, null, "invoice-readers", SharedAccessProtocol.HttpsOnly, null);
}
```

## CA5378: Do not disable ServicePointManagerSecurityProtocols

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5378)

Setting this switch to true limits WCF on .NET Framework to TLS 1.0, which is insecure. The rule also reports on modern .NET, but the switch is a .NET Framework setting.

**Breaks the rule**

```csharp
AppContext.SetSwitch("Switch.System.ServiceModel.DisableUsingServicePointManagerSecurityProtocols", true);
```

**Fixed**

```csharp
AppContext.SetSwitch("Switch.System.ServiceModel.DisableUsingServicePointManagerSecurityProtocols", false);
```

## CA5379: Ensure Key Derivation Function algorithm is sufficiently strong

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5379)

`Rfc2898DeriveBytes` with SHA-1 or MD5 makes a weaker key than SHA-256 or above. The static `Rfc2898DeriveBytes.Pbkdf2` method, which modern .NET recommends, is not checked.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public static class BackupKey
{
    public static byte[] Derive(string password, byte[] salt)
    {
        using Rfc2898DeriveBytes derive = new(password, salt, 600_000, HashAlgorithmName.SHA1);
        return derive.GetBytes(32);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public static class BackupKey
{
    public static byte[] Derive(string password, byte[] salt)
    {
        using Rfc2898DeriveBytes derive = new(password, salt, 600_000, HashAlgorithmName.SHA256);
        return derive.GetBytes(32);
    }
}
```

## CA5380: Do Not Add Certificates To Root Store

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5380)

A certificate added to the trusted root store can vouch for any site, so a stolen or careless one undermines every connection from the machine.

**Breaks the rule**

```csharp
using System.Security.Cryptography.X509Certificates;

public class CertificateInstaller
{
    public void Install(X509Certificate2 certificate)
    {
        using X509Store store = new(StoreName.Root);
        store.Open(OpenFlags.ReadWrite);
        store.Add(certificate);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography.X509Certificates;

public class CertificateInstaller
{
    public void Install(X509Certificate2 certificate)
    {
        using X509Store store = new(StoreName.My);
        store.Open(OpenFlags.ReadWrite);
        store.Add(certificate);
    }
}
```

## CA5381: Ensure Certificates Are Not Added To Root Store

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5381)

Companion to CA5380 for the uncertain cases: the store might be the trusted root store on some paths.

**Breaks the rule**

```csharp
using System.Security.Cryptography.X509Certificates;

public class CertificateInstaller
{
    public void Install(X509Certificate2 certificate, bool trustAsRoot)
    {
        StoreName name = StoreName.My;
        if (trustAsRoot)
        {
            name = StoreName.Root;
        }

        using X509Store store = new(name);
        store.Open(OpenFlags.ReadWrite);
        store.Add(certificate);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography.X509Certificates;

public class CertificateInstaller
{
    public void Install(X509Certificate2 certificate)
    {
        using X509Store store = new(StoreName.My);
        store.Open(OpenFlags.ReadWrite);
        store.Add(certificate);
    }
}
```

## CA5382: Use Secure Cookies In ASP.NET Core

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5382)

A cookie without `Secure` can be sent over plain HTTP, where it can be read. Not worth relying on: current ASP.NET Core code does not trigger it.

**Note:** On modern ASP.NET Core this never reports ordinary `Response.Cookies.Append` calls, because it looks for a concrete cookie class rather than the `IResponseCookies` interface.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Http;

public class BasketCookie
{
    public void Write(HttpResponse response, string basketId)
    {
        CookieOptions options = new() { Secure = false };
        response.Cookies.Append("basket", basketId, options);
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Http;

public class BasketCookie
{
    public void Write(HttpResponse response, string basketId)
    {
        CookieOptions options = new() { Secure = true };
        response.Cookies.Append("basket", basketId, options);
    }
}
```

## CA5383: Ensure Use Secure Cookies In ASP.NET Core

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5383)

Companion to CA5382 for the uncertain cases, such as `Secure` set on only some paths. Not worth relying on: current ASP.NET Core code does not trigger it.

**Note:** On modern ASP.NET Core this never reports ordinary `Response.Cookies.Append` calls, because it looks for a concrete cookie class rather than the `IResponseCookies` interface.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Http;

public class BasketCookie
{
    public void Write(HttpResponse response, string basketId, bool isHttps)
    {
        CookieOptions options = new();
        if (isHttps)
        {
            options.Secure = true;
        }

        response.Cookies.Append("basket", basketId, options);
    }
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Http;

public class BasketCookie
{
    public void Write(HttpResponse response, string basketId)
    {
        CookieOptions options = new() { Secure = true };
        response.Cookies.Append("basket", basketId, options);
    }
}
```

## CA5384: Do Not Use Digital Signature Algorithm (DSA)

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5384)

DSA is too weak for new signatures. It reports returning a DSA object or creating one with `new`, but not `DSA.Create()` assigned to a local variable.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public class InvoiceSigner
{
    public DSA CreateKey() => DSA.Create(2048);
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public class InvoiceSigner
{
    public ECDsa CreateKey() => ECDsa.Create(ECCurve.NamedCurves.nistP256);
}
```

## CA5385: Use Rivest-Shamir-Adleman (RSA) Algorithm With Sufficient Key Size

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5385)

An RSA key shorter than 2048 bits can be broken with enough computing power. It checks constructors, but not `RSA.Create(1024)` or the `KeySize` property, which is how modern code sets the size.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

using RSA key = new RSACryptoServiceProvider(1024);
```

**Fixed**

```csharp
using System.Security.Cryptography;

using RSA key = new RSACryptoServiceProvider(2048);
```

## CA5386: Avoid hardcoding SecurityProtocolType value

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5386)

Naming TLS 1.2 or 1.3 ties the program to that version even after it becomes unsafe; older versions are reported by CA5364 instead. `ServicePointManager` is obsolete on modern .NET, where CA5398 is the more useful check.

**Breaks the rule**

```csharp
using System.Net;

ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12;
```

**Fixed**

```csharp
using System.Net;

ServicePointManager.SecurityProtocol = SecurityProtocolType.SystemDefault;
```

## CA5387: Do Not Use Weak Key Derivation Function With Insufficient Iteration Count

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5387)

Too few iterations make a password-derived key quick to guess; this rule asks for at least 100,000. The static `Rfc2898DeriveBytes.Pbkdf2` method, which modern .NET recommends, is not checked.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public static class BackupKey
{
    public static byte[] Derive(string password, byte[] salt)
    {
        using Rfc2898DeriveBytes derive = new(password, salt, 1_000, HashAlgorithmName.SHA256);
        return derive.GetBytes(32);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public static class BackupKey
{
    public static byte[] Derive(string password, byte[] salt)
    {
        using Rfc2898DeriveBytes derive = new(password, salt, 600_000, HashAlgorithmName.SHA256);
        return derive.GetBytes(32);
    }
}
```

## CA5388: Ensure Sufficient Iteration Count When Using Weak Key Derivation Function

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5388)

Companion to CA5387 for the uncertain cases, where the iteration count is too low on only some paths. A count passed in as a parameter is not reported.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public static class BackupKey
{
    public static byte[] Derive(string password, byte[] salt, bool legacy)
    {
        int iterations = 600_000;
        if (legacy)
        {
            iterations = 1_000;
        }

        using Rfc2898DeriveBytes derive = new(password, salt, iterations, HashAlgorithmName.SHA256);
        return derive.GetBytes(32);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public static class BackupKey
{
    public static byte[] Derive(string password, byte[] salt)
    {
        using Rfc2898DeriveBytes derive = new(password, salt, 600_000, HashAlgorithmName.SHA256);
        return derive.GetBytes(32);
    }
}
```

## CA5389: Do Not Add Archive Item's Path To The Target File System Path

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5389)

An archive entry can be named with `..` segments, so using its path directly lets the archive write outside the target folder.

**Breaks the rule**

```csharp
using System.IO.Compression;

public class PhotoImporter
{
    public void Extract(ZipArchiveEntry entry, string folder)
    {
        string path = Path.Combine(folder, entry.FullName);
        entry.ExtractToFile(path);
    }
}
```

**Fixed**

```csharp
using System.IO.Compression;

public class PhotoImporter
{
    public void Extract(ZipArchiveEntry entry, string folder)
    {
        string path = Path.Combine(folder, Path.GetFileName(entry.FullName));
        entry.ExtractToFile(path);
    }
}
```

## CA5390: Do not hard-code encryption key

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5390)

An encryption key in source code can be read by anyone with the repository or the compiled file. Detection is partial: a `u8` literal or a 32-byte key written as Base64 is missed.

**Breaks the rule**

```csharp
using System.Security.Cryptography;
using System.Text;

public class NoteEncryptor
{
    public Aes Create()
    {
        Aes aes = Aes.Create();
        aes.Key = Encoding.UTF8.GetBytes("k3y-for-invoices");
        return aes;
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public class NoteEncryptor(byte[] key)
{
    public Aes Create()
    {
        Aes aes = Aes.Create();
        aes.Key = key;
        return aes;
    }
}
```

## CA5391: Use antiforgery tokens in ASP.NET Core MVC controllers

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5391)

A POST, PUT, PATCH or DELETE action without an antiforgery check can be triggered by another site using the visitor's login. It only reports when the project already uses an antiforgery attribute somewhere, and by default only on classes derived from `Controller`.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

public class OrdersController : Controller
{
    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Create(string item) => RedirectToAction("Index");

    [HttpPost]
    public IActionResult Cancel(int id) => RedirectToAction("Index");
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

public class OrdersController : Controller
{
    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Create(string item) => RedirectToAction("Index");

    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Cancel(int id) => RedirectToAction("Index");
}
```

## CA5392: Use DefaultDllImportSearchPaths attribute for P/Invokes

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5392)

Without the attribute, Windows searches several folders for the native library, including the current directory, where an attacker could plant one. It covers both `DllImport` and `LibraryImport`.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public static class NativeMethods
{
    [DllImport("user32.dll")]
    public static extern bool MessageBeep(uint type);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public static class NativeMethods
{
    [DllImport("user32.dll")]
    [DefaultDllImportSearchPaths(DllImportSearchPath.System32)]
    public static extern bool MessageBeep(uint type);
}
```

## CA5393: Do not use unsafe DllImportSearchPath value

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5393)

`AssemblyDirectory` and similar values search folders an attacker may be able to write to. Libraries that ship their own native files next to the assembly need `AssemblyDirectory`, so they will have to suppress it.

**Breaks the rule**

```csharp
using System.Runtime.InteropServices;

public static class NativeMethods
{
    [DllImport("user32.dll")]
    [DefaultDllImportSearchPaths(DllImportSearchPath.AssemblyDirectory)]
    public static extern bool MessageBeep(uint type);
}
```

**Fixed**

```csharp
using System.Runtime.InteropServices;

public static class NativeMethods
{
    [DllImport("user32.dll")]
    [DefaultDllImportSearchPaths(DllImportSearchPath.System32)]
    public static extern bool MessageBeep(uint type);
}
```

## CA5394: Do not use insecure randomness

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5394)

`Random` is predictable, so tokens or passwords made with it can be guessed. It reports every use, including harmless ones such as shuffling or jitter.

**Breaks the rule**

```csharp
int code = Random.Shared.Next(100_000, 1_000_000);

Console.WriteLine($"Your sign-in code is {code}");
```

**Fixed**

```csharp
using System.Security.Cryptography;

int code = RandomNumberGenerator.GetInt32(100_000, 1_000_000);

Console.WriteLine($"Your sign-in code is {code}");
```

## CA5395: Miss HttpVerb attribute for action methods

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5395)

An action with no HTTP verb attribute also accepts GET, which antiforgery checks do not cover. Like CA5391, it only reports when the project already uses an antiforgery attribute somewhere, and by default only on classes derived from `Controller`.

**Breaks the rule**

```csharp
using Microsoft.AspNetCore.Mvc;

public class OrdersController : Controller
{
    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Create(string item) => RedirectToAction("Index");

    public IActionResult Details(int id) => View(id);
}
```

**Fixed**

```csharp
using Microsoft.AspNetCore.Mvc;

public class OrdersController : Controller
{
    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Create(string item) => RedirectToAction("Index");

    [HttpGet]
    public IActionResult Details(int id) => View(id);
}
```

## CA5396: Set HttpOnly to true for HttpCookie

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5396)

A cookie without `HttpOnly` can be read by injected script. It checks `System.Web.HttpCookie`, so it only applies to .NET Framework ASP.NET.

**Breaks the rule**

```csharp
using System.Web;

HttpCookie cookie = new("session", "a1b2c3");
cookie.HttpOnly = false;
```

**Fixed**

```csharp
using System.Web;

HttpCookie cookie = new("session", "a1b2c3");
cookie.HttpOnly = true;
```

## CA5397: Do not use deprecated SslProtocols values

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** no
- **Vendor default:** `silent`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5397)

SSL 3.0, TLS 1.0 and TLS 1.1 have known weaknesses; `None` lets the operating system choose. On modern .NET the compiler also marks these TLS versions as obsolete (SYSLIB0039).

**Breaks the rule**

```csharp
using System.Security.Authentication;

using HttpClientHandler handler = new() { SslProtocols = SslProtocols.Tls11 };
```

**Fixed**

```csharp
using System.Security.Authentication;

using HttpClientHandler handler = new() { SslProtocols = SslProtocols.None };
```

## CA5398: Avoid hardcoded SslProtocols values

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5398)

Naming TLS 1.2 or 1.3 ties the program to that version even after it becomes unsafe. `None` lets the operating system choose.

**Breaks the rule**

```csharp
using System.Security.Authentication;

using HttpClientHandler handler = new() { SslProtocols = SslProtocols.Tls12 };
```

**Fixed**

```csharp
using System.Security.Authentication;

using HttpClientHandler handler = new() { SslProtocols = SslProtocols.None };
```

## CA5399: HttpClients should enable certificate revocation list checks

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5399)

Without the setting, a server certificate that has been revoked is still accepted. It only checks a `HttpClientHandler` or `WinHttpHandler` passed to `HttpClient`, so `new HttpClient()` and `SocketsHttpHandler` are not reported.

**Breaks the rule**

```csharp
using HttpClientHandler handler = new();
using HttpClient client = new(handler);

Console.WriteLine(await client.GetStringAsync("https://example.com/prices"));
```

**Fixed**

```csharp
using HttpClientHandler handler = new() { CheckCertificateRevocationList = true };
using HttpClient client = new(handler);

Console.WriteLine(await client.GetStringAsync("https://example.com/prices"));
```

## CA5400: Ensure HttpClient certificate revocation list check is not disabled

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5400)

Companion to CA5399 for the uncertain cases, where revocation checking is turned on for only some paths.

**Breaks the rule**

```csharp
public class PriceClient
{
    public HttpClient Create(bool checkRevocation)
    {
        HttpClientHandler handler = new();
        if (checkRevocation)
        {
            handler.CheckCertificateRevocationList = true;
        }

        return new HttpClient(handler);
    }
}
```

**Fixed**

```csharp
public class PriceClient
{
    public HttpClient Create()
    {
        HttpClientHandler handler = new() { CheckCertificateRevocationList = true };
        return new HttpClient(handler);
    }
}
```

## CA5401: Do not use CreateEncryptor with non-default IV

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5401)

Reusing an initialization vector (IV) lets an attacker spot repeated messages. Every `CreateEncryptor(key, iv)` call is reported, even when the IV is freshly random, but `EncryptCbc` is not.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public class NoteEncryptor
{
    public ICryptoTransform Create(byte[] key, byte[] iv)
    {
        using Aes aes = Aes.Create();
        return aes.CreateEncryptor(key, iv);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public class NoteEncryptor
{
    public ICryptoTransform Create(byte[] key)
    {
        using Aes aes = Aes.Create();
        aes.Key = key;
        return aes.CreateEncryptor();
    }
}
```

## CA5402: Use CreateEncryptor with the default IV

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5402)

Companion to CA5401 for the uncertain cases, where the IV is replaced on only some paths. It needs the algorithm to be created with `new`, so code using `Aes.Create()` is not reported.

**Breaks the rule**

```csharp
using System.Security.Cryptography;

public class NoteEncryptor
{
    public ICryptoTransform Create(byte[] iv, bool reuseIv)
    {
        using AesCng aes = new();
        if (reuseIv)
        {
            aes.IV = iv;
        }

        return aes.CreateEncryptor();
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography;

public class NoteEncryptor
{
    public ICryptoTransform Create()
    {
        using AesCng aes = new();
        return aes.CreateEncryptor();
    }
}
```

## CA5403: Do not hard-code certificate

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5403)

A certificate in source code can be read by anyone with the repository or the compiled file, and replacing it means a new release.

**Breaks the rule**

```csharp
using System.Security.Cryptography.X509Certificates;

public class CertificateLoader
{
    public X509Certificate2 Load()
    {
        byte[] data = Convert.FromBase64String("MIIC3jCCAcagAwIBAgIQ");
        return new X509Certificate2(data);
    }
}
```

**Fixed**

```csharp
using System.Security.Cryptography.X509Certificates;

public class CertificateLoader
{
    public X509Certificate2 Load(string path) => X509CertificateLoader.LoadCertificateFromFile(path);
}
```

## CA5404: Do not disable token validation checks

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5404)

Turning off the audience, issuer, lifetime or expiry check lets a service accept tokens that were not meant for it or have run out.

**Breaks the rule**

```csharp
using Microsoft.IdentityModel.Tokens;

public static class TokenSettings
{
    public static TokenValidationParameters Create() => new()
    {
        ValidIssuer = "https://login.example.com",
        ValidAudience = "orders-api",
        ValidateAudience = false,
    };
}
```

**Fixed**

```csharp
using Microsoft.IdentityModel.Tokens;

public static class TokenSettings
{
    public static TokenValidationParameters Create() => new()
    {
        ValidIssuer = "https://login.example.com",
        ValidAudience = "orders-api",
        ValidateAudience = true,
    };
}
```

## CA5405: Do not always skip token validation in delegates

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://learn.microsoft.com/dotnet/fundamentals/code-analysis/quality-rules/ca5405)

A lifetime or audience validator that always returns true skips the check it replaces, so expired or unrelated tokens are accepted.

**Breaks the rule**

```csharp
using Microsoft.IdentityModel.Tokens;

public static class TokenSettings
{
    public static TokenValidationParameters Create() => new()
    {
        ValidIssuer = "https://login.example.com",
        ValidAudience = "orders-api",
        LifetimeValidator = (notBefore, expires, token, parameters) => true,
    };
}
```

**Fixed**

```csharp
using Microsoft.IdentityModel.Tokens;

public static class TokenSettings
{
    public static TokenValidationParameters Create() => new()
    {
        ValidIssuer = "https://login.example.com",
        ValidAudience = "orders-api",
        LifetimeValidator = (notBefore, expires, token, parameters) => expires > DateTime.UtcNow,
    };
}
```

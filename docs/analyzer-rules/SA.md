# SA rules

<!-- source:start -->
Describes **StyleCop.Analyzers 1.3.180**.
<!-- source:end -->

The rules of `StyleCop.Analyzers`, which this package carries. The `SX` rules are StyleCop's own alternatives to some `SA` rules. `dotnet format analyzers` applies the fixes.

[About these documents](README.md)

<!-- index:start -->
37 of 202 rules are enabled.

| Rule | Title | Enabled | Fixed by `dotnet format` | Vendor default |
|---|---|---|---|---|
| [SA0001](#sa0001-xml-comment-analysis-disabled) | XML comment analysis disabled |  |  | `warning` |
| [SA0002](#sa0002-invalid-settings-file) | Invalid settings file |  |  | `warning` |
| [SA1000](#sa1000-keywords-should-be-spaced-correctly) | Keywords should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1001](#sa1001-commas-should-be-spaced-correctly) | Commas should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1002](#sa1002-semicolons-should-be-spaced-correctly) | Semicolons should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1003](#sa1003-symbols-should-be-spaced-correctly) | Symbols should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1004](#sa1004-documentation-lines-should-begin-with-single-space) | Documentation lines should begin with single space | ✅ `warning` | yes | `warning` |
| [SA1005](#sa1005-single-line-comments-should-begin-with-single-space) | Single line comments should begin with single space | ✅ `warning` | yes | `warning` |
| [SA1006](#sa1006-preprocessor-keywords-should-not-be-preceded-by-space) | Preprocessor keywords should not be preceded by space | ✅ `warning` | yes | `warning` |
| [SA1007](#sa1007-operator-keyword-should-be-followed-by-space) | Operator keyword should be followed by space | ✅ `warning` | yes | `warning` |
| [SA1008](#sa1008-opening-parenthesis-should-be-spaced-correctly) | Opening parenthesis should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1009](#sa1009-closing-parenthesis-should-be-spaced-correctly) | Closing parenthesis should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1010](#sa1010-opening-square-brackets-should-be-spaced-correctly) | Opening square brackets should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1011](#sa1011-closing-square-brackets-should-be-spaced-correctly) | Closing square brackets should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1012](#sa1012-opening-braces-should-be-spaced-correctly) | Opening braces should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1013](#sa1013-closing-braces-should-be-spaced-correctly) | Closing braces should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1014](#sa1014-opening-generic-brackets-should-be-spaced-correctly) | Opening generic brackets should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1015](#sa1015-closing-generic-brackets-should-be-spaced-correctly) | Closing generic brackets should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1016](#sa1016-opening-attribute-brackets-should-be-spaced-correctly) | Opening attribute brackets should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1017](#sa1017-closing-attribute-brackets-should-be-spaced-correctly) | Closing attribute brackets should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1018](#sa1018-nullable-type-symbols-should-be-spaced-correctly) | Nullable type symbols should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1019](#sa1019-member-access-symbols-should-be-spaced-correctly) | Member access symbols should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1020](#sa1020-increment-decrement-symbols-should-be-spaced-correctly) | Increment decrement symbols should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1021](#sa1021-negative-signs-should-be-spaced-correctly) | Negative signs should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1022](#sa1022-positive-signs-should-be-spaced-correctly) | Positive signs should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1023](#sa1023-dereference-and-access-of-symbols-should-be-spaced-correctly) | Dereference and access of symbols should be spaced correctly | ✅ `warning` | yes | `warning` |
| [SA1024](#sa1024-colons-should-be-spaced-correctly) | Colons Should Be Spaced Correctly | ✅ `warning` | yes | `warning` |
| [SA1025](#sa1025-code-should-not-contain-multiple-whitespace-in-a-row) | Code should not contain multiple whitespace in a row | ✅ `warning` | yes | `warning` |
| [SA1026](#sa1026-code-should-not-contain-space-after-new-or-stackalloc-keyword-in-implicitly-typed-array-allocation) | Code should not contain space after new or stackalloc keyword in implicitly typed array allocation | ✅ `warning` | yes | `warning` |
| [SA1027](#sa1027-use-tabs-correctly) | Use tabs correctly | ✅ `warning` | yes | `warning` |
| [SA1028](#sa1028-code-should-not-contain-trailing-whitespace) | Code should not contain trailing whitespace | ✅ `warning` | yes | `warning` |
| [SA1100](#sa1100-do-not-prefix-calls-with-base-unless-local-implementation-exists) | Do not prefix calls with base unless local implementation exists | ✅ `warning` | yes | `warning` |
| [SA1101](#sa1101-prefix-local-calls-with-this) | Prefix local calls with this | ⛔ by [IDE0003](IDE.md#ide0003-remove-this-qualification) | yes | `warning` |
| [SA1102](#sa1102-query-clause-should-follow-previous-clause) | Query clause should follow previous clause |  | yes | `warning` |
| [SA1103](#sa1103-query-clauses-should-be-on-separate-lines-or-all-on-one-line) | Query clauses should be on separate lines or all on one line |  | yes | `warning` |
| [SA1104](#sa1104-query-clause-should-begin-on-new-line-when-previous-clause-spans-multiple-lines) | Query clause should begin on new line when previous clause spans multiple lines |  | yes | `warning` |
| [SA1105](#sa1105-query-clauses-spanning-multiple-lines-should-begin-on-own-line) | Query clauses spanning multiple lines should begin on own line |  | yes | `warning` |
| [SA1106](#sa1106-code-should-not-contain-empty-statements) | Code should not contain empty statements |  | yes | `warning` |
| [SA1107](#sa1107-code-should-not-contain-multiple-statements-on-one-line) | Code should not contain multiple statements on one line | ✅ `warning` | yes | `warning` |
| [SA1108](#sa1108-block-statements-should-not-contain-embedded-comments) | Block statements should not contain embedded comments |  |  | `warning` |
| [SA1109](#sa1109-block-statements-should-not-contain-embedded-regions) | Block statements should not contain embedded regions |  |  | `none` |
| [SA1110](#sa1110-opening-parenthesis-or-bracket-should-be-on-declaration-line) | Opening parenthesis or bracket should be on declaration line |  | yes | `warning` |
| [SA1111](#sa1111-closing-parenthesis-should-be-on-line-of-last-parameter) | Closing parenthesis should be on line of last parameter |  | yes | `warning` |
| [SA1112](#sa1112-closing-parenthesis-should-be-on-line-of-opening-parenthesis) | Closing parenthesis should be on line of opening parenthesis |  | yes | `warning` |
| [SA1113](#sa1113-comma-should-be-on-the-same-line-as-previous-parameter) | Comma should be on the same line as previous parameter |  | yes | `warning` |
| [SA1114](#sa1114-parameter-list-should-follow-declaration) | Parameter list should follow declaration |  | yes | `warning` |
| [SA1115](#sa1115-parameter-should-follow-comma) | Parameter should follow comma |  | yes | `warning` |
| [SA1116](#sa1116-split-parameters-should-start-on-line-after-declaration) | Split parameters should start on line after declaration |  | yes | `warning` |
| [SA1117](#sa1117-parameters-should-be-on-same-line-or-separate-lines) | Parameters should be on same line or separate lines |  | yes | `warning` |
| [SA1118](#sa1118-parameter-should-not-span-multiple-lines) | Parameter should not span multiple lines |  |  | `warning` |
| [SA1119](#sa1119-statement-should-not-use-unnecessary-parenthesis) | Statement should not use unnecessary parenthesis |  | yes | `warning` |
| [SA1120](#sa1120-comments-should-contain-text) | Comments should contain text | ✅ `warning` | yes | `warning` |
| [SA1121](#sa1121-use-built-in-type-alias) | Use built-in type alias |  | yes | `warning` |
| [SA1122](#sa1122-use-stringempty-for-empty-strings) | Use string.Empty for empty strings |  | yes | `warning` |
| [SA1123](#sa1123-do-not-place-regions-within-elements) | Do not place regions within elements |  | yes | `warning` |
| [SA1124](#sa1124-do-not-use-regions) | Do not use regions |  | yes | `warning` |
| [SA1125](#sa1125-use-shorthand-for-nullable-types) | Use shorthand for nullable types |  |  | `warning` |
| [SA1126](#sa1126-prefix-calls-correctly) | Prefix calls correctly |  |  | `none` |
| [SA1127](#sa1127-generic-type-constraints-should-be-on-their-own-line) | Generic type constraints should be on their own line |  | yes | `warning` |
| [SA1128](#sa1128-put-constructor-initializers-on-their-own-line) | Put constructor initializers on their own line |  | yes | `warning` |
| [SA1129](#sa1129-do-not-use-default-value-type-constructor) | Do not use default value type constructor |  | yes | `warning` |
| [SA1130](#sa1130-use-lambda-syntax) | Use lambda syntax |  | yes | `warning` |
| [SA1131](#sa1131-use-readable-conditions) | Use readable conditions |  | yes | `warning` |
| [SA1132](#sa1132-do-not-combine-fields) | Do not combine fields |  | yes | `warning` |
| [SA1133](#sa1133-do-not-combine-attributes) | Do not combine attributes |  | yes | `warning` |
| [SA1134](#sa1134-attributes-should-not-share-line) | Attributes should not share line |  | yes | `warning` |
| [SA1135](#sa1135-using-directives-should-be-qualified) | Using directives should be qualified |  | yes | `warning` |
| [SA1136](#sa1136-enum-values-should-be-on-separate-lines) | Enum values should be on separate lines |  | yes | `warning` |
| [SA1137](#sa1137-elements-should-have-the-same-indentation) | Elements should have the same indentation |  | yes | `warning` |
| [SA1139](#sa1139-use-literal-suffix-notation-instead-of-casting) | Use literal suffix notation instead of casting |  | yes | `warning` |
| [SA1141](#sa1141-use-tuple-syntax) | Use tuple syntax |  |  | `warning` |
| [SA1142](#sa1142-refer-to-tuple-fields-by-name) | Refer to tuple fields by name |  | yes | `warning` |
| [SA1143](#sa1143-conditional-expressions-must-be-formatted-consistently) | Conditional expressions must be formatted consistently |  | yes | `warning` |
| [SA1200](#sa1200-using-directives-should-be-placed-correctly) | Using directives should be placed correctly |  | yes | `warning` |
| [SA1201](#sa1201-elements-should-appear-in-the-correct-order) | Elements should appear in the correct order | ✅ `warning` | yes | `warning` |
| [SA1202](#sa1202-elements-should-be-ordered-by-access) | Elements should be ordered by access | ✅ `warning` | yes | `warning` |
| [SA1203](#sa1203-constants-should-appear-before-fields) | Constants should appear before fields | ✅ `warning` | yes | `warning` |
| [SA1204](#sa1204-static-elements-should-appear-before-instance-elements) | Static elements should appear before instance elements | ✅ `warning` | yes | `warning` |
| [SA1205](#sa1205-partial-elements-should-declare-access) | Partial elements should declare access |  | yes | `warning` |
| [SA1206](#sa1206-declaration-keywords-should-follow-order) | Declaration keywords should follow order |  | yes | `warning` |
| [SA1207](#sa1207-protected-should-come-before-internal) | Protected should come before internal |  | yes | `warning` |
| [SA1208](#sa1208-system-using-directives-should-be-placed-before-other-using-directives) | System using directives should be placed before other using directives |  | yes | `warning` |
| [SA1209](#sa1209-using-alias-directives-should-be-placed-after-other-using-directives) | Using alias directives should be placed after other using directives |  | yes | `warning` |
| [SA1210](#sa1210-using-directives-should-be-ordered-alphabetically-by-namespace) | Using directives should be ordered alphabetically by namespace |  | yes | `warning` |
| [SA1211](#sa1211-using-alias-directives-should-be-ordered-alphabetically-by-alias-name) | Using alias directives should be ordered alphabetically by alias name |  | yes | `warning` |
| [SA1212](#sa1212-property-accessors-should-follow-order) | Property accessors should follow order |  | yes | `warning` |
| [SA1213](#sa1213-event-accessors-should-follow-order) | Event accessors should follow order |  | yes | `warning` |
| [SA1214](#sa1214-readonly-fields-should-appear-before-non-readonly-fields) | Readonly fields should appear before non-readonly fields |  | yes | `warning` |
| [SA1216](#sa1216-using-static-directives-should-be-placed-at-the-correct-location) | Using static directives should be placed at the correct location |  | yes | `warning` |
| [SA1217](#sa1217-using-static-directives-should-be-ordered-alphabetically) | Using static directives should be ordered alphabetically |  | yes | `warning` |
| [SA1300](#sa1300-element-should-begin-with-upper-case-letter) | Element should begin with upper-case letter | ✅ `warning` | yes | `warning` |
| [SA1301](#sa1301-element-should-begin-with-lower-case-letter) | Element should begin with lower-case letter |  |  | `none` |
| [SA1302](#sa1302-interface-names-should-begin-with-i) | Interface names should begin with I |  |  | `warning` |
| [SA1303](#sa1303-const-field-names-should-begin-with-upper-case-letter) | Const field names should begin with upper-case letter |  | yes | `warning` |
| [SA1304](#sa1304-non-private-readonly-fields-should-begin-with-upper-case-letter) | Non-private readonly fields should begin with upper-case letter |  | yes | `warning` |
| [SA1305](#sa1305-names-should-not-use-hungarian-notation) | Names should not use Hungarian notation |  |  | `none` |
| [SA1306](#sa1306-field-names-should-begin-with-lower-case-letter) | Field names should begin with lower-case letter | ⛔ by [IDE1006](IDE.md#ide1006-naming-styles) | yes | `warning` |
| [SA1307](#sa1307-accessible-fields-should-begin-with-upper-case-letter) | Accessible fields should begin with upper-case letter |  | yes | `warning` |
| [SA1308](#sa1308-variable-names-should-not-be-prefixed) | Variable names should not be prefixed |  | yes | `warning` |
| [SA1309](#sa1309-field-names-should-not-begin-with-underscore) | Field names should not begin with underscore | ⛔ by [IDE1006](IDE.md#ide1006-naming-styles) | yes | `warning` |
| [SA1310](#sa1310-field-names-should-not-contain-underscore) | Field names should not contain underscore |  | yes | `warning` |
| [SA1311](#sa1311-static-readonly-fields-should-begin-with-upper-case-letter) | Static readonly fields should begin with upper-case letter |  | yes | `warning` |
| [SA1312](#sa1312-variable-names-should-begin-with-lower-case-letter) | Variable names should begin with lower-case letter |  | yes | `warning` |
| [SA1313](#sa1313-parameter-names-should-begin-with-lower-case-letter) | Parameter names should begin with lower-case letter |  | yes | `warning` |
| [SA1314](#sa1314-type-parameter-names-should-begin-with-t) | Type parameter names should begin with T |  |  | `warning` |
| [SA1315](#sa1315-parameter-names-should-match-inherited-names) | Parameter names should match inherited names |  | yes | `warning` |
| [SA1316](#sa1316-tuple-element-names-should-use-correct-casing) | Tuple element names should use correct casing |  |  | `warning` |
| [SA1317](#sa1317-identifier-should-be-named-only-with-latin-letters) | Identifier should be named only with Latin letters |  |  | `warning` |
| [SA1400](#sa1400-access-modifier-should-be-declared) | Access modifier should be declared |  | yes | `warning` |
| [SA1401](#sa1401-fields-should-be-private) | Fields should be private |  |  | `warning` |
| [SA1402](#sa1402-file-may-only-contain-a-single-type) | File may only contain a single type |  |  | `warning` |
| [SA1403](#sa1403-file-may-only-contain-a-single-namespace) | File may only contain a single namespace |  |  | `warning` |
| [SA1404](#sa1404-code-analysis-suppression-should-have-justification) | Code analysis suppression should have justification |  | yes | `warning` |
| [SA1405](#sa1405-debugassert-should-provide-message-text) | Debug.Assert should provide message text |  |  | `warning` |
| [SA1406](#sa1406-debugfail-should-provide-message-text) | Debug.Fail should provide message text |  |  | `warning` |
| [SA1407](#sa1407-arithmetic-bitwise-and-shift-expressions-should-declare-precedence) | Arithmetic, bitwise, and shift expressions should declare precedence |  | yes | `warning` |
| [SA1408](#sa1408-conditional-expressions-should-declare-precedence) | Conditional expressions should declare precedence |  | yes | `warning` |
| [SA1409](#sa1409-remove-unnecessary-code) | Remove unnecessary code |  |  | `none` |
| [SA1410](#sa1410-remove-delegate-parenthesis-when-possible) | Remove delegate parenthesis when possible |  | yes | `warning` |
| [SA1411](#sa1411-attribute-constructor-should-not-use-unnecessary-parenthesis) | Attribute constructor should not use unnecessary parenthesis |  | yes | `warning` |
| [SA1412](#sa1412-store-files-as-utf-8-with-byte-order-mark) | Store files as UTF-8 with byte order mark |  | yes | `none` |
| [SA1413](#sa1413-use-trailing-comma-in-multi-line-initializers-and-lists) | Use trailing comma in multi-line initializers and lists |  | yes | `warning` |
| [SA1414](#sa1414-tuple-types-in-signatures-should-have-element-names) | Tuple types in signatures should have element names |  |  | `warning` |
| [SA1500](#sa1500-braces-for-multi-line-statements-should-not-share-line) | Braces for multi-line statements should not share line |  | yes | `warning` |
| [SA1501](#sa1501-statement-should-not-be-on-a-single-line) | Statement should not be on a single line |  | yes | `warning` |
| [SA1502](#sa1502-element-should-not-be-on-a-single-line) | Element should not be on a single line |  | yes | `warning` |
| [SA1503](#sa1503-braces-should-not-be-omitted) | Braces should not be omitted |  | yes | `warning` |
| [SA1504](#sa1504-all-accessors-should-be-single-line-or-multi-line) | All accessors should be single-line or multi-line |  | yes | `warning` |
| [SA1505](#sa1505-opening-braces-should-not-be-followed-by-blank-line) | Opening braces should not be followed by blank line |  | yes | `warning` |
| [SA1506](#sa1506-element-documentation-headers-should-not-be-followed-by-blank-line) | Element documentation headers should not be followed by blank line |  | yes | `warning` |
| [SA1507](#sa1507-code-should-not-contain-multiple-blank-lines-in-a-row) | Code should not contain multiple blank lines in a row |  | yes | `warning` |
| [SA1508](#sa1508-closing-braces-should-not-be-preceded-by-blank-line) | Closing braces should not be preceded by blank line |  | yes | `warning` |
| [SA1509](#sa1509-opening-braces-should-not-be-preceded-by-blank-line) | Opening braces should not be preceded by blank line |  | yes | `warning` |
| [SA1510](#sa1510-chained-statement-blocks-should-not-be-preceded-by-blank-line) | Chained statement blocks should not be preceded by blank line |  | yes | `warning` |
| [SA1511](#sa1511-while-do-footer-should-not-be-preceded-by-blank-line) | While-do footer should not be preceded by blank line |  | yes | `warning` |
| [SA1512](#sa1512-single-line-comments-should-not-be-followed-by-blank-line) | Single-line comments should not be followed by blank line |  | yes | `warning` |
| [SA1513](#sa1513-closing-brace-should-be-followed-by-blank-line) | Closing brace should be followed by blank line |  | yes | `warning` |
| [SA1514](#sa1514-element-documentation-header-should-be-preceded-by-blank-line) | Element documentation header should be preceded by blank line |  | yes | `warning` |
| [SA1515](#sa1515-single-line-comment-should-be-preceded-by-blank-line) | Single-line comment should be preceded by blank line |  | yes | `warning` |
| [SA1516](#sa1516-elements-should-be-separated-by-blank-line) | Elements should be separated by blank line |  | yes | `warning` |
| [SA1517](#sa1517-code-should-not-contain-blank-lines-at-start-of-file) | Code should not contain blank lines at start of file |  | yes | `warning` |
| [SA1518](#sa1518-use-line-endings-correctly-at-end-of-file) | Use line endings correctly at end of file |  | yes | `warning` |
| [SA1519](#sa1519-braces-should-not-be-omitted-from-multi-line-child-statement) | Braces should not be omitted from multi-line child statement |  | yes | `warning` |
| [SA1520](#sa1520-use-braces-consistently) | Use braces consistently |  | yes | `warning` |
| [SA1600](#sa1600-elements-should-be-documented) | Elements should be documented |  |  | `warning` |
| [SA1601](#sa1601-partial-elements-should-be-documented) | Partial elements should be documented |  |  | `warning` |
| [SA1602](#sa1602-enumeration-items-should-be-documented) | Enumeration items should be documented |  |  | `warning` |
| [SA1603](#sa1603-documentation-should-contain-valid-xml) | Documentation should contain valid XML |  |  | `none` |
| [SA1604](#sa1604-element-documentation-should-have-summary) | Element documentation should have summary |  |  | `warning` |
| [SA1605](#sa1605-partial-element-documentation-should-have-summary) | Partial element documentation should have summary |  |  | `warning` |
| [SA1606](#sa1606-element-documentation-should-have-summary-text) | Element documentation should have summary text |  |  | `warning` |
| [SA1607](#sa1607-partial-element-documentation-should-have-summary-text) | Partial element documentation should have summary text |  |  | `warning` |
| [SA1608](#sa1608-element-documentation-should-not-have-default-summary) | Element documentation should not have default summary |  |  | `warning` |
| [SA1609](#sa1609-property-documentation-should-have-value) | Property documentation should have value |  | yes | `none` |
| [SA1610](#sa1610-property-documentation-should-have-value-text) | Property documentation should have value text |  | yes | `warning` |
| [SA1611](#sa1611-element-parameters-should-be-documented) | Element parameters should be documented |  |  | `warning` |
| [SA1612](#sa1612-element-parameter-documentation-should-match-element-parameters) | Element parameter documentation should match element parameters |  | yes | `warning` |
| [SA1613](#sa1613-element-parameter-documentation-should-declare-parameter-name) | Element parameter documentation should declare parameter name |  |  | `warning` |
| [SA1614](#sa1614-element-parameter-documentation-should-have-text) | Element parameter documentation should have text |  |  | `warning` |
| [SA1615](#sa1615-element-return-value-should-be-documented) | Element return value should be documented |  | yes | `warning` |
| [SA1616](#sa1616-element-return-value-documentation-should-have-text) | Element return value documentation should have text |  |  | `warning` |
| [SA1617](#sa1617-void-return-value-should-not-be-documented) | Void return value should not be documented |  | yes | `warning` |
| [SA1618](#sa1618-generic-type-parameters-should-be-documented) | Generic type parameters should be documented |  |  | `warning` |
| [SA1619](#sa1619-generic-type-parameters-should-be-documented-partial-class) | Generic type parameters should be documented partial class |  |  | `warning` |
| [SA1620](#sa1620-generic-type-parameter-documentation-should-match-type-parameters) | Generic type parameter documentation should match type parameters |  |  | `warning` |
| [SA1621](#sa1621-generic-type-parameter-documentation-should-declare-parameter-name) | Generic type parameter documentation should declare parameter name |  |  | `warning` |
| [SA1622](#sa1622-generic-type-parameter-documentation-should-have-text) | Generic type parameter documentation should have text |  |  | `warning` |
| [SA1623](#sa1623-property-summary-documentation-should-match-accessors) | Property summary documentation should match accessors |  | yes | `warning` |
| [SA1624](#sa1624-property-summary-documentation-should-omit-accessor-with-restricted-access) | Property summary documentation should omit accessor with restricted access |  | yes | `warning` |
| [SA1625](#sa1625-element-documentation-should-not-contain-duplicate-entries) | Element documentation should not contain duplicate entries |  |  | `warning` |
| [SA1626](#sa1626-single-line-comments-should-not-use-documentation-style-slashes) | Single-line comments should not use documentation style slashes |  | yes | `warning` |
| [SA1627](#sa1627-documentation-text-should-not-be-empty) | Documentation text should not be empty |  |  | `warning` |
| [SA1628](#sa1628-documentation-text-should-begin-with-a-capital-letter) | Documentation text should begin with a capital letter |  |  | `none` |
| [SA1629](#sa1629-documentation-text-should-end-with-a-period) | Documentation text should end with a period |  | yes | `warning` |
| [SA1630](#sa1630-documentation-text-should-contain-whitespace) | Documentation text should contain whitespace |  |  | `none` |
| [SA1631](#sa1631-documentation-should-meet-character-percentage) | Documentation should meet character percentage |  |  | `none` |
| [SA1632](#sa1632-documentation-text-should-meet-minimum-character-length) | Documentation text should meet minimum character length |  |  | `none` |
| [SA1633](#sa1633-file-should-have-header) | File should have header |  | yes | `warning` |
| [SA1634](#sa1634-file-header-should-show-copyright) | File header should show copyright |  | yes | `warning` |
| [SA1635](#sa1635-file-header-should-have-copyright-text) | File header should have copyright text |  | yes | `warning` |
| [SA1636](#sa1636-file-header-copyright-text-should-match) | File header copyright text should match |  | yes | `warning` |
| [SA1637](#sa1637-file-header-should-contain-file-name) | File header should contain file name |  | yes | `warning` |
| [SA1638](#sa1638-file-header-file-name-documentation-should-match-file-name) | File header file name documentation should match file name |  | yes | `warning` |
| [SA1639](#sa1639-file-header-should-have-summary) | File header should have summary |  |  | `none` |
| [SA1640](#sa1640-file-header-should-have-valid-company-text) | File header should have valid company text |  | yes | `warning` |
| [SA1641](#sa1641-file-header-company-name-text-should-match) | File header company name text should match |  | yes | `warning` |
| [SA1642](#sa1642-constructor-summary-documentation-should-begin-with-standard-text) | Constructor summary documentation should begin with standard text |  | yes | `warning` |
| [SA1643](#sa1643-destructor-summary-documentation-should-begin-with-standard-text) | Destructor summary documentation should begin with standard text |  | yes | `warning` |
| [SA1644](#sa1644-documentation-headers-should-not-contain-blank-lines) | Documentation headers should not contain blank lines |  |  | `none` |
| [SA1645](#sa1645-included-documentation-file-does-not-exist) | Included documentation file does not exist |  |  | `none` |
| [SA1646](#sa1646-included-documentation-xpath-does-not-exist) | Included documentation XPath does not exist |  |  | `none` |
| [SA1647](#sa1647-include-node-does-not-contain-valid-file-and-path) | Include node does not contain valid file and path |  |  | `none` |
| [SA1648](#sa1648-inheritdoc-should-be-used-with-inheriting-class) | inheritdoc should be used with inheriting class |  | yes | `warning` |
| [SA1649](#sa1649-file-name-should-match-first-type-name) | File name should match first type name |  |  | `warning` |
| [SA1650](#sa1650-element-documentation-should-be-spelled-correctly) | Element documentation should be spelled correctly |  |  | `none` |
| [SA1651](#sa1651-do-not-use-placeholder-elements) | Do not use placeholder elements |  | yes | `warning` |
| [SA1653](#sa1653-only-one-partial-declaration-should-contain-summary-documentation) | Only one partial declaration should contain summary documentation |  | yes | `warning` |
| [SA1654](#sa1654-properly-encode-generic-brackets) | Properly encode generic brackets |  | yes | `warning` |
| [SX1101](#sx1101-do-not-prefix-local-calls-with-this) | Do not prefix local calls with 'this.' |  | yes | `none` |
| [SX1309](#sx1309-field-names-should-begin-with-underscore) | Field names should begin with underscore |  | yes | `none` |
| [SX1309S](#sx1309s-static-field-names-should-begin-with-underscore) | Static field names should begin with underscore | ⛔ by [IDE1006](IDE.md#ide1006-naming-styles) | yes | `none` |
| [SX1412](#sx1412-store-files-as-utf-8-without-byte-order-mark) | Store files as UTF-8 without byte order mark |  | yes | `none` |
<!-- index:end -->

## SA0001: XML comment analysis disabled

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA0001.html)

The compiler is not parsing `///` comments, so StyleCop's documentation rules cannot check them. Setting `GenerateDocumentationFile` to `true` in the project file clears it; the C# does not change.

**Note:** Example not verified against the analyzer: the rule reports on the project's documentation setting rather than on code, and the test harness always parses documentation comments.

**Breaks the rule**

```csharp
// Project file: no GenerateDocumentationFile property
public class Order
{
    /// <summary>Gets the total before tax.</summary>
    public decimal Total { get; init; }
}
```

**Fixed**

```csharp
// Project file: <GenerateDocumentationFile>true</GenerateDocumentationFile>
public class Order
{
    /// <summary>Gets the total before tax.</summary>
    public decimal Total { get; init; }
}
```

## SA0002: Invalid settings file

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA0002.html)

A stylecop.json that cannot be read is ignored, so every StyleCop rule silently falls back to its default settings. The file below is missing a closing brace.

**Note:** Example not verified against the analyzer: the fix is to repair stylecop.json by adding the missing brace, so the C# is the same in both blocks.

With this `stylecop.json`:

```json
{
  "settings": {
    "orderingRules": {
      "usingDirectivesPlacement": "outsideNamespace"
  }
}
```

**Breaks the rule**

```csharp
public class Order
{
    public decimal Total { get; init; }
}
```

**Fixed**

```csharp
public class Order
{
    public decimal Total { get; init; }
}
```

## SA1000: Keywords should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1000.html)

Control-flow keywords such as `if`, `while` and `return` take a space after them, while `typeof`, `default` and similar take none. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var attempts = 3;
while(attempts > 0)
{
    attempts--;
}
```

**Fixed**

```csharp
var attempts = 3;
while (attempts > 0)
{
    attempts--;
}
```

## SA1001: Commas should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1001.html)

A comma is followed by a space and never preceded by one. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var total = Math.Max(10 ,20);
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = Math.Max(10, 20);
Console.WriteLine(total);
```

## SA1002: Semicolons should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1002.html)

A semicolon is followed by a space unless it ends the line, and is not preceded by one. IDE0055 also reports this example.

**Breaks the rule**

```csharp
for (var attempt = 0;attempt < 3;attempt++)
{
    Console.WriteLine(attempt) ;
}
```

**Fixed**

```csharp
for (var attempt = 0; attempt < 3; attempt++)
{
    Console.WriteLine(attempt);
}
```

## SA1003: Symbols should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1003.html)

Binary, assignment, conditional and lambda operators need whitespace on both sides, and unary operators must sit against their operand. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var price = 10m;
var total = price*3+5;
Console.WriteLine(total);
```

**Fixed**

```csharp
var price = 10m;
var total = price * 3 + 5;
Console.WriteLine(total);
```

## SA1004: Documentation lines should begin with single space

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1004.html)

Each `///` line needs a space between the slashes and its text. Extra indentation after that space is allowed.

**Breaks the rule**

```csharp
public class Order
{
    ///<summary>Gets the total before tax.</summary>
    public decimal Total { get; init; }
}
```

**Fixed**

```csharp
public class Order
{
    /// <summary>Gets the total before tax.</summary>
    public decimal Total { get; init; }
}
```

## SA1005: Single line comments should begin with single space

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1005.html)

A `//` comment needs one space before its text. Commented-out code written with `////` is exempt.

**Breaks the rule**

```csharp
//The gateway drops the first request after a restart.
Console.WriteLine("Retrying");
```

**Fixed**

```csharp
// The gateway drops the first request after a restart.
Console.WriteLine("Retrying");
```

## SA1006: Preprocessor keywords should not be preceded by space

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1006.html)

A preprocessor directive should have no space between `#` and its keyword.

**Breaks the rule**

```csharp
# if DEBUG
Console.WriteLine("Debug build");
# endif
Console.WriteLine("Started");
```

**Fixed**

```csharp
#if DEBUG
Console.WriteLine("Debug build");
#endif
Console.WriteLine("Started");
```

## SA1007: Operator keyword should be followed by space

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1007.html)

The `operator` keyword in an overload needs a space before the operator symbol. IDE0055 also reports this example.

**Breaks the rule**

```csharp
public readonly record struct Money(decimal Amount)
{
    public static Money operator+(Money left, Money right) => new(left.Amount + right.Amount);
}
```

**Fixed**

```csharp
public readonly record struct Money(decimal Amount)
{
    public static Money operator +(Money left, Money right) => new(left.Amount + right.Amount);
}
```

## SA1008: Opening parenthesis should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1008.html)

An opening parenthesis has no space after it, and none before it unless a keyword or operator precedes it. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var total = Math.Round (12.345m, 2);
Console.WriteLine( total);
```

**Fixed**

```csharp
var total = Math.Round(12.345m, 2);
Console.WriteLine(total);
```

## SA1009: Closing parenthesis should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1009.html)

A closing parenthesis has no space before it, and the spacing after it depends on what follows. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var total = Math.Round(12.345m, 2 );
Console.WriteLine(total );
```

**Fixed**

```csharp
var total = Math.Round(12.345m, 2);
Console.WriteLine(total);
```

## SA1010: Opening square brackets should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1010.html)

An opening square bracket used for indexing or an array type has no space on either side. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var totals = new List<decimal> { 10m, 20m };
Console.WriteLine(totals [0]);
```

**Fixed**

```csharp
var totals = new List<decimal> { 10m, 20m };
Console.WriteLine(totals[0]);
```

## SA1011: Closing square brackets should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1011.html)

A closing square bracket has no space before it, and needs one after it only when followed by something like an operator or a name. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var totals = new List<decimal> { 10m, 20m };
Console.WriteLine(totals[0 ]);
```

**Fixed**

```csharp
var totals = new List<decimal> { 10m, 20m };
Console.WriteLine(totals[0]);
```

## SA1012: Opening braces should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1012.html)

An opening brace on the same line as other code needs a space on both sides. Interpolation braces are exempt; IDE0055 also reports this example.

**Breaks the rule**

```csharp
var totals = new List<decimal> {10m, 20m };
Console.WriteLine(totals.Sum());
```

**Fixed**

```csharp
var totals = new List<decimal> { 10m, 20m };
Console.WriteLine(totals.Sum());
```

## SA1013: Closing braces should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1013.html)

A closing brace on the same line as other code needs a space before it. Interpolation braces are exempt; IDE0055 also reports this example.

**Breaks the rule**

```csharp
var totals = new List<decimal> { 10m, 20m};
Console.WriteLine(totals.Sum());
```

**Fixed**

```csharp
var totals = new List<decimal> { 10m, 20m };
Console.WriteLine(totals.Sum());
```

## SA1014: Opening generic brackets should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1014.html)

The `<` opening a type argument or type parameter list has no space on either side. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var totals = new List <decimal>();
Console.WriteLine(totals.Count);
```

**Fixed**

```csharp
var totals = new List<decimal>();
Console.WriteLine(totals.Count);
```

## SA1015: Closing generic brackets should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1015.html)

The `>` closing a type argument or type parameter list has no space before it, and the spacing after it depends on what follows. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var totals = new List<decimal >();
Console.WriteLine(totals.Count);
```

**Fixed**

```csharp
var totals = new List<decimal>();
Console.WriteLine(totals.Count);
```

## SA1016: Opening attribute brackets should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1016.html)

The `[` opening an attribute has no space after it. IDE0055 also reports this example.

**Breaks the rule**

```csharp
[ Serializable]
public class Order
{
    public decimal Total { get; init; }
}
```

**Fixed**

```csharp
[Serializable]
public class Order
{
    public decimal Total { get; init; }
}
```

## SA1017: Closing attribute brackets should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1017.html)

The `]` closing an attribute has no space before it. IDE0055 also reports this example.

**Breaks the rule**

```csharp
[Serializable ]
public class Order
{
    public decimal Total { get; init; }
}
```

**Fixed**

```csharp
[Serializable]
public class Order
{
    public decimal Total { get; init; }
}
```

## SA1018: Nullable type symbols should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1018.html)

The `?` of a nullable type sits directly against the type name. IDE0055 also reports this example.

**Breaks the rule**

```csharp
public class Order
{
    public DateTime ? ShippedOn { get; init; }
}
```

**Fixed**

```csharp
public class Order
{
    public DateTime? ShippedOn { get; init; }
}
```

## SA1019: Member access symbols should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1019.html)

Member access symbols such as `.` and `?.` have no space on either side. A line break before the symbol is allowed, so chained calls can still wrap; IDE0055 also reports this example.

**Breaks the rule**

```csharp
var customer = " Ada ";
Console.WriteLine(customer .Trim());
```

**Fixed**

```csharp
var customer = " Ada ";
Console.WriteLine(customer.Trim());
```

## SA1020: Increment decrement symbols should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1020.html)

`++` and `--` sit directly against the variable they change. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var attempts = 0;
attempts ++;
Console.WriteLine(attempts);
```

**Fixed**

```csharp
var attempts = 0;
attempts++;
Console.WriteLine(attempts);
```

## SA1021: Negative signs should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1021.html)

A negative sign has no space after it, and needs one before it unless it follows an opening bracket. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var discount = - 5m;
Console.WriteLine(discount);
```

**Fixed**

```csharp
var discount = -5m;
Console.WriteLine(discount);
```

## SA1022: Positive signs should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1022.html)

A unary plus has no space after it, and needs one before it unless it follows an opening bracket. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var surcharge = + 5m;
Console.WriteLine(surcharge);
```

**Fixed**

```csharp
var surcharge = +5m;
Console.WriteLine(surcharge);
```

## SA1023: Dereference and access of symbols should be spaced correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1023.html)

In unsafe code, `*` and `&` sit against the type or variable they apply to. Only relevant to projects that allow unsafe code; IDE0055 also reports this example.

**Breaks the rule**

```csharp
public static class Pixels
{
    public static unsafe byte Read(byte *source) => *source;
}
```

**Fixed**

```csharp
public static class Pixels
{
    public static unsafe byte Read(byte* source) => *source;
}
```

## SA1024: Colons Should Be Spaced Correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1024.html)

The colon in a base list, constraint, constructor initializer or conditional has a space on both sides, while one ending a label or naming an argument has none before it. IDE0055 also reports this example.

**Breaks the rule**

```csharp
public class OrderNotFoundException: Exception
{
}
```

**Fixed**

```csharp
public class OrderNotFoundException : Exception
{
}
```

## SA1025: Code should not contain multiple whitespace in a row

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1025.html)

Two or more spaces in a row inside a line of code are reported. This rules out lining up assignments or values in columns; IDE0055 also reports this example.

**Breaks the rule**

```csharp
var net      = 100m;
var discount = 5m;
Console.WriteLine(net - discount);
```

**Fixed**

```csharp
var net = 100m;
var discount = 5m;
Console.WriteLine(net - discount);
```

## SA1026: Code should not contain space after new or stackalloc keyword in implicitly typed array allocation

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1026.html)

In an implicitly typed array, `new` or `stackalloc` sits directly against the `[`. IDE0055 also reports this example.

**Breaks the rule**

```csharp
var totals = new [] { 10m, 20m };
Console.WriteLine(totals.Sum());
```

**Fixed**

```csharp
var totals = new[] { 10m, 20m };
Console.WriteLine(totals.Sum());
```

## SA1027: Use tabs correctly

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1027.html)

Indentation must match the configured style, which is spaces unless `indent_style = tab` or stylecop.json says otherwise. The first block is indented with a tab; IDE0055 also reports this example.

**Breaks the rule**

<!-- editorconfig-checker-disable -->

```csharp
public class Order
{
	public decimal Total { get; init; }
}
```

<!-- editorconfig-checker-enable -->

**Fixed**

```csharp
public class Order
{
    public decimal Total { get; init; }
}
```

## SA1028: Code should not contain trailing whitespace

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1028.html)

Spaces or tabs at the end of a line are invisible and create noise in diffs. The first line of the first block ends in two spaces; IDE0055 also reports this example.

**Breaks the rule**

```csharp
var total = 100m;  
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = 100m;
Console.WriteLine(total);
```

## SA1100: Do not prefix calls with base unless local implementation exists

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1100.html)

Calling an inherited member through `base.` when the class does not override it means an override added later is silently skipped. The code fix is not offered when a subclass could override the member, because the change could then alter behaviour.

**Breaks the rule**

```csharp
public class Repository
{
    protected virtual void Log(string message) => Console.WriteLine(message);
}

public sealed class OrderRepository : Repository
{
    public void Save() => base.Log("Order saved");
}
```

**Fixed**

```csharp
public class Repository
{
    protected virtual void Log(string message) => Console.WriteLine(message);
}

public sealed class OrderRepository : Repository
{
    public void Save() => this.Log("Order saved");
}
```

## SA1101: Prefix local calls with this

⛔ **Cannot be enabled** alongside [IDE0003](IDE.md#ide0003-remove-this-qualification)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- **Mutually exclusive with:** [IDE0003: Remove 'this' qualification](IDE.md#ide0003-remove-this-qualification), because one removes the `this.` the other requires, under the `dotnet_style_qualification_for_*` options this package sets
- **Mutually exclusive with:** [SX1101: Do not prefix local calls with 'this.'](#sx1101-do-not-prefix-local-calls-with-this), because one requires the `this.` the other forbids
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1101.html)

Every use of an instance member must be written with `this.`. Contradicts the .NET default of omitting it (IDE0003), so enforce one or the other.

**Breaks the rule**

```csharp
public class Order
{
    public decimal Net { get; init; }

    public decimal Total() => Net * 1.2m;
}
```

**Fixed**

```csharp
public class Order
{
    public decimal Net { get; init; }

    public decimal Total() => this.Net * 1.2m;
}
```

## SA1102: Query clause should follow previous clause

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1102.html)

A query clause starts on the same line as the previous clause or on the next one, with no blank line between them.

**Breaks the rule**

```csharp
int[] totals = [10, 200, 300];
var large = from total in totals

            where total > 100
            select total;
Console.WriteLine(large.Count());
```

**Fixed**

```csharp
int[] totals = [10, 200, 300];
var large = from total in totals
            where total > 100
            select total;
Console.WriteLine(large.Count());
```

## SA1103: Query clauses should be on separate lines or all on one line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1103.html)

A query is written either entirely on one line or with every clause on its own line, not a mixture.

**Breaks the rule**

```csharp
int[] totals = [10, 200, 300];
var large = from total in totals where total > 100
            select total;
Console.WriteLine(large.Count());
```

**Fixed**

```csharp
int[] totals = [10, 200, 300];
var large = from total in totals where total > 100 select total;
Console.WriteLine(large.Count());
```

## SA1104: Query clause should begin on new line when previous clause spans multiple lines

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1104.html)

When a query clause wraps over several lines, the next clause must start on a new line so it is not lost at the end of the wrapped one.

**Breaks the rule**

```csharp
int[] totals = [10, 200, 300];
var large = from total in totals
            where total > 100
                && total < 250 select total;
Console.WriteLine(large.Count());
```

**Fixed**

```csharp
int[] totals = [10, 200, 300];
var large = from total in totals
            where total > 100
                && total < 250
            select total;
Console.WriteLine(large.Count());
```

## SA1105: Query clauses spanning multiple lines should begin on own line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1105.html)

A query clause that wraps over several lines must start on its own line rather than after the previous clause.

**Breaks the rule**

```csharp
int[] totals = [10, 200, 300];
var large = from total in totals where total > 100
                && total < 250
            select total;
Console.WriteLine(large.Count());
```

**Fixed**

```csharp
int[] totals = [10, 200, 300];
var large = from total in totals
            where total > 100
                && total < 250
            select total;
Console.WriteLine(large.Count());
```

## SA1106: Code should not contain empty statements

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1106.html)

A stray semicolon is an empty statement: at best noise, at worst an accidental empty loop or `if` body.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    public static void Wait()
    {
        Thread.Sleep(100);;
    }
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    public static void Wait()
    {
        Thread.Sleep(100);
    }
}
```

## SA1107: Code should not contain multiple statements on one line

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1107.html)

A second statement on the same line is easy to miss when reading. Top-level statements are not checked, only those inside a block.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    public static void Wait()
    {
        Console.WriteLine("Waiting"); Thread.Sleep(100);
    }
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    public static void Wait()
    {
        Console.WriteLine("Waiting");
        Thread.Sleep(100);
    }
}
```

## SA1108: Block statements should not contain embedded comments

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1108.html)

A comment between a statement and its opening brace splits the two apart. Put it above the statement or inside the block.

**Breaks the rule**

```csharp
var attempts = 3;
if (attempts > 2) // The gateway allows two retries.
{
    Console.WriteLine("Giving up");
}
```

**Fixed**

```csharp
var attempts = 3;

// The gateway allows two retries.
if (attempts > 2)
{
    Console.WriteLine("Giving up");
}
```

## SA1109: Block statements should not contain embedded regions

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1109.html)

Intended to report a `#region` between a statement and its opening brace. SA1124 reports every region, including this one.

**Note:** StyleCop.Analyzers never implemented this rule, so it never reports.

**Breaks the rule**

```csharp
var attempts = 3;
if (attempts > 2)
#region Give up
{
    Console.WriteLine("Giving up");
}
#endregion
```

**Fixed**

```csharp
var attempts = 3;
if (attempts > 2)
{
    Console.WriteLine("Giving up");
}
```

## SA1110: Opening parenthesis or bracket should be on declaration line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1110.html)

The opening parenthesis or bracket stays on the same line as the name it belongs to.

**Breaks the rule**

```csharp
var total = Math.Round
    (12.345m, 2);
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = Math.Round(
    12.345m, 2);
Console.WriteLine(total);
```

## SA1111: Closing parenthesis should be on line of last parameter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1111.html)

The closing parenthesis goes on the same line as the last parameter. This rules out the common style of giving it a line of its own.

**Breaks the rule**

```csharp
var total = Math.Round(
    12.345m,
    2
);
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = Math.Round(
    12.345m,
    2);
Console.WriteLine(total);
```

## SA1112: Closing parenthesis should be on line of opening parenthesis

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1112.html)

When there are no parameters, both parentheses go on the same line.

**Breaks the rule**

```csharp
var id = Guid.NewGuid(
);
Console.WriteLine(id);
```

**Fixed**

```csharp
var id = Guid.NewGuid();
Console.WriteLine(id);
```

## SA1113: Comma should be on the same line as previous parameter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1113.html)

The comma between parameters goes at the end of the line, not at the start of the next one.

**Breaks the rule**

```csharp
var total = Math.Round(
    12.345m
    , 2);
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = Math.Round(
    12.345m,
    2);
Console.WriteLine(total);
```

## SA1114: Parameter list should follow declaration

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1114.html)

The first parameter starts on the same line as the opening parenthesis or on the next one, with no blank line between.

**Breaks the rule**

```csharp
var total = Math.Round(

    12.345m,
    2);
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = Math.Round(
    12.345m,
    2);
Console.WriteLine(total);
```

## SA1115: Parameter should follow comma

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1115.html)

Each parameter starts on the same line as the previous one or on the next, with no blank line between.

**Breaks the rule**

```csharp
var total = Math.Round(
    12.345m,

    2);
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = Math.Round(
    12.345m,
    2);
Console.WriteLine(total);
```

## SA1116: Split parameters should start on line after declaration

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1116.html)

Once parameters wrap over several lines, the first one must also start on a new line. Rules out lining later arguments up under the first.

**Breaks the rule**

```csharp
var total = Math.Round(12.345m,
                       2);
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = Math.Round(
    12.345m,
    2);
Console.WriteLine(total);
```

## SA1117: Parameters should be on same line or separate lines

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1117.html)

Parameters go all on one line or each on its own line, not a mixture.

**Breaks the rule**

```csharp
var total = Math.Clamp(
    150m, 0m,
    100m);
Console.WriteLine(total);
```

**Fixed**

```csharp
var total = Math.Clamp(
    150m,
    0m,
    100m);
Console.WriteLine(total);
```

## SA1118: Parameter should not span multiple lines

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1118.html)

A parameter after the first that wraps over several lines makes the parameter count hard to see; use a variable instead. Lambdas, calls, object creation, strings and `switch` expressions are among the exemptions.

**Breaks the rule**

```csharp
var net = 100m;
var total = Math.Max(
    10m,
    net
        + (net * 0.2m));
Console.WriteLine(total);
```

**Fixed**

```csharp
var net = 100m;
var gross = net + (net * 0.2m);
var total = Math.Max(10m, gross);
Console.WriteLine(total);
```

## SA1119: Statement should not use unnecessary parenthesis

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1119.html)

Parentheses that change nothing, typically around a whole expression, add noise. Parentheses that clarify precedence inside a larger expression are not reported.

**Breaks the rule**

```csharp
var net = 100m;
var total = (net * 1.2m);
Console.WriteLine(total);
```

**Fixed**

```csharp
var net = 100m;
var total = net * 1.2m;
Console.WriteLine(total);
```

## SA1120: Comments should contain text

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1120.html)

An empty comment says nothing and is usually left over from an edit.

**Breaks the rule**

```csharp
var attempts = 3;

//
Console.WriteLine(attempts);
```

**Fixed**

```csharp
var attempts = 3;

Console.WriteLine(attempts);
```

## SA1121: Use built-in type alias

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1121.html)

Built-in types are written with their C# keyword (`int`, `string`) instead of the .NET type name. Overlaps with IDE0049.

**Breaks the rule**

```csharp
Int32 attempts = 3;
Console.WriteLine(attempts);
```

**Fixed**

```csharp
int attempts = 3;
Console.WriteLine(attempts);
```

## SA1122: Use string.Empty for empty strings

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1122.html)

`string.Empty` states that the empty string is deliberate, where `""` can look like a forgotten value. Purely a style preference.

**Breaks the rule**

```csharp
var note = "";
Console.WriteLine(note);
```

**Fixed**

```csharp
var note = string.Empty;
Console.WriteLine(note);
```

## SA1123: Do not place regions within elements

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1123.html)

A `#region` inside a method hides part of its body, and usually marks code that should be its own method. SA1124 is stricter and reports every region.

**Breaks the rule**

```csharp
public class OrderImporter
{
    public void Import()
    {
        #region Parsing
        Console.WriteLine("Parsing");
        #endregion
    }
}
```

**Fixed**

```csharp
public class OrderImporter
{
    public void Import()
    {
        Console.WriteLine("Parsing");
    }
}
```

## SA1124: Do not use regions

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1124.html)

Every `#region` is reported, because editors collapse regions and hide the code inside them.

**Breaks the rule**

```csharp
public class Order
{
    #region Properties
    public decimal Total { get; init; }
    #endregion
}
```

**Fixed**

```csharp
public class Order
{
    public decimal Total { get; init; }
}
```

## SA1125: Use shorthand for nullable types

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1125.html)

`int?` is the usual C# spelling of `Nullable<int>` and is shorter to read.

**Breaks the rule**

```csharp
public class Order
{
    public Nullable<DateTime> ShippedOn { get; init; }
}
```

**Fixed**

```csharp
public class Order
{
    public DateTime? ShippedOn { get; init; }
}
```

## SA1126: Prefix calls correctly

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1126.html)

Intended to require a `this.`, `base.` or type-name prefix on every member call. SA1101 covers the `this.` part.

**Note:** StyleCop.Analyzers never implemented this rule, so it never reports.

**Breaks the rule**

```csharp
public class Order
{
    public static Order Create() => new();

    public static Order CreateDraft() => Create();
}
```

**Fixed**

```csharp
public class Order
{
    public static Order Create() => new();

    public static Order CreateDraft() => Order.Create();
}
```

## SA1127: Generic type constraints should be on their own line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1127.html)

Each `where` clause goes on its own line, so constraints are not lost at the end of a long declaration. Applies even when there is only one.

**Breaks the rule**

```csharp
public class Repository<TEntity> where TEntity : class
{
    public List<TEntity> Items { get; } = [];
}
```

**Fixed**

```csharp
public class Repository<TEntity>
    where TEntity : class
{
    public List<TEntity> Items { get; } = [];
}
```

## SA1128: Put constructor initializers on their own line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1128.html)

A `: base(...)` or `: this(...)` initializer goes on its own line, even when it would fit after the constructor's parameters.

**Breaks the rule**

```csharp
public class OrderNotFoundException : Exception
{
    public OrderNotFoundException(string id) : base($"Order {id} not found")
    {
    }
}
```

**Fixed**

```csharp
public class OrderNotFoundException : Exception
{
    public OrderNotFoundException(string id)
        : base($"Order {id} not found")
    {
    }
}
```

## SA1129: Do not use default value type constructor

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1129.html)

`new T()` on a struct with no constructor of its own just gives the zeroed default value, which `default` says plainly.

**Breaks the rule**

```csharp
var elapsed = new TimeSpan();
Console.WriteLine(elapsed);
```

**Fixed**

```csharp
var elapsed = default(TimeSpan);
Console.WriteLine(elapsed);
```

## SA1130: Use lambda syntax

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1130.html)

A lambda does the same job as an anonymous `delegate` method with less syntax.

**Breaks the rule**

```csharp
Func<decimal, decimal> addTax = delegate(decimal net) { return net * 1.2m; };
Console.WriteLine(addTax(100m));
```

**Fixed**

```csharp
Func<decimal, decimal> addTax = net => net * 1.2m;
Console.WriteLine(addTax(100m));
```

## SA1131: Use readable conditions

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1131.html)

Comparisons read more naturally with the variable on the left and the constant on the right.

**Breaks the rule**

```csharp
var attempts = 3;
if (3 == attempts)
{
    Console.WriteLine("Giving up");
}
```

**Fixed**

```csharp
var attempts = 3;
if (attempts == 3)
{
    Console.WriteLine("Giving up");
}
```

## SA1132: Do not combine fields

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1132.html)

One field per declaration keeps each one visible and lets it carry its own documentation. Local variables are not reported.

**Breaks the rule**

```csharp
public class Parcel
{
    private int width, height;

    public int Area() => width * height;

    public void Resize(int size) => width = height = size;
}
```

**Fixed**

```csharp
public class Parcel
{
    private int width;
    private int height;

    public int Area() => width * height;

    public void Resize(int size) => width = height = size;
}
```

## SA1133: Do not combine attributes

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1133.html)

Each attribute gets its own square brackets, so adding or removing one is a single-line change.

**Breaks the rule**

```csharp
[Serializable, Obsolete("Use Invoice")]
public class Bill
{
    public decimal Total { get; init; }
}
```

**Fixed**

```csharp
[Serializable]
[Obsolete("Use Invoice")]
public class Bill
{
    public decimal Total { get; init; }
}
```

## SA1134: Attributes should not share line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1134.html)

An attribute goes on its own line, not beside another attribute or the member it applies to. Attributes on parameters are not reported.

**Breaks the rule**

```csharp
public class Order
{
    [Obsolete("Use Total")] public decimal Amount { get; init; }
}
```

**Fixed**

```csharp
public class Order
{
    [Obsolete("Use Total")]
    public decimal Amount { get; init; }
}
```

## SA1135: Using directives should be qualified

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1135.html)

A `using` inside a namespace can name another namespace relative to it, which hides where the types come from. Using directives at the top of the file are always fully qualified, so they never trigger it.

**Breaks the rule**

```csharp
namespace System.Orders
{
    using Text;

    public class OrderPrinter
    {
        public StringBuilder Output { get; } = new();
    }
}
```

**Fixed**

```csharp
namespace System.Orders
{
    using System.Text;

    public class OrderPrinter
    {
        public StringBuilder Output { get; } = new();
    }
}
```

## SA1136: Enum values should be on separate lines

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1136.html)

Each enum value goes on its own line, which keeps diffs small and leaves room for documentation.

**Breaks the rule**

```csharp
public enum OrderStatus
{
    Draft, Paid,
    Shipped,
}
```

**Fixed**

```csharp
public enum OrderStatus
{
    Draft,
    Paid,
    Shipped,
}
```

## SA1137: Elements should have the same indentation

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1137.html)

Siblings, such as statements in one block or members of one type, must share the same indentation. It checks them only against each other, not against the expected depth.

**Breaks the rule**

```csharp
var net = 100m;
if (net > 50m)
{
    net -= 5m;
      Console.WriteLine(net);
}
```

**Fixed**

```csharp
var net = 100m;
if (net > 50m)
{
    net -= 5m;
    Console.WriteLine(net);
}
```

## SA1139: Use literal suffix notation instead of casting

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1139.html)

A literal suffix such as `L` or `m` gives the constant its type directly instead of converting an `int` or `double`.

**Breaks the rule**

```csharp
var fileSize = (long)1024;
Console.WriteLine(fileSize);
```

**Fixed**

```csharp
var fileSize = 1024L;
Console.WriteLine(fileSize);
```

## SA1141: Use tuple syntax

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1141.html)

Tuple syntax is shorter than `ValueTuple<...>` and allows the elements to be named.

**Breaks the rule**

```csharp
public class OrderBook
{
    public ValueTuple<int, decimal> Summarise() => (3, 100m);
}
```

**Fixed**

```csharp
public class OrderBook
{
    public (int, decimal) Summarise() => (3, 100m);
}
```

## SA1142: Refer to tuple fields by name

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1142.html)

Reading a named tuple element as `Item1` throws away the name that explains it.

**Breaks the rule**

```csharp
(int Count, decimal Total) summary = (3, 100m);
Console.WriteLine(summary.Item2);
```

**Fixed**

```csharp
(int Count, decimal Total) summary = (3, 100m);
Console.WriteLine(summary.Total);
```

## SA1143: Conditional expressions must be formatted consistently

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1143.html)

A `?:` expression goes on one line, or puts `?` and `:` at the start of their own indented lines, or lines up a chain of conditions. Anything in between is reported.

**Breaks the rule**

```csharp
var total = 100m;
var shipping = total > 50m ? 0m :
    5m;
Console.WriteLine(shipping);
```

**Fixed**

```csharp
var total = 100m;
var shipping = total > 50m ? 0m : 5m;
Console.WriteLine(shipping);
```

## SA1200: Using directives should be placed correctly

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1200.html)

By default StyleCop wants `using` directives inside the namespace, the opposite of the .NET templates and IDE0065. Set the option to `outside_namespace` to flip it.

With this in `.editorconfig`:

```ini
[*.cs]
csharp_using_directive_placement = inside_namespace
```

**Breaks the rule**

```csharp
using System.Text;

namespace Shop.Orders;

public class OrderPrinter
{
    public StringBuilder Output { get; } = new();
}
```

**Fixed**

```csharp
namespace Shop.Orders;

using System.Text;

public class OrderPrinter
{
    public StringBuilder Output { get; } = new();
}
```

## SA1201: Elements should appear in the correct order

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1201.html)

Members follow a fixed order by kind: fields, constructors, finalizers, delegates, events, enums, interfaces, properties, indexers, operators, methods, then nested types. The order can be changed with `stylecop.ordering.memberKindOrder`.

**Breaks the rule**

```csharp
public class Invoice
{
    public decimal Total { get; }

    public Invoice(decimal total) => Total = total;
}
```

**Fixed**

```csharp
public class Invoice
{
    public Invoice(decimal total) => Total = total;

    public decimal Total { get; }
}
```

## SA1202: Elements should be ordered by access

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1202.html)

Among members of the same kind, the most accessible come first, from `public` down to `private`. This rules out keeping a private helper directly above its public caller.

**Breaks the rule**

```csharp
public class OrderService
{
    private static void Log(string message) => Console.WriteLine(message);

    public static void Save() => Log("Order saved");
}
```

**Fixed**

```csharp
public class OrderService
{
    public static void Save() => Log("Order saved");

    private static void Log(string message) => Console.WriteLine(message);
}
```

## SA1203: Constants should appear before fields

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1203.html)

Constants come before other fields of the same accessibility, so a type's fixed values are together at the top.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    private int attempts;
    private const int MaxAttempts = 3;

    public bool TryAgain() => ++attempts < MaxAttempts;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    private const int MaxAttempts = 3;
    private int attempts;

    public bool TryAgain() => ++attempts < MaxAttempts;
}
```

## SA1204: Static elements should appear before instance elements

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1204.html)

Among members of the same kind and accessibility, static ones come before instance ones.

**Breaks the rule**

```csharp
public class Order
{
    public void Ship() => Console.WriteLine("Shipped");

    public static Order Create() => new();
}
```

**Fixed**

```csharp
public class Order
{
    public static Order Create() => new();

    public void Ship() => Console.WriteLine("Shipped");
}
```

## SA1205: Partial elements should declare access

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1205.html)

A `partial` type without an access modifier may be public or internal depending on another file, so each part should say which.

**Breaks the rule**

```csharp
partial class OrderService
{
    public void Save() => Console.WriteLine("Saved");
}
```

**Fixed**

```csharp
internal partial class OrderService
{
    public void Save() => Console.WriteLine("Saved");
}
```

## SA1206: Declaration keywords should follow order

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1206.html)

Modifiers go in the order access, `static`, then the rest. IDE0036 covers the same ground with a configurable order.

**Breaks the rule**

```csharp
public class Order
{
    static public Order Create() => new();
}
```

**Fixed**

```csharp
public class Order
{
    public static Order Create() => new();
}
```

## SA1207: Protected should come before internal

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1207.html)

The two-word access levels are written `protected internal` and `private protected`. The compiler accepts either order, so this is only for consistency.

**Breaks the rule**

```csharp
public class Repository
{
    internal protected void Log(string message) => Console.WriteLine(message);
}
```

**Fixed**

```csharp
public class Repository
{
    protected internal void Log(string message) => Console.WriteLine(message);
}
```

## SA1208: System using directives should be placed before other using directives

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1208.html)

`System` namespaces come before all others in the `using` list. Set `dotnet_sort_system_directives_first = false` for purely alphabetical order.

**Breaks the rule**

```csharp
using Newtonsoft.Json;
using System.Text;

var output = new StringBuilder();
output.Append(JsonConvert.SerializeObject(new { Total = 100m }));
```

**Fixed**

```csharp
using System.Text;
using Newtonsoft.Json;

var output = new StringBuilder();
output.Append(JsonConvert.SerializeObject(new { Total = 100m }));
```

## SA1209: Using alias directives should be placed after other using directives

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1209.html)

Alias directives (`using X = ...`) come after all the plain `using` directives.

**Breaks the rule**

```csharp
using Json = Newtonsoft.Json.JsonConvert;
using System.Text;

var output = new StringBuilder();
output.Append(Json.SerializeObject(new { Total = 100m }));
```

**Fixed**

```csharp
using System.Text;
using Json = Newtonsoft.Json.JsonConvert;

var output = new StringBuilder();
output.Append(Json.SerializeObject(new { Total = 100m }));
```

## SA1210: Using directives should be ordered alphabetically by namespace

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1210.html)

Plain `using` directives are sorted alphabetically by namespace, which avoids merge conflicts and duplicates.

**Breaks the rule**

```csharp
using System.Text;
using System.Globalization;

var output = new StringBuilder();
output.Append(CultureInfo.InvariantCulture, $"{100m:N2}");
```

**Fixed**

```csharp
using System.Globalization;
using System.Text;

var output = new StringBuilder();
output.Append(CultureInfo.InvariantCulture, $"{100m:N2}");
```

## SA1211: Using alias directives should be ordered alphabetically by alias name

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1211.html)

Alias directives are sorted alphabetically by the alias, not by the type it points to.

**Breaks the rule**

```csharp
using Text = System.Text.StringBuilder;
using Json = Newtonsoft.Json.JsonConvert;

var output = new Text();
output.Append(Json.SerializeObject(new { Total = 100m }));
```

**Fixed**

```csharp
using Json = Newtonsoft.Json.JsonConvert;
using Text = System.Text.StringBuilder;

var output = new Text();
output.Append(Json.SerializeObject(new { Total = 100m }));
```

## SA1212: Property accessors should follow order

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1212.html)

In a property or indexer, `get` is written before `set` or `init`.

**Breaks the rule**

```csharp
public class Order
{
    public decimal Total { set; get; }
}
```

**Fixed**

```csharp
public class Order
{
    public decimal Total { get; set; }
}
```

## SA1213: Event accessors should follow order

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1213.html)

In an event with custom accessors, `add` is written before `remove`.

**Breaks the rule**

```csharp
public class OrderFeed
{
    private EventHandler? shipped;

    public event EventHandler Shipped
    {
        remove { shipped -= value; }
        add { shipped += value; }
    }
}
```

**Fixed**

```csharp
public class OrderFeed
{
    private EventHandler? shipped;

    public event EventHandler Shipped
    {
        add { shipped += value; }
        remove { shipped -= value; }
    }
}
```

## SA1214: Readonly fields should appear before non-readonly fields

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1214.html)

Among fields of the same accessibility, `readonly` ones come before those that can change.

**Breaks the rule**

```csharp
public class RetryPolicy(int limit)
{
    private int attempts;
    private readonly int maxAttempts = limit;

    public bool TryAgain() => ++attempts < maxAttempts;
}
```

**Fixed**

```csharp
public class RetryPolicy(int limit)
{
    private readonly int maxAttempts = limit;
    private int attempts;

    public bool TryAgain() => ++attempts < maxAttempts;
}
```

## SA1216: Using static directives should be placed at the correct location

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1216.html)

`using static` directives go after the plain ones and before the aliases.

**Breaks the rule**

```csharp
using static System.Math;
using System.Text;

var output = new StringBuilder();
output.Append(Max(10, 20));
```

**Fixed**

```csharp
using System.Text;
using static System.Math;

var output = new StringBuilder();
output.Append(Max(10, 20));
```

## SA1217: Using static directives should be ordered alphabetically

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1217.html)

`using static` directives are sorted alphabetically by the full type name.

**Breaks the rule**

```csharp
using static System.Math;
using static System.Console;

WriteLine(Max(10, 20));
```

**Fixed**

```csharp
using static System.Console;
using static System.Math;

WriteLine(Max(10, 20));
```

## SA1300: Element should begin with upper-case letter

✅ **Enabled** at `warning`

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1300.html)

Types, methods, properties, events and namespaces start with an upper-case letter.

**Breaks the rule**

```csharp
public class Order
{
    public void ship() => Console.WriteLine("Shipped");
}
```

**Fixed**

```csharp
public class Order
{
    public void Ship() => Console.WriteLine("Shipped");
}
```

## SA1301: Element should begin with lower-case letter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1301.html)

A placeholder for elements that must start with a lower-case letter, of which StyleCop defines none. SA1306, SA1312 and SA1313 cover fields, variables and parameters.

**Note:** The rule is documented as having no situation in which it reports, so it does nothing.

**Breaks the rule**

```csharp
var Total = 100m;
Console.WriteLine(Total);
```

**Fixed**

```csharp
var total = 100m;
Console.WriteLine(total);
```

## SA1302: Interface names should begin with I

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1302.html)

Interface names start with `I`, the convention throughout .NET.

**Breaks the rule**

```csharp
public interface OrderStore
{
    void Save(string orderId);
}
```

**Fixed**

```csharp
public interface IOrderStore
{
    void Save(string orderId);
}
```

## SA1303: Const field names should begin with upper-case letter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1303.html)

Constant fields start with an upper-case letter whatever their accessibility. Local constants are not reported.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    private const int maxAttempts = 3;

    public static bool CanRetry(int attempts) => attempts < maxAttempts;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    private const int MaxAttempts = 3;

    public static bool CanRetry(int attempts) => attempts < MaxAttempts;
}
```

## SA1304: Non-private readonly fields should begin with upper-case letter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1304.html)

A `readonly` field that other types can see starts with an upper-case letter, like a property. With SA1307 also on, that rule reports public and internal fields and this one only `protected` and `private protected` ones.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    protected readonly int maxAttempts = 3;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    protected readonly int MaxAttempts = 3;
}
```

## SA1305: Names should not use Hungarian notation

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1305.html)

Reports names starting with one or two lower-case letters and then a capital, taken to be a type prefix. Off by default and prone to false reports: `dbContext` and `idList` are caught unless `db` and `id` are added to `allowedHungarianPrefixes` in stylecop.json.

**Breaks the rule**

```csharp
var nAttempts = 3;
Console.WriteLine(nAttempts);
```

**Fixed**

```csharp
var attempts = 3;
Console.WriteLine(attempts);
```

## SA1306: Field names should begin with lower-case letter

⛔ **Cannot be enabled** alongside [IDE1006](IDE.md#ide1006-naming-styles)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- **Mutually exclusive with:** [IDE1006: Naming Styles](IDE.md#ide1006-naming-styles), because the naming rules this package sets want a private static field in `PascalCase`, not `camelCase`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1306.html)

Private and protected fields start with a lower-case letter. Constants and `static readonly` fields are exempt.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    private int Attempts;

    public bool TryAgain() => ++Attempts < 3;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    private int attempts;

    public bool TryAgain() => ++attempts < 3;
}
```

## SA1307: Accessible fields should begin with upper-case letter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1307.html)

Public and internal fields start with an upper-case letter, like properties.

**Breaks the rule**

```csharp
public class Parcel
{
    public int width;
}
```

**Fixed**

```csharp
public class Parcel
{
    public int Width;
}
```

## SA1308: Variable names should not be prefixed

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1308.html)

Prefixes such as `m_` and `s_` on field names are reported. This contradicts the `s_` convention for static fields used by the .NET runtime team.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    private int m_attempts;

    public bool TryAgain() => ++m_attempts < 3;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    private int attempts;

    public bool TryAgain() => ++attempts < 3;
}
```

## SA1309: Field names should not begin with underscore

⛔ **Cannot be enabled** alongside [IDE1006](IDE.md#ide1006-naming-styles)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- **Mutually exclusive with:** [IDE1006: Naming Styles](IDE.md#ide1006-naming-styles), because the naming rules this package sets want a private instance field to start with an underscore
- **Mutually exclusive with:** [SX1309: Field names should begin with underscore](#sx1309-field-names-should-begin-with-underscore), because one forbids the leading underscore the other requires
- **Mutually exclusive with:** [SX1309S: Static field names should begin with underscore](#sx1309s-static-field-names-should-begin-with-underscore), because one forbids the leading underscore the other requires on static fields
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1309.html)

Field names must not start with an underscore. This contradicts the widespread `_camelCase` convention for private fields, so leave it off where that is used.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    private int _attempts;

    public bool TryAgain() => ++_attempts < 3;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    private int attempts;

    public bool TryAgain() => ++attempts < 3;
}
```

## SA1310: Field names should not contain underscore

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1310.html)

Field names must not contain underscores between words, which also catches `UPPER_CASE` constants. The code fix only deletes the underscores, giving `MAXATTEMPTS` here, so rename by hand.

**Breaks the rule**

```csharp
public class RetryPolicy
{
    private const int MAX_ATTEMPTS = 3;

    public static bool CanRetry(int attempts) => attempts < MAX_ATTEMPTS;
}
```

**Fixed**

```csharp
public class RetryPolicy
{
    private const int MaxAttempts = 3;

    public static bool CanRetry(int attempts) => attempts < MaxAttempts;
}
```

## SA1311: Static readonly fields should begin with upper-case letter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1311.html)

Reports a static readonly field whose name starts with a lower-case letter; the convention treats such fields like constants. It ignores a leading underscore, so it does not enforce or forbid `_name`.

**Breaks the rule**

```csharp
public static class RetryPolicy
{
    internal static readonly TimeSpan initialDelay = TimeSpan.FromSeconds(2);
}
```

**Fixed**

```csharp
public static class RetryPolicy
{
    internal static readonly TimeSpan InitialDelay = TimeSpan.FromSeconds(2);
}
```

## SA1312: Variable names should begin with lower-case letter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1312.html)

Reports a local variable whose name starts with an upper-case letter, which makes it look like a property or type.

**Breaks the rule**

```csharp
int[] prices = [12, 30, 8];
int Total = prices.Sum();
Console.WriteLine(Total);
```

**Fixed**

```csharp
int[] prices = [12, 30, 8];
int total = prices.Sum();
Console.WriteLine(total);
```

## SA1313: Parameter names should begin with lower-case letter

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1313.html)

Reports a parameter whose name starts with an upper-case letter. Positional record parameters are exempt because they become properties.

**Breaks the rule**

```csharp
public class Basket
{
    public decimal Total { get; private set; }

    public void Add(decimal Price) => Total += Price;
}
```

**Fixed**

```csharp
public class Basket
{
    public decimal Total { get; private set; }

    public void Add(decimal price) => Total += price;
}
```

## SA1314: Type parameter names should begin with T

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1314.html)

Reports a type parameter whose name does not start with `T`, which makes it hard to tell from a real type.

**Breaks the rule**

```csharp
public interface IRepository<Entity>
{
    Entity? Find(int id);
}
```

**Fixed**

```csharp
public interface IRepository<TEntity>
{
    TEntity? Find(int id);
}
```

## SA1315: Parameter names should match inherited names

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1315.html)

Reports a parameter named differently from the one it overrides or implements, which breaks callers using named arguments. It overlaps APB0003, and also reports common renames of framework names such as the `obj` in `Equals(object obj)`.

**Breaks the rule**

```csharp
public abstract class Exporter
{
    public abstract void Export(string path);
}

public class CsvExporter : Exporter
{
    public override void Export(string file) => File.WriteAllText(file, "id,total");
}
```

**Fixed**

```csharp
public abstract class Exporter
{
    public abstract void Export(string path);
}

public class CsvExporter : Exporter
{
    public override void Export(string path) => File.WriteAllText(path, "id,total");
}
```

## SA1316: Tuple element names should use correct casing

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1316.html)

Reports tuple element names that do not use the configured casing. The default is PascalCase; set `tupleElementNameCasing` in stylecop.json for camelCase.

**Breaks the rule**

```csharp
public class PriceRange
{
    public (decimal min, decimal max) Limits() => (5m, 250m);
}
```

**Fixed**

```csharp
public class PriceRange
{
    public (decimal Min, decimal Max) Limits() => (5m, 250m);
}
```

## SA1317: Identifier should be named only with Latin letters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1317.html)

Reports declared names containing letters outside A-Z and a-z, because look-alike letters from other alphabets are easy to miss. Accented letters such as `é` are reported too.

**Breaks the rule**

```csharp
public class Café
{
    public int Tables { get; set; }
}
```

**Fixed**

```csharp
public class Cafe
{
    public int Tables { get; set; }
}
```

## SA1400: Access modifier should be declared

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1400.html)

Reports types and members with no explicit access modifier, where the reader has to remember the default. IDE0040 covers the same ground.

**Breaks the rule**

```csharp
class Invoice
{
    decimal total;

    public void Add(decimal amount) => total += amount;
}
```

**Fixed**

```csharp
internal class Invoice
{
    private decimal total;

    public void Add(decimal amount) => total += amount;
}
```

## SA1401: Fields should be private

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1401.html)

Reports non-private fields in classes, which expose state that a property could control.

**Breaks the rule**

```csharp
public class Customer
{
    public string Name = "";
}
```

**Fixed**

```csharp
public class Customer
{
    public string Name { get; set; } = "";
}
```

## SA1402: File may only contain a single type

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1402.html)

Reports a file that declares more than one top-level type, so each type can be found by file name. By default classes and records count; `topLevelTypes` in stylecop.json adds other kinds.

**Breaks the rule**

```csharp
public class Order
{
    public int Id { get; set; }
}

public class Invoice
{
    public int Number { get; set; }
}
```

**Fixed**

```csharp
// Invoice moves to Invoice.cs.
public class Order
{
    public int Id { get; set; }
}
```

## SA1403: File may only contain a single namespace

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1403.html)

Reports a file that declares more than one namespace, which hides types from anyone browsing by folder.

**Breaks the rule**

```csharp
namespace Shop.Orders
{
    public class Order;
}

namespace Shop.Billing
{
    public class Invoice;
}
```

**Fixed**

```csharp
// Shop.Billing.Invoice moves to its own file.
namespace Shop.Orders
{
    public class Order;
}
```

## SA1404: Code analysis suppression should have justification

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1404.html)

Reports `[SuppressMessage]` without a `Justification`, which leaves later readers guessing whether the suppression is still needed. The code fix inserts only a placeholder, and that placeholder is itself reported.

**Breaks the rule**

```csharp
using System.Diagnostics.CodeAnalysis;

public class Importer
{
    [SuppressMessage("Design", "CA1031:Do not catch general exception types")]
    public bool TryImport(Action import)
    {
        try { import(); return true; }
        catch (Exception) { return false; }
    }
}
```

**Fixed**

```csharp
using System.Diagnostics.CodeAnalysis;

public class Importer
{
    [SuppressMessage("Design", "CA1031:Do not catch general exception types", Justification = "Plug-ins may throw anything.")]
    public bool TryImport(Action import)
    {
        try { import(); return true; }
        catch (Exception) { return false; }
    }
}
```

## SA1405: Debug.Assert should provide message text

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1405.html)

Reports `Debug.Assert` without a message, so a failed assertion does not say what was expected.

**Breaks the rule**

```csharp
using System.Diagnostics;

int quantity = args.Length;
Debug.Assert(quantity > 0);
Console.WriteLine(quantity);
```

**Fixed**

```csharp
using System.Diagnostics;

int quantity = args.Length;
Debug.Assert(quantity > 0, "Quantity must be positive.");
Console.WriteLine(quantity);
```

## SA1406: Debug.Fail should provide message text

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1406.html)

Reports `Debug.Fail` with an empty or null message, which stops the program without saying why.

**Breaks the rule**

```csharp
using System.Diagnostics;

if (args.Length == 0)
{
    Debug.Fail("");
}
```

**Fixed**

```csharp
using System.Diagnostics;

if (args.Length == 0)
{
    Debug.Fail("An input file is required.");
}
```

## SA1407: Arithmetic, bitwise, and shift expressions should declare precedence

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1407.html)

Reports arithmetic, bitwise and shift expressions that mix operators of different precedence without parentheses. It fires on familiar cases such as `a + b * c`, so expect noise in numeric code.

**Breaks the rule**

```csharp
decimal price = 20m, shipping = 5m;
int quantity = 3;
decimal total = shipping + price * quantity;
Console.WriteLine(total);
```

**Fixed**

```csharp
decimal price = 20m, shipping = 5m;
int quantity = 3;
decimal total = shipping + (price * quantity);
Console.WriteLine(total);
```

## SA1408: Conditional expressions should declare precedence

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1408.html)

Reports conditions that mix `&&` and `||` without parentheses, where the grouping is easy to misread.

**Breaks the rule**

```csharp
bool isAdmin = args.Contains("admin"), isOwner = args.Contains("owner"), isLocked = args.Contains("locked");
bool canEdit = isAdmin || isOwner && !isLocked;
Console.WriteLine(canEdit);
```

**Fixed**

```csharp
bool isAdmin = args.Contains("admin"), isOwner = args.Contains("owner"), isLocked = args.Contains("locked");
bool canEdit = isAdmin || (isOwner && !isLocked);
Console.WriteLine(canEdit);
```

## SA1409: Remove unnecessary code

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1409.html)

Meant to report code that can be removed without changing behaviour, such as an empty `finally`. Enabling it has no effect.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
try
{
    Console.WriteLine("Importing");
}
finally
{
}
```

**Fixed**

```csharp
Console.WriteLine("Importing");
```

## SA1410: Remove delegate parenthesis when possible

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1410.html)

Reports empty parentheses on an anonymous method that takes no parameters. It only concerns the old `delegate` syntax, not lambdas.

**Breaks the rule**

```csharp
Action notify = delegate() { Console.WriteLine("Order shipped"); };
notify();
```

**Fixed**

```csharp
Action notify = delegate { Console.WriteLine("Order shipped"); };
notify();
```

## SA1411: Attribute constructor should not use unnecessary parenthesis

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1411.html)

Reports empty parentheses on an attribute that is given no arguments, since they add nothing.

**Breaks the rule**

```csharp
public class LegacyClient
{
    [Obsolete()]
    public void Connect() => Console.WriteLine("Connecting");
}
```

**Fixed**

```csharp
public class LegacyClient
{
    [Obsolete]
    public void Connect() => Console.WriteLine("Connecting");
}
```

## SA1412: Store files as UTF-8 with byte order mark

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [SX1412: Store files as UTF-8 without byte order mark](#sx1412-store-files-as-utf-8-without-byte-order-mark), because one requires the byte order mark the other forbids
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1412.html)

Reports source files not saved as UTF-8 with a byte order mark. It is the opposite of SX1412, so enable at most one of them.

**Note:** The byte order mark is three invisible bytes at the start of the file, so both blocks look the same; the analyzer was confirmed to report a file without the mark and accept one with it.

**Breaks the rule**

```csharp
public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
public class Order
{
    public int Id { get; set; }
}
```

## SA1413: Use trailing comma in multi-line initializers and lists

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1413.html)

Reports a multi-line initializer, enum or similar list whose last item has no trailing comma. With the comma, adding an item changes one line in the diff instead of two; MA0007 is similar.

**Breaks the rule**

```csharp
public enum OrderStatus
{
    Pending,
    Shipped,
    Delivered
}
```

**Fixed**

```csharp
public enum OrderStatus
{
    Pending,
    Shipped,
    Delivered,
}
```

## SA1414: Tuple types in signatures should have element names

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1414.html)

Reports unnamed tuple elements in member signatures, which leave callers with `Item1` and `Item2`.

**Breaks the rule**

```csharp
public class PriceRange
{
    public (decimal, decimal) Limits() => (5m, 250m);
}
```

**Fixed**

```csharp
public class PriceRange
{
    public (decimal Min, decimal Max) Limits() => (5m, 250m);
}
```

## SA1500: Braces for multi-line statements should not share line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1500.html)

Reports a brace of a multi-line block that shares its line with other code. It enforces Allman braces, so it reports every block in a K&R-style codebase.

**Breaks the rule**

```csharp
if (args.Length == 0) {
    Console.WriteLine("No orders");
}
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
```

## SA1501: Statement should not be on a single line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1501.html)

Reports a braced statement written entirely on one line. Empty `catch` and `finally` blocks are allowed.

**Breaks the rule**

```csharp
if (args.Length == 0) { return; }

Console.WriteLine(args[0]);
```

**Fixed**

```csharp
if (args.Length == 0)
{
    return;
}

Console.WriteLine(args[0]);
```

## SA1502: Element should not be on a single line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1502.html)

Reports a type or member whose braces are all on one line. Single-line accessors are allowed, but empty bodies such as `{ }` are reported.

**Breaks the rule**

```csharp
public class Greeter
{
    public string Greet(string name) { return $"Hello {name}"; }
}
```

**Fixed**

```csharp
public class Greeter
{
    public string Greet(string name)
    {
        return $"Hello {name}";
    }
}
```

## SA1503: Braces should not be omitted

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1503.html)

Reports a control-flow statement whose body has no braces. It overlaps IDE0011, and `allowBracelessIfStatements` in stylecop.json can permit single-line jumps such as `if (x) return;`.

**Breaks the rule**

```csharp
if (args.Length == 0)
    return;

Console.WriteLine(args[0]);
```

**Fixed**

```csharp
if (args.Length == 0)
{
    return;
}

Console.WriteLine(args[0]);
```

## SA1504: All accessors should be single-line or multi-line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1504.html)

Reports a property, indexer or event where one accessor is on a single line and another spans several.

**Breaks the rule**

```csharp
public class Product
{
    private decimal price;

    public decimal Price
    {
        get { return price; }
        set
        {
            price = Math.Max(0, value);
        }
    }
}
```

**Fixed**

```csharp
public class Product
{
    private decimal price;

    public decimal Price
    {
        get { return price; }
        set { price = Math.Max(0, value); }
    }
}
```

## SA1505: Opening braces should not be followed by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1505.html)

Reports a blank line directly after an opening brace.

**Breaks the rule**

```csharp
if (args.Length == 0)
{

    Console.WriteLine("No orders");
}
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
```

## SA1506: Element documentation headers should not be followed by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1506.html)

Reports a blank line between a documentation comment and the element it describes, which makes them look unrelated.

**Breaks the rule**

```csharp
/// <summary>A customer order.</summary>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
/// <summary>A customer order.</summary>
public class Order
{
    public int Id { get; set; }
}
```

## SA1507: Code should not contain multiple blank lines in a row

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1507.html)

Reports two or more blank lines in a row.

**Breaks the rule**

```csharp
int count = args.Length;


Console.WriteLine(count);
```

**Fixed**

```csharp
int count = args.Length;

Console.WriteLine(count);
```

## SA1508: Closing braces should not be preceded by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1508.html)

Reports a blank line directly before a closing brace.

**Breaks the rule**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");

}
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
```

## SA1509: Opening braces should not be preceded by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1509.html)

Reports a blank line directly before an opening brace, which separates a block from the statement or member it belongs to.

**Breaks the rule**

```csharp
if (args.Length == 0)

{
    Console.WriteLine("No orders");
}
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
```

## SA1510: Chained statement blocks should not be preceded by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1510.html)

Reports a blank line before `else`, `catch` or `finally`, which hides that the blocks belong together.

**Breaks the rule**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}

else
{
    Console.WriteLine($"{args.Length} orders");
}
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
else
{
    Console.WriteLine($"{args.Length} orders");
}
```

## SA1511: While-do footer should not be preceded by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1511.html)

Reports a blank line before the `while` of a do-while loop, which makes it look like a separate statement.

**Breaks the rule**

```csharp
int attempt = 0;
do
{
    attempt++;
}

while (attempt < 3);
```

**Fixed**

```csharp
int attempt = 0;
do
{
    attempt++;
}
while (attempt < 3);
```

## SA1512: Single-line comments should not be followed by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1512.html)

Reports a `//` comment followed by a blank line, which separates it from the code it describes.

**Breaks the rule**

```csharp
string[] orders = args;

// A single order ships at the flat rate.

decimal shipping = orders.Length == 1 ? 5m : orders.Length * 4m;
Console.WriteLine(shipping);
```

**Fixed**

```csharp
string[] orders = args;

// A single order ships at the flat rate.
decimal shipping = orders.Length == 1 ? 5m : orders.Length * 4m;
Console.WriteLine(shipping);
```

## SA1513: Closing brace should be followed by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1513.html)

Reports a closing brace followed directly by another statement or member instead of a blank line. Chained blocks such as `else` and nested closing braces are exempt.

**Breaks the rule**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
Console.WriteLine("Done");
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}

Console.WriteLine("Done");
```

## SA1514: Element documentation header should be preceded by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1514.html)

Reports a documentation comment with no blank line above it, unless it is the first item in its scope.

**Breaks the rule**

```csharp
public class Order
{
    /// <summary>Gets or sets the order number.</summary>
    public int Id { get; set; }
    /// <summary>Gets or sets the order total.</summary>
    public decimal Total { get; set; }
}
```

**Fixed**

```csharp
public class Order
{
    /// <summary>Gets or sets the order number.</summary>
    public int Id { get; set; }

    /// <summary>Gets or sets the order total.</summary>
    public decimal Total { get; set; }
}
```

## SA1515: Single-line comment should be preceded by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1515.html)

Reports a `//` comment on its own line with no blank line above it, unless it is the first item in its scope.

**Breaks the rule**

```csharp
int count = args.Length;
// A single order ships at the flat rate.
decimal shipping = count == 1 ? 5m : count * 4m;
Console.WriteLine(shipping);
```

**Fixed**

```csharp
int count = args.Length;

// A single order ships at the flat rate.
decimal shipping = count == 1 ? 5m : count * 4m;
Console.WriteLine(shipping);
```

## SA1516: Elements should be separated by blank line

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1516.html)

Reports adjacent members or types with no blank line between them. Runs of fields and of one-line properties are exempt, but one-line methods, including those in interfaces, are not.

**Breaks the rule**

```csharp
public interface IOrderStore
{
    void Save(int orderId);
    void Delete(int orderId);
}
```

**Fixed**

```csharp
public interface IOrderStore
{
    void Save(int orderId);

    void Delete(int orderId);
}
```

## SA1517: Code should not contain blank lines at start of file

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1517.html)

Reports blank lines at the start of a file.

**Breaks the rule**

```csharp

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
public class Order
{
    public int Id { get; set; }
}
```

## SA1518: Use line endings correctly at end of file

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1518.html)

Reports blank lines at the end of a file. By default a single final newline is optional; `newlineAtEndOfFile` in stylecop.json can require or forbid it.

**Breaks the rule**

```csharp
public class Order
{
    public int Id { get; set; }
}
    
```

**Fixed**

```csharp
public class Order
{
    public int Id { get; set; }
}
```

## SA1519: Braces should not be omitted from multi-line child statement

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1519.html)

Reports a brace-less body that spans several lines, where it is easy to misjudge which code belongs to the statement. It is a milder alternative to SA1503, which reports every missing brace.

**Breaks the rule**

```csharp
if (args.Length == 0)
    Console.WriteLine(
        "No orders were supplied.");
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine(
        "No orders were supplied.");
}
```

## SA1520: Use braces consistently

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1520.html)

Reports an `if`/`else` chain where some clauses have braces and others do not. It is a milder alternative to SA1503, which reports every missing brace.

**Breaks the rule**

```csharp
if (args.Length == 0)
    Console.WriteLine("No orders");
else
{
    Console.WriteLine($"{args.Length} orders");
}
```

**Fixed**

```csharp
if (args.Length == 0)
{
    Console.WriteLine("No orders");
}
else
{
    Console.WriteLine($"{args.Length} orders");
}
```

## SA1600: Elements should be documented

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1600.html)

Reports a type or member with no documentation comment. By default this includes internal elements but not private ones, so it is noisy in applications; the `documentationRules` settings in stylecop.json narrow it.

**Breaks the rule**

```csharp
/// <summary>Calculates order totals.</summary>
public class OrderCalculator
{
    public decimal AddTax(decimal net) => net * 1.2m;
}
```

**Fixed**

```csharp
/// <summary>Calculates order totals.</summary>
public class OrderCalculator
{
    /// <summary>Adds sales tax to a net amount.</summary>
    /// <param name="net">The amount before tax.</param>
    /// <returns>The amount including tax.</returns>
    public decimal AddTax(decimal net) => net * 1.2m;
}
```

## SA1601: Partial elements should be documented

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1601.html)

Reports a partial type or member with no documentation comment on any part. It is the partial counterpart of SA1600.

**Breaks the rule**

```csharp
public partial class OrderCalculator
{
}
```

**Fixed**

```csharp
/// <summary>Calculates order totals.</summary>
public partial class OrderCalculator
{
}
```

## SA1602: Enumeration items should be documented

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1602.html)

Reports an enum member with no documentation comment, even where its name already says everything.

**Breaks the rule**

```csharp
/// <summary>The state of an order.</summary>
public enum OrderStatus
{
    /// <summary>The order has not been sent.</summary>
    Pending,

    Shipped,
}
```

**Fixed**

```csharp
/// <summary>The state of an order.</summary>
public enum OrderStatus
{
    /// <summary>The order has not been sent.</summary>
    Pending,

    /// <summary>The order has left the warehouse.</summary>
    Shipped,
}
```

## SA1603: Documentation should contain valid XML

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1603.html)

Meant to report documentation comments that are not well-formed XML. Enabling it has no effect; the compiler reports the same problem as CS1570 when documentation is generated.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <summary>Calculates order totals.
public class OrderCalculator
{
}
```

**Fixed**

```csharp
/// <summary>Calculates order totals.</summary>
public class OrderCalculator
{
}
```

## SA1604: Element documentation should have summary

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1604.html)

Reports a documentation comment that has no `<summary>`, the part editors show in tooltips.

**Breaks the rule**

```csharp
/// <remarks>Rates change every April.</remarks>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
/// <remarks>Rates change every April.</remarks>
public class TaxTable
{
}
```

## SA1605: Partial element documentation should have summary

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1605.html)

Reports a documented partial element with neither a `<summary>` nor a `<content>` tag. Use `<content>` on the secondary parts of a partial type.

**Breaks the rule**

```csharp
/// <remarks>Rates change every April.</remarks>
public partial class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
/// <remarks>Rates change every April.</remarks>
public partial class TaxTable
{
}
```

## SA1606: Element documentation should have summary text

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1606.html)

Reports an empty `<summary>`, which looks documented but tells the reader nothing.

**Breaks the rule**

```csharp
/// <summary>
/// </summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>
/// Looks up tax rates by country.
/// </summary>
public class TaxTable
{
}
```

## SA1607: Partial element documentation should have summary text

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1607.html)

Reports an empty `<summary>` or `<content>` on a partial element. It is the partial counterpart of SA1606.

**Breaks the rule**

```csharp
/// <summary>
/// </summary>
public partial class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>
/// Looks up tax rates by country.
/// </summary>
public partial class TaxTable
{
}
```

## SA1608: Element documentation should not have default summary

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1608.html)

Reports a summary still holding the "Summary description for" text that Visual Studio templates generate.

**Breaks the rule**

```csharp
/// <summary>
/// Summary description for TaxTable.
/// </summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>
/// Looks up tax rates by country.
/// </summary>
public class TaxTable
{
}
```

## SA1609: Property documentation should have value

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1609.html)

Reports a documented property without a `<value>` tag. The text usually repeats the summary, so the rule adds a lot of writing for little gain.

**Breaks the rule**

```csharp
public class Order
{
    /// <summary>Gets or sets the order total.</summary>
    public decimal Total { get; set; }
}
```

**Fixed**

```csharp
public class Order
{
    /// <summary>Gets or sets the order total.</summary>
    /// <value>The order total.</value>
    public decimal Total { get; set; }
}
```

## SA1610: Property documentation should have value text

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1610.html)

Reports an empty `<value>` tag on a property. Properties without the tag are left alone, unlike with SA1609.

**Breaks the rule**

```csharp
public class Order
{
    /// <summary>Gets or sets the order total.</summary>
    /// <value></value>
    public decimal Total { get; set; }
}
```

**Fixed**

```csharp
public class Order
{
    /// <summary>Gets or sets the order total.</summary>
    /// <value>The order total.</value>
    public decimal Total { get; set; }
}
```

## SA1611: Element parameters should be documented

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1611.html)

Reports a parameter with no `<param>` tag on an element that has a documentation comment.

**Breaks the rule**

```csharp
public class PriceList
{
    /// <summary>Applies a discount to a price.</summary>
    /// <param name="price">The original price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Discount(decimal price, decimal rate) => price * (1 - rate);
}
```

**Fixed**

```csharp
public class PriceList
{
    /// <summary>Applies a discount to a price.</summary>
    /// <param name="price">The original price.</param>
    /// <param name="rate">The discount as a fraction of the price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Discount(decimal price, decimal rate) => price * (1 - rate);
}
```

## SA1612: Element parameter documentation should match element parameters

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1612.html)

Reports a `<param>` tag that names a parameter the element does not have, or lists parameters in the wrong order. The code fix renames the tag but discards its text.

**Breaks the rule**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="amount">The original price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Halve(decimal price) => price / 2;
}
```

**Fixed**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="price">The original price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Halve(decimal price) => price / 2;
}
```

## SA1613: Element parameter documentation should declare parameter name

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1613.html)

Reports a `<param>` tag with a missing or empty `name`, so the text belongs to no parameter.

**Breaks the rule**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param>The original price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Halve(decimal price) => price / 2;
}
```

**Fixed**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="price">The original price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Halve(decimal price) => price / 2;
}
```

## SA1614: Element parameter documentation should have text

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1614.html)

Reports a `<param>` tag with no text, as editors generate when stubbing a comment.

**Breaks the rule**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="price"></param>
    /// <returns>The reduced price.</returns>
    public decimal Halve(decimal price) => price / 2;
}
```

**Fixed**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="price">The original price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Halve(decimal price) => price / 2;
}
```

## SA1615: Element return value should be documented

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1615.html)

Reports a documented method that returns a value but has no `<returns>` tag. The code fix can only add an empty tag, which SA1616 then reports.

**Breaks the rule**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="price">The original price.</param>
    public decimal Halve(decimal price) => price / 2;
}
```

**Fixed**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="price">The original price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Halve(decimal price) => price / 2;
}
```

## SA1616: Element return value documentation should have text

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1616.html)

Reports a `<returns>` tag with no text.

**Breaks the rule**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="price">The original price.</param>
    /// <returns></returns>
    public decimal Halve(decimal price) => price / 2;
}
```

**Fixed**

```csharp
public class PriceList
{
    /// <summary>Halves a price.</summary>
    /// <param name="price">The original price.</param>
    /// <returns>The reduced price.</returns>
    public decimal Halve(decimal price) => price / 2;
}
```

## SA1617: Void return value should not be documented

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1617.html)

Reports a `<returns>` tag on a method that returns nothing, usually left over from an earlier signature.

**Breaks the rule**

```csharp
public class Notifier
{
    /// <summary>Prints a message.</summary>
    /// <param name="text">The message to print.</param>
    /// <returns>True when printed.</returns>
    public void Send(string text) => Console.WriteLine(text);
}
```

**Fixed**

```csharp
public class Notifier
{
    /// <summary>Prints a message.</summary>
    /// <param name="text">The message to print.</param>
    public void Send(string text) => Console.WriteLine(text);
}
```

## SA1618: Generic type parameters should be documented

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1618.html)

Reports a type parameter with no `<typeparam>` tag on a documented generic type or method.

**Breaks the rule**

```csharp
/// <summary>Stores items in memory.</summary>
public class MemoryStore<TItem>
{
}
```

**Fixed**

```csharp
/// <summary>Stores items in memory.</summary>
/// <typeparam name="TItem">The type of item to store.</typeparam>
public class MemoryStore<TItem>
{
}
```

## SA1619: Generic type parameters should be documented partial class

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1619.html)

Reports a type parameter with no `<typeparam>` tag on a partial generic type that has a `<summary>`. Parts documented with `<content>` are exempt.

**Breaks the rule**

```csharp
/// <summary>Stores items in memory.</summary>
public partial class MemoryStore<TItem>
{
}
```

**Fixed**

```csharp
/// <summary>Stores items in memory.</summary>
/// <typeparam name="TItem">The type of item to store.</typeparam>
public partial class MemoryStore<TItem>
{
}
```

## SA1620: Generic type parameter documentation should match type parameters

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1620.html)

Reports a `<typeparam>` tag that names a type parameter the element does not have, or lists them in the wrong order.

**Breaks the rule**

```csharp
/// <summary>Stores items in memory.</summary>
/// <typeparam name="TEntity">The type of item to store.</typeparam>
public class MemoryStore<TItem>
{
}
```

**Fixed**

```csharp
/// <summary>Stores items in memory.</summary>
/// <typeparam name="TItem">The type of item to store.</typeparam>
public class MemoryStore<TItem>
{
}
```

## SA1621: Generic type parameter documentation should declare parameter name

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1621.html)

Reports a `<typeparam>` tag with a missing or empty `name`, so the text belongs to no type parameter.

**Breaks the rule**

```csharp
/// <summary>Stores items in memory.</summary>
/// <typeparam>The type of item to store.</typeparam>
public class MemoryStore<TItem>
{
}
```

**Fixed**

```csharp
/// <summary>Stores items in memory.</summary>
/// <typeparam name="TItem">The type of item to store.</typeparam>
public class MemoryStore<TItem>
{
}
```

## SA1622: Generic type parameter documentation should have text

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1622.html)

Reports a `<typeparam>` tag with no text.

**Breaks the rule**

```csharp
/// <summary>Stores items in memory.</summary>
/// <typeparam name="TItem"></typeparam>
public class MemoryStore<TItem>
{
}
```

**Fixed**

```csharp
/// <summary>Stores items in memory.</summary>
/// <typeparam name="TItem">The type of item to store.</typeparam>
public class MemoryStore<TItem>
{
}
```

## SA1623: Property summary documentation should match accessors

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1623.html)

Requires a property summary to start with wording that matches its accessors, such as "Gets" or "Gets or sets". Bool properties need "Gets a value indicating whether" or the matching variant.

**Breaks the rule**

```csharp
public class Order
{
    /// <summary>The order total.</summary>
    public decimal Total { get; set; }
}
```

**Fixed**

```csharp
public class Order
{
    /// <summary>Gets or sets the order total.</summary>
    public decimal Total { get; set; }
}
```

## SA1624: Property summary documentation should omit accessor with restricted access

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1624.html)

Reports a summary starting "Gets or sets" when one accessor is less visible than the property, since most callers cannot use it.

**Breaks the rule**

```csharp
public class Order
{
    /// <summary>Gets or sets the order total.</summary>
    public decimal Total { get; private set; }
}
```

**Fixed**

```csharp
public class Order
{
    /// <summary>Gets the order total.</summary>
    public decimal Total { get; private set; }
}
```

## SA1625: Element documentation should not contain duplicate entries

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1625.html)

Reports two tags in one comment with identical text, a sign of copy and paste.

**Breaks the rule**

```csharp
public class NameFormatter
{
    /// <summary>Joins two names.</summary>
    /// <param name="first">Part of the name.</param>
    /// <param name="last">Part of the name.</param>
    /// <returns>The full name.</returns>
    public string Join(string first, string last) => $"{first} {last}";
}
```

**Fixed**

```csharp
public class NameFormatter
{
    /// <summary>Joins two names.</summary>
    /// <param name="first">The given name.</param>
    /// <param name="last">The family name.</param>
    /// <returns>The full name.</returns>
    public string Join(string first, string last) => $"{first} {last}";
}
```

## SA1626: Single-line comments should not use documentation style slashes

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1626.html)

Reports `///` on an ordinary comment, since three slashes are reserved for documentation.

**Breaks the rule**

```csharp
public class NameFormatter
{
    public string Join(string first, string last)
    {
        /// Family names are always upper case.
        return $"{first} {last.ToUpperInvariant()}";
    }
}
```

**Fixed**

```csharp
public class NameFormatter
{
    public string Join(string first, string last)
    {
        // Family names are always upper case.
        return $"{first} {last.ToUpperInvariant()}";
    }
}
```

## SA1627: Documentation text should not be empty

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1627.html)

Reports an empty documentation tag, such as `<remarks>` or `<example>`, that no more specific rule covers.

**Breaks the rule**

```csharp
/// <summary>Looks up tax rates by country.</summary>
/// <remarks></remarks>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
/// <remarks>Rates change every April.</remarks>
public class TaxTable
{
}
```

## SA1628: Documentation text should begin with a capital letter

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1628.html)

Meant to report documentation text that does not begin with a capital letter. Enabling it has no effect.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <summary>looks up tax rates by country.</summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public class TaxTable
{
}
```

## SA1629: Documentation text should end with a period

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1629.html)

Reports documentation text that does not end with a full stop, question mark or exclamation mark. `excludeFromPunctuationCheck` in stylecop.json exempts chosen tags.

**Breaks the rule**

```csharp
/// <summary>Looks up tax rates by country</summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public class TaxTable
{
}
```

## SA1630: Documentation text should contain whitespace

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1630.html)

Meant to report documentation text with no spaces, a sign that it is not a real description. Enabling it has no effect.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <summary>Taxrates.</summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public class TaxTable
{
}
```

## SA1631: Documentation should meet character percentage

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1631.html)

Meant to report documentation text made up mostly of symbols rather than letters. Enabling it has no effect.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <summary>--- (tax) --- %%% ---.</summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public class TaxTable
{
}
```

## SA1632: Documentation text should meet minimum character length

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1632.html)

Meant to report documentation text too short to be useful. Enabling it has no effect.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <summary>A table.</summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public class TaxTable
{
}
```

## SA1633: File should have header

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1633.html)

Reports a file with no header comment at the top. The default is StyleCop's XML form; stylecop.json, added to the project as an additional file, sets the text or switches to plain comments.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

## SA1634: File header should show copyright

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1634.html)

Reports an XML file header that has no `<copyright>` tag. It does not apply when `xmlHeader` is false in stylecop.json.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
// <author>Sales team</author>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>
// <author>Sales team</author>

public class Order
{
    public int Id { get; set; }
}
```

## SA1635: File header should have copyright text

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1635.html)

Reports a file header whose `<copyright>` tag has no text.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
// <copyright file="Order.cs" company="Contoso">
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

## SA1636: File header copyright text should match

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1636.html)

Reports a file header whose copyright text differs from `copyrightText` in stylecop.json. Without that setting it expects the default text for the placeholder company.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Property of Contoso.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

## SA1637: File header should contain file name

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1637.html)

Reports a file header whose `<copyright>` tag has no `file` attribute.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
// <copyright company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

## SA1638: File header file name documentation should match file name

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1638.html)

Reports a file header whose `file` attribute does not match the real file name, as happens after a rename. The example file is Order.cs.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
// <copyright file="Purchase.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

## SA1639: File header should have summary

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1639.html)

Reports a file header with no `<summary>` tag, or an empty one. The text tends to repeat the documentation of the type in the file.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>
// <summary>Defines the Order class.</summary>

public class Order
{
    public int Id { get; set; }
}
```

## SA1640: File header should have valid company text

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1640.html)

Reports a file header whose `<copyright>` tag has a missing or empty `company` attribute.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
// <copyright file="Order.cs" company="">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

## SA1641: File header company name text should match

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1641.html)

Reports a file header whose `company` attribute differs from `companyName` in stylecop.json. It reports nothing until `companyName` is set.

With this `stylecop.json`:

```json
{
  "settings": {
    "documentationRules": { "companyName": "Contoso" }
  }
}
```

**Breaks the rule**

```csharp
// <copyright file="Order.cs" company="Fabrikam">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
// <copyright file="Order.cs" company="Contoso">
// Copyright (c) Contoso. All rights reserved.
// </copyright>

public class Order
{
    public int Id { get; set; }
}
```

## SA1642: Constructor summary documentation should begin with standard text

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1642.html)

Requires a constructor summary to start with fixed wording, "Initializes a new instance of the ... class." The text is boilerplate, though the code fix can write it.

**Breaks the rule**

```csharp
public class Order
{
    /// <summary>Creates an order.</summary>
    public Order()
    {
    }
}
```

**Fixed**

```csharp
public class Order
{
    /// <summary>
    /// Initializes a new instance of the <see cref="Order"/> class.
    /// </summary>
    public Order()
    {
    }
}
```

## SA1643: Destructor summary documentation should begin with standard text

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1643.html)

Requires a finalizer summary to start with fixed wording, "Finalizes an instance of the ... class." Few codebases have enough finalizers for it to matter.

**Breaks the rule**

```csharp
public class TempFile
{
    /// <summary>Deletes the file.</summary>
    ~TempFile() => File.Delete("orders.tmp");
}
```

**Fixed**

```csharp
public class TempFile
{
    /// <summary>
    /// Finalizes an instance of the <see cref="TempFile"/> class.
    /// </summary>
    ~TempFile() => File.Delete("orders.tmp");
}
```

## SA1644: Documentation headers should not contain blank lines

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1644.html)

Meant to report blank lines inside a section of a documentation comment. Enabling it has no effect.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <summary>
/// Looks up tax rates by country.
///
/// Rates change every April.
/// </summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>
/// Looks up tax rates by country.
/// Rates change every April.
/// </summary>
public class TaxTable
{
}
```

## SA1645: Included documentation file does not exist

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1645.html)

Meant to report an `<include>` tag that points to a missing file. Enabling it has no effect; the compiler reports the same problem as CS1589 when documentation is generated.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <include file="Missing.xml" path="docs/taxTable/*" />
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <include file="TaxTable.xml" path="docs/taxTable/*" />
public class TaxTable
{
}
```

## SA1646: Included documentation XPath does not exist

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1646.html)

Meant to report an `<include>` tag whose XPath matches nothing in the included file. Enabling it has no effect.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

With this `TaxTable.xml`:

```xml
<docs>
  <taxTable><summary>Looks up tax rates by country.</summary></taxTable>
</docs>
```

**Breaks the rule**

```csharp
/// <include file="TaxTable.xml" path="docs/priceTable/*" />
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <include file="TaxTable.xml" path="docs/taxTable/*" />
public class TaxTable
{
}
```

## SA1647: Include node does not contain valid file and path

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1647.html)

Meant to report an `<include>` tag without a valid `file` and `path`. Enabling it has no effect; the compiler reports a missing attribute as CS1590 when documentation is generated.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <include file="TaxTable.xml" />
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <include file="TaxTable.xml" path="docs/taxTable/*" />
public class TaxTable
{
}
```

## SA1648: inheritdoc should be used with inheriting class

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1648.html)

Reports `<inheritdoc/>` on an element that has nothing to inherit from, which leaves it undocumented. A `cref` attribute is always allowed, and the code fix only deletes the tag.

**Breaks the rule**

```csharp
public class TaxTable
{
    /// <inheritdoc/>
    public decimal RateFor(string country) => country == "GB" ? 0.2m : 0m;
}
```

**Fixed**

```csharp
public class TaxTable
{
    /// <summary>Gets the tax rate of a country.</summary>
    /// <param name="country">The two-letter country code.</param>
    /// <returns>The rate as a fraction.</returns>
    public decimal RateFor(string country) => country == "GB" ? 0.2m : 0m;
}
```

## SA1649: File name should match first type name

- **Fixed by `dotnet format`:** no
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1649.html)

Reports a file whose name does not match the first type declared in it; the example file is Order.cs. `fileNamingConvention` in stylecop.json sets how generic types are named.

**Breaks the rule**

```csharp
public class Purchase
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
public class Order
{
    public int Id { get; set; }
}
```

## SA1650: Element documentation should be spelled correctly

- **Fixed by `dotnet format`:** no
- **Vendor default:** `none`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1650.html)

Meant to report spelling mistakes in documentation text. Enabling it has no effect.

**Note:** StyleCop.Analyzers intentionally left this rule out, so it never reports.

**Breaks the rule**

```csharp
/// <summary>Looks up tax raets by country.</summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public class TaxTable
{
}
```

## SA1651: Do not use placeholder elements

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1651.html)

Reports `<placeholder>` tags, which StyleCop's own code fixes insert around generated text that a person still has to review.

**Breaks the rule**

```csharp
/// <summary><placeholder>Looks up tax rates by country.</placeholder></summary>
public class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public class TaxTable
{
}
```

## SA1653: Only one partial declaration should contain summary documentation

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1653.html)

Reports a partial type with a `<summary>` on more than one part, since the parts are merged into one documentation entry. Secondary parts should use `<content>`.

**Breaks the rule**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public partial class TaxTable
{
}

/// <summary>Loads the rates from disk.</summary>
public partial class TaxTable
{
}
```

**Fixed**

```csharp
/// <summary>Looks up tax rates by country.</summary>
public partial class TaxTable
{
}

/// <content>Loads the rates from disk.</content>
public partial class TaxTable
{
}
```

## SA1654: Properly encode generic brackets

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `warning`
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SA1654.html)

Reports escaped angle brackets around generic arguments in a `cref`. Braces mean the same thing and are easier to read.

**Breaks the rule**

```csharp
/// <summary>Wraps a <see cref="List&lt;T&gt;"/> of orders.</summary>
public class OrderBook
{
}
```

**Fixed**

```csharp
/// <summary>Wraps a <see cref="List{T}"/> of orders.</summary>
public class OrderBook
{
}
```

## SX1101: Do not prefix local calls with 'this.'

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [SA1101: Prefix local calls with this](#sa1101-prefix-local-calls-with-this), because one requires the `this.` the other forbids
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SX1101.html)

Reports `this.` where it is not needed to tell a member from a parameter or local. It is the opposite of SA1101, so enable at most one of them.

**Breaks the rule**

```csharp
public class Basket
{
    private decimal total;

    public void Add(decimal price) => this.total += price;
}
```

**Fixed**

```csharp
public class Basket
{
    private decimal total;

    public void Add(decimal price) => total += price;
}
```

## SX1309: Field names should begin with underscore

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [SA1309: Field names should not begin with underscore](#sa1309-field-names-should-not-begin-with-underscore), because one forbids the leading underscore the other requires
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SX1309.html)

Requires private instance fields to start with an underscore. It is the opposite of SA1309, so enable at most one of them; static fields are covered by SX1309S.

**Breaks the rule**

```csharp
public class Basket
{
    private decimal total;

    public void Add(decimal price) => total += price;
}
```

**Fixed**

```csharp
public class Basket
{
    private decimal _total;

    public void Add(decimal price) => _total += price;
}
```

## SX1309S: Static field names should begin with underscore

⛔ **Cannot be enabled** alongside [IDE1006](IDE.md#ide1006-naming-styles)

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [IDE1006: Naming Styles](IDE.md#ide1006-naming-styles), because the naming rules this package sets want a private static field in `PascalCase`, without an underscore
- **Mutually exclusive with:** [SA1309: Field names should not begin with underscore](#sa1309-field-names-should-not-begin-with-underscore), because one forbids the leading underscore the other requires on static fields
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SX1309S.html)

Requires private static fields to start with an underscore; `readonly` and `const` fields are exempt. It contradicts SA1309, so enable at most one of them.

**Breaks the rule**

```csharp
public class Basket
{
    private static int created;

    public Basket() => created++;
}
```

**Fixed**

```csharp
public class Basket
{
    private static int _created;

    public Basket() => _created++;
}
```

## SX1412: Store files as UTF-8 without byte order mark

- **Fixed by `dotnet format`:** yes
- **Vendor default:** `none`
- **Mutually exclusive with:** [SA1412: Store files as UTF-8 with byte order mark](#sa1412-store-files-as-utf-8-with-byte-order-mark), because one requires the byte order mark the other forbids
- [Vendor documentation](https://dotnetanalyzers.github.io/StyleCopAnalyzers/SX1412.html)

Reports source files saved as UTF-8 with a byte order mark. It is the opposite of SA1412, so enable at most one of them.

**Note:** The byte order mark is three invisible bytes at the start of the file, so both blocks look the same; the analyzer was confirmed to report a file with the mark and accept one without it.

**Breaks the rule**

```csharp
public class Order
{
    public int Id { get; set; }
}
```

**Fixed**

```csharp
public class Order
{
    public int Id { get; set; }
}
```

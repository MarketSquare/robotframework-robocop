# Release notes

## [9.7.0](https://github.com/MarketSquare/robotframework-robocop/compare/v9.6.1...v9.7.0) (2027-01-01)


### Features

* **ARG04:** add ${EMPTY} for an undefined argument value with --fix ([#2042](https://github.com/MarketSquare/robotframework-robocop/issues/2042)) ([4ade7b8](https://github.com/MarketSquare/robotframework-robocop/commit/4ade7b8e069e4eaace042d923c9564b064ac9ea3))


### Bug Fixes

* don't break shift operators with the fix of not-enough-whitespace-around-operator ([#2044](https://github.com/MarketSquare/robotframework-robocop/issues/2044)) ([f381641](https://github.com/MarketSquare/robotframework-robocop/commit/f3816419a5f1fd006eabf033f43626ed09f2c322))
* keep comments with the fix of deprecated-run-keyword-if ([#2041](https://github.com/MarketSquare/robotframework-robocop/issues/2041)) ([3a1685b](https://github.com/MarketSquare/robotframework-robocop/commit/3a1685b53a46817eb4fe900f8b0761ce862c8bab))
* keep the Tasks section header in place in AlignTemplatedTestCases ([#2046](https://github.com/MarketSquare/robotframework-robocop/issues/2046)) ([85c5af7](https://github.com/MarketSquare/robotframework-robocop/commit/85c5af76e0cc6a9eb1e5bb92903a8f294167af67))
* run the same keywords after the fix of deprecated-run-keyword-if ([#2040](https://github.com/MarketSquare/robotframework-robocop/issues/2040)) ([e5baea9](https://github.com/MarketSquare/robotframework-robocop/commit/e5baea97af638cd773993af56bd6478465a0a18f))
* use utf-8 for documentation templates, text_file report and line ending detection ([#2047](https://github.com/MarketSquare/robotframework-robocop/issues/2047)) ([271fce1](https://github.com/MarketSquare/robotframework-robocop/commit/271fce184f8b7bba9f1906257a6349b166ec34c8))

## [9.6.1](https://github.com/MarketSquare/robotframework-robocop/compare/v9.6.0...v9.6.1) (2026-12-31)


### Bug Fixes

* mark the fix of wrong-case-in-keyword-call as unsafe ([#2038](https://github.com/MarketSquare/robotframework-robocop/issues/2038)) ([a777816](https://github.com/MarketSquare/robotframework-robocop/commit/a77781695fa608beccaf5209d703c36a7c9576ea))

## [9.6.0](https://github.com/MarketSquare/robotframework-robocop/compare/v9.5.1...v9.6.0) (2026-12-29)


### Features

* add overridden-iterated-variable rule ([#2011](https://github.com/MarketSquare/robotframework-robocop/issues/2011)) ([7c58d80](https://github.com/MarketSquare/robotframework-robocop/commit/7c58d80807f4401d47e183b3cd72726d29202841))
* **NAME04:** replace underscores in keyword names with --fix ([#2021](https://github.com/MarketSquare/robotframework-robocop/issues/2021)) ([da0bfcf](https://github.com/MarketSquare/robotframework-robocop/commit/da0bfcf5c82a7496fd5e5c49770493fea227829b))
* **ORD03:** move a section header to its recommended place with --fix ([#2023](https://github.com/MarketSquare/robotframework-robocop/issues/2023)) ([5984e65](https://github.com/MarketSquare/robotframework-robocop/commit/5984e651a97d87415c16073820acde6f3e473a59))


### Bug Fixes

* add missing ELSE for inline IF in ReplaceWithVAR ([#2025](https://github.com/MarketSquare/robotframework-robocop/issues/2025)) ([01c2026](https://github.com/MarketSquare/robotframework-robocop/commit/01c2026203bef98167b048aff085ea099dafa5aa))
* don't break documentation with pipes in NormalizeSeparators ([#2014](https://github.com/MarketSquare/robotframework-robocop/issues/2014)) ([221df8a](https://github.com/MarketSquare/robotframework-robocop/commit/221df8ae9cb207e8326f22b5efefedc0c3e349cd))
* don't repeat the condition of inline IFs in AlignTemplatedTestCases ([#2015](https://github.com/MarketSquare/robotframework-robocop/issues/2015)) ([8221b41](https://github.com/MarketSquare/robotframework-robocop/commit/8221b419387dfddb97516c47b07afd364183e256))
* handle invalid variable names in RenameVariables ([#2032](https://github.com/MarketSquare/robotframework-robocop/issues/2032)) ([1998b03](https://github.com/MarketSquare/robotframework-robocop/commit/1998b03a4d0ce93a346b3ee7aeca0867d326fe42))
* inline IF with a comment after the assignment in the alignment formatters ([#2029](https://github.com/MarketSquare/robotframework-robocop/issues/2029)) ([d6493a9](https://github.com/MarketSquare/robotframework-robocop/commit/d6493a9bb0c5c65d24dc7128085c9b4e3d3a070c))
* keep all branches of multi-line inline IFs in NormalizeSeparators ([#2019](https://github.com/MarketSquare/robotframework-robocop/issues/2019)) ([7b296e3](https://github.com/MarketSquare/robotframework-robocop/commit/7b296e303cf905b7dc137af18af4d37a2db7c64a))
* keep execution order when fixing ORD01 and ORD02 ([#2028](https://github.com/MarketSquare/robotframework-robocop/issues/2028)) ([f279208](https://github.com/MarketSquare/robotframework-robocop/commit/f2792086419b4e21009f7f0a65af7a8e82bc809f))
* keep IF blocks when the keyword uses ELSE in InlineIf ([#2017](https://github.com/MarketSquare/robotframework-robocop/issues/2017)) ([582403f](https://github.com/MarketSquare/robotframework-robocop/commit/582403f2b96cb7b9ace47eb4b1bc5904f53d907b))
* keep lists assigned to scalars in ReplaceWithVAR ([#2027](https://github.com/MarketSquare/robotframework-robocop/issues/2027)) ([9f51944](https://github.com/MarketSquare/robotframework-robocop/commit/9f51944f1194bdd5cdb2488074779b4fc4741424))
* keep the line breaks of multi-line inline IFs in NormalizeNewLines ([#2026](https://github.com/MarketSquare/robotframework-robocop/issues/2026)) ([07c3714](https://github.com/MarketSquare/robotframework-robocop/commit/07c3714653a8b17ab597318628eb14ed7c4cc8df))
* keep the text of tags with multiple variables in NormalizeTags ([#2013](https://github.com/MarketSquare/robotframework-robocop/issues/2013)) ([4d18636](https://github.com/MarketSquare/robotframework-robocop/commit/4d1863662b629fd870789d014e9272b73c67087d))
* keep the type of lists and dictionaries in ReplaceWithVAR ([#2016](https://github.com/MarketSquare/robotframework-robocop/issues/2016)) ([4c5b7db](https://github.com/MarketSquare/robotframework-robocop/commit/4c5b7db07aeb474bc9e61fd7510348cbc0efa436))
* keep values unchanged when replacing keywords with VAR ([#2033](https://github.com/MarketSquare/robotframework-robocop/issues/2033)) ([bc76021](https://github.com/MarketSquare/robotframework-robocop/commit/bc760217d42f52ba253682ba31ef946b7e5a8954))
* keep variables and comments in ReplaceWithVAR ([#2024](https://github.com/MarketSquare/robotframework-robocop/issues/2024)) ([38d85e0](https://github.com/MarketSquare/robotframework-robocop/commit/38d85e0d6e39bea0d2fb10cf1e8188e034d5470f))
* **KW06:** a keyword from the suite file wins over the same name in resources ([#2020](https://github.com/MarketSquare/robotframework-robocop/issues/2020)) ([4ab26a0](https://github.com/MarketSquare/robotframework-robocop/commit/4ab26a0b3a6ea175ea095cfd3db2680823c2edd9))
* resolve escaped names of Set Local Variable in RenameVariables ([#2018](https://github.com/MarketSquare/robotframework-robocop/issues/2018)) ([cd1d3f4](https://github.com/MarketSquare/robotframework-robocop/commit/cd1d3f4c6831a63de71bbac1aab8f3f8e6cc5418))
* use configured separator before comments moved from inline IF ([#2034](https://github.com/MarketSquare/robotframework-robocop/issues/2034)) ([930b705](https://github.com/MarketSquare/robotframework-robocop/commit/930b705f0f852cf3bf0aeb3c59139f0afbb90c68))


### Documentation

* correct the name of the option for unsafe fixes ([#2031](https://github.com/MarketSquare/robotframework-robocop/issues/2031)) ([32fd328](https://github.com/MarketSquare/robotframework-robocop/commit/32fd328fa58719a8a306f18b5877d19be29a050b))


### Refactoring

* rename overridden-iterator rule to overridden-iterated-variable ([#2035](https://github.com/MarketSquare/robotframework-robocop/issues/2035)) ([e43cbe1](https://github.com/MarketSquare/robotframework-robocop/commit/e43cbe195ff2b6e60fe75d32537d3e0dbef90bbf))

## [9.5.1](https://github.com/MarketSquare/robotframework-robocop/compare/v9.5.0...v9.5.1) (2026-12-09)


### Bug Fixes

* track try variables in later branches ([#2009](https://github.com/MarketSquare/robotframework-robocop/issues/2009)) ([8f8cd6a](https://github.com/MarketSquare/robotframework-robocop/commit/8f8cd6a4c4ad276993bb93b9c89e793262e11338))

## [9.5.0](https://github.com/MarketSquare/robotframework-robocop/compare/v9.4.0...v9.5.0) (2026-11-28)


### Features

* add cyclomatic and cognitive complexity rules ([#1987](https://github.com/MarketSquare/robotframework-robocop/issues/1987)) ([7a1bafc](https://github.com/MarketSquare/robotframework-robocop/commit/7a1bafcf6b19e237e565cca150a12e60ae9d6efe)), closes [#537](https://github.com/MarketSquare/robotframework-robocop/issues/537)
* add nesting depth rules for keywords and test cases ([#1989](https://github.com/MarketSquare/robotframework-robocop/issues/1989)) ([d6e8d7d](https://github.com/MarketSquare/robotframework-robocop/commit/d6e8d7d46452be2ca2ec99ba9a207379ab5f02ec))
* add too-many-required-arguments and too-many-optional-arguments rules ([#1933](https://github.com/MarketSquare/robotframework-robocop/issues/1933)) ([613bda2](https://github.com/MarketSquare/robotframework-robocop/commit/613bda2e5c071b77cebdf605694dc6b9daedbae3))
* process markdown blocks as one suite ([#1988](https://github.com/MarketSquare/robotframework-robocop/issues/1988)) ([02ef03a](https://github.com/MarketSquare/robotframework-robocop/commit/02ef03af00858ac353ecfbea48054ecccc89b16b))
* split missing-section-variable-type into keyword and test variable rules ([#1982](https://github.com/MarketSquare/robotframework-robocop/issues/1982)) ([36d5f79](https://github.com/MarketSquare/robotframework-robocop/commit/36d5f79cbb153677651f456f88362875095c9e44))


### Bug Fixes

* bypass formatter cache for line ranges ([#1985](https://github.com/MarketSquare/robotframework-robocop/issues/1985)) ([0616595](https://github.com/MarketSquare/robotframework-robocop/commit/0616595f9ffb8ed5536cadd48702ec3ed93c9e54))
* detect suite initialization files by the exact file name ([#2007](https://github.com/MarketSquare/robotframework-robocop/issues/2007)) ([f01337e](https://github.com/MarketSquare/robotframework-robocop/commit/f01337e73c626139cd625178513a85df7dae8dd9))
* do not report calls resolved by Set Library Search Order ([#2002](https://github.com/MarketSquare/robotframework-robocop/issues/2002)) ([0ae6d19](https://github.com/MarketSquare/robotframework-robocop/commit/0ae6d192df6d6e91fb1e7081aa465efa6606123e)), closes [#1993](https://github.com/MarketSquare/robotframework-robocop/issues/1993)
* find keywords provided by the suites importing a resource file ([#2003](https://github.com/MarketSquare/robotframework-robocop/issues/2003)) ([fe128c1](https://github.com/MarketSquare/robotframework-robocop/commit/fe128c1dd73dbbea0fbad6e736aa69f0adb6d896))
* include files passed on the command line in the project context ([#2004](https://github.com/MarketSquare/robotframework-robocop/issues/2004)) ([71c513c](https://github.com/MarketSquare/robotframework-robocop/commit/71c513c066ee95f56b61cb155081db68b2b279bc))
* recognize localized and multi-word BDD prefixes ([#1999](https://github.com/MarketSquare/robotframework-robocop/issues/1999)) ([ccb8225](https://github.com/MarketSquare/robotframework-robocop/commit/ccb8225aed0619a6263362c85030207b940c0285))
* report prefixed calls matching resource files with the same name ([#2001](https://github.com/MarketSquare/robotframework-robocop/issues/2001)) ([dc6da38](https://github.com/MarketSquare/robotframework-robocop/commit/dc6da388de4d6735fb449de57d208a679e142dd8))
* resolve BDD calls without the prefix first on Robot Framework 7.1+ ([#2000](https://github.com/MarketSquare/robotframework-robocop/issues/2000)) ([af8356a](https://github.com/MarketSquare/robotframework-robocop/commit/af8356a0a09622b3981dc9b6508e89cdb5f82e81)), closes [#1994](https://github.com/MarketSquare/robotframework-robocop/issues/1994)
* resolve prefixed calls to keywords with dots in the name ([#2005](https://github.com/MarketSquare/robotframework-robocop/issues/2005)) ([f68379d](https://github.com/MarketSquare/robotframework-robocop/commit/f68379de8b00c6d85a32ef5a7372e655e0dcf07c))

## [9.4.0](https://github.com/MarketSquare/robotframework-robocop/compare/v9.3.0...v9.4.0) (2026-11-09)


### Performance

* read source file only once ([#1969](https://github.com/MarketSquare/robotframework-robocop/issues/1969)) ([772d538](https://github.com/MarketSquare/robotframework-robocop/commit/772d5381cd18e0bb0c073110a7d9cf9f3e166b5a))
* resolve paths through cached parent directory ([#1971](https://github.com/MarketSquare/robotframework-robocop/issues/1971)) ([dd0202e](https://github.com/MarketSquare/robotframework-robocop/commit/dd0202e3952954c5f86f658f99120139a2c8c235))
* skip commented code check when rule is disabled ([#1968](https://github.com/MarketSquare/robotframework-robocop/issues/1968)) ([d762a07](https://github.com/MarketSquare/robotframework-robocop/commit/d762a072b2ccb876676677dd229d5b9a9a883be0))
* skip disablers search in files without disablers ([#1974](https://github.com/MarketSquare/robotframework-robocop/issues/1974)) ([f480a76](https://github.com/MarketSquare/robotframework-robocop/commit/f480a767579631fba427a1652b3b1873ca146824))
* speed up relative path computation ([#1970](https://github.com/MarketSquare/robotframework-robocop/issues/1970)) ([8051fc8](https://github.com/MarketSquare/robotframework-robocop/commit/8051fc8fd466f19bb64e4078a27d3b232b48eb24))
* speed up the slowest checkers ([#1976](https://github.com/MarketSquare/robotframework-robocop/issues/1976)) ([43f756c](https://github.com/MarketSquare/robotframework-robocop/commit/43f756c2c827358979694768e03db5e163273b61))


### Miscellaneous

* release 9.4.0 ([#1978](https://github.com/MarketSquare/robotframework-robocop/issues/1978)) ([6aa8a99](https://github.com/MarketSquare/robotframework-robocop/commit/6aa8a996e05d049872f918e7db6e47985ec59344))

## [9.3.0](https://github.com/MarketSquare/robotframework-robocop/compare/v9.2.0...v9.3.0) (2026-11-07)


### Features

* add jobs option for parallel processing ([#1965](https://github.com/MarketSquare/robotframework-robocop/issues/1965)) ([86b7531](https://github.com/MarketSquare/robotframework-robocop/commit/86b7531f056816e0ae6018557829a042290c6bbc))


### Bug Fixes

* check gitignore directory patterns against the actual path ([#1961](https://github.com/MarketSquare/robotframework-robocop/issues/1961)) ([a2f39c0](https://github.com/MarketSquare/robotframework-robocop/commit/a2f39c059326e34c8766cb143e9a36edc5bf499a))
* do not leak language header between files ([#1963](https://github.com/MarketSquare/robotframework-robocop/issues/1963)) ([657293b](https://github.com/MarketSquare/robotframework-robocop/commit/657293b15f0f2861bf9dff1e13b426edf1617c8d))
* restore severity of cached diagnostics ([#1962](https://github.com/MarketSquare/robotframework-robocop/issues/1962)) ([90c0930](https://github.com/MarketSquare/robotframework-robocop/commit/90c0930e658cad8906752a20b325d608bf3dd32c))


### Performance

* speed up file discovery and cache lookups ([#1964](https://github.com/MarketSquare/robotframework-robocop/issues/1964)) ([836a895](https://github.com/MarketSquare/robotframework-robocop/commit/836a895ed54f6e6f8dae65c6928209ee412b6b48))

## [9.2.0](https://github.com/MarketSquare/robotframework-robocop/compare/v9.1.2...v9.2.0) (2026-11-06)


### Features

* support embedded robot code in markdown and python files ([#1932](https://github.com/MarketSquare/robotframework-robocop/issues/1932)) ([6e81470](https://github.com/MarketSquare/robotframework-robocop/commit/6e81470b16e07942dc4ad062cade954b6c2c77c2))


### Bug Fixes

* handle Set Local Variable in variable naming rules ([#1953](https://github.com/MarketSquare/robotframework-robocop/issues/1953)) ([57f1cce](https://github.com/MarketSquare/robotframework-robocop/commit/57f1cce9ac48138b016113d6b353a39135cfc564))
* remove jinja syntax from unused-resource rule docs ([#1960](https://github.com/MarketSquare/robotframework-robocop/issues/1960)) ([d98afa6](https://github.com/MarketSquare/robotframework-robocop/commit/d98afa69f2977df3fdb46220f73c7f2a92538346))

## [9.1.2](https://github.com/MarketSquare/robotframework-robocop/compare/v9.1.1...v9.1.2) (2026-10-23)


### Bug Fixes

* detect extended variable syntax usage in project rules ([#1948](https://github.com/MarketSquare/robotframework-robocop/issues/1948)) ([49fd2ec](https://github.com/MarketSquare/robotframework-robocop/commit/49fd2eccb9619ca0485ec7b363980666e39d883b)), closes [#1947](https://github.com/MarketSquare/robotframework-robocop/issues/1947)

## [9.1.1](https://github.com/MarketSquare/robotframework-robocop/compare/v9.1.0...v9.1.1) (2026-10-10)


### Bug Fixes

* derive source lines from provided model to keep fixes consistent ([#1944](https://github.com/MarketSquare/robotframework-robocop/issues/1944)) ([b34b5f1](https://github.com/MarketSquare/robotframework-robocop/commit/b34b5f178dac7f4900c83d01e9015485a2e38654))
* **formatter:** keep inline comment cells together in ReplaceWithVAR ([#1788](https://github.com/MarketSquare/robotframework-robocop/issues/1788)) ([4d704e8](https://github.com/MarketSquare/robotframework-robocop/commit/4d704e87d439c4945db8aa98baf4018da4ab97d0))
* ignore tzdata in deptry unused dependency check ([#1945](https://github.com/MarketSquare/robotframework-robocop/issues/1945)) ([129c834](https://github.com/MarketSquare/robotframework-robocop/commit/129c8345047d93188a05b95756a7d27434f355e6))


### Documentation

* add SVG versions of Robocop logos ([#1941](https://github.com/MarketSquare/robotframework-robocop/issues/1941)) ([4db4000](https://github.com/MarketSquare/robotframework-robocop/commit/4db400059c2371a84fbfeb16b20770b5cd2a0104))

## [9.1.0](https://github.com/MarketSquare/robotframework-robocop/compare/v9.0.0...v9.1.0) (2026-09-25)


### Features

* register deprecated rules so they are recognized in configuration ([#1928](https://github.com/MarketSquare/robotframework-robocop/issues/1928)) ([86b7b95](https://github.com/MarketSquare/robotframework-robocop/commit/86b7b956f983db4647cae71c2881d821250be662))


### Bug Fixes

* Drop usage of `pytz`, use `ZoneInfo` instead ([#1938](https://github.com/MarketSquare/robotframework-robocop/issues/1938)) ([dea7b0c](https://github.com/MarketSquare/robotframework-robocop/commit/dea7b0ca5e25398a062b0182509b0251bf83b4c0))


### Refactoring

* name fix-loop convergence limits ([#1931](https://github.com/MarketSquare/robotframework-robocop/issues/1931)) ([8c341a9](https://github.com/MarketSquare/robotframework-robocop/commit/8c341a9731ebcc4eecf2538aecd7564a2f9c4690))
* reuse RuleSeverity.parser for severity thresholds ([#1930](https://github.com/MarketSquare/robotframework-robocop/issues/1930)) ([a2886cb](https://github.com/MarketSquare/robotframework-robocop/commit/a2886cb4cebf357f253ff8266cc8ff213e468251))

## [9.0.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.8.0...v9.0.0) (2026-08-21)

More detailed notes regarding 9.0.0 [here](9.0.0.md).

## [8.8.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.7.0...v8.8.0) (2026-08-12)


### Features

* Support Robot Framework 7.5 by relaxing upper version bound to &lt;7.6 ([#1804](https://github.com/MarketSquare/robotframework-robocop/issues/1804)) ([de41ead](https://github.com/MarketSquare/robotframework-robocop/commit/de41eadcf45023fe8455171f9d8b427e7bef66d0))

## [8.7.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.6.0...v8.7.0) (2026-08-12)


### Features

* add --verbose option to list formatters command to print configurables ([#1802](https://github.com/MarketSquare/robotframework-robocop/issues/1802)) ([d425866](https://github.com/MarketSquare/robotframework-robocop/commit/d425866a062c7f22aca5ff680920104808e580e9))
* Make list rules more verbose; print configurables (with --verbose) and default/modified values ([#1799](https://github.com/MarketSquare/robotframework-robocop/issues/1799)) ([5d94399](https://github.com/MarketSquare/robotframework-robocop/commit/5d9439917486c373fdef9f91dde204bc1c34b0ab))


### Bug Fixes

* robocop docs formatters fails to print non-default formatters ([#1801](https://github.com/MarketSquare/robotframework-robocop/issues/1801)) ([703ebeb](https://github.com/MarketSquare/robotframework-robocop/commit/703ebebe60b88e324b875eb99dfbdb9771bbfe07))

## [8.6.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.5.0...v8.6.0) (2026-08-06)


### Features

* **SplitTooLongLine:** add per-type align_new_line options ([#1796](https://github.com/MarketSquare/robotframework-robocop/issues/1796)) ([7135db6](https://github.com/MarketSquare/robotframework-robocop/commit/7135db615ef42f6a1b8771255c9022e720e117ac))

## [8.5.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.4.1...v8.5.0) (2026-07-31)


### Features

* support --config option in list rules/formatters docs options ([#1791](https://github.com/MarketSquare/robotframework-robocop/issues/1791)) ([61024dd](https://github.com/MarketSquare/robotframework-robocop/commit/61024dda84e55590f59c0daaf6d9a79e20e6a038))

## [8.4.1](https://github.com/MarketSquare/robotframework-robocop/compare/v8.4.0...v8.4.1) (2026-07-30)


### Bug Fixes

* mark --ignore values as matched for rules below --threshold ([#1786](https://github.com/MarketSquare/robotframework-robocop/issues/1786)) ([70d0ab6](https://github.com/MarketSquare/robotframework-robocop/commit/70d0ab69f42c3b7dbd4f61605929c8122771a52c)), closes [#1775](https://github.com/MarketSquare/robotframework-robocop/issues/1775)

## [8.4.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.3.2...v8.4.0) (2026-07-30)


### Features

* keep first setting argument on the setting line in SplitTooLongLine ([#1784](https://github.com/MarketSquare/robotframework-robocop/issues/1784)) ([59416c8](https://github.com/MarketSquare/robotframework-robocop/commit/59416c86baa8dbe0d5ac0b342bfb06194038e157)), closes [#1723](https://github.com/MarketSquare/robotframework-robocop/issues/1723)

## [8.3.2](https://github.com/MarketSquare/robotframework-robocop/compare/v8.3.1...v8.3.2) (2026-06-17)


### Bug Fixes

* respect `fmt: off` when aligning comments in keyword/test-case aligners ([#1771](https://github.com/MarketSquare/robotframework-robocop/issues/1771)) ([d7f7dba](https://github.com/MarketSquare/robotframework-robocop/commit/d7f7dba3b1c4805fa6379e1076c4845e083dc0e4))

## [8.3.1](https://github.com/MarketSquare/robotframework-robocop/compare/v8.3.0...v8.3.1) (2026-06-17)


### Bug Fixes

* stop AlignKeywords/TestCasesSection from aligning comments outside test cases and keywords ([#1768](https://github.com/MarketSquare/robotframework-robocop/issues/1768)) ([ff98d1b](https://github.com/MarketSquare/robotframework-robocop/commit/ff98d1bc90c442717ff99cd08caaf0304e7a433d))

## [8.3.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.11...v8.3.0) (2026-06-17)


### Features

* Add `test_types` option to AlignTestCasesSection for templated/non-templated tests ([#1764](https://github.com/MarketSquare/robotframework-robocop/issues/1764)) ([acfdb45](https://github.com/MarketSquare/robotframework-robocop/commit/acfdb4563e0f5938b678565cbe856b496f61d905))

## [8.2.11](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.10...v8.2.11) (2026-06-12)


### Bug Fixes

* add deptry dependency check ([#1761](https://github.com/MarketSquare/robotframework-robocop/issues/1761)) ([4990e53](https://github.com/MarketSquare/robotframework-robocop/commit/4990e53a26f9ba065b2440f92f3e251989912628))
* References to upstream `click` causing further side effects ([#1754](https://github.com/MarketSquare/robotframework-robocop/issues/1754)) ([#1755](https://github.com/MarketSquare/robotframework-robocop/issues/1755)) ([4007e29](https://github.com/MarketSquare/robotframework-robocop/commit/4007e291c49736d645958dcaacfd97ec9f0d2f12))

## [8.2.10](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.9...v8.2.10) (2026-06-05)


### Bug Fixes

* Fix unused-variable false positive for variables consumed only in [Teardown] ([#1757](https://github.com/MarketSquare/robotframework-robocop/issues/1757)) ([a936fd3](https://github.com/MarketSquare/robotframework-robocop/commit/a936fd3c45d1fec09b0eaecdd3f8fbc9210a2fa7))

## [8.2.9](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.8...v8.2.9) (2026-05-26)


### Bug Fixes

* add click as explicit dependency ([#1751](https://github.com/MarketSquare/robotframework-robocop/issues/1751)) ([47ee186](https://github.com/MarketSquare/robotframework-robocop/commit/47ee186cc0cbeef8cf97751bac7555a58b1c7c6e))

## [8.2.8](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.7...v8.2.8) (2026-05-11)


### Bug Fixes

* Fix documentation typos & add documentation linter ([#1738](https://github.com/MarketSquare/robotframework-robocop/issues/1738)) ([2a45e93](https://github.com/MarketSquare/robotframework-robocop/commit/2a45e93432c94d1b8bf76b999172b1f582053e6e))
* Fix formatting result incorrectly cached in no overwrite modes (--diff/--no-overwrite) ([#1742](https://github.com/MarketSquare/robotframework-robocop/issues/1742)) ([1d7fadc](https://github.com/MarketSquare/robotframework-robocop/commit/1d7fadcc8b247564b1a07246edb550776a24a3b5))

## [8.2.7](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.6...v8.2.7) (2026-04-14)


### Bug Fixes

* Keyword naming rules with library import with underscores is now detected properly ([#1734](https://github.com/MarketSquare/robotframework-robocop/issues/1734)) ([a86b1d4](https://github.com/MarketSquare/robotframework-robocop/commit/a86b1d4133008a844ac45268076874f85189390b))

## [8.2.6](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.5...v8.2.6) (2026-04-13)


### Bug Fixes

* ensure that configuration files are loaded in the order (robocop.toml &gt; robot.toml &gt; pyproject.toml) ([#1729](https://github.com/MarketSquare/robotframework-robocop/issues/1729)) ([b7e041f](https://github.com/MarketSquare/robotframework-robocop/commit/b7e041f314e375035fc61d29348425df8168dc89))
* pygments 2.20.0 failing to build our documentaton ([#1731](https://github.com/MarketSquare/robotframework-robocop/issues/1731)) ([e6a5945](https://github.com/MarketSquare/robotframework-robocop/commit/e6a594589b9e23d24c505b47fd4bd7f090d98130))

## [8.2.5](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.4...v8.2.5) (2026-04-07)


### Bug Fixes

* Fix section-out-of-order not supporting comments section ([#1725](https://github.com/MarketSquare/robotframework-robocop/issues/1725)) ([56f0ab2](https://github.com/MarketSquare/robotframework-robocop/commit/56f0ab2a2dffbabddfccf5473be369b8252cf9de))

## [8.2.4](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.3...v8.2.4) (2026-03-27)


### Bug Fixes

* Add missing robot:exit-on-failure tag to reserved tag list ([#1712](https://github.com/MarketSquare/robotframework-robocop/issues/1712)) ([1f2097a](https://github.com/MarketSquare/robotframework-robocop/commit/1f2097a701984439a3a3e5c2583ac37f21d06bb4))

## [8.2.3](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.2...v8.2.3) (2026-03-17)


### Bug Fixes

* Fix missing force-exclude flag from the configuration file ([#1708](https://github.com/MarketSquare/robotframework-robocop/issues/1708)) ([90cea8c](https://github.com/MarketSquare/robotframework-robocop/commit/90cea8c9ee78552e8c86a58297553e6703f50e38))
* Fix unused-variable reported on the FOR loop variable with type ([#1706](https://github.com/MarketSquare/robotframework-robocop/issues/1706)) ([260f4f4](https://github.com/MarketSquare/robotframework-robocop/commit/260f4f44c012266a8fdce06a8c5ece84e4c98383))

## [8.2.2](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.1...v8.2.2) (2026-02-27)


### Bug Fixes

* Fix fatal attribute error when running Robocop ([#1698](https://github.com/MarketSquare/robotframework-robocop/issues/1698)) ([47ac87e](https://github.com/MarketSquare/robotframework-robocop/commit/47ac87eae4a4a789d1bda4159dad285c725b8449))

## [8.2.1](https://github.com/MarketSquare/robotframework-robocop/compare/v8.2.0...v8.2.1) (2026-02-27)


### Bug Fixes

* Fix circular import error due to ConfigManager split from config.py ([#1695](https://github.com/MarketSquare/robotframework-robocop/issues/1695)) ([09e3fda](https://github.com/MarketSquare/robotframework-robocop/commit/09e3fdaa8e83a16b19f49c5f199f728d056fde27))

## [8.2.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.1.1...v8.2.0) (2026-02-22)


### Features

* **mcp:** Allow to pass configuration file path via MCP tools ([#1691](https://github.com/MarketSquare/robotframework-robocop/issues/1691)) ([da5dc6e](https://github.com/MarketSquare/robotframework-robocop/commit/da5dc6e04cda7764608fd10abf4e9e7574836a2e))

## [8.1.1](https://github.com/MarketSquare/robotframework-robocop/compare/v8.1.0...v8.1.1) (2026-02-20)


### Bug Fixes

* Fix unused-variable reported on variable names starting with digit ([#1689](https://github.com/MarketSquare/robotframework-robocop/issues/1689)) ([fc6b78d](https://github.com/MarketSquare/robotframework-robocop/commit/fc6b78de9faa3d61acc0a6e9f8424c0cc4333efa))

## [8.1.0](https://github.com/MarketSquare/robotframework-robocop/compare/v8.0.0...v8.1.0) (2026-02-19)


### Features

* Replace `typer-slim` with `typer` ([#1685](https://github.com/MarketSquare/robotframework-robocop/issues/1685)) ([b83400f](https://github.com/MarketSquare/robotframework-robocop/commit/b83400f5727d4a4b82092319401abdf7fba699e8))


### Bug Fixes

* unused-argument rule raised when argument is used in item access or inline eval ([#1687](https://github.com/MarketSquare/robotframework-robocop/issues/1687)) ([d014a53](https://github.com/MarketSquare/robotframework-robocop/commit/d014a53d32b9effe696fccc993f675efb3724941))

## [8.0.0](https://github.com/MarketSquare/robotframework-robocop/compare/v7.2.0...v8.0.0) (2026-02-11)


More detailed notes regarding 8.0.0 [here](8.0.0.md).

### Breaking changes

* dropped support for Python 3.9
* dropped support for Robot Framework 4
* Deprecated ``deprecated-statement`` rule
* Deprecated ``ReplaceReturns`` formatter
* Deprecated ``AddMissingEnd`` formatter
* refactored source files handling with common ``SourceFile`` class
* redesigned configuration layer for typing safety and OOP friendliness

### Features

* Fixable rules (#1617) (128c849)
* deprecate ``deprecated-statement`` rule and split into new rules
* new rule DEPR08 ``deprecated-run-keyword-if``
* new rule DEPR09 ``deprecated-loop-keyword``
* new rule DEPR10 ``deprecated-return-keyword`` (with a fix)
* new rule DEPR11 ``deprecated-return-setting`` (with a fix)
* Robocop is now more verbose
* Keyword naming rules and formatters quotation handling
* performance improvements (#1611) (eea1c56)
* ``report()`` can be now used from the rule class (#1644) (8aff795)
* Robocop is now fully typed (#1661) (42045dc)
* list rules can now return the result when used from the Python (#1629) (457d135)
* MCP is now aware of local config (#1673) (55e18b6)
* Skip documentation by default in NormalizeSeparators (#1672) (5b1ae35)
* Added or improved support for variable type conversion (#1654) (#1650) (#1651) (#1652) #1653)
* New rule ANN04 ``set-keyword-with-type``
* Add ``case_normalization`` parameter to enforce case by RenameKeywords (#1667) (49a0b02)

### Bug fixes

* add explicit typing-extensions dependency (#1680) (b406f25)
* Fix #1174 expression-can-be-simplified raised for == 0 (#1649) (d0f4985)
* Fix #1422 - ReplaceWithVAR formatter replacing variables with item access (#1648) (a9c3377)
* Fix caching the issues with fixes (#1623) (256874b)
* Fix extend-select matching only on rule id, not on rule name (#1669) (403ff7d)
* Fix format --extend-select not enabling formatters (#1668) (3c76c50)
* Fix not all issue format parameters supported by extended output (#1624) (727c38d)
* Fix too-long-variable-name throwing exception on Set X Variable without arguments (#1675) (3a55663)
* multiple paths passed to robocop check/format command resolving to the same config (#1614) (bdcfd48)
* Fix rst-style urls in the documentation (#1640) (eb1dcab)
* Update RenameVariables formatter so it treats numbers as part of word and does not split on it (#1663) (eddfd96)

## [7.2.0](https://github.com/MarketSquare/robotframework-robocop/compare/v7.1.0...v7.2.0) (2026-01-01)


### Features

* **mcp:** add new tools and improve UX for large codebases ([#1601](https://github.com/MarketSquare/robotframework-robocop/issues/1601)) ([9b1d871](https://github.com/MarketSquare/robotframework-robocop/commit/9b1d871a2c40549de1d2f1b707201da47f6c68a6))
* **mcp:** add response caching and error handling middleware ([#1599](https://github.com/MarketSquare/robotframework-robocop/issues/1599)) ([406cfbe](https://github.com/MarketSquare/robotframework-robocop/commit/406cfbefaa229664fdd39e5265f2f47958aabb64))
* **mcp:** enhance MCP server with batch operations, quality metrics, and improved LLM guidance ([#1593](https://github.com/MarketSquare/robotframework-robocop/issues/1593)) ([c6a853b](https://github.com/MarketSquare/robotframework-robocop/commit/c6a853bd016eff8f65742c79c511fd8712abc1a3))
* Refactor print_issues report to gain 3x perfomance gain on printing ([#1605](https://github.com/MarketSquare/robotframework-robocop/issues/1605)) ([6755d96](https://github.com/MarketSquare/robotframework-robocop/commit/6755d96ceadb0b78a80f6e70e5e262967029fde3))


### Bug Fixes

* **caching:** Fix CLI always overriding cache=true/false in the configuration file ([#1608](https://github.com/MarketSquare/robotframework-robocop/issues/1608)) ([b31a5ef](https://github.com/MarketSquare/robotframework-robocop/commit/b31a5ef95c1d706623656aa3f1417730f8c23034))
* **release:** fix triggering Github workflows from automated scripts ([#1594](https://github.com/MarketSquare/robotframework-robocop/issues/1594)) ([72ce0ff](https://github.com/MarketSquare/robotframework-robocop/commit/72ce0ff36aed05eef362aa0aeed80324b2ec7a8e))

## [7.1.0](https://github.com/MarketSquare/robotframework-robocop/compare/v7.0.0...v7.1.0) (2025-12-23)


### Features

* add commented-out-code detection rule (COM06) ([#1564](https://github.com/MarketSquare/robotframework-robocop/issues/1564)) ([8afa9d2](https://github.com/MarketSquare/robotframework-robocop/commit/8afa9d268d4ca909cf56225992962c39a088f8bf))
* add file-level caching for linter and formatter to skip unchanged files ([#1565](https://github.com/MarketSquare/robotframework-robocop/issues/1565)) ([ceb02cc](https://github.com/MarketSquare/robotframework-robocop/commit/ceb02ccff7cf5316ef8debb5040bfa625981eba0))
* add MCP server for AI assistant integration ([#1583](https://github.com/MarketSquare/robotframework-robocop/issues/1583)) ([c68330a](https://github.com/MarketSquare/robotframework-robocop/commit/c68330a34a740e86388ee540327ed6f1d1fe83fb))
* add three separate rules for variable type annotations (RF 7.3+) ([#1579](https://github.com/MarketSquare/robotframework-robocop/issues/1579)) ([03ef483](https://github.com/MarketSquare/robotframework-robocop/commit/03ef483446a153137035c48f8f6e63ce02cca480))
* automate release process with release-please ([#1571](https://github.com/MarketSquare/robotframework-robocop/issues/1571)) ([4bd6d3f](https://github.com/MarketSquare/robotframework-robocop/commit/4bd6d3f5cddaa4c85085ca87b8960720e77d8dd6))
* **VAR02:** add ignore parameter for unused-variable rule ([#1576](https://github.com/MarketSquare/robotframework-robocop/issues/1576)) ([0c2ebf4](https://github.com/MarketSquare/robotframework-robocop/commit/0c2ebf41a2f43f0cb73e586b3e254c02cdfacf7c))


### Bug Fixes

* Invalid Robocop disabler accepted as disabler for all rules ([#1569](https://github.com/MarketSquare/robotframework-robocop/issues/1569)) ([595ffdb](https://github.com/MarketSquare/robotframework-robocop/commit/595ffdb83a3b50ccebf4883493b221076782836b))
* **mcp:** fix limit handling bugs and add enhancements ([#1589](https://github.com/MarketSquare/robotframework-robocop/issues/1589)) ([0926a4d](https://github.com/MarketSquare/robotframework-robocop/commit/0926a4d114b10bdb8a468a472f1105d9a227c645))


### Documentation

* add annotations rule group to documentation ([#1439](https://github.com/MarketSquare/robotframework-robocop/issues/1439)) ([#1588](https://github.com/MarketSquare/robotframework-robocop/issues/1588)) ([50cbfa7](https://github.com/MarketSquare/robotframework-robocop/commit/50cbfa72cd34997ce0a63aeaaa5e109a05f83bb6))
* Add caching documentation ([#1572](https://github.com/MarketSquare/robotframework-robocop/issues/1572)) ([5d941e8](https://github.com/MarketSquare/robotframework-robocop/commit/5d941e849f5ac84a8208b1d21ccdf861006b4cbc))

## 7.0.0

### Features

- **Breaking change** Add option ``--extend-select`` for linter and formatter ([issue #1546](https://github.com/MarketSquare/robotframework-robocop/issues/1546))

    ``--extend-select`` allows to enable rules and formatters on top of the ``select`` configuration. It can be used to
    retain all default rules or formatters and only add additional ones:
    
    ```
    robocop check --extend-select no-embedded-keyword-arguments
    robocop format --extend-select AlignKeywordsSection --extend-select CustomFormatter
    ```

    Since previous ``--custom-formatters`` formatter option already behaved like a ``--extend-select`` option (which was
    not documented), it is now **deprecated and renamed** to ``--extend-select`` instead.

    It is also recommended to use ``--extend-select`` over ``--configue name.enabled=True``.

- **Breaking change** Split ``wrong-case-in-keyword-name`` rule into two separate rules ([issue #1471](https://github.com/MarketSquare/robotframework-robocop/issues/1471)):

    ``wrong-case-in-keyword-name`` which checks case convention in keyword definition name
    ``wrong-case-in-keyword-call`` which checks case convention in keyword call name

    It allows configuring different conventions for keyword definition and keyword call names. If you have existing
    configuration for ``wrong-case-in-keyword-name`` (you are ignoring it or configuring) you need to apply the same
    config to ``wrong-case-in-keyword-call`` to retain old behaviour.

- ``SplitTooLongLine`` can now split more settings types: Library imports, Test Tags and Keyword Tags ([issue #1454](https://github.com/MarketSquare/robotframework-robocop/issues/1454))

    Example code before and after the change:

    ```robotframework
    Library    CustomLibraryWithLongerNameAndSeveralArguments    first_argument    second_argument=${longer_variable_name}    WITH NAME    name
    ```

    ```robotframework
    Library             CustomLibraryWithLongerNameAndSeveralArguments
    ...                     first_argument
    ...                     second_argument=${longer_variable_name}
    ...                 WITH NAME    name
    ```

- Restore project checkers ([issue #1108](https://github.com/MarketSquare/robotframework-robocop/issues/1108))

    Project checkers were temporarily removed in the Robocop 6.0. There are now brought back in a new form, as a separate
    command:

    ```
    robocop check-project
    ```

    This command behaves similarly to the ``check`` command, but it only runs project rules.

    The project checks itself were also refactored to be more flexible. See [project checker](https://robocop.dev/stable/linter/linter/#project-checks)
    and [custom rules project checker](https://robocop.dev/stable/linter/custom_rules/#project-checks) for reference.

- Extend robocop disablers to the whole node ([issue #1515](https://github.com/MarketSquare/robotframework-robocop/issues/1515)

    Robocop will now ignore issues in the whole node (keyword, test case, for loop, keyword call, etc.) when the disabler
    is set in the header / keyword call body. For example:

    ```robotframework
    *** Keywords ***
    My Keyword  
        FOR    ${var}    IN    1  2  3  # robocop: off=unused-variable
             Log    1
        END
        Keyword    # robocop: off=bad-indent
        ...    ${var}
        ...    ${var2}
    ```

    Previously, Robocop would ignore ``unused-variable`` only when reported on the ``FOR`` header and ``bad-indent`` only
    when reported on the same line as disabler comment. After this change, those issues will be ignored in the whole
    FOR loop and the whole ``Keyword`` call respectively.

- Ignore unused variables starting with ``_`` (``${_variable}``) ([issue #1457](https://github.com/MarketSquare/robotframework-robocop/issues/1457)

### Fixes

- Fix ``unused-variable`` and ``variable-overwritten-before-usage`` rules not reporting violations in ``TRY`` blocks ([issue #1548](https://github.com/MarketSquare/robotframework-robocop/issues/1548))
- Fix ``wrong-case-in-keyword-call`` rule false positive report on names with ``.`` character with first_word_capitalized = True ([issue #1555](https://github.com/MarketSquare/robotframework-robocop/issues/1555))
- Fix ``wrong-case-in-keyword-name`` rule incorrectly handling names with ``.`` character ([issue #1555](https://github.com/MarketSquare/robotframework-robocop/issues/1555))

### Documentation

- Added documentation linters (with MegaLinter) and fixed several issues in our documentation.

## 6.13.0

### Features

- Add ``per_file_ignores`` option to ignore rules matching file patterns ([issue #1134](https://github.com/MarketSquare/robotframework-robocop/issues/1134))

Example configuration:

```toml
[tool.robocop.lint.per_file_ignores]
"test.robot" = ["VAR02"]
"ignore_subdir/*" = ["empty-line-after-section", "DOC01"]
"ignore_file_in_subpath/test2.robot" = ["SPC10"]
```

- Allow manually disabling reports with ``enabled=False``. It can be used to disable default ``print_issues`` report ([issue #1540](https://github.com/MarketSquare/robotframework-robocop/issues/1540))
- Add ``docs_url`` property to rule class which points to rule documentation URL ([issue #1432](https://github.com/MarketSquare/robotframework-robocop/issues/1432))

### Fixes

- Fix piping output (``robocop check > output.txt``) not working on Windows because of code lines converted to emojis ([issue #1539](https://github.com/MarketSquare/robotframework-robocop/issues/1539))
- Fix configuration file loaded from the root directory with ``--ignore-file-config`` option enabled (other configuration files were correctly ignored)

### Documentation

- Describe how to extend the Robocop Rule class using ``docs_url`` as an example ([here](https://robocop.dev/stable/linter/custom_rules/#change-rule-class-behaviour)).

## 6.12.0

### Features

- Add ``extends`` configuration parameter which allows inheriting configuration from another file ([issue #1453](https://github.com/MarketSquare/robotframework-robocop/issues/1453))
- Change ``mixed-tabs-and-spaces`` (SPC06) rule behaviour to report all occurrences of mixed tabs and spaces in a file ([issue #848](https://github.com/MarketSquare/robotframework-robocop/issues/848))
-  ``format_files`` (robocop API entrypoint for formatting files) now accepts ``return_result`` parameter for returning exit code instead of raising SystemExit
- ``RenameVariables`` not longer replaces spaces in variable names with the math operators ([issue #1428](https://github.com/MarketSquare/robotframework-robocop/issues/1428))

### Fixes

- Fix ``AlignKeywordsSection`` and ``AlignTestCasesSection`` not aligning VAR variables ([issue #1493](https://github.com/MarketSquare/robotframework-robocop/issues/1493))
- Fix optional ``no-embedded-keyword-arguments`` rule fatal exception when reading a file with invalid syntax
- Fix the empty configuration file causing Robocop to fail ([issue #1536](https://github.com/MarketSquare/robotframework-robocop/issues/1536))

### Documentation

- Add ``deprecated names`` section to all the rules that list previous names and ids of the rule

## 6.11.0

### Features

- Add ``--silent`` option to disable all output when running Robocop ([issue #1512](https://github.com/MarketSquare/robotframework-robocop/issues/1512))
- Improve startup performance of the Robocop (using a Robocop repository as a benchmark: from 5s to 0.3s). It was done
  by fixing issues in handling ignored files and by properly caching configuration files (to avoid multiple lookups).
  The difference may be noticeable only for the large, complex projects ([issue #1503](https://github.com/MarketSquare/robotframework-robocop/issues/1503))

### Fixes

- Fix directories from the ``.gitignore`` file not ignored ([issue #1503](https://github.com/MarketSquare/robotframework-robocop/issues/1503))
- Fix ``migrate`` command migrating formatters with ``enabled=False`` from the old transform to select option ([issue #1492](https://github.com/MarketSquare/robotframework-robocop/issues/1492))
- Fix ``migrate`` command not splitting multiline configurations ([issue #1491](https://github.com/MarketSquare/robotframework-robocop/issues/1491))
- Fix multiline inline IF splitting. To avoid issues when formatting such code, **all inline IFs are now flattened to a single line** ([issue #1506](https://github.com/MarketSquare/robotframework-robocop/issues/1506)):

```robotframework
*** Test Cases ***
Multiline inline IF
    IF    True
    ...    Something
```

becomes:

```robotframework
*** Test Cases ***
Multiline inline IF
    IF    True    Something
```
- Fix ``enabled`` formatter parameter not validating as a boolean ([issue #1476](https://github.com/MarketSquare/robotframework-robocop/issues/1476))

### Documentation

- Mark disabled rules in the documentation (previously they were not distinguishable from the enabled rules) ([issue #1518](https://github.com/MarketSquare/robotframework-robocop/issues/1518))
- Add two new sections to the documentation:
  - [Python API Reference](https://robocop.dev/stable/user_guide/python_api/)
  - [AI integration](https://robocop.dev/stable//integrations/ai/)

## 6.10.1

### Fixes

- Fix ``verbose``, ``force_exclude`` and ``skip_gitignore`` options not supported in the configuration file

### Documentation

- Fix incorrect code examples in the documentation.

## 6.10.0

### Documentation

Release a new documentation website.

Rewrite of our documentation from Sphinx to MkDocs, now hosted at https://robocop.dev.

## 6.9.2

### Fixes

- Fix invalid Robot Framework dependency version range

## 6.9.1

### Fixes

- Fix invalid rule positions stopping Sonar Qube import ([issue #1417](https://github.com/MarketSquare/robotframework-robocop/issues/1417))
End-to-end testing of Sonar Qube issue imports revealed multiple problems with diagnostic positioning.
All problematic rules included an incorrect offset of 1. The following rules have been corrected:

- ``invalid-setting-in-resource`` (ERR16)
- ``unreachable-code`` (MISC10)
- ``keyword-name-is-reserved-word`` (NAME03)
- ``invalid-section`` (NAME16)

## 6.9.0

### Documentation

Rule documentation now contains information about deprecated names. It is especially helpful during migration to
Robocop 6.0 or comparing results between old and new Robocop reports.

## 6.8.3

### Fixes

- Fix Robocop failing to scan directory with dangling symlink ([issue #1494](https://github.com/MarketSquare/robotframework-robocop/issues/1494))

Robocop should be able to scan a directory with dangling (pointing to a non-existing path) symlink.

## 6.8.2

### Fixes

- Fix comment handling in Set Variable If with ReplaceWithVAR formatter ([issue #1495](https://github.com/MarketSquare/robotframework-robocop/issues/1495))

``ReplaceWithVAR`` no longer abruptly stops when converting ``Set Variable If`` with comments to ``VAR``.

## 6.8.1

### Fixes

- Fix Python 3.14 compatibility issues, where Robocop disabled 1/3 of the rules.

## 6.8.0

### Features

- Add a new rule: unused disabler rule ([issue #1312](https://github.com/MarketSquare/robotframework-robocop/issues/1312))

A new rule ``unused-disabler`` (MISC15) has been added to detect Robocop disabler directives (such as ``# noqa`` or
``# robocop: off``) that are not being used. This typically occurs when:

- A code violation is fixed, but the disabler is not removed
- A rule is disabled globally, making local disablers redundant
- Multiple overlapping disablers are present

- Improved comment handling in SplitTooLongLine formatter ([issue #1444](https://github.com/MarketSquare/robotframework-robocop/issues/1444))

The ``SplitTooLongLine`` formatter now has better comment handling.

**Previous behavior:**

When formatting keyword call or ``VAR`` by ``SplitTooLongLine`` formatter, comments were moved above the statement,
for example:

```
Long Keyword That Will Be Split    multiple   args  # comment
```

Was formatted to:

```
# comment
Long Keyword That Will Be Split
...    multiple
...    args
```

This caused unindented effect where robocop disabler directives (e.g. ``# robocop: off``) were also moved above the
statement and no longer applied correctly.

**New behavior:**

Comments are now kept on the first line of the split statement:

```
Long Keyword That Will Be Split  # comment
...    multiple
...    args
```

This ensures that disablers and other comments remain associated with the correct statement.

- Disablers are discoverable anywhere in comments

Disabler directives can now be placed anywhere within a comment, not just at the beginning.

**Previous behavior:**

Only the first disabler at the start of a comment was recognised:

```
# only robocop: off=some-rule is recognized
Keyword Call  # robocop: off=some-rule robocop: fmt: off

# only noqa is recognized
Keyword Call  # noqa robocop fmt: off

# nothing is recognized
Keyword Call  # TODO: robocop: off
```

**New behavior:**

All disablers are now recognised regardless of their position in the comment. Additionally, the syntax is more
flexible and rules can be separated by commas with or without spaces:

```
# Both formats are now valid:
# robocop: off=rule1,rule2
# robocop: off=rule1, rule2
```

### Fixes

- Fix overwrite mode not working from the configuration file ([issue #1478](https://github.com/MarketSquare/robotframework-robocop/issues/1478))

Fixed an issue where the ``overwrite`` mode was not being applied when specified in the configuration file. The
following configuration now works correctly:

```toml
[tool.robocop.format]
overwrite = false
```

- Fix rules url pointing to a non-existing location ([issue #1481](https://github.com/MarketSquare/robotframework-robocop/issues/1481))

Rules urls (such as SARIF helpUri, or diagnostic message urls) were pointing to non-existent locations after a
documentation refactor. URLs now correctly point to:

https://robocop.readthedocs.io/en/v{version}/rules/rules_list.html#{rule-name} .

- Fix line too long rule reporting lines with new disablers

New disabler directives (``robocop: fmt: off`` and ``fmt: off``) were not ignored by ``line-too-long`` rule.

From now on, together with other disablers, comments with disablers will be ignored when checking line length.

# Discovery and evidence ledger

Inventory app targets/flavors and native/JS bridge entry points. Inspect pubspec.yaml and pubspec.lock (including path/git overrides and platform subpackages), package source available locally, plugin registrants and version-specific code. Check conditional imports, kIsWeb, defaultTargetPlatform, feature flags, mock/test stores, method channel handlers, Android Kotlin/Java and Swift/ObjC. Do not infer native from a Dart API name. Inspect merged Android manifests (or source precedence/flavor overrides), target/min SDK in Gradle, XML backup rules, FileProvider paths, permissions and native key generation; iOS Info.plist, entitlements, build settings and actual Keychain queries, app-group containers; index.html, scripts, manifests, compiled-source availability, worker registration, Web storage SDKs. Source-only: generated binaries unavailable are a coverage gap, not authorization for extraction.

Discovery terms (not verdicts): token/refresh/password/secret/document/account; SharedPreferences and async/cached variants, write/read/delete/deleteAll, FlutterSecureStorage, AndroidOptions/IOSOptions/WebOptions, File/Directory, path_provider, Hive/openBox/encryptionCipher, Isar, sqflite/openDatabase, cache manager, download/export/share, SQLCipher, method channels, native preferences/Keychain, browser local/session Storage, indexedDB, CacheStorage, service workers, cookie handling. Trace actual arguments and returned values, serialization, base64, encryption and keys, file destinations, logs and errors. Look at code reading the data, not only writes.

Ledger for each data representation and target:
- source and sensitivity; actor, purpose, persistence requirement and identity/account binding;
- effective writer and backend; effective location, serialization, encryption/authentication, key origin/use/rotation, operations under lock/background;
- readers (app, same-developer group, share recipient, local user, backup/transfer, same-origin script), OS/version and access preconditions;
- duplicate copies (attachments, WAL/journal, export/share, backup, old namespace, log, migration recovery, browser tabs/workers); current lifecycle and async failure/fallback;
- source line for each critical link; proven controls and unsupplied configuration. Distinguish requirement failure vs proven reader vs speculative exploit.

Evidence of protected data in one backend does not cover every call. Document data classification from domain/consumer, not key name alone. An API that returns data to its intended logged-in user is not a storage vulnerability by itself.

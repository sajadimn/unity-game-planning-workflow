# Unity 6.7 setup checklist

Found while setting up a Unity 6000.7.0f1 project (2026-12-20). The full set of 24 packages was then tested in new empty projects on Unity 6.7 and 6.2 (Android): same results on both, every package installs and compiles. Use these versions or newer in every new Unity 6.7 project. All of them also work on older Unity 6 versions (most back to 2022.3), so the same tarballs fit every project.

## New project order (tested in an empty 6.7 project, 2026-12-20)

1. Create the project. Any platform works (marketplace 1.4.3+ compiles on desktop too); switch to Android when you start building.
2. Copy the tarballs into `LocalPackages/` and list them in `Packages/manifest.json`.
3. Open the Editor (not batch mode: the installers only run in a normal Editor). Answer the **Missing Signature** window once by keeping the packages.
4. Wait for the installers (about 10 minutes, several reloads). The Editor may restart once; on that restart a "Duplicate assembly 'Google.VersionHandler.dll'" warning can show once, before the dependency-manager stand-in takes over. (Analytics older than 2.1.2 and Game Update older than 1.0.1 also showed a short-lived Firebase compile error here.)
5. Expected at the end: 0 compile errors, Unity's External Dependency Manager active with the stand-in embedded, Odin's Localization module off, "Tapsell needs its app key" (game setting), all package tests green (on desktop, two Android-only store tests are Inconclusive by design).

## OneUp packages (tarballs in `LocalPackages/`)

| Package | Minimum | Why |
|---|---|---|
| `noname-oneup-dotween` | 1.3.31 | Older layout logs "Couldn't find DOTween's Modules directory" on every reload (DOTween's editor treats a package inside `Library/PackageCache` as a project folder). |
| `noname-oneup-localization` | 1.0.3 | `Object.GetInstanceID()` is an error from Unity 6.5. |
| `noname-oneup-game-icon` | 1.0.2 | Unity 6.7 removed the Android Legacy and Round icon kinds. |
| `noname-oneup-build-pipeline` | 1.3.1 | `iOSBuildType` / `iOSBuildConfigType` are errors on 6.7. |
| `noname-oneup-analytics` | 2.1.2 | Installs GameAnalytics 8.4.0 and Firebase 13.17.1; its Firebase code waits for Firebase Analytics (no compile error while installing). |
| `noname-oneup-game-update` | 1.0.2 | Its Firebase code waits for Firebase Remote Config (no compile error while installing); creates the `UI` table if missing. |
| `noname-oneup-rate-us` | 1.1.1 | Creates the `UI` table if missing. |
| `noname-oneup-marketplace` | 1.4.3 | Compiles on every platform: 1.4.2 fails on desktop (new projects) and in iOS player builds (Google Play libraries are Android-only). |
| `noname-oneup-firebase-notification` | 1.1.1 | Installs Firebase 13.17.1. |
| `noname-oneup-odin` | 4.0.2-5 | Turns Odin's Localization module off once (obsolete-API warnings on 6.7). |
| `noname-oneup-dependency-manager` | 1.0.0 | Makes Unity's External Dependency Manager the active one (see below). |

Take each one from its package's latest GitHub release (`gh release download`), never from another project. Other games keep their older tarballs until the user asks to update them.

## SDKs

- **GameAnalytics 8.4.0 or newer.** 8.0.1 does not compile on 6.5+ (`hierarchyWindowItemOnGUI`, `EditorUtility.InstanceIDToObject`).
- **Firebase 13.17.1** (latest 13.x). Not 14.x yet: Firebase 14 needs Swift Packages instead of CocoaPods for iOS, and the iOS build setup doesn't support that. Firebase 14 also needs Android minSdk 24.
- Projects with their own `Assets/Settings/Analytics/AnalyticsSdkVersionsConfig.asset` or `Assets/Settings/FirebaseNotification/FirebaseNotificationSdkVersionsConfig.asset` must list the same versions. Their `Update SDKs` menus otherwise put the old versions back.
- **AppLovin MAX 9.7.1** is the latest. Its Integration Manager window logs a `NullReferenceException` in `MaxSdkUtils.CompareVersions` (an ad network comes back without a version). This is harmless and can't be fixed from the project.

## External Dependency Manager

Google's EDM4U (`com.google.external-dependency-manager`) shows as **deprecated** on 6.7. Every SDK still depends on it. `noname-oneup-dependency-manager` handles the switch to Unity's `com.unity.external-dependency-manager` (2022.3+):
1. It saves the choice first (`ProjectSettings/ExternalDependencyManagerSettings.json`: `edmEnabled` and `selectionPresented` true). It turns off "Patch AndroidManifest.xml" in `ProjectSettings/GvhProjectSettings.xml`, because packages never edit project manifests.
2. It adds Unity's package, then copies that package's stand-in to `Packages/com.google.external-dependency-manager`. The stand-in replaces Google's package.

Without the saved choice, Unity's manager disables itself and asks. Until then both load: duplicate `Google.VersionHandler` assemblies and three "Cannot add menu item" errors, and Unity adds `UNITY_EDM_DISABLED` to the Android defines. To go back: `Assets > External Dependency Manager > Change To Alternative EDM`.

## Odin

`noname-oneup-odin` 4.0.2-5 turns the **Unity.Localization** module off once, which removes about 15 CS0618 warnings per compile. Nothing uses the module.

## Project tests (Step 00)

- `FT00_08_DOTweenEditorFindsModulesDirectory` (`Assets/Tests/Packages/DOTweenPackage`).
- Package tests for analytics, Firebase notification, Odin and dependency manager (`Assets/Tests/Packages/<Name>Package`), plus the DOTween test above.
- List loaded assemblies with `UnityEngine.Assemblies.CurrentAssemblies.GetLoadedAssemblies()`, not `AppDomain.CurrentDomain.GetAssemblies()` (warning UAC0005 on 6.7).

## Expected and harmless on 6.7 (don't spend time on them)

- "N packages have been installed without signatures". Also a **Missing Signature** window when a new unsigned package is added: keep the package and close the window, or Unity waits and tests don't start. Signing needs a Unity Cloud organization.
- Google Play Core / App Update: ".meta exists but its asset can't be found / Couldn't delete … immutable folder" (their packaging).
- GameAnalytics: "CONTRIBUTING.md has no meta file" (their packaging).
- Package Manager log: "Built-in package fingerprint file … cannot be found" (Unity 6.7 install).
- Firebase from local tarballs: "Failed to determine the install location of package com.google.firebase.app@…" (registry lookup only).

## Project settings a new project needs

- **Sprite Packer Mode: Sprite Atlas V2 - Enabled** (Project Settings > Editor). A new project has it off, so the Rate Us / Game Update popup atlases (and the game's UI atlases) aren't packed and `SpriteAtlas.GetSprite` returns null.
- Run `OneUp/Localization/Setup` by hand. The `UI` table is created by Rate Us 1.1.1+ / Game Update 1.0.2+ setup when missing (`Assets/Localization/Tables`).

## Package repos

A global `*~` gitignore skips `~` folders: package repos must add them with `git add -f`. Game Update's and Rate Us's `Assets~` were missing until 2026-12-20.

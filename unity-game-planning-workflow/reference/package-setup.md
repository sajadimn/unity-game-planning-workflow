# Package setup checklist

Every `noname-oneup` package works on any Unity version. Always take each package's latest release from GitHub (SKILL.md section 2), never from another project.

## New project order

1. Create the project. Any platform works; switch to Android when you start building.
2. Download the tarballs into `LocalPackages/` and list them in `Packages/manifest.json`.
3. Open the Editor (not batch mode: the package installers only run in a normal Editor). Answer the **Missing Signature** window by keeping the packages.
4. Wait for the installers (about 10 minutes, several reloads). The Editor may restart once; a "Duplicate assembly 'Google.VersionHandler.dll'" warning can show once on that restart, before the dependency-manager stand-in takes over.
5. Expected at the end: 0 compile errors, Unity's External Dependency Manager active with the stand-in embedded, Odin's Localization module off, "Tapsell needs its app key" (a game setting), all package tests green (on desktop, two Android-only store tests are Inconclusive by design).

## SDKs installed by the packages

- The analytics and firebase-notification packages install GameAnalytics and Firebase. Projects with their own `Assets/Settings/Analytics/AnalyticsSdkVersionsConfig.asset` or `Assets/Settings/FirebaseNotification/FirebaseNotificationSdkVersionsConfig.asset` must list the same versions as the package, or the `Update SDKs` menus put old versions back.
- Firebase stays on 13.x: Firebase 14 needs Swift Packages instead of CocoaPods for iOS, which the iOS build setup doesn't support, and Android minSdk 24.
- AppLovin MAX's Integration Manager window may log a `NullReferenceException` in `MaxSdkUtils.CompareVersions` (an ad network without a version). Harmless; it can't be fixed from the project.

## External Dependency Manager

Every SDK depends on an External Dependency Manager. `noname-oneup-dependency-manager` makes Unity's `com.unity.external-dependency-manager` the active one instead of Google's EDM4U:
1. It saves the choice first (`ProjectSettings/ExternalDependencyManagerSettings.json`: `edmEnabled` and `selectionPresented` true) and turns off "Patch AndroidManifest.xml" in `ProjectSettings/GvhProjectSettings.xml`, because packages never edit project manifests.
2. It adds Unity's package, then copies its stand-in to `Packages/com.google.external-dependency-manager`, which replaces Google's package.

Without the saved choice both load: duplicate `Google.VersionHandler` assemblies, three "Cannot add menu item" errors, and `UNITY_EDM_DISABLED` in the Android defines. To go back: `Assets > External Dependency Manager > Change To Alternative EDM`.

## Odin

`noname-oneup-odin` turns Odin's **Unity.Localization** module off once (it only adds obsolete-API warnings; nothing uses it).

## Project tests (Step 00)

- Package tests in `Assets/Tests/Packages/<Name>Package` (for example analytics, Firebase notification, Odin, dependency manager, DOTween modules directory).
- List loaded assemblies with `UnityEngine.Assemblies.CurrentAssemblies.GetLoadedAssemblies()` where available, not `AppDomain.CurrentDomain.GetAssemblies()`.

## Expected and harmless (don't spend time on them)

- "N packages have been installed without signatures", and a **Missing Signature** window when a new unsigned package is added: keep the package and close the window, or Unity waits and tests don't start.
- Google Play Core / App Update: ".meta exists but its asset can't be found / Couldn't delete … immutable folder" (their packaging).
- GameAnalytics: "CONTRIBUTING.md has no meta file" (their packaging).
- Package Manager log: "Built-in package fingerprint file … cannot be found".
- Firebase from local tarballs: "Failed to determine the install location of package com.google.firebase.app@…" (registry lookup only).

## Project settings a new project needs

- **Sprite Packer Mode: Sprite Atlas V2 - Enabled** (Project Settings > Editor). Off by default, so the Rate Us / Game Update popup atlases and the game's UI atlases aren't packed and `SpriteAtlas.GetSprite` returns null.
- Run `OneUp/Localization/Setup` by hand. The Rate Us and Game Update setups create the `UI` table in `Assets/Localization/Tables` when it is missing.

## Package repos

A global `*~` gitignore skips `~` folders: package repos must add them with `git add -f`.

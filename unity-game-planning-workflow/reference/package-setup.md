# Package setup checklist

Every `noname-oneup` package works on any Unity version and sets itself up on import (dependency manager, Odin options, localization setup, the `UI` table, per-game config assets). Always take each package's latest release from GitHub (SKILL.md section 2), never from another project.

## New project order

1. Create the project with the Unity version the user chose. Any platform works; switch to Android when you start building.
2. Download the tarballs into `LocalPackages/` and list them in `Packages/manifest.json`.
3. Open the Editor (not batch mode: the package installers only run in a normal Editor). Answer the **Missing Signature** window by keeping the packages.
4. Wait for the installers (about 10 minutes, several reloads; the Editor may restart once).
5. Expected at the end: 0 compile errors, all package tests green (on desktop, two Android-only store tests are Inconclusive by design), and "Tapsell needs its app key" until the game sets its own key.

## Project settings the packages don't set

- **Sprite Packer Mode: Sprite Atlas V2 - Enabled** (Project Settings > Editor). Off by default, so popup and UI atlases aren't packed and `SpriteAtlas.GetSprite` returns null.

## SDK versions

- Projects with their own `Assets/Settings/Analytics/AnalyticsSdkVersionsConfig.asset` or `Assets/Settings/FirebaseNotification/FirebaseNotificationSdkVersionsConfig.asset` must list the same SDK versions as the package, or the `Update SDKs` menus put old versions back.
- Firebase stays on 13.x: Firebase 14 needs Swift Packages instead of CocoaPods for iOS, which the iOS build setup doesn't support, and Android minSdk 24.

## Project tests (Step 00)

- Package tests in `Assets/Tests/Packages/<Name>Package`.
- List loaded assemblies with `UnityEngine.Assemblies.CurrentAssemblies.GetLoadedAssemblies()` where available, not `AppDomain.CurrentDomain.GetAssemblies()`.

## Expected and harmless (don't spend time on them)

- "N packages have been installed without signatures", and a **Missing Signature** window when a new unsigned package is added: keep the package and close the window, or Unity waits and tests don't start.
- A one-time "Duplicate assembly 'Google.VersionHandler.dll'" warning on the first restart, before the dependency manager takes over.
- AppLovin MAX Integration Manager: `NullReferenceException` in `MaxSdkUtils.CompareVersions` (an ad network without a version).
- Google Play Core / App Update: ".meta exists but its asset can't be found / Couldn't delete … immutable folder" (their packaging).
- GameAnalytics: "CONTRIBUTING.md has no meta file" (their packaging).
- Package Manager log: "Built-in package fingerprint file … cannot be found".
- Firebase from local tarballs: "Failed to determine the install location of package com.google.firebase.app@…" (registry lookup only).

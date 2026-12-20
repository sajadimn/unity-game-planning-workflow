---
name: "unity-game-planning-workflow"
description: "Plan and develop a Unity mobile game: GDD, step-by-step roadmap, feature docs, noname-oneup packages, UserManager/LoadingManager, plan-first branch-per-step workflow."
---

# Unity game planning and development workflow

Use this for any new Unity mobile game: writing the GDD, turning it into a roadmap, setting up the project and running development step by step.

## 0. Golden rules
- **Never guess.** Anything unclear becomes a question to the user. Mark unconfirmed GDD points as [Seen] / [Inferred] / [Proposed].
- **Never create art, 3D models, animations, icons or sounds**, and never recreate them from reference footage. Ask the user to send theirs or approve a placeholder (`PH_<Asset>`, primitives, flat colors). Track placeholders in `Docs/PROGRESS.md` under "Placeholders to replace".
- **Reuse noname-oneup packages first**, before writing new code or adding other packages.
- Keep the GDD, roadmap and docs updated whenever work changes them.

## 1. Setup questions (ask first)
1. Game name and project folder path.
2. Reference material (footage, files, links).
3. Unity version and platforms (default: mobile portrait, Android + iOS).
4. Anything not decided yet (e.g. backend) is marked **TBD** and planned so it can be added later.

Stores are not asked: every game targets all stores supported by the marketplace package.

## 2. Packages (noname-oneup)
Public repos: `https://github.com/sajadimn/noname-oneup-<name>`. Each has GitHub Releases with a `.tgz` attached.

Packages: ads, age-signals, analytics, audio, build-pipeline, dotween, event-manager, firebase-notification, game-icon, game-update, google-consent, localization, marketplace, mobile-notification, odin, page-manager, rate-us, region, save, singleton, upm-git-dependency-resolver, utility, vibration.

Install each needed package:
1. Get the latest release (or a pinned version): `GET https://api.github.com/repos/sajadimn/noname-oneup-<name>/releases/latest` (no sign-in needed), or `gh release download -R sajadimn/noname-oneup-<name> -p '*.tgz' -D LocalPackages`.
2. Save the `.tgz` into `<project>/LocalPackages/`.
3. Add to `Packages/manifest.json`: `"<package id>": "file:../LocalPackages/<file>.tgz"`.
4. If a release, file or access is missing, stop and ask.

Never copy keys or secrets between projects (EncryptedPlayerPrefsKeys asset, keystores, Firebase files). Each project gets its own. Ask before changing package code.

## 3. GDD
- Markdown file `<Game>_GDD.md`, built from the reference material.
- Sections: overview, core loop, rules, boosters/features, economy, screen flow, art and audio direction (placeholders), tech (feature-to-package map), open questions, roadmap summary.
- Map every feature to a package. New code only where no package fits.
- Turn every unclear point into a numbered question (Q-01...). Ask the core-rule questions first, write answers back right away as numbered rules.

## 4. Roadmap (`ROADMAP.md`)
- Break the GDD into many small steps grouped in phases. No step should need one giant prompt.
- Each step has: goal, branch name, tests (acceptance), related open questions, and a ready-to-paste prompt, e.g. `"<Game> Step NN — <title>. Follow CLAUDE.md and show me the plan first."`
- **Step 00 — Project setup**: create the Unity project, move the GDD and roadmap into `Docs/`, download the packages into LocalPackages, install graphify, add Sonnet read-only explorer subagents in `.claude/agents/`, create docs skeleton, and check the packages compile on the chosen Unity version.

## 5. Development workflow (write into CLAUDE.md / AGENTS.md)
1. When a step prompt arrives, write a plan for that step and get the user's approval before coding.
2. Write automated tests (EditMode/PlayMode) for every step and feature. Prefer TDD.
3. One branch per step (`step/NN-<slug>`). When done, open a PR to `main`. The user merges by hand.
4. Every feature gets its own doc in `Docs/Features/<Feature>.md` from `_TEMPLATE.md`.
5. Update GDD, roadmap, `Docs/PROGRESS.md` when the work changes them.
6. Use graphify and the Sonnet explorer subagents to explore and find files.

## 6. Docs layout
```
Docs/
  <Game>_GDD.md, ROADMAP.md
  PROGRESS.md            // step status, decisions, placeholders to replace
  TESTING_STRATEGY.md
  Features/README.md, _TEMPLATE.md, <Feature>.md
CLAUDE.md (= AGENTS.md)  // the rules in this skill
```

## 7. UserManager and LoadingManager (core pattern)
**UserManager** owns all player data and all config assets. **LoadingManager** is the boot sequence in the first scene. Gameplay code never calls `SaveManager` or `Resources.Load` for configs directly; it goes through `UserManager.Instance`. (Packages load their own config and save their own data.)

Packages used: **singleton** (`Singleton<T>`, `MonoSingleton<T>`), **save** (`SaveManager.Save<T>/Load<T>/DeleteKey/DeleteAll`, XML in EncryptedPlayerPrefs with backup key; its editor script creates the per-project keys asset, never copy/regenerate/print it), **event-manager** (`RegisterGlobalEvent/RemoveGlobalEvent/SendGlobalEvent`, event names as `const string` on the sender; UserManager sends no events).

### Files
```
Assets/Scripts/User/
  Managers/UserManager.cs            // partial: load/save, configs, settings, level, currencies
  Managers/UserManager.<Feature>.cs  // one partial per larger feature
  Models/UserModels.cs               // UserData and sections (plain classes)
  Models/UserConfigs.cs              // main ScriptableObject config
  Resources/<Name>.asset             // config assets, loaded by name
Assets/Scripts/UI/Loading/
  Manager/LoadingManager.cs          // MonoBehaviour, boot sequence
  Controller/LoadingController.cs    // MonoSingleton: loading screen, progress, async scene load
Assets/Scenes/Loading.unity          // build index 0, then Menu, Game
```

### UserManager rules
- `public partial class UserManager : Singleton<UserManager>`.
- Configs: one lazy cached getter per ScriptableObject, `Resources.Load<T>(const name)`. Typed getters read values. Test overrides via nullable fields set by `UseXxx(int? value)`.
- User data: one `UserData` object under one save key `"UserData"`. `GetUserData()` cached with a dirty flag; `SaveUserData()` saves and marks dirty; `ReloadUserData()`.
- `CreateUserData()` runs every boot: load or new, rebuild each section with `CreateXxxData(d)` (keep saved values, fill defaults from configs), save. This is the migration step.
- Per-field API named `GetXxx / IsXxx / SaveXxx / UnlockXxx / ResetXxx`, null-guarded.
- Runtime-only values in plain fields with `GetRuntimeXxx / SaveRuntimeXxx`.
- Game rules live in small pure static classes taking state + `DateTime now`, so they are unit-testable.
- `#if UNITY_EDITOR` `UseIsolatedUserData(bool)` keeps Play Mode tests off the real save.

### Adding a feature
- **Config**: ScriptableObject with `[CreateAssetMenu]`, asset in `User/Resources/`, `const` name + cached field + `GetXxxConfigs()` in UserManager (or its feature partial), and one warm-up line in LoadingManager.
- **User data**: plain XML-friendly class + field on `UserData`, `CreateXxxData(d)` called in `CreateUserData()`, Get/Save methods, and EditMode tests for defaults, migration from an old save, and save/load round trip.

### LoadingManager boot order
1. `Awake`: `vSyncCount = 0`, target frame rate; start region, then marketplace/purchase.
2. `Start` coroutine: show loading, progress 0.5, wait for store data, 0.8.
3. `UserManager.Instance.CreateUserData()`, then boot-time data fixes.
4. Warm every config getter (one line per config).
5. Start SDK packages used (ads, consent, vibration, notifications), then `ApplySavedPreferences()`.
6. Wait for localization, set language (saved, else default).
7. Progress 1, pick first scene from user data, `LoadingController.ShowPage(new LoadData { fromScene = "Loading", toScene = ... })`.

### Skeleton
```csharp
public class UserData { public PrivateData privateData = new(); public PreferredData preferredData = new(); }
public class PrivateData { public int level; public string userId; }
public class PreferredData { public string language; public bool music = true, sound = true, vibration = true; }

[CreateAssetMenu(menuName = "<Game>/UserConfigs", fileName = "UserConfigs")]
public class UserConfigs : ScriptableObject { public int starterCoin; }

public partial class UserManager : Singleton<UserManager>
{
    private const string UserDataKey = "UserData";
    private const string UserConfigsResource = "UserConfigs";
    private UserConfigs userConfigs;
    private UserData currentUserData;
    private bool isUserDataUpdated = true;

    public UserConfigs GetUserConfigs() => userConfigs ??= Resources.Load<UserConfigs>(UserConfigsResource);

    public UserData GetUserData()
    {
        if (!isUserDataUpdated) return currentUserData;
        isUserDataUpdated = false;
        return currentUserData = SaveManager.Load<UserData>(UserDataKey);
    }
    public void SaveUserData(UserData data) { isUserDataUpdated = true; SaveManager.Save(UserDataKey, data); }
    public void ReloadUserData() => isUserDataUpdated = true;

    public void CreateUserData()
    {
        UserData d = GetUserData() ?? new UserData();
        d.privateData = CreatePrivateData(d);
        d.preferredData = CreatePreferredData(d);
        SaveUserData(d);
    }
    private PrivateData CreatePrivateData(UserData d) => new PrivateData {
        level = d.privateData?.level ?? 0,
        userId = string.IsNullOrEmpty(d.privateData?.userId) ? System.Guid.NewGuid().ToString() : d.privateData.userId };
    private PreferredData CreatePreferredData(UserData d) => new PreferredData {
        language = d.preferredData?.language, music = d.preferredData?.music ?? true,
        sound = d.preferredData?.sound ?? true, vibration = d.preferredData?.vibration ?? true };

    public int? GetLevel() => GetUserData()?.privateData?.level;
    public void SaveLevel(int level) { var d = GetUserData() ?? new UserData(); d.privateData ??= new PrivateData(); d.privateData.level = level; SaveUserData(d); }
}

public class LoadingManager : MonoBehaviour
{
    [SerializeField] private int targetFrameRate = 60;
    private void Awake() { QualitySettings.vSyncCount = 0; Application.targetFrameRate = targetFrameRate; /* start region/store */ }
    private IEnumerator Start()
    {
        LoadingController.Instance.ShowLoading();
        LoadingController.Instance.SetBootProgress(0.5f);
        // yield return new WaitWhile(() => <store not ready>);
        UserManager.Instance.CreateUserData();
        UserManager.Instance.GetUserConfigs();   // one line per config
        ApplySavedPreferences();
        LoadingController.Instance.SetBootProgress(1f);
        LoadingController.Instance.ShowPage(new LoadData { fromScene = "Loading", toScene = "Game" });
        yield break;
    }
    public static void ApplySavedPreferences() { /* audio, vibration from UserManager getters */ }
}
```
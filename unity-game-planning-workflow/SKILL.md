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
Repos: `https://github.com/sajadimn/noname-oneup-<name>`. Each has GitHub Releases with a `.tgz` attached. New packages are added over time, so **never use a fixed list**: always fetch the current list from GitHub.

**Find every package** (when writing the GDD's feature-to-package map, planning a step, or whenever a feature might fit a package):
1. List the repos (signed in with `gh`, so private repos such as odin are included): `gh repo list sajadimn --limit 500 --json name,description,isArchived -q '.[] | select(.name | startswith("noname-oneup-")) | select(.isArchived | not) | "\(.name)\t\(.description)"'`.
2. For a package whose description doesn't say enough, read its README: `gh api repos/sajadimn/<repo>/readme -q .content | base64 -d`.
3. Map features to packages from this list. A package that is new since the last plan is considered like any other.

**Bring a package in, at its latest version, whenever a step needs it** (Step 00 for the packages its plan names, any later step for a package it needs that the project doesn't have yet or has at an older version):
1. Latest release: `gh release view -R sajadimn/<repo> --json tagName,assets -q '.tagName, (.assets[] | select(.name | endswith(".tgz")) | .name)'`.
2. Download it: `gh release download <tag> -R sajadimn/<repo> -p '*.tgz' -D LocalPackages`.
3. Read its package id, version and dependencies from the tarball: `tar -xzOf LocalPackages/<file>.tgz package/package.json`.
4. One tarball per package: remove the older tarball of the same package from `LocalPackages/`.
5. Add or update the entry in `Packages/manifest.json`: `"<package id>": "file:../LocalPackages/<file>.tgz"`.
6. Dependencies: tarballs don't resolve git dependencies, so for every `noname-oneup-*` (or other git) dependency in its `package.json`, bring that package in the same way and list it in the manifest too.
7. Name in the step plan every package added or updated, with its old and new version, so the user approves it with the plan.
8. If a release, `.tgz` or access is missing, stop and ask.

Packages come only from their GitHub releases: never copy tarballs, versions or manifest entries from another project, and never name another project as the source in the GDD, roadmap or docs. Only the current project moves to new versions; other games keep theirs until the user asks.

Never copy keys or secrets between projects (EncryptedPlayerPrefsKeys asset, keystores, Firebase files). Each project gets its own. Ask before changing package code.

## 3. GDD
- Markdown file `<Game>_GDD.md`, built from the reference material.
- Sections: overview, core loop, rules, boosters/features, economy, screen flow, art and audio direction (placeholders), tech (feature-to-package map), open questions, roadmap summary.
- Map every feature to a package from the list fetched from GitHub (section 2). New code only where no package fits.
- Turn every unclear point into a numbered question (Q-01...). Ask the core-rule questions first, write answers back right away as numbered rules.

## 4. Roadmap (`ROADMAP.md`)
- Break the GDD into many small steps grouped in phases. No step should need one giant prompt.
- Each step has: goal, branch name, tests (acceptance), related open questions, and a ready-to-paste prompt, e.g. `"<Game> Step NN — <title>. Follow CLAUDE.md and show me the plan first."`
- **Step 00 — Project setup**: create the Unity project, move the GDD and roadmap into `Docs/`, fetch the package list from GitHub and download the latest release of the packages the GDD's feature-to-package map needs (plus their dependencies) into LocalPackages (section 2; packages later steps need are brought in by those steps), install graphify, add Sonnet read-only explorer subagents in `.claude/agents/`, create docs skeleton, and check the packages compile on the chosen Unity version. Also create the three scenes (Loading at build index 0, Menu, Game), the Assets folder skeleton (section 8), and the aspect-ratio canvas setup (section 9).

## 5. Development workflow (write into CLAUDE.md / AGENTS.md)
1. When a step prompt arrives, write a plan for that step and get the user's approval before coding.
2. Write automated tests (EditMode/PlayMode) for every step and feature. Prefer TDD.
   - **Win/Loss tests are required**: one test for every win condition and every lose condition, checking they trigger correctly and consistently (never both, never twice).
   - **Aspect-ratio tests are required** for 9:16, 9:19.5, 9:21 and 3:4 (see section 9).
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
  Managers/LoadingManager.cs         // MonoBehaviour, boot sequence
  Controllers/LoadingController.cs    // MonoSingleton: loading screen, progress, async scene load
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
- **Config**: ScriptableObject type in `Scripts/<Feature>/Models/` with `[CreateAssetMenu]`, asset in `Scripts/<Feature>/<Feature>/Resources/<Feature>Configs.asset` (main game config stays in `User/Resources/`), `const` name + cached field + `GetXxxConfigs()` in UserManager (or its feature partial), and one warm-up line in LoadingManager.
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

## 8. Assets folder structure
Subfolder names are always **plural** (Controllers, Managers, Models...).
```
Assets/
  Scenes/                     Loading.unity (build index 0), Menu.unity, Game.unity
  Scripts/
    Core/                     <Game>.Core.asmdef only, no scripts
    <Feature>/                one folder per feature
      Logic/                  pure rules, testable; holds <Game>.Core.asmref
        Models/               data classes used by Logic
      Presentations/          view scripts; holds <Game>.Core.asmref
      Controllers/            MonoBehaviours wiring a page/popup/object
      Managers/               feature managers
      Components/             small reusable MonoBehaviours
      Models/                 config ScriptableObject types, UI models
      Editor/                 editor-only scripts
      Prefabs/                prefabs/materials only this feature uses
      <Feature>/Resources/    <Feature>Configs.asset (read through UserManager)
    User/                     Managers/UserManager*.cs, Models/, Resources/UserConfigs.asset
    UI/
      Loading/ Menu/ Game/    one folder per scene: Controllers/, Managers/, Presentations/...
      Settings/ Components/ Presentations/ Models/ Prefabs/   shared UI
    DevelopMode/              debug/cheat tools
    Editor/                   project-wide editor scripts
  Prefabs/
    Resources/Pages/          full-screen pages, loaded by name by page-manager
    Resources/PopUps/         popups, loaded by name by page-manager
  Sprites/
    Icon/                     app icon
    UI/<Feature>/             one sprite folder per feature
    UI/Assets/                shared UI art + atlas
  Animations/UI/   Fonts/<Language>/   Localization/   Sound/   Shaders/
  Resources/                  only project-wide assets loaded by name
  Settings/<Package>/Resources/  each package's config asset
  Settings/Resources/         save keys asset (never copy, print or regenerate)
  Settings/BuildPipeline/     build configs
  Tests/
    EditMode/                 <Game>.Tests.EditMode.asmdef; <Feature>Tests.cs
    PlayMode/                 <Game>.Tests.PlayMode.asmdef; <Feature>PlayModeTests.cs
    Support/<Feature>/        hook interfaces and fakes
    Adapters/<Feature>/       scene hook scripts
    Fixtures/<Kind>/          test-only data, never under Resources
    Packages/<Name>Package/   tests for local packages
```

Rules for a new feature:
1. Create `Scripts/<Feature>/` with only the subfolders it needs; no scripts in `Core/`.
2. Pure rules in `Logic/` (+ `Logic/Models/`), views in `Presentations/`, each with a `<Game>.Core.asmref` so EditMode tests reach them.
3. Scene wiring in `Controllers/`, `Managers/`, `Components/` (Assembly-CSharp, no asmref).
4. Config type in `Models/`, asset in `<Feature>/<Feature>/Resources/`, read only through UserManager.
5. Feature-only prefabs in `Scripts/<Feature>/Prefabs/`; page/popup prefabs in `Prefabs/Resources/Pages/` or `PopUps/`.
6. Sprites in `Sprites/UI/<Feature>/`; animations in `Animations/UI/`.
7. Tests in `Tests/EditMode/<Feature>Tests.cs`, `Tests/PlayMode/<Feature>PlayModeTests.cs`, hooks in `Tests/Support/<Feature>/` and `Tests/Adapters/<Feature>/`, data in `Tests/Fixtures/`.
8. Package configs in `Settings/<Package>/Resources/`, package tests in `Tests/Packages/<Name>Package/`.
9. Move files with their `.meta`. Game scripts use no namespace.

## 9. Aspect ratios (TransformAspectScaler)
Support every screen shape with `TransformAspectScaler` from the **utility** package. Never write a new scaler, never add safe-area or adaptive-scale components, never switch canvases to Expand.

Component: `transformType` (Transform / RectTransform), `defaultAspect` (9:16), `baseSize` (1), `isLower` (true = shrink to fit, false = grow to cover). Runs once in `OnEnable`. RectTransform mode applies half the correction (for UI), Transform mode the full correction.

Canvas setup (every UI canvas): Screen Space - Camera; CanvasScaler Scale With Screen Size, 1080x1920, Match Width Or Height, **Match 0.5**. The 0.5 match and the RectTransform half-correction work together; never change one without the other. Overlay canvases for tutorials/effects have no scaler.

Where to put it (all 9:16, base 1, enabled, never on a stretched object):
1. **Popup content: shrink.** Popup = root (stretch) > inner (stretch) > `background` (stretch dim, no scaler) + `Back` (centre, 1080x1920, all content) with RectTransform, isLower = true.
2. **Full-screen art: grow.** Backgrounds and full-screen art, centred at 1080x1920 or wider: RectTransform, isLower = false.
3. **Fills behind map art / covering particles: grow full.** Transform, isLower = false.
4. **HUD widgets and corner buttons: shrink.** Currency counters, profile and event buttons, reward grids, shop icons: RectTransform, isLower = true on the widget; its parent keeps the anchor.
5. Change `baseSize` only when the designer asks.

Game camera: not scaled by the component. Set the orthographic size once at level start from the board size and the same 9:16 comparison. The top HUD bar moves down only by the notch height.

Example:
```
PopUpCanvas (Screen Space - Camera; 1080x1920, Match 0.5)
└─ Settings (stretch) > Settings (stretch)
   ├─ background  stretch dim Image        (no scaler)
   └─ Back        centre 1080x1920         RectTransform, 9:16, base 1, isLower ✔
MenuCanvas
├─ Backdrop      centre 1080x1920 Image   RectTransform, 9:16, base 1, isLower ✘
├─ MapFill       centre 1080x1920 Image   Transform,     9:16, base 1, isLower ✘
└─ TopLeft > Coin                         RectTransform, 9:16, base 1, isLower ✔
```

Tests (EditMode unless noted):
- `TransformAspectScaler` comes from the utility package assembly, not a copy.
- Every scaler in prefabs and scenes is enabled and uses 9:16.
- Every UI canvas uses Scale With Screen Size, 1080x1920, Match Width Or Height, 0.5.
- Each popup's `Back` shrinks; each full-screen background grows.
- No safe-area or adaptive-scale component anywhere.
- PlayMode: layouts fit at 9:16, 9:19.5, 9:21 and 3:4 (scale math, nothing off-screen).

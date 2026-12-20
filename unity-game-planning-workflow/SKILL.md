---
name: "unity-game-planning-workflow"
description: "Plan and develop a Unity mobile game step by step: GDD with numbered rules and questions, roadmap, feature docs, noname-oneup packages (latest releases from GitHub), UserManager/LoadingManager, TDD, branch and PR per step, English/Persian text, page-manager UI, aspect ratios, Unity MCP/CLI, save-data protection. Use when planning, setting up or building a Unity mobile game, or running one of its roadmap steps."
---

# Unity game planning and development workflow

Use this for any new Unity mobile game: writing the GDD, turning it into a roadmap, setting up the project and running development step by step. It is the single source for this workflow: templates in `templates/`, details in `reference/`, Unity helper scripts in `scripts/` (all next to this file).

| File | Goes to / use |
|---|---|
| `templates/CLAUDE.md` | project root as `CLAUDE.md` and `AGENTS.md` (same text) |
| `templates/GDD.md` | `Docs/<Game>_GDD.md` |
| `templates/ROADMAP.md`, `PROGRESS.md`, `TESTING_STRATEGY.md` | `Docs/` |
| `templates/FT_TEMPLATE.md`, `FEATURES_README.md` | `Docs/Features/_TEMPLATE.md`, `Docs/Features/README.md` |
| `templates/pull_request_template.md` | project root |
| `templates/EXPLORER_AGENT.md` | `.claude/agents/<game>-explorer.md` (read-only Sonnet explorer) |
| `reference/package-setup.md` | package install order, SDK notes, harmless console notices, project settings |
| `reference/save-data-protection.md` | back up and restore the user's save data around play-mode runs |
| `reference/unity-tools.md` | Unity MCP, Unity CLI, screenshots |
| `scripts/unity_mcp.py`, `scripts/unity_run_tests.sh` | drive the Unity MCP server directly when its tools aren't connected |

## 0. Golden rules
- **Never guess.** Anything unclear becomes a question to the user. Mark unconfirmed GDD points as [Seen] / [Inferred] / [Proposed]. Never build anything marked **TBD** or **OPEN**. Once the user has decided what they want, decide the technical details yourself and report them in the PR.
- **Never create art, 3D models, animations, icons or sounds**, and never recreate them from reference footage. Ask the user to send theirs or approve a placeholder (`PH_<Asset>`, primitives, flat colors). Track placeholders in `Docs/PROGRESS.md` under "Placeholders to replace".
- **Reuse noname-oneup packages first**, before writing new code or adding other packages. Never bring packages, package files or keys from another game, and never name another game in docs, code, commits or PRs.
- **Every document stays up to date, unasked** (section 6).
- **Never judge level difficulty**; the user supplies the levels. Report only winnable / not winnable.
- **Chat holds results, decisions and questions only.** Don't list changed files, paths, diffs or code unless the user asks. When the user only asks a question, answer it and stop.

### Code style
- **No comments in code**, ever. Explanations go in feature docs, commits and PRs; rule traceability lives in test tags.
- **No namespace** in game scripts; assembly names keep the game prefix (`<Game>.Core`). Use `global::Type` when a member hides a type name.
- One class per file, file name = class name, PascalCase, `[SerializeField] private` fields. Plain data classes of one feature share `<Feature>Models.cs`; a MonoBehaviour or ScriptableObject keeps its own file.
- No magic numbers in gameplay code: tuning values live in one config.
- Names: managers `…Manager`, pages `…Page` / `…Controller`, RTL text helpers `RTL…`. A class doing a standard job always has the standard name, never a new one:

  | Job | Name |
  |---|---|
  | Starts the game in the Loading scene (boot order, configs, saved data, first scene) | `LoadingManager` |
  | Loading screen and scene loading | `LoadingController` |
  | Player data and configs | `UserManager` |
  | Runs the level in the Game scene: sets it up, follows play, decides win or lose, tells the HUD page to show the result | `GameManager` (never `GameController`) |
  | Level loading and progress | `LevelManager` |
  | The HUD page of the Game scene | `GameUIController` / `GameUIPage` |

  `…Manager` runs a system; `…Controller` is only for a page, popup or screen (with its `…Page`). Don't put the game's name in a class name.
- When the user sends a code snippet, use it as written (drop comments, camelCase parameters). Where they sent none, copy how the existing methods of that class build their data; don't swap in your own helper.
- A file that is no longer needed is deleted (git keeps it) and the user is told; never move files to `_Legacy` or any set-aside folder. Move Unity assets with their `.meta` so GUIDs survive.
- When the user asks to remove unused files, remove only what nothing references (GUIDs in scenes, prefabs, assets, Addressables; names used by code), and remove the folders (and their `.meta`) left empty. Files moved into a `…~` folder need `git add -f` (a global `*~` gitignore would turn the move into a delete).

## 1. Setup questions (ask first)
1. Game name and project folder path.
2. Reference material (footage, files, links).
3. Unity version to create the project with, and platforms (default: mobile portrait, Android + iOS). The version is used only to create the project: every package works on any version.
4. Anything not decided yet (e.g. backend) is marked **TBD** and planned so it can be added later.

Stores are not asked: every game targets all stores supported by the marketplace package.

## 2. Packages (noname-oneup)
Repos: `https://github.com/sajadimn/noname-oneup-<name>`. Each has GitHub Releases with a `.tgz` attached. New packages are added over time, so **never use a fixed list**: always fetch the current list from GitHub.

**Find every package** (when writing the GDD's feature-to-package map, planning a step, or whenever a feature might fit a package):
1. List the repos (signed in with `gh`, so private repos such as odin are included): `gh repo list sajadimn --limit 500 --json name,description,isArchived -q '.[] | select(.name | startswith("noname-oneup-")) | select(.isArchived | not) | "\(.name)\t\(.description)"'`.
2. For a package whose description doesn't say enough, read its README: `gh api repos/sajadimn/<repo>/readme -q .content | base64 -d`.
3. Map features to packages from this list. A package that is new since the last plan is considered like any other.
4. Package names in this skill (page-manager, localization, utility, save…) are examples of how a job was done when the skill was written, never a complete or fixed list. When a package on GitHub does a job better or covers a job this skill does by hand, use that package and follow its README, even if this skill never names it.

**Bring a package in, at its latest version, whenever a step needs it** (Step 00 for the packages its plan names, any later step for a package it needs that the project doesn't have yet or has at an older version):
1. Latest release: `gh release view -R sajadimn/<repo> --json tagName,assets -q '.tagName, (.assets[] | select(.name | endswith(".tgz")) | .name)'`.
2. Download it: `gh release download <tag> -R sajadimn/<repo> -p '*.tgz' -D LocalPackages`.
3. Read its package id, version and dependencies from the tarball: `tar -xzOf LocalPackages/<file>.tgz package/package.json`.
4. One tarball per package: remove the older tarball of the same package from `LocalPackages/`.
5. Add or update the entry in `Packages/manifest.json`: `"<package id>": "file:../LocalPackages/<file>.tgz"`. Don't add a package that only helps installs from git URLs (such as `upm-git-dependency-resolver`): it does nothing for tarballs.
6. Dependencies: tarballs don't resolve git dependencies, so for every `noname-oneup-*` (or other git) dependency in its `package.json`, bring that package in the same way and list it in the manifest too.
7. Name in the step plan every package added or updated, with its old and new version, so the user approves it with the plan.
8. If a release, `.tgz` or access is missing, stop and ask.

Packages come only from their GitHub releases: never copy tarballs, versions or manifest entries from another project, and never name another project as the source in the GDD, roadmap or docs. Only the current project moves to new versions; other games keep theirs until the user asks.

Never copy keys or secrets between projects (EncryptedPlayerPrefsKeys asset, keystores, Firebase files). Each project gets its own. Ask before changing package code.

## 3. GDD
- Markdown file `<Game>_GDD.md` from `templates/GDD.md`, built from the reference material. It is the only source of truth for gameplay: rules numbered R-xx, decisions in its decision log with the date.
- Sections: overview, core loop, rules, boosters/features, economy, screen flow, art and audio direction (placeholders), tech (feature-to-package map), open questions, roadmap summary.
- Map every feature to a package from the list fetched from GitHub (section 2). New code only where no package fits.
- Turn every unclear point into a numbered question (Q-01...). Ask the core-rule questions first, write answers back right away as numbered rules.

## 4. Roadmap (`ROADMAP.md`)
- From `templates/ROADMAP.md`. Break the GDD into many small steps grouped in phases. No step should need one giant prompt.
- Each step has: goal, branch name, feature doc, build list, tests (acceptance), done when, what the user checks by hand, related open questions, and a ready-to-paste prompt, e.g. `"<Game> Step NN — <title>. Follow CLAUDE.md and show me the plan first."`
- Typical phases: foundation (setup, UserManager/LoadingManager, test infrastructure) → core rules in pure C# (EditMode TDD) → presentation and first playable → content and onboarding → boosters/features → meta → monetization and release.
- **Step 00 — Project setup**: create the Unity project with the Unity version the user chose, move the GDD and roadmap into `Docs/`, fetch the package list from GitHub and download the latest release of the packages the GDD's feature-to-package map needs (plus their dependencies) into LocalPackages (section 2; packages later steps need are brought in by those steps), install graphify, add Sonnet read-only explorer subagents in `.claude/agents/`, create the docs from `templates/`, and check the packages compile (install order: `reference/package-setup.md`). Also create the three scenes (Loading at build index 0, Menu, Game), the Assets folder skeleton (section 8), and the aspect-ratio canvas setup (section 9).

## 5. Development workflow (write into CLAUDE.md / AGENTS.md)
1. **One step per session**, only the step the user names. Read `Docs/PROGRESS.md` first.
2. **Plan first:** the feature doc, the tests (IDs and method names), the files, the packages added or updated, the docs to update, the assets needed, and every open question. Wait for the user's OK; after it, do the routine work (branch, tests, commits, push, PR) without asking again.
3. **TDD, in this order:**
   1. Doc: fill the feature doc's test plan (section 3) and design (section 4). Never remove a listed test without asking.
   2. Red: write the tests, confirm they fail (a compile failure counts), mark them 🔴, commit `Step NN: tests (red)`.
   3. Green: the simplest code that passes. Never change a test to pass without the user's agreement.
   4. Refactor with the tests green.
   5. Doc again: tests 🟢, final design, files, manual checklist, changelog, status; update `PROGRESS.md` and the step's status in `ROADMAP.md`.
   A bug fix starts with a failing test.
4. **Tests:**
   - Named after their IDs (`FT05_01_OuterRingExposed`) and tagged `[Property("Rule", "R-xx")]`; slow ones `[Category("Slow")]`.
   - Pure rules in the Core assembly, MonoBehaviours thin, view logic in testable helpers.
   - **Win/Loss tests are required**: one test for every win condition and every lose condition, checking they trigger correctly and consistently (never both, never twice).
   - **Aspect-ratio tests are required** for 9:16, 9:19.5, 9:21 and 3:4 (see section 9).
   - For each change run only the new and edited tests (`--filter`); never remove tests to save time.
   - Follow `Docs/TESTING_STRATEGY.md` (from `templates/TESTING_STRATEGY.md`).
5. **Done** = every test in the feature doc 🟢, 0 compile errors, docs updated, PR open with the manual checklist. ✅ only after the user merges; until then 🟦 In review.
6. **Git:**
   - Start: clean `git status`, no open step PR, `git checkout main && git pull --ff-only`, then `git checkout -b step/NN-<slug>` in the project folder itself (never a separate worktree), carrying the user's local changes. If the previous step PR is still open, ask whether to continue on that branch or create a new one.
   - Commits: `Step NN: plan and test plan` → `Step NN: tests (red)` → `Step NN: <summary> (green)` → `Step NN: refactor` / `Step NN: docs` → `Step NN: progress`. Commit `.meta` files with their assets.
   - Stage only what you changed (`git add <paths>`, never `git add -A` / `.`).
   - "Check out <branch>" means checkout and `git pull --ff-only`, then refresh the Editor.
   - Before every push, check the PR is still open (`gh pr view N --json state`); if it was merged, branch from HEAD and open a new PR.
   - Never push to `main`, merge, approve, force-push, delete branches or change GitHub settings.
7. **Pull requests:** body from `pull_request_template.md`, fully filled (test counts, red/green SHAs, rules, manual checklist, every doc updated, questions). No game or project names in PR titles, bodies or commit messages. End by giving the user the PR link, what to check in Unity, and the questions.
8. **Review:** "Address the review on PR #N": read `gh pr view N --comments` and `gh api repos/{owner}/{repo}/pulls/N/comments`, fix with TDD, commit `Step NN: review fixes`, push, reply with a summary. Don't resolve the user's comments.
9. **Exploring:** graphify (`graphify query "…" --budget 1500`) and the game's read-only Sonnet explorer (`templates/EXPLORER_AGENT.md`) find files; the main session plans and codes. Don't start an explorer for a file you already know; give it one narrow question. Building a graph is expensive: only when the user asks; after big changes offer `graphify update .` (code only) at most once per step.

## 6. Docs layout
```
Docs/
  <Game>_GDD.md, ROADMAP.md
  PROGRESS.md            (read first every session: step status, decisions, placeholders to replace)
  TESTING_STRATEGY.md
  Features/README.md, _TEMPLATE.md, FT-xx_<feature>.md
CLAUDE.md = AGENTS.md    (same text, changed together in the same commit)
pull_request_template.md
```

**Every request updates the docs it touches, before code**, on the step branch; name them in the plan and list them in the PR:

| Request | GDD | ROADMAP | Feature docs | PROGRESS |
|---|---|---|---|---|
| New feature | new rules R-xx, sections, decision log | new step | new FT doc + README index | new row |
| Bug fix | only if the rule was unclear or wrong | affected step's Done when | failing test in the test plan, changelog | note |
| Rule edit | rule text + decision log first | affected steps | test plans of every affected FT (list them first), changelog | note |
| UI / tuning / other | affected section + decision log | affected step | sections 3–7 | note |

Record each decision with the user's name and date, e.g. "(<user>, 2026-12-19)". If unsure whether a doc needs a change, check it rather than skip it.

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
    private void Awake() { QualitySettings.vSyncCount = 0; Application.targetFrameRate = targetFrameRate; }
    private IEnumerator Start()
    {
        LoadingController.Instance.ShowLoading();
        LoadingController.Instance.SetBootProgress(0.5f);
        UserManager.Instance.CreateUserData();
        UserManager.Instance.GetUserConfigs();
        ApplySavedPreferences();
        LoadingController.Instance.SetBootProgress(1f);
        LoadingController.Instance.ShowPage(new LoadData { fromScene = "Loading", toScene = "Game" });
        yield break;
    }
    public static void ApplySavedPreferences() { }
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
5. Change `baseSize` only when the user asks.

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

## 10. UI pages (page-manager)
- Every page, popup and HUD screen is a `Page` subclass from the **page-manager** package: `SetPageEvents()` (button wiring, once), `SetPageProperty()` (references, once), `ShowPage(object data)`, `HidePage(object data)`. Content is the page object's first child.
- Open and close through `PageManager.Instance`: `ShowPageByName("Result", data: isWinner)`, `ShowPageByName("Settings", saveLast: true)`, `BackToLastPage()`. Popup prefabs in `Prefabs/Resources/PopUps`, page prefabs in `Prefabs/Resources/Pages`.
- Standard names: HUD `GameUIPage`, win `ResultPage`, lose `LevelFailedPage`, level flow `LevelManager`, debug tools `DevelopMode`. A page built from another page's structure for a different job is named after its new job.
- Buttons are `UIButton` (utility package). Drop TBD parts (coins, ads, boosters, offers) unless the GDD designs them.
- Visuals: the game's own art and dialog style; ask the user for missing art or a placeholder.

## 11. Text, localization and fonts
- **Every player-facing text is in English and Persian** through the **localization** package and Unity Localization, table `UI`. No hardcoded English (DevelopMode text is exempt).
  - Static labels: a `LocalizeStringEvent` (table `UI`) that sets the `RTLTextMeshPro` text.
  - Text set from code: `LocalizeSetting.GetLocalizationString("UI", KEY)`, refreshed on locale change.
  - New keys are `UPPER_SNAKE` with both languages. The `UI` table holds only keys the game uses.
  - **Ask the user to confirm every Persian translation** before using it.
  - In Persian text avoid brackets (not mirrored in mixed text) and check where ∞ and leading numbers land by screenshot.
- Text fields are `RTLTextMeshPro`, never `TextMeshProUGUI` (setting text through a TMP reference skips Persian shaping).
- Fonts: one font asset per language with a `Shadow` and a `NoShadow` material, from the `Fonts` table (`Fonts`, `MaterialShadow`, `MaterialNoShadow`), applied by `RTLFontChanger`. Never add per-screen font or material keys.
- A label with its own outline/shadow color gets `RTLShadowColor`; every `RTLTextMeshPro` with Has Shadow has one.
- Run `OneUp/Localization/Setup` once in a new project. Check new text in both languages by screenshot (size, vertical centering, sharpness).
- `RTLFontChanger` subscribes to the locale change in `OnEnable`/`OnDisable`, so a switch in the scene's first frame isn't missed.
- A game with its own font keeps `Fonts/English` and `Fonts/Persian`, each with the font, its font asset, `Shadow.mat` and `NoShadow.mat` (also their Addressables addresses); the Persian font asset is labeled `Preload`. Only `_MainTex` / `_GradientScale` follow the game's atlas (`_GradientScale` = atlas padding + 1).

## 12. Sprites and app icon
- UI images in `Sprites/UI/<Feature>/` (shared ones in `Sprites/UI/Assets/` with an atlas). Import: Sprite (2D and UI), Single, mesh Tight, no mipmaps, Bilinear, Clamp, alpha is transparency, PPU 100; Android override ASTC 6×6, max 512. Atlases: no rotation, no tight packing. Sprite Packer Mode: Sprite Atlas V2 - Enabled.
- App icon: the **game-icon** package (`OneUp → Game Icon`) from the user's square art, into `Sprites/Icon` (adaptive in `Sprites/Icon/Adaptive`). Always fill the Android adaptive icon, full-bleed and opaque; never cut the art to a shape. Run it after every icon change.

## 13. Unity tools and save data
- Use the Unity MCP tools when connected (refresh, compile, console, scenes, tests). If the session's MCP failed but Unity is open, drive the server with `scripts/unity_mcp.py` / `scripts/unity_run_tests.sh`; otherwise the Unity CLI; otherwise tell the user exactly what to click and wait. Details: `reference/unity-tools.md`.
- **Never change the user's save data.** Back it up before any play-mode run or PlayMode test and restore it after (`reference/save-data-protection.md`).
- PlayMode runs may flip `ProjectSettings/EditorSettings.asset`: restore it, don't commit it.

## 14. Android, builds and protected files
- Packages never edit a manifest in `Assets`; what they need goes in their own `.androidlib`, or into Unity's generated Gradle copy.
- Release builds use R8: Minify Release on, Minify Debug off, a custom Proguard file with keep rules for Java classes called from C#, and `proguard-android-optimize.txt` in the launcher template. If R8 breaks an SDK, add a keep rule with a test; never turn optimization off.
- Monetization, analytics and ads stay TBD until a step says otherwise.
- Never edit SDK folders (Firebase, MaxSdk, GoogleMobileAds, Tapsell, GA-SDK, appmetrica, ExternalDependencyManager, Plugins/Sirenix, Plugins/Demigiant, TextMesh Pro).
- Never open, print or change secrets: keystores, `google-services.json`, `GoogleService-Info.plist`, `EncryptedPlayerPrefsKeys.asset`. Ask before changing `Packages/manifest.json` (a step plan that names the package changes counts).
- Save keys: `EncryptedPlayerPrefsKeysGenerator` (save package) creates `Assets/Settings/Resources/EncryptedPlayerPrefsKeys.asset` with random values once per project; commit it and never edit, print or regenerate it (players would lose their saves). A game already released gets that asset filled with its current keys instead.

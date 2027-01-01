# Unity Game Planning Workflow

A [Claude](https://claude.com) skill (and Claude Code plugin) for making Unity mobile games step by step with the [`noname-oneup`](https://github.com/sajadimn?tab=repositories&q=noname-oneup) packages. It turns your references into a game design document (GDD), splits that into a roadmap of small steps, sets up the project, and then builds the game one approved step at a time: a plan you approve, tests first, one branch and pull request per step, docs always current.

The skill is [`unity-game-planning-workflow/SKILL.md`](unity-game-planning-workflow/SKILL.md), with its templates, references and scripts next to it.

## Contents

- [Install](#install)
- [What it does, from idea to game](#what-it-does-from-idea-to-game)
- [Rules it follows](#rules-it-follows)
- [Files it creates](#files-it-creates)
- [Changing the skill](#changing-the-skill)
- [Publishing on Bale](#publishing-on-bale)
- [What's in this repo](#whats-in-this-repo)

## Install

### Claude Code (from GitHub, updates itself)

```
/plugin marketplace add sajadimn/unity-game-planning-workflow
/plugin install unity-game-planning-workflow@noname-oneup
```

Turn on auto-update for the `noname-oneup` marketplace in `/plugin`, or run `/plugin marketplace update noname-oneup` to get changes after they are merged.

### Claude Code (manual copy)

```bash
git clone https://github.com/sajadimn/unity-game-planning-workflow.git
mkdir -p ~/.claude/skills
cp -R unity-game-planning-workflow/unity-game-planning-workflow ~/.claude/skills/
```

### Claude app (claude.ai / desktop)

Zip the `unity-game-planning-workflow` folder (the one containing `SKILL.md`) and upload it under **Skills** in the app's settings.

## What it does, from idea to game

### 1. Setup questions
It asks for the game name and project folder, your references (videos, files, links), the Unity version to create the project with, and the platforms (default: portrait, Android and iOS). Anything you haven't decided is marked **TBD** and planned so it can be added later.

### 2. Game design document
- Written from your references into `Docs/<Game>_GDD.md`: overview, core loop, rules, levels, boosters/features, economy, screen flow, art and audio needs, tech, testing, open questions, roadmap summary.
- Every gameplay rule is numbered (**R-01, R-02…**) and is the source of truth.
- Every unclear point becomes a numbered question (**Q-01…**). Core-rule questions are asked first; your answers go back in as rules, with your name and the date in the decision log.
- Unconfirmed points are marked **[Seen] / [Inferred] / [Proposed]** and asked about before they are built.
- **Feature-to-package map:** it lists every `noname-oneup-*` repo on GitHub (new and private ones included) and maps each feature to a package. New code is written only where no package fits.

### 3. Roadmap
`Docs/ROADMAP.md`: the game split into many small steps in phases (foundation → core rules → first playable → content → features → meta → monetization and release). Each step has a goal, branch, feature doc, build list, tests, "done when", what you check by hand, its open questions and a prompt you paste, for example:

> MyGame Step 05 — Booster bar. Follow CLAUDE.md and show me the plan first.

### 4. Step 00 — project setup
- Creates the Unity project with the Unity version you chose, with Git, a `.gitignore` and the PR template.
- Brings in only the packages Step 00 itself uses. Every other package comes later, with the step that first uses it.
- Creates the Loading (build index 0), Menu and Game scenes, the Assets folder layout and the aspect-ratio canvas setup.
- Sets portrait, Android and iOS player settings and Sprite Atlas V2.
- Writes `CLAUDE.md` = `AGENTS.md`, the docs, graphify and a read-only Sonnet explorer subagent.
- Checks everything compiles (install order, SDK notes and harmless console notices are in `reference/package-setup.md`).

### 5. Every later step
1. **Plan:** the feature doc, tests, files, packages added, docs to update, assets needed and questions. It waits for your OK.
2. **Tests first:** writes the tests, confirms they fail, commits `tests (red)`.
3. **Code:** the simplest code that passes, commits `(green)`, then refactors.
4. **Docs:** marks tests 🟢 and updates the feature doc, GDD, roadmap and `PROGRESS.md`.
5. **Pull request** with a filled template and a manual checklist. You review and merge.
6. **Review:** say "Address the review on PR #N" and it fixes your comments with tests and replies.

### 6. Adding packages
A package comes in only when the step you are developing writes game code that needs it (no packages ahead of time, Step 00 included): that step downloads the latest release from GitHub, adds it to the manifest and brings in its dependencies. Packages already in the project are not updated. A package added to GitHub later is picked up automatically.

### 7. Art and audio
It never makes art or sound. When a step needs an asset it asks you to send it or approve a placeholder (`PH_<Asset>`), tracked under "Placeholders to replace" so none ships by mistake.

## Rules it follows

### Golden rules
- **Never guess.** Anything unclear is asked. Nothing marked TBD or OPEN is built. Once you've decided what you want, it picks the technical details and reports them in the PR.
- **Never creates art, models, animations, icons or sounds**, and never copies them from references.
- **Packages first.** Never brings packages, package files or keys from another game, and never names another game in docs, code, commits or PRs.
- **Docs always current**, without being asked.

### Code
- No comments in code. No namespace in game scripts.
- One class per file, `[SerializeField] private` fields, no magic numbers (tuning lives in configs).
- Standard names: `…Manager` for systems, `…Controller` for pages and popups (a `Page` subclass), `RTL…` for RTL text helpers. Standard jobs always use the same class: `LoadingManager` starts the game, `LoadingController` shows loading and loads scenes, `UserManager` holds player data and configs, `GameManager` runs the level (never `GameController`), `LevelManager` loads levels. `…Manager` runs a system; `…Controller` is only for a page, popup or screen. No game name in class names.
- Code snippets you send are used as written.
- Unneeded files are deleted (git keeps them) and you're told; no `_Legacy` folders. Assets move with their `.meta`.
- "Remove unused files" removes only what nothing references, and the empty folders left behind.

### Architecture
- **UserManager** owns all player data (one `UserData`, saved through the save package) and all configs (one ScriptableObject per feature, lazy getters). Pages and gameplay never touch saves or configs directly. Packages handle their own config, data and analytics.
- **LoadingManager** boot order: region → marketplace → user data → every config → SDK packages → language → first scene.
- Pure rules in a `<Game>.Core` assembly (no UnityEngine), thin MonoBehaviours.
- A fixed Assets folder layout (plural folder names, one folder per feature).

### Tests
- Test-driven, in order: doc → red → green → refactor → docs.
- Tests named after their IDs (`FT05_01_…`) and tagged with the rules they cover (`[Property("Rule", "R-xx")]`).
- **Required:** a test for every win and every lose condition; layout tests at 9:16, 9:19.5, 9:21 and 3:4; a test that every feature config is loaded by `LoadingManager` at boot.
- Only new and changed tests run during a step; tests are never removed to save time.
- Done = all feature tests green, 0 compile errors, docs updated, PR open. ✅ only after you merge.

### Git and pull requests
- One branch per step (`step/NN-<slug>`), in the project folder (no worktrees); asks before starting a new step while the previous PR is open.
- Fixed commit sequence: plan → tests (red) → green → refactor/docs → progress. Stages only its own changes.
- Checks the PR is still open before every push.
- Never pushes to `main`, merges, approves, force-pushes, deletes branches or changes GitHub settings.
- No game or project names in PRs or commits.

### UI
- Every page, popup and HUD is a `Page` subclass driven by `PageManager`; buttons are `UIButton`.
- Every screen shape is handled by `TransformAspectScaler` with one canvas setup (1080×1920, match 0.5); no safe-area components.

### Text
- Every player-facing text in **English and Persian** (`UI` table, `RTLTextMeshPro`); you confirm every Persian translation.
- One font per language with Shadow / NoShadow materials; per-label colors through `RTLShadowColor`.
- New text is checked in both languages by screenshot.

### Sprites and icon
- Fixed sprite import settings and atlases.
- App icon from your art with the game-icon package.

### Unity, saves and builds
- Uses Unity MCP, then the Unity CLI, then tells you what to click.
- **Never changes your save data:** backs it up before play-mode runs and restores it after.
- Release builds use R8 with optimization.
- Never opens or prints secrets (keystores, Firebase files, save keys) and never edits SDK folders.
- Save keys are created once per project and never edited, printed or regenerated; a released game keeps its current keys.

## Files it creates

```
<Project>/
  CLAUDE.md = AGENTS.md          instructions for Claude Code and Codex
  pull_request_template.md
  LocalPackages/                 one noname-oneup tarball per package
  .claude/agents/<game>-explorer.md
  Docs/
    <Game>_GDD.md                rules R-xx, questions Q-xx, decision log
    ROADMAP.md                   steps with prompts
    PROGRESS.md                  status, placeholders to replace, open questions
    TESTING_STRATEGY.md
    Features/README.md, _TEMPLATE.md, FT-xx_<feature>.md
```

## Changing the skill

Every change goes through a pull request and **bumps `version` in `.claude-plugin/plugin.json`**: Claude Code only updates an installed plugin when its version goes up.

## Publishing on Bale

A second skill in the same plugin, [`publish-on-bale/SKILL.md`](publish-on-bale/SKILL.md). Ask "publish this game on Bale" and it goes step by step: package and web build, hosting, bot settings, channel and group, payment server, and the move from the test bot to the release bot. It fills one sheet with every name, text, price and link for you to approve, then sets them in Bale through your Chrome.

It creates the bot too. You copy its tokens into the server's setup yourself; the skill never types or repeats them.

## What's in this repo

```
unity-game-planning-workflow/
  SKILL.md                       the workflow and every rule
  templates/                     CLAUDE.md, GDD, ROADMAP, PROGRESS, TESTING_STRATEGY,
                                 feature doc, features index, PR template, explorer agent
  reference/
    package-setup.md             install order, SDK notes, harmless notices
    save-data-protection.md      back up and restore save data around play-mode runs
    unity-tools.md               Unity MCP, Unity CLI, screenshots
  scripts/
    unity_mcp.py                 call the Unity MCP server directly
    unity_run_tests.sh           run Unity tests through it and wait for the result
publish-on-bale/
  SKILL.md                       the steps, who does what, common mistakes
  reference/bale-web.md          BotFather, channel and group screens
  templates/BALE_SHEET.md        names, texts, prices and status of one game
.claude-plugin/                  plugin and marketplace manifests
```

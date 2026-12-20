# <Game> — instructions for AI agents (Claude Code / Codex)

`CLAUDE.md` (Claude Code) and `AGENTS.md` (Codex) hold the **same text**. Change both in the same commit.

## What this project is

- **<Game>**: <one-line pitch>, for <Android / iOS>, <portrait>, built in **Unity <version>** with <URP>.
- Built with the `noname-oneup` packages (`LocalPackages/`, latest GitHub releases).
- Git: <GitHub repo `owner/repo` | local only for now>. Every step is done on its own branch and delivered as a pull request that <user> reviews and merges.

## Documents (read before working)

| File | Purpose |
|---|---|
| `Docs/<Game>_GDD.md` | The spec. Rules R-xx and the decision log are the source of truth for gameplay. |
| `Docs/ROADMAP.md` | Ordered steps: goal, branch, feature doc, tests, done when, prompt. |
| `Docs/PROGRESS.md` | Status, notes, placeholders to replace, open questions. **Read it first every session.** |
| `Docs/TESTING_STRATEGY.md` | How this game is tested. Follow it for every test. |
| `Docs/Features/` | One living doc per feature (FT-xx) from `_TEMPLATE.md`. Index: `Docs/Features/README.md`. |

## How to work

1. **One step per session**, only the step <user> names.
2. **Plan first:** feature doc, tests (IDs and method names), files, packages added or updated (old → new version), docs to update, assets needed, open questions. Wait for the OK; then do the routine work (branch, tests, commits, push, PR) without asking again.
3. **TDD:** doc (FT sections 3–4) → red (tests fail, 🔴, commit `Step NN: tests (red)`) → green (simplest code; never change a test without agreement) → refactor → doc again (🟢, sections 4–7, status, PROGRESS, ROADMAP status). A bug fix starts with a failing test.
4. **Tests** are named after their IDs (`FT05_01_…`) and tagged `[Property("Rule", "R-xx")]`. Every win and lose condition has a test; layouts are tested at 9:16, 9:19.5, 9:21 and 3:4. Run only new and edited tests unless asked.
5. **Ready for review** = all feature-doc tests 🟢, 0 compile errors, docs updated, PR open with the manual checklist. ✅ only after <user> merges.
6. **Never guess, never invent design.** Ask. Don't build TBD or OPEN items; [Inferred] / [Proposed] points are questions in the plan. Answers go into the GDD (rule + decision log with date), ROADMAP and PROGRESS.
7. **Never create art, models, animations, icons or sounds.** Ask for them or for an approved placeholder `PH_<Asset>`, listed in the FT doc section 6 and in PROGRESS "Placeholders to replace". Code reads assets through config references.
8. **End every step:** push, open the PR, give <user> the link, what to check in Unity, and the questions.

## Keeping documents up to date

Every request (feature, fix, rule edit, UI, tuning) updates the GDD, ROADMAP, feature docs, `Docs/Features/README.md` and PROGRESS where affected, before code, on the step branch. Name them in the plan, list them in the PR. Record each decision as "(<user>, YYYY-MM-DD)".

## Git and pull requests

- Start: clean `git status`, no open step PR (else ask), `git checkout main && git pull --ff-only`, `git checkout -b step/NN-<slug>` in this folder (no worktrees).
- Commits: `Step NN: plan and test plan` → `tests (red)` → `<summary> (green)` → `refactor` / `docs` → `progress`. Stage only your own changes (`git add <paths>`). Commit `.meta` with assets.
- Check the PR is still open before every push. PR body from `pull_request_template.md`, fully filled. No game or project names in PRs or commits.
- Never push to `main`, merge, approve, force-push, delete branches or change GitHub settings.

## Architecture

- **Packages first.** Map features to `noname-oneup-*` packages (GDD tech section); bring a package in at its latest release when a step needs it. Ask before changing package code: changes go through a PR in the package repo. Package tests live in `Assets/Tests/Packages/<Name>Package/`.
- **UserManager** owns all player data (through `SaveManager`) and all configs (ScriptableObjects in `Resources`, lazy `Get<Feature>Configs()`). Pages and gameplay never touch saves or `Resources.Load` directly. Packages load their own config and save their own data.
- **LoadingManager** boots the game: Region → Marketplace → `UserManager.CreateUserData` → every config getter → SDK packages → language → first scene.
- **Pure core:** rules in `<Game>.Core` (pure C#, no UnityEngine). MonoBehaviours only wire and animate.
- **UI:** `Page` subclasses with `PageManager`; buttons are `UIButton`; layouts with `TransformAspectScaler`.
- **Text:** English and Persian for every player-facing text (`UI` table, `RTLTextMeshPro`). <user> confirms every Persian translation.
- **Folders:** <fill from the skill's Assets folder structure: feature folders, Core asmdef, test asmdefs, levels and fixtures paths>.

## Style

No comments in code. No namespace in game scripts. One class per file, `[SerializeField] private` fields, no magic numbers (tuning in configs). Unneeded files are deleted (git keeps them) and <user> is told; no `_Legacy` folders.

## Protected

Never open, print or change keystores, `google-services.json`, `GoogleService-Info.plist` or `EncryptedPlayerPrefsKeys.asset`. Never edit SDK folders. Never change <user>'s save data: back it up before play-mode runs and restore it after.

## Exploring

graphify (`graphify-out/`, git-ignored): `graphify query "<question>"`; `graphify update .` after big code changes. The read-only Sonnet explorer `.claude/agents/<game>-explorer.md` finds files; the main session plans and codes. Codex has no subagents: use graphify directly.

## Unity tools

Unity MCP when connected (refresh, compile, console, scenes, tests); otherwise the Unity CLI; otherwise tell <user> exactly what to click and wait.

# <Game> — Roadmap

Small steps, done **in order, one per session**. Rule IDs (R-xx) point to `Docs/<Game>_GDD.md`; how to test: `Docs/TESTING_STRATEGY.md`; exact tests per step: each feature doc.

Status: ⬜ Not started · 🟨 In progress · 🟦 In review · ✅ Done · ⛔ Blocked (why)

## How a step runs

1. The previous PR is merged and the working copy is clean.
2. New session (or `/clear`) in the project folder; paste the step's prompt.
3. Approve or correct the plan.
4. The agent: test plan → failing tests (red commit) → code (green commit) → refactor → docs. It stops only for design questions.
5. It pushes and opens a PR, and gives you the link.
6. Review on GitHub and in Unity (Test Runner, manual checklist), then merge, or comment and say `Address the review on PR #N. Follow CLAUDE.md.`

If a step is too big at planning, ask to split it.

---

## Phase 0 — Foundation

### Step 00 — Project setup ⬜
- **Goal:** an empty Unity project that compiles with the packages the GDD needs, under Git, with the docs in `Docs/`.
- **Branch:** `step/00-project-setup` · **Feature doc:** FT-00 Project setup
- **Build:**
  - Create the project with Unity <version> (the version the user chose); Git with a Unity `.gitignore` and `pull_request_template.md`.
  - Fetch the `noname-oneup-*` list from GitHub; download the latest release of each package in the GDD's feature-to-package map, plus their package dependencies, into `LocalPackages/`; list them in `Packages/manifest.json`. Follow the skill's `reference/package-setup.md`.
  - Loading (build index 0), Menu and Game scenes; the Assets folder skeleton; the aspect-ratio canvas setup.
  - Portrait, Android and iOS player settings; Sprite Atlas V2 enabled; `OneUp/Localization/Setup`.
  - graphify, the read-only Sonnet explorer in `.claude/agents/`, `CLAUDE.md` = `AGENTS.md`, docs skeleton.
- **Tests:** FT00-01 every package resolves and its assembly loads · FT00-02 portrait only · FT00-03 the EditMode test assembly runs · FT00-04 empty Android and iOS development builds.
- **Done when:** tests green, 0 compile errors, docs in `Docs/`, PR open.
- **Prompt:** "<Game> Step 00 — Project setup. Follow CLAUDE.md and show me the plan first."

### Step 01 — UserManager and LoadingManager ⬜
- **Goal:** the game boots: Loading → `LoadingManager` → configs preloaded → `UserManager` creates or loads player data → Menu.
- **Branch:** `step/01-infrastructure` · **Feature doc:** FT-01 Infrastructure
- **Tests:** first-run defaults from `UserConfigs` · save → reload round trip · every config getter returns the asset · boot steps in order · PlayMode: Loading reaches Menu.
- **Prompt:** "<Game> Step 01 — UserManager and LoadingManager. Follow CLAUDE.md and show me the plan first."

### Step 02 — Test infrastructure ⬜
- **Goal:** Core and test asmdefs, test hooks interface, helpers, rule-traceability test.

## Phase 1 — Core rules (pure C#, EditMode TDD)

### Step NN — <name> ⬜
- **Goal:**
- **Branch:** `step/NN-<slug>` · **Feature doc:** FT-xx <name>
- **Build:**
- **Tests:** (IDs, rules)
- **Open questions:** (Q-xx this step needs answered first)
- **Done when:** all FT-xx tests 🟢, 0 compile errors, docs updated, PR open.
- **You check:**
- **Prompt:** "<Game> Step NN — <name>. Follow CLAUDE.md and show me the plan first."

## Phase 2 — Presentation and first playable
Board view → animation → input and HUD (first PlayMode tests) → level flow (pages) → first device build.

## Phase 3 — Content and onboarding
Level tools → levels and tutorial.

## Phase 4 — Boosters and features

## Phase 5 — Meta
Coins, victory and fail pages, home screen, settings.

## Phase 6 — Monetization, analytics and release
TBD until the GDD decides them.

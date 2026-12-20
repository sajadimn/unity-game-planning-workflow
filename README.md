# Unity Game Planning Workflow (Claude skill)

A [Claude](https://claude.com) skill for planning and building a Unity mobile game step by step. It turns your reference material into a game design document (GDD), breaks that into a roadmap of small steps, sets up the project with the `noname-oneup` Unity packages, and then builds the game one step at a time: a plan you approve first, tests for every feature, one branch and pull request per step.

The skill itself is [`unity-game-planning-workflow/SKILL.md`](unity-game-planning-workflow/SKILL.md).

## What it covers

- **Golden rules:** never guess (unclear points become questions), never create art or sounds (you send yours or approve a placeholder), reuse the packages first, keep the docs current.
- **GDD:** built from your references, every feature mapped to a package, open questions numbered Q-01, Q-02…
- **Roadmap:** many small steps in phases, each with a goal, branch, tests and a ready-to-paste prompt. Step 00 is project setup.
- **Development workflow:** plan first, automated tests (including required win/loss and aspect-ratio tests), one branch per step, a PR you merge yourself, one doc per feature.
- **Core code pattern:** `UserManager` for all player data and configs, `LoadingManager` for the boot sequence, with a code skeleton.
- **Assets folder structure:** where scenes, feature scripts, configs, prefabs, sprites and tests go, and the rules for adding a new feature.
- **Aspect ratios:** supporting every screen shape with `TransformAspectScaler` from the utility package, the canvas setup, and where to put the scaler.

## Install

### Claude Code (from GitHub, stays up to date)

```
/plugin marketplace add sajadimn/unity-game-planning-workflow
/plugin install unity-game-planning-workflow@noname-oneup
```

Run `/plugin marketplace update noname-oneup` (or turn on auto-update for the marketplace in `/plugin`) to get new versions after a change is merged.

### Claude Code (manual copy)

Copy the skill folder into your personal skills folder (available in every project):

```bash
git clone https://github.com/sajadimn/unity-game-planning-workflow.git
mkdir -p ~/.claude/skills
cp -R unity-game-planning-workflow/unity-game-planning-workflow ~/.claude/skills/
```

Or, for one project only, copy it into that project's `.claude/skills/` folder. Restart Claude Code; the skill then shows up in its skill list and loads by itself when you ask to plan or build a Unity game.

### Claude app (claude.ai / desktop)

Zip the `unity-game-planning-workflow` folder (the one containing `SKILL.md`) and upload it in the **Skills** section of the app's settings.

## How to use

1. **Start a new game.** Tell Claude something like:
   > Use the unity-game-planning-workflow skill. I want to make a new Unity mobile game.

2. **Answer the setup questions.** Claude asks for:
   - the game name and the project folder path,
   - your reference material (gameplay videos, files, links),
   - the Unity version and platforms (default: portrait, Android and iOS),
   - anything not decided yet, which is marked **TBD** and planned so it can be added later.

3. **Review the GDD.** Claude writes `<Game>_GDD.md` from your references, maps each feature to a package, and lists every unclear point as a numbered question. Answer the core-rule questions first; Claude writes your answers back into the GDD as numbered rules.

4. **Review the roadmap.** Claude writes `ROADMAP.md`: the game split into small steps grouped in phases. Each step has a goal, a branch name, its tests, related open questions and a prompt you can paste.

5. **Run Step 00 (project setup).** Paste its prompt. Claude creates the Unity project, moves the GDD and roadmap into `Docs/`, looks up every `noname-oneup` package on GitHub and downloads the latest release of the ones the game needs into `LocalPackages/`, creates the Loading, Menu and Game scenes, the Assets folder skeleton and the aspect-ratio canvas setup, sets up the docs, `CLAUDE.md` / `AGENTS.md` and explorer subagents, and checks everything compiles.

6. **Build the game one step at a time.** For each step, paste its prompt, for example:
   > MyGame Step 05 — Booster bar. Follow CLAUDE.md and show me the plan first.

   For every step Claude will:
   - show you a plan and wait for your OK,
   - write the tests, then the code, on its own branch `step/NN-<slug>`,
   - write or update the feature doc and update the GDD, roadmap and `Docs/PROGRESS.md`,
   - open a pull request to `main` with a manual checklist.

   You review and merge the PR yourself, then send the next step's prompt.

7. **Art and audio.** Whenever a step needs an asset, Claude asks you to send it or to approve a placeholder (`PH_<Asset>`). Placeholders are tracked in `Docs/PROGRESS.md` under "Placeholders to replace" so none ships by mistake.

## Packages

The skill uses the public `noname-oneup-*` Unity packages (`https://github.com/sajadimn/noname-oneup-<name>`), each installed from the `.tgz` attached to its GitHub release. The skill fetches the current list from GitHub each time (new packages included) and brings in the latest release of a package whenever a step needs it; see section 2 of the skill.

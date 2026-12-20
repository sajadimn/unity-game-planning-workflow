# <Game> — Game Design Document

| Version | Date |
|---|---|
| 0.1 | <date> |

## 0. Instructions for AI agents

1. **Rules are law.** Every gameplay rule has an ID (`R-xx`, Appendix B). Implement each exactly as written; tag tests with the rules they cover.
2. **Don't invent design.** **TBD** = undecided, don't build it. **OPEN** = unanswered question, don't resolve it. **[Seen]** = seen in the references, **[Inferred]** / **[Proposed]** = unconfirmed: ask before building.
3. *default* values are technical choices so work can start, not design rules.
4. Ask when a rule is unclear or two rules conflict. Work one roadmap step at a time.

## 1. Overview
Pitch, genre, platforms, orientation, target stores, references.

## 2. Core loop

## 3. Rules summary
Plain-language rules; the numbered rules are in Appendix B.

## 4. Level structure and content

## 5. Boosters and features

## 6. Economy
Currencies, rewards, prices (*default* where not decided).

## 7. Screen flow and HUD
Loading → Menu → Game; every page and popup.

## 8. Art and audio direction
What is needed; every asset is sent by the user or replaced by an approved placeholder `PH_<Asset>`.

## 9. Tech
### 9.1 Architecture
Core (pure C#, `<Game>.Core`) / game layer / tests.
### 9.2 Unity version and compatibility
### 9.3 Feature-to-package map
| Feature | noname-oneup package | Notes |
|---|---|---|
### 9.4 Data and configs
`UserData` sections, `<Feature>Configs`, level format.

## 10. Testing
Win/loss conditions, aspect ratios, solver/content checks.

## 11. Monetization and analytics
TBD until decided.

## 12. Roadmap summary
Phases and steps; full detail in `ROADMAP.md`.

## 13. Open questions
### 13.1 Questions (Q-xx)
| ID | Question | Needed by step | Answer (who, date) |
|---|---|---|---|

## Appendix A. Glossary (use these names in code)
| Term | Meaning |
|---|---|

## Appendix B. Rules (source of truth)
- **R-01** …

## Appendix C. Decision log
| Date | Who | Decision |
|---|---|---|

# <Game> — Testing Strategy

How <Game> is tested. Every roadmap step follows this; the concrete tests per feature live in its feature doc (section 3).

## 1. Principles
1. **The rules are the product.** Most effort goes into the pure C# Core, where tests are fast and exact.
2. **Test first (TDD).** Red → green → refactor (see `CLAUDE.md`).
3. **Deterministic always.** No real time, no unseeded `Random`, no `Thread.Sleep`.
4. **Every rule is traceable.** Each R-xx has ≥ 1 test tagged `[Property("Rule", "R-xx")]`; a test checks this automatically (section 5).
5. **A bug is a missing test.** Every fix starts with a failing test.
6. **Thin views.** Testable logic in pure helpers; MonoBehaviours only wire and animate.

## 2. Test layers
| Layer | Runs in | Assembly | Covers |
|---|---|---|---|
| Unit | EditMode | `<Game>.Tests.EditMode` | one rule per test |
| Integration | EditMode | same | several rules or systems working together, event order |
| Content | EditMode `[Slow]` | same | every shipped level loads, validates and is winnable |
| PlayMode | PlayMode | `<Game>.Tests.PlayMode` | scene loads, input works, a level can be won and lost, result screens |
| Manual / device | Editor & phones | — | look and feel, touch, performance |

## 3. Test infrastructure
### 3.1 Assemblies
Core (no refs) · EditMode tests (Core, NUnit, Newtonsoft) · PlayMode tests (Core, NUnit, TestRunner).

### 3.2 Conventions
One test class per feature · method name starts with the test ID · `[Property("Rule", …)]` tags · one behavior per test · `[Category("Slow")]` for slow tests.

## 4. What to test, by area
### 4.1 Unit tests — table: area, rules, must-include edge cases
### 4.2 Integration tests
### 4.3 Content tests — every level: loads, validates, winnable
### 4.4 PlayMode tests — boot like the game (Loading → Menu → Game), never write the real save
### 4.5 Manual and device checks — in each FT doc section 6

## 5. Rule traceability
An EditMode test reads the GDD, collects every `R-\d+[a-z]?`, collects all `[Property("Rule", …)]` values by reflection from the test assemblies, and fails listing uncovered rules.

## 6. When tests run
During a step: the new and edited tests · end of Game-layer steps and before builds: EditMode + PlayMode · before release: everything + device checklist.

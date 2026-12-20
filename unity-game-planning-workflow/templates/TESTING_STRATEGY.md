# <Game> — Testing Strategy

How <Game> is tested. Every roadmap step follows this; the concrete tests per feature live in its feature doc (section 3).

## 1. Principles
1. **The rules are the product.** Most effort goes into the pure C# Core, where tests are fast and exact.
2. **Test first (TDD).** Red → green → refactor (see `CLAUDE.md`). Done only when the whole suite is green.
3. **Deterministic always.** No real time, no unseeded `Random`, fixed `dt`, no `Thread.Sleep`, no frame-rate dependence.
4. **Every rule is traceable.** Each R-xx has ≥ 1 test tagged `[Property("Rule", "R-xx")]`; a test checks this automatically (section 6).
5. **A bug is a missing test.** Every fix starts with a failing test.
6. **Thin views.** Testable logic in `Core/Presentation`; MonoBehaviours only wire and animate.

## 2. Test pyramid
| Layer | Runs in | Assembly | Speed | Covers |
|---|---|---|---|---|
| Unit | EditMode | `<Game>.Tests.EditMode` | < 10 ms | one rule per test |
| Simulation / integration | EditMode | same | < 1 s | model + simulator on fixture levels, scripted solutions, event order |
| Property / invariant | EditMode `[Slow]` | same | ≤ 10 s total | thousands of seeded random playouts, invariants after every event |
| Content | EditMode `[Slow]` | same | per level | every shipped level loads, validates, is winnable (solver bot) |
| PlayMode smoke | PlayMode | `<Game>.Tests.PlayMode` | seconds | scene loads, input reaches model, a level can be won, result screens |
| Manual / device | Editor & phones | — | minutes | look & feel, safe area, touch, performance |

Target mix: ~70 % unit, ~20 % simulation/property/content, ~10 % PlayMode.

## 3. Test infrastructure
### 3.1 Assemblies
Core (no refs) · EditMode tests (Core, NUnit, Newtonsoft) · PlayMode tests (Core, NUnit, TestRunner). PlayMode reaches the Game layer only through `I<Game>TestHooks` (defined in Core, implemented by the game controller), found with `FindObjectsByType<MonoBehaviour>` + `is I<Game>TestHooks`.

### 3.2 Helpers (`Tests/EditMode/Support/`)
| Helper | Purpose |
|---|---|
| `LevelBuilder` | build levels in code with a compact text notation |
| `BoardNotation` | print/parse board state as text for readable asserts |
| `EventRecorder` | record model events in order as strings |
| `SimDriver` | run the simulator with fixed dt until idle / condition / cap |
| `InvariantChecker` | assert all invariants, hooked to `EventRecorder` |
| `FixtureLevels` | load fixtures from `Assets/Tests/Fixtures/Levels` and shipped levels |
| `FakeSaveStore` | in-memory save store |
| `SeededRandom` | `System.Random(seed)`; failures print the seed |

### 3.3 Conventions
One test class per feature · method name starts with the test ID · `[Property("Rule", …)]` tags · arrange with builders, assert with notation/recorder · one behavior per test · `[Category("Slow")]` for property and content tests; full suite before every green commit.

## 4. What to test, by area
### 4.1 Unit tests — table: area, rules, must-include edge cases
### 4.2 Simulation, invariants (I1…), property tests, determinism, frame-rate independence (`Step(0.5)` == 30 × `Step(1/60)`), event order, zero GC allocation in steady state
### 4.3 Content tests — every level: loads, validates, winnable; stats reported only (never used to judge difficulty)
### 4.4 PlayMode smoke tests — boot like the game (Loading → Menu → Game), never write the real save
### 4.5 Manual and device checks — in each FT doc section 6; 60 fps on a low-end Android, safe area, RTL text

## 5. Coverage targets
Rules 100 % tagged · GDD tests 100 % 🟢 · Core lines ≥ 90 % · Core/Presentation ≥ 80 % · Game layer not measured · levels 100 % valid and winnable.

## 6. Rule traceability
An EditMode test reads the GDD, collects every `R-\d+[a-z]?`, collects all `[Property("Rule", …)]` values by reflection from the test assemblies, and fails listing uncovered rules.

## 7. When tests run
During a step: feature tests · before every green commit: full EditMode incl. Slow · end of Game-layer steps and before builds: EditMode + PlayMode · before release: everything + device checklist.

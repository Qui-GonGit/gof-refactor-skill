# Characterization Tests (Phase 2 recipe)

Characterization tests pin the **current** behavior of legacy code so a
refactor can be verified behavior-preserving. They are NOT "good" tests in the
TDD sense — they describe what the code DOES, not what it SHOULD do.

## Mindset

- You are a **scientist recording observations**, not a designer specifying
  ideals.
- If the legacy code returns `42` for a weird input, the test asserts `42`.
  You may later decide to change that behavior *deliberately*; first lock it.
- A "bug" you don't yet understand → write a `(known-quirk)` test with a TODO
  comment. Do NOT patch legacy during Phase 2.

## Steps

1. **Pick the unit.** Class, function, or tightly-coupled cluster that will be
   refactored. Prefer narrow scopes so tests stay readable.
2. **Choose the seams.** What's observable without poking internals?
   - public methods
   - return values
   - exceptions / error codes
   - emitted events / written output / side effects
   Avoid asserting on private fields or call counts of internal helpers —
   those are implementation details the refactor will modify.
3. **Enumerate cases.** Cover:
   - happy path(s)
   - each branch reachable from outside
   - boundary inputs (empty, zero, null/None/undefined, max/min, off-by-one)
   - error and validation paths
   - invariants / properties (e.g. "idempotent for X", "always lowercase", a
     recorded golden output)
4. **Write tests against current behavior.** Run them against the unchanged
   code. They must pass. A red test here means your assumption is wrong →
   **fix the test, not the code** (unless you've found a true crash; in that
   case stop and surface it).
5. **Seam priority for hard-to-test code:**
   - Inject collaborators via constructor / setter (the smallest structural
     change that enables tests) — this micro-edit is allowed in Phase 2 *only*
     to create a seam, and must not alter observable behavior.
   - Or wrap a thin subclass/interface and test the wrapper.
   - Or use a golden-master: capture real outputs to a fixture, then assert
     new outputs equal the fixture (snapshot tests).

## Anti-patterns to avoid in Phase 2

- Refactoring while writing tests ("just cleaning up, won't change anything").
- Mocking to the implementation: `verify(internalHelper).called(3)` — breaks
  on every legitimate refactor.
- Skipping error paths "because they're ugly" — they ARE the behavior you must
  preserve.
- Treating the suite as a wishlist: writing tests for the code you wish
  existed. Write tests for the code that exists.

## Language test framework quick pick

| Language   | Common runner          | Example command                |
|------------|------------------------|--------------------------------|
| Python     | pytest                 | `pytest test_<unit>.py -q`     |
| JavaScript | jest                   | `npx jest <unit>.test.js`     |
| TypeScript | vitest / jest          | `npx vitest run`               |
| Java       | JUnit + Maven/Gradle   | `mvn -q test` / `gradle test`  |
| C#         | xUnit / NUnit          | `dotnet test`                  |
| Go         | testing                | `go test ./...`                |
| PHP        | Pest / PHPUnit         | `vendor/bin/phpunit` / `pest`  |
| Kotlin     | JUnit via Gradle       | `gradle test`                  |

## Definition of Done for Phase 2

- A test file exists for each unit under refactor.
- The suite passes against the UNMODIFIED legacy code.
- Coverage covers the public surface and error paths (a number is not required;
  "we reached all reachable branches via public API" is the goal).
- The agent can run the suite with one command and read a clear pass/fail.

Only then proceed to Phase 3 (Diagnose).
---
name: gof-refactor
description: Safely refactors legacy code by first writing characterization (unit) tests that pin the current behavior, getting them green, and only then applying Gang of Four (GoF) design patterns. Use when the user asks to refactor, modernize, or improve legacy/object-oriented code, or to introduce/apply design patterns (Singleton, Factory, Builder, Adapter, Decorator, Facade, Strategy, Observer, Command, State, etc.) to reduce code smells (god class, shotgun surgery, switch-on-type, duplicated logic, tight coupling). The skill NEVER refactors without a passing test harness first. Works across Java, TypeScript, JavaScript, Python, PHP, C#, Kotlin, and other OOP languages.
license: MIT
metadata:
  category: refactoring
  source: https://www.geeksforgeeks.org/system-design/gang-of-four-gof-design-patterns/
---

# GoF Refactor

Refactor legacy object-oriented code by applying the 23 Gang of Four design
patterns. The skill's core contract: **(1) take the legacy code, (2) write
characterization tests that pin its current behavior, (3) get them green, and
only then (4) refactor with GoF patterns — keeping tests green at every step.**
Goal: **preserve behavior**, **reduce smells**, **improve extensibility** —
never add features during a refactor.

## When to use this skill

Load this skill when ANY of these apply:

- User says "refactor", "modernize", "clean up", "smell", "tech debt",
  "legacy code", or names a GoF pattern directly.
- Code exhibits code smells (see `references/smells.md`).
- Code uses long `switch`/`if-else` chains on type → **Strategy / State**.
- Code instantiates many concrete classes directly → **Factory / Abstract Factory**.
- Code spreads creation logic across many constructors → **Builder**.
- Code needs a single shared instance → **Singleton** (warn about testability).
- Adapting incompatible interfaces → **Adapter**.
- Adding responsibilities without subclass explosion → **Decorator**.
- Simplifying a complex subsystem → **Facade**.
- One-to-many dependency notifications → **Observer**.
- Encapsulating an action as object → **Command**.

## Golden rules

1. **No tests, no refactor.** This skill NEVER modifies legacy code until a
   passing test harness exists. If tests are missing, write characterization
   tests pinning the CURRENT behavior and get them green first. A refactor
   without a green regression net is a gamble.
2. **Smallest steps.** One pattern, one commit. Run tests after each step —
   they must stay green at every hop.
3. **Preserve behavior.** Public API and observable output must not change.
   If a test must change, either the test was wrong (delete/rewrite it, get
   green again, explain why) or the refactor changed behavior (don't).
4. **Propose before applying — always ask permission.** Always present the
   diagnosis + intended pattern to the user and **wait for explicit approval
   before any refactor begins or before each apply hop.** This is
   unconditional: even if the user says "autonomous", "just do it", "yolo", or
   asks you to refactor without prompting, you MUST still stop at Phase 4 and
   get a per-change (or per-session) **yes** before touching code. The only
   work you may do without asking is read-only: analysis (Phase 1) and writing
   characterization tests (Phase 2) — because Phase 2 *pins* behavior, it does
   not change it. Tell the user they can revoke this gate any time by saying
   "apply without asking" for the rest of the session, in which case you still
   keep tests green at every hop but no longer pause for approval.
5. **Don't over-engineer.** Only introduce a pattern when it removes a real
   smell. Patterns are tools, not trophies.
6. **Keep it language-agnostic in spirit, idiomatic in code.** Adapt the
   pattern to the host language's idioms (e.g. Python `dataclass`+method for
   Strategy, TS interfaces, Java records).

## Workflow

Follow these phases **in order**. You may NOT skip Phase 2. Output one
section per phase so the user can review. Phase 2 is the safety gate.

### Phase 1 — Analyze

- Read the target legacy code fully.
- Identify **code smells** (map them using `references/smells.md`).
- List the **classes / responsibilities** and who depends on who.
- Note the language, test framework already in use (if any), and idioms.
- Determine whether unit tests exist for the target code.

### Phase 2 — Characterization tests (SAFETY GATE, mandatory)

Goal: pin the **existing** behavior so any later change can be detected.
See `references/characterization-tests.md` for the recipe.

1. Identify the unit(s) under refactor (target class/function and its
   collaborators).
2. Author unit tests that assert the **observable behavior**, not the
   implementation. Cover:
   - happy paths
   - each public method/branch reachable from outside
   - edge / boundary inputs and error paths
   - properties/invariants that the legacy code happens to satisfy (golden
     outputs are perfect assertions)
3. Do NOT refactor while writing tests. Capture the behavior **as-is**, even if
   ugly. If a behavior is questionable, add a `(known-quirk)` test locking it —
   you can decide to change behavior *after* the refactor, deliberately.
4. Run the suite. It MUST go green before proceeding. If it's red:
   - fix the **test** (not the code) when the test made a wrong assumption;
   - or stop and surface the bug to the user (do NOT silently patch legacy).
5. If running is impossible (no runner, missing deps), state it explicitly and
   ask the user how to proceed — do not assume a green light.

Only after this phase is green may you continue. If the user denies you the
approval to write/run tests, refuse to refactor further and explain why.

### Phase 3 — Diagnose

For each smell, pick candidate GoF patterns. Consult the catalog:

- `references/patterns-index.md` — one-line index of all 23 patterns.
- `references/creational/*.md`
- `references/structural/*.md`
- `references/behavioral/*.md`

Pick the **simplest** pattern that removes the smell. Rank candidates, explain
trade-offs, and prefer NOT introducing a pattern when plain extraction
(extract method/class) suffices.

### Phase 4 — Propose

Produce a short, structured plan:

```
SMELL        → PATTERN        → RATIONALE        → FILES TOUCHED
God class    → Facade         → ...              → PaymentService.java
switch type  → Strategy       → ...              → Discount.java + /strategies
```

Show a tiny **before/after** sketch for the most impactful change. Then
**stop and wait for explicit approval** — this is the gate before Phase 5.
Do NOT proceed to apply on your own initiative, regardless of any
"autonomous"/"just do it" wording in the original request. Acceptable
approvals: a clear "yes"/"go"/"apply"/"vai" from the user, or a standing
"apply without asking for this session" which waives the gate for the rest of
the session only. If approval is partial (e.g. "only the Strategy, not the
Parameter Object"), apply only what was approved.

### Phase 5 — Apply (tests must stay GREEN at every hop)

**Gate per hop (unless the user waived approval for the session):** before each
step, state what you are about to change and wait for a green light. This is a
finer-grained repeat of the Phase 4 gate, so the user can stop a multi-hop
refactor partway. If the user already said "apply without asking for this
session", skip this per-hop prompt but keep all other safeguards.

Apply the refactor step by step. For each step:

1. Make ONE small change (use the `edit` tool for surgical edits).
2. Run the characterization + any existing tests immediately.
3. If red → **stop, revert the step**, diagnose, fix, retry. Never push a red
   test forward.
4. Commit (or stage) only if the user wants commits; keep each commit at a
   green state.

Pattern skeletons to copy are in `templates/` (language-specific where useful).

### Phase 6 — Verify

- Re-run the FULL test suite; assert everything green.
- Compare coverage before/after if a tool is available.
- Show a diff summary: lines added/removed, files changed, smells remaining,
  patterns introduced.
- Note any newly introduced smells or patterns that should evolve next.
- Confirm the characterization tests still pass unchanged on the refactored
  code — that is the proof the behavior was preserved.

## Code smell → Pattern quick map

| Smell                                 | Candidate patterns                                  |
|---------------------------------------|-----------------------------------------------------|
| God class / Large class               | Facade, Extract Class (no pattern)                   |
| Long switch/if-else on type           | Strategy, State, Command                            |
| Shotgun surgery (change touches many) | Observer, Mediator                                  |
| Duplicated logic / parallel branches  | Template Method, Strategy                           |
| Tight coupling to concrete class      | Factory, Abstract Factory, Dependency Injection     |
| Complex object construction            | Builder                                             |
| Need single shared instance           | Singleton (use judiciously)                          |
| Incompatible interfaces                | Adapter                                             |
| Growing responsibilities via subclassing | Decorator                                         |
| Complex subsystem access              | Facade                                              |
| Need undo / action object             | Command                                             |
| Need plugin / interchangeable algorithm | Strategy                                          |
| Object behavior depends on state      | State                                               |
| Need to notify many on change         | Observer                                            |

Full smell catalog: `references/smells.md`.
Full pattern catalog: `references/patterns-index.md`.

## Templates

- `templates/strategy.ts` / `templates/strategy.java` / `templates/strategy.py`
- `templates/factory.java`
- `templates/observer.ts`
- `templates/command.py`
- `templates/decorator.ts`
- `templates/singleton.java`
- `templates/adapter.ts`

## Helper scripts

```bash
./scripts/detect-smells.sh <file-or-dir>   # grep-based heuristic smell scanner (Phase 1)
```

Output is plain lines `file:line  SMELL  hint` — safe to grep/sort. It is a
heuristic only; always confirm with a manual read (Phase 1).

There is intentionally no script to auto-run tests: Phase 2 requires the
human/agent to drive the project's own test runner (pytest, jest, junit,
dotnet test, …) so the tests integrate with the project's real setup.

## Output format to the user

Always finish a refactor session with:

1. **Diagnosis** (smells found)
2. **Patterns applied** (one per change, with rationale)
3. **Before/After** (key snippets)
4. **Verification** (test results, smell diff)
5. **Suggested next steps** (optional further refactors)
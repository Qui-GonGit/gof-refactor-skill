# gof-refactor skill

A [pi](https://github.com/badlogic/pi-coding-agent) / [Agent Skills](https://agentskills.io)
skill that **refactors legacy object-oriented code using Gang of Four design
patterns — but only after pinning the current behaviour with characterization
tests**.

## What it does

The skill enforces a safety-first contract:

1. **Analyze** — read the legacy code, list smells (with a heuristic scanner).
2. **Characterization tests** *(safety gate, mandatory)* — write unit tests
   that capture the **current** behaviour and get them green. No refactor until
   the net is green.
3. **Diagnose** — map smells to the simplest applicable GoF pattern.
4. **Propose** — show a tiny before/after plan and ask before applying.
5. **Apply** — small surgical edits; tests must remain green at every step.
6. **Verify** — full suite green, smell diff, behaviour preserved.

## Why tests first

A refactor without a green regression net is a gamble. Pinning the current
behaviour first lets the agent confidently reshape the code while proving the
observable output didn't change.

## Install

### Global (all projects)
```bash
git clone <this-repo> ~/.pi/agent/skills/gof-refactor
```

### Per-project
```bash
git clone <this-repo> .pi/skills/gof-refactor
```

Pi discovers directories containing a `SKILL.md`, so as soon as the directory
is in a skills location the `gof-refactor` skill is available.

### Verify it loaded
```bash
pi
# inside pi:  /skill:gof-refactor
```

## Layout

```
gof-refactor-skill/
├── SKILL.md                       # frontmatter + workflow
├── references/
│   ├── patterns-index.md          # one-line index of all 23 patterns
│   ├── smells.md                  # code-smell catalog
│   ├── characterization-tests.md  # Phase 2 safety-gate recipe
│   ├── creational/                # 5 patterns
│   ├── structural/                # 7 patterns
│   └── behavioral/                # 11 patterns
├── templates/                     # language-specific pattern skeletons
├── examples/
│   └── discount-engine/           # full end-to-end demo (see below)
│       ├── legacy/                # original + refactored code
│       ├── tests/                 # 14 characterization tests
│       └── run-demo.sh            # runs the demo
└── scripts/
    └── detect-smells.sh           # heuristic smell scanner (Phase 1)
```

## Using it

Just describe the task naturally; pi matches on the description:

> Refactor `OrderService` — it has a giant switch on payment type and a god
> class for charging. Pin behaviour first, then clean up with patterns.

Or invoke directly:

```
/skill:gof-refactor src/legacy/OrderService.java
```

## Helper script

```bash
./scripts/detect-smells.sh <file-or-dir>
# Output:  file:line  SMELL  hint   — grep/sort friendly
```

Heuristic only — always confirm with a manual read.

## Worked example — `discount-engine` (end-to-end, runnable)

A tiny but complete walkthrough of the skill's contract: **legacy code →
characterization tests (green) → GoF refactor (tests still green → behavior
preserved).** It uses only the Python stdlib (`unittest`) so it runs anywhere.
Full code and a runnable script live in [`examples/discount-engine/`](examples/discount-engine/README.md).

### The legacy code

One god-class, `DiscountEngine`, with three smells:

- `calculate(customer_type, amount)` — switch-on-type over 4 customer tiers,
  each branch a different algorithm with its own quirk to preserve:
  - `silver` rounds DOWN to the nearest multiple of 5
  - `gold` applies a flat 100 voucher for orders strictly > 500
  - `vip` never goes below 50
  - unknown types silently return the full amount (no error)
- `format_receipt(amount, currency, country, lang, dry_run, retries)` — 6
  positional params (long-parameter-list).
- `convert(amount, from, to)` — hardcoded stale rates (a data smell, not really
  a GoF shape; left alone on purpose — see *next steps* in the example README).

The unmodified "before" snapshot is
[`examples/discount-engine/legacy/discount.py.legacy-original`](examples/discount-engine/legacy/discount.py.legacy-original).

### Phase 1 — Analyze

`detect-smells.sh` flags the switch and the long param list (god class also
visible by inspection):

```
legacy/discount.py.legacy-original:10  BRANCH-CHAIN  switch/if-else chain — consider Strategy/State
legacy/discount.py.legacy-original:12  BRANCH-CHAIN  switch/if-else chain — consider Strategy/State
legacy/discount.py.legacy-original:16  BRANCH-CHAIN  switch/if-else chain — consider Strategy/State
legacy/discount.py.legacy-original:22  BRANCH-CHAIN  switch/if-else chain — consider Strategy/State
legacy/discount.py.legacy-original:30  LONG-PARAMS   function with 7+ params — consider Builder / Parameter Object
```

### Phase 2 — Characterization tests (safety gate, mandatory)

[`tests/test_legacy_behavior.py`](examples/discount-engine/tests/test_legacy_behavior.py)
writes **14 unit tests** that pin the current behavior, quirks included, and
gets them green on the **unmodified** legacy code before any refactor.

Two tests initially came back red — both were wrong **assumptions in the
tests**, not bugs in the code:

- `vip` at 100 returns `70` (`0.7 * 100 = 70 > 50`, the floor doesn't kick in)
- `EUR→USD` returns `109.00000000000001` (float multiplies are not exact)

Per the skill's rule — *"if red, fix the test, not the code (unless you've
found a real crash)"* — the tests were corrected to assert the actual output.
With the net green, the safety gate opens and the refactor may begin.

### Phase 3 — Diagnose

| Smell                                | Pattern                |
|--------------------------------------|------------------------|
| switch-on-type in `calculate`        | **Strategy**           |
| long params in `format_receipt`      | **Parameter Object**   |
| hardcoded rates in `convert`         | (no GoF pattern — a data/config extraction, deferred) |

### Phase 4 — Propose (before/after, the biggest change)

```python
# BEFORE — 12-line switch with quirks inline
# AFTER  — Strategy + registry; quirks live inside each strategy
def calculate(self, customer_type, amount):
    return _resolve_strategy(customer_type).apply(amount)
```

### Phase 5 — Apply (green at every hop)

- **Hop 1 — Strategy.** The switch is replaced by
  [`legacy/strategies/`](examples/discount-engine/legacy/strategies/discount_strategies.py):
  a `REGISTRY` plus an `IdentityStrategy` default for unknown types. Each quirk
  (silver `//5*5`, gold `>500 → -100`, vip `max(·,50)`, unknown silent) is
  preserved inside its own strategy. **14/14 green.**
- **Hop 2 — Parameter Object.** `format_receipt` now internally builds a
  `ReceiptRequest` dataclass; the formatting logic moves to
  [`legacy/formatter/`](examples/discount-engine/legacy/formatter/receipt.py).
  The public method signature is kept identical so neither callers nor tests move.
  **14/14 green.**

During Hop 1 the suite briefly went red on a wrong import path
(`from strategies` vs `from legacy.strategies`). The skill's prescribed
reaction is **stop, revert the step, diagnose, fix, retry** — which is what
happened: the import was corrected (a packaging mistake, not a behavior
change), the suite went green again, then the commit was made.

### Phase 6 — Verify

- **14/14 tests green on the refactored code, with the test file untouched
  since Phase 2** → the proof behavior was preserved.
- Smell scan **before**: 3× `BRANCH-CHAIN`, 1× `LONG-PARAMS`.
- Smell scan **after**: 1 residual `BRANCH-CHAIN` (false positive on a single
  `if from == to` guard in `convert`) and 1 `LONG-PARAMS` (the public wrapper
  that delegates to the Parameter Object — acceptable; the logic left the
  method).

### Run it

```bash
./examples/discount-engine/run-demo.sh
```

Output starts with the Phase 1 smell scan on the original file and ends with:

```
Ran 14 tests in 0.001s

OK
```

See [`examples/discount-engine/README.md`](examples/discount-engine/README.md)
for the full per-phase narrative.

## License

MIT. See `LICENSE`. Pattern descriptions are concise summaries adapted from
the public Gang of Four catalogue and
[GeeksforGeeks GoF overview](https://www.geeksforgeeks.org/system-design/gang-of-four-gof-design-patterns/).
# Example: discount-engine (end-to-end)

A small, fully self-contained walkthrough that exercises the skill's contract
end-to-end: **legacy code → characterization tests (green) → GoF refactor
(tests still green → behavior preserved).** Uses only the Python standard
library (`unittest`), so it runs anywhere Python 3 does.

## The legacy code

One god-class, `DiscountEngine`, with three smells:

- `calculate(customer_type, amount)` — switch-on-type over 4 customer tiers
  (`regular`/`silver`/`gold`/`vip`), each branch is a different algorithm with
  its own **quirk** that must be preserved:
  - silver rounds DOWN to the nearest multiple of 5
  - gold applies a flat 100 voucher for orders strictly > 500
  - vip never goes below 50
  - unknown types silently return the full amount (no error)
- `format_receipt(amount, currency, country, lang, dry_run, retries)` — 6
  positional params (long-parameter-list).
- `convert(amount, from, to)` — hardcoded stale rates (a data smell, not really
  a GoF-shape problem; left alone on purpose — see *next steps*).

See `legacy/discount.py.legacy-original` for the unmodified "before" snapshot.

## The contract, played out

### Phase 1 — Analyze
`detect-smells.sh` flags the switch and the long param list (god class also
visible by inspection).

### Phase 2 — Characterization tests (safety gate)
`tests/test_legacy_behavior.py` writes **14 unit tests** that pin the current
behavior, quirks included, and gets them green on the **unmodified** legacy
code. Two tests first came back red — both were wrong **assumptions in the
tests**, not bugs:
- `vip` at 100 returns `70` (`0.7 * 100 = 70 > 50`, the floor doesn't kick in)
- `EUR→USD` returns `109.00000000000001` (float multiplies are not exact)

Per the skill's rule "if red, fix the *test*, not the code (unless you've found
a real crash)", the tests were corrected to assert the actual output. With the
net green, the safety gate opens.

### Phase 3 — Diagnose
| Smell                               | Pattern            |
|-------------------------------------|--------------------|
| switch-on-type in `calculate`       | **Strategy**       |
| long params in `format_receipt`     | **Parameter Object** |
| hardcoded rates in `convert`        | (no GoF pattern — a data/config extraction, deferred) |

### Phase 4 — Propose
Tiny before/after for the biggest change:
```python
# BEFORE — 12-line switch with quirks inline
def calculate(self, customer_type, amount):
    if   customer_type == "regular": return amount
    elif customer_type == "silver":  return int(amount * 0.9 // 5 * 5)
    elif customer_type == "gold":
        d = amount * 0.8
        return d - 100 if amount > 500 else d
    elif customer_type == "vip":      return max(amount * 0.7, 50.0)
    else:                              return amount

# AFTER — Strategy + registry; quirks live inside each strategy
def calculate(self, customer_type, amount):
    return _resolve_strategy(customer_type).apply(amount)
```

### Phase 5 — Apply (green at every hop)
- Hop 1 — Strategy: one switch replaced by `legacy/strategies/`, registry +
  `IdentityStrategy` default for unknown. 14/14 green.
- Hop 2 — Parameter Object: `format_receipt` now takes a `ReceiptRequest`
  dataclass; logic lives in `legacy/formatter/`. 14/14 green. Public API kept
  unchanged, so callers and tests don't move.

During Hop 1 the suite briefly went red on a wrong import path
(`from strategies` vs `from legacy.strategies`). The skill's prescribed
reaction is **stop, revert the step, diagnose, fix, retry** — that's what
happened: the import was corrected (a packaging mistake, not a behavior
change), suite green again, then commit.

### Phase 6 — Verify
- 14/14 tests green on the refactored code, **with the test file untouched**
  since Phase 2 → the proof behavior was preserved.
- Smell scan before: 3× `BRANCH-CHAIN`, 1× `LONG-PARAMS`.
- Smell scan after: 1 residual `BRANCH-CHAIN` (false positive on a single
  `if from == to` guard) and 1 `LONG-PARAMS` (the public wrapper that delegates
  to the Parameter Object — acceptable, the logic left the method).

### Suggested next steps
- `convert` rates → extract a `CurrencyTable` (plain data extraction, not GoF).
- `format_receipt` label map → a small i18n-light `LABELS` map.
- `DiscountEngine` is now a thin facade; consider making the three collaborators
  directly injectable, or mark the class as a **Facade** explicitly.

## Run it
```bash
./examples/discount-engine/run-demo.sh
```
Output ends with the unittest report: `Ran 14 tests ... OK`.
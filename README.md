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

## License

MIT. See `LICENSE`. Pattern descriptions are concise summaries adapted from
the public Gang of Four catalogue and
[GeeksforGeeks GoF overview](https://www.geeksforgeeks.org/system-design/gang-of-four-gof-design-patterns/).
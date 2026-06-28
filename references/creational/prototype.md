# Prototype

**Intent:** Create new objects by cloning a prototypical instance, avoiding
`new` + many constructor args.

## When to use
- Creating an object is expensive or needs many setup steps to repeat.
- Configurations/caches built once then copied.

## Example (Python)
```python
import copy
class Prototype:
    def clone(self): return copy.deepcopy(self)
```

## When NOT to use
- Cheap constructors; deep-clone cost not justified.

## Refactor tip
Useful when re-reading config or re-running setup for each instance is wasteful.
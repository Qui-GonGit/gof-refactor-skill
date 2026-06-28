# Flyweight

**Intent:** Share fine-grained objects to support many similar instances
efficiently by separating shared (intrinsic) state from context (extrinsic).

## When to use
- Huge numbers of near-identical small objects (cells, glyphs, particles,
  interned strings).

## When NOT to use
- Counts are modest, identity/equality matters → standard objects/records.

## Example (Python)
```python
class Glyph:
    def __init__(self, char): self.char = char   # intrinsic
_pool = {}
def glyph(c):
    return _pool.setdefault(c, Glyph(c))
# context (x, y, style) is passed or stored separately, not inside Glyph
```

## Refactor tip
Rare in business logic; common in text rendering, games, and intern pools.
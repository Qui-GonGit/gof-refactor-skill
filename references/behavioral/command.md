# Command

**Intent:** Encapsulate a request/operation as an object, allowing
parameterization, queueing, logging, and undo.

## When to use
- Undo/redo support.
- Queue / schedule / replay operations (job systems, editors).
- Decouple invoker from receiver.

## When NOT to use
- Single direct call site, no undo/queue needs → a plain function.

## Example (Python)
```python
class Command:
    def execute(self): ...
    def undo(self): ...

class Move(Command):
    def __init__(self, p, dx, dy): self.p, self.dx, self.dy = p, dx, dy
    def execute(self): self.p.move(self.dx, self.dy)
    def undo(self): self.p.move(-self.dx, -self.dy)
```

## Refactor tip
Replaces giant action methods with `switch (action)` when you need replay or
undo. Each command is independently unit-testable — fits Phase 2 perfectly.
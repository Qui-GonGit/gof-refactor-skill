# Interpreter

**Intent:** Define a grammar and an interpreter that evaluates sentences in
that language.

## When to use
- Mini-DSLs, rule engines, query/expression parsers.

## When NOT to use
- Business logic doesn't need a language → don't build a grammar.
- A real parser/ANTLR or existing lib does the job.

## Example (Python)
```python
class Expr: def interpret(self, ctx): ...
class Number(Expr):
    def __init__(self, v): self.v = v
    def interpret(self, ctx): return self.v
class Add(Expr):
    def __init__(self, l, r): self.l, self.r = l, r
    def interpret(self, ctx): return self.l.interpret(ctx) + self.r.interpret(ctx)
```

## Refactor tip
Rare in business refactor; reserve for genuine expression-evaluation needs.
Often a Strategy/Visitor solves the same itch with less ceremony.
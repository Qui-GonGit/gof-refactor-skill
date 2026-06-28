# Iterator

**Intent:** Provide sequential access to an aggregate's elements without
exposing its internal representation.

## When to use
- Custom collections; uniform traversal of heterogeneous aggregations.
- Lazy/generator-style traversal in languages that support them.

## When NOT to use
- Language already gives iterators/generators/iterable for free → use them.

## Example (Python)
```python
def walk(tree):
    if tree is not None:
        yield from walk(tree.left); yield tree.val; yield from walk(tree.right)
```

## Refactor tip
In modern languages this is mostly a built-in (`Symbol.iterator`, `iter()`,
`IEnumerable`, channels). Reaching for hand-rolled Iterator classes is rare.
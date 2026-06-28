# Composite

**Intent:** Compose objects into tree structures; treat individual objects and
compositions uniformly via a common interface.

## When to use
- Hierarchical/part-whole structures (UI widgets, file systems, org trees,
  rules).

## When NOT to use
- Flat collection → a normal list/array is enough.

## Example (TypeScript)
```ts
interface Component { render(): void; }
class Leaf implements Component { render() {} }
class Group implements Component {
  constructor(private children: Component[] = []) {}
  render() { this.children.forEach(c => c.render()); }
}
```

## Refactor tip
Replaces special-case code for "container vs leaf" with one recursive type.
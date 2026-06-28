# Visitor

**Intent:** Represent an operation to be performed on elements of an object
structure without changing their classes.

## When to use
- Stable object structure but frequently changing operations (type-checking
  ASTs, reporting over a fixed shape).
- Double-dispatch: behavior depends on the runtime type of two objects.

## When NOT to use
- Structure changes often (new node types force touching every visitor) →
  Pattern matching / sum types or Strategy is cheaper.
- Single type hierarchy without type-dependent ops → don't.

## Example (TypeScript)
```ts
interface Visitor { visitText(n: TextNode): void; visitImage(n: ImageNode): void; }
interface Node { accept(v: Visitor): void; }
class TextNode implements Node {
  constructor(public text: string){}
  accept(v: Visitor){ v.visitText(this); }
}
class ImageNode implements Node {
  constructor(public src: string){}
  accept(v: Visitor){ v.visitImage(this); }
}
class HtmlRender implements Visitor {
  out = '';
  visitText(n: TextNode){ this.out += `<p>${n.text}</p>`; }
  visitImage(n: ImageNode){ this.out += `<img src="${n.src}"/>`; }
}
```

## Refactor tip
Reserved for big type-dependent `if (n instanceof X)` clusters. In languages
with algebraic data types + pattern matching (Rust, Scala, TS discriminated
unions), prefer a function `match` over Visitor.
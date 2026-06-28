# Proxy

**Intent:** Provide a placeholder controlling access to another object
(lazy load, access control, remote, caching, logging).

## When to use
- Object creation is expensive and rare to use → Virtual Proxy (lazy).
- Access must be guarded/audited → Protection Proxy.
- Remote object access → Remote Proxy.

## When NOT to use
- No need for indirection → refer directly.

## Example (TypeScript)
```ts
class HeavyImage {
  constructor(public readonly src: string){ this.bytes = load(src); } // eager
}
class LazyImageProxy implements Image {
  private inner?: HeavyImage;
  draw() { this.inner ??= new HeavyImage(this.src); this.inner.draw(); }
}
```

## Refactor tip
Same interface as the real subject → characterization tests on the real one
keep validating the proxy after substitution.
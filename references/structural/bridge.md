# Bridge

**Intent:** Decouple an abstraction from its implementation so the two can vary
independently.

## When to use
- Abstraction and platform/impl both vary, producing combinatorial subclasses.

## When NOT to use
- Single impl axis → Strategy often suffices.

## Example (TypeScript)
```ts
interface Renderer { renderCircle(r: number): void; }
class VectorRenderer implements Renderer { renderCircle(r){} }
class RasterRenderer implements Renderer { renderCircle(r){} }
abstract class Shape { constructor(protected r: Renderer){} abstract draw(): void; }
class Circle extends Shape { constructor(r:Renderer, private radius:number){ super(r);} draw(){ this.r.renderCircle(this.radius); } }
```

## Refactor tip
Replaces `CircleVector, CircleRaster, SquareVector, SquareRaster` explosion.
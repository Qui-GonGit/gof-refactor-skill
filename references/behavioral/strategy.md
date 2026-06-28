# Strategy

**Intent:** Define a family of interchangeable algorithms behind one
interface, letting the chosen one vary at runtime.

## When to use
- `switch (type)` over many alternatives — the single most common legacy
  smell cured by Strategy.
- Variant algorithms you want to swap (sorting, pricing, validation).

## When NOT to use
- Only one strategy exists and change is unlikely → don't.
- The "type" is genuinely a 1:1 enum with stable behavior → a function
  dispatch table may be shorter.

## Example (TypeScript)
```ts
interface Discount { apply(price: number): number; }
class NoDiscount implements Discount { apply(p){ return p; } }
class PercentDiscount implements Discount { constructor(private pct:number){} apply(p){ return p * (1 - this.pct/100); } }
class Cart {
  constructor(private discount: Discount){}
  total(price: number){ return this.discount.apply(price); }
}
```

## Refactor tip
Step 1: extract each `case` into a class/function implementing a common
interface. Step 2: replace the switch with a lookup (Map registry). Step 3:
each strategy becomes individually characterizable — green → safe. Strategy
overlaps with State; see `state.md` for the distinction.
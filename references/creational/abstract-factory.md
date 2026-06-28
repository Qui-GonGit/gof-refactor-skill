# Abstract Factory

**Intent:** Provide an interface for creating *families* of related or
dependent objects without specifying their concrete classes.

## When to use
- Multiple product families that must be used together consistently.
- A system must be independent of how its products are created/composed.

## When NOT to use
- Single product, not a family → use **Factory Method** or plain constructor.
- Families rarely added → adds classes for little benefit.

## Structure
```
AbstractFactory    ← createProductA(), createProductB()
  ├── FactoryA  -> returns A1, B1
  └── FactoryB  -> returns A2, B2
```

## Example (TypeScript)
```ts
interface GUIFactory { button(): Button; checkbox(): Checkbox; }
class WinFactory implements GUIFactory { button() { return new WinButton(); } checkbox() { return new WinCheckbox(); } }
class MacFactory implements GUIFactory { button() { return new MacButton(); } checkbox() { return new MacCheckbox(); } }
```

## Refactor tip
Often confused with Factory Method. Abstract Factory = **families**; Factory
Method = **single product, subclass decides**.
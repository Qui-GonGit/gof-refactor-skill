# Template Method

**Intent:** Define the skeleton of an algorithm in a base class, deferring
some steps to subclasses.

## When to use
- Several classes share an algorithm structure with only a few varying steps.
- Tightens duplicated code without abstraction explosion.

## When NOT to use
- Steps vary independently / compositional reuse is more flexible → Strategy
  composition is often cleaner than inheritance.
- The "template" is short → a plain function with callbacks/lambdas suffices.

## Example (Java)
```java
abstract class Game {
  final void play() { init(); takeTurns(); end(); }
  abstract void init();
  abstract void takeTurns();
  abstract void end();
}
```

## Refactor tip
Replaces "copy-paste methods that differ by 2 of 20 lines." Prefer composition
+ lambdas when modern language support is good; inheritance adds coupling.
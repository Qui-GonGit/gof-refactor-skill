# Factory Method

**Intent:** Define an interface for creating an object, but let subclasses
decide which class to instantiate. Defers instantiation to subclasses.

## When to use
- A class can't anticipate the class of objects it must create.
- You want subclasses to choose the concrete type.

## When NOT to use
- The total number of concrete types is fixed and small → simple factory function.
- Families of products → **Abstract Factory**.

## Example (Java)
```java
abstract class Logistics { abstract Transport create(); }
class RoadLogistics extends Logistics { Transport create() { return new Truck(); } }
class SeaLogistics extends Logistics { Transport create() { return new Ship(); } }
```

## Refactor tip
Replaces `if (type == X) return new X()` creation switches. Pair with Strategy
when behavior also varies by type.
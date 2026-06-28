# Builder

**Intent:** Separate construction of a complex object from its representation,
allowing the same build steps to create different representations.

## When to use
- Constructor with many optional parameters ("telescoping constructor").
- Object built in steps; final product may be immutable.

## When NOT to use
- Few params and rarely vary → plain constructor / Parameter Object suffice.

## Example (Java)
```java
Pizza p = new Pizza.Builder().size(L).cheese(true).pepperoni(true).build();
```

## Refactor tip
A **fluent builder** tackles the `MyClass(int, String, boolean, int)` smell.
Python: use keyword args + dataclass first; reach for Builder only when steps
have logic. TypeScript: use an optional-fields object literal unless build
validation is required.
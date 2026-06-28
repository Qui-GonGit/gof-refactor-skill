# Singleton

**Intent:** Ensure a class has exactly one instance and provide global access.

## When to use
- Genuine single shared resource (config, connection pool — but DIs often better).
- Sparingly. Most uses hide global mutable state.

## When NOT to use
- As a way to make globals "look OO".
- When tests predictably suffer (hidden coupling).

## Example (Java, thread-safe)
```java
public class Config {
  private static final Config INSTANCE = new Config();
  private Config() {}
  public static Config get() { return INSTANCE; }
}
```
Or the enum-singleton idiom (Java). TypeScript: module-scoped const is often enough. Python: a module is a singleton.

## Refactor tip
Prefer Dependency Injection over Singleton when possible. If you must, prefer
**eager** or **enum-based** over lazy double-checked locking.
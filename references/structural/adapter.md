# Adapter

**Intent:** Convert the interface of a class into another interface clients
expect. Adapter lets classes work together that couldn't otherwise because of
incompatible interfaces.

## When to use
- Integrate legacy / third-party / library code into your domain interfaces.
- Wrap an external API whose shape you don't control.

## When NOT to use
- You control both sides → just align the interfaces (refactor the actual class).
- Wrapping adds no value over a thin function → use a plain converter function.

## Example (TypeScript)
```ts
interface ILogger { log(msg: string): void; }
class LegacyConsole { writeLine(s: string) { /* ... */ } }
class LoggerAdapter implements ILogger {
  constructor(private legacy: LegacyConsole) {}
  log(msg: string) { this.legacy.writeLine(`[log] ${msg}`); }
}
```

## Refactor tip
Adapter is the cleanest way to keep legacy code untouched behind a new seam
during a wider refactor. Pair with **Facade** when the legacy surface is big.
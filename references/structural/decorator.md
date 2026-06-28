# Decorator

**Intent:** Attach additional responsibilities to an object dynamically without
subclassing. Decorators wrap and forward, adding behavior before/after.

## When to use
- Optional, stackable behaviors (logging, caching, validation, retry).
- Subclassing would explode the combinations.

## When NOT to use
- One variant → just a subclass or function composition.
- You start nesting more than 3–4 decorators → readability suffers; consider a
  small explicit pipeline / chain instead.

## Example (TypeScript)
```ts
interface DataSource { read(): string; write(s: string): void; }
class FileDataSource implements DataSource { /*...*/ }
class EncryptionDecorator implements DataSource {
  constructor(private w: DataSource){}
  read() { return decrypt(this.w.read()); }
  write(s: string) { this.w.write(encrypt(s)); }
}
```

## Refactor tip
Replaces `EncryptedFile`, `CompressedFile`, `EncryptedCompressedFile`. easily
tests each layer in isolation (matches characterization test approach).
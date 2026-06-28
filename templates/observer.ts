// Observer — TypeScript skeleton
export type Listener<T> = (value: T) => void;

export class Subject<T> {
  private listeners = new Set<Listener<T>>();

  subscribe(l: Listener<T>): () => void {
    this.listeners.add(l);
    return () => this.listeners.delete(l);
  }

  notify(value: T): void {
    this.listeners.forEach((l) => l(value));
  }
}

// Usage
// const s = new Subject<number>();
// const unsub = s.subscribe((v) => console.log(v));
// s.notify(42);     // logs 42
// unsub();          // unsubscribe
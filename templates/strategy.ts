// Strategy — TypeScript skeleton
// Replace `switch (kind)` over many alternatives with one interface + registry.
export interface Strategy {
  run(input: unknown): unknown;
}

export class StrategyA implements Strategy {
  run(i: unknown) { return i; }
}
export class StrategyB implements Strategy {
  run(i: unknown) { return i; }
}

// Registry pattern: keep strategies in a Map and look them up by key.
export const strategies: Record<string, Strategy> = {
  a: new StrategyA(),
  b: new StrategyB(),
};

export function runStrategy(kind: string, input: unknown) {
  const s = strategies[kind];
  if (!s) throw new Error(`Unknown strategy: ${kind}`);
  return s.run(input);
}
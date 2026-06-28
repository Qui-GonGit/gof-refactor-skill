# State

**Intent:** Allow an object to alter its behavior when its internal state
changes; the object appears to "change class".

## When to use
- Object behavior depends on a mode/status, with many `if (state == X)` branches
  scattered across methods.

## When NOT to use
- Few states, single switch → a small enum + function may suffice.
- Behavior doesn't really vary by state → no need.

## Example (TypeScript)
```ts
interface PhoneState { name: string; }
class Ringing implements PhoneState {
  name = 'ringing';
  // behavior lives outside; Phone delegates based on current state
}
```
Or, classic: each `State` owns methods (`onPickup()`, `onHangup()`) that
transition the context to a different state object.

## Refactor tip
State and Strategy are structurally identical; difference is intent: State
**transitions itself**, Strategy is **chosen from outside**. Pick State when
the transitions are part of the model.
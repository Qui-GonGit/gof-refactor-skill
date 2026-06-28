# Mediator

**Intent:** Centralize complex communication between colleagues so they don't
refer to each other directly.

## When to use
- Many-to-many object interactions that became a tangled web.
- UI form coordination, chat rooms, airline-traffic hub.

## When NOT to use
- Few participants → communicate directly.
- Mediator turns into a god object → split responsibilities or use Observer.

## Example (TypeScript)
```ts
class ChatMediator {
  private users: User[] = [];
  register(u: User){ this.users.push(u); }
  broadcast(from: User, msg: string){ this.users.filter(u=>u!==from).forEach(u=>u.receive(msg)); }
}
class User {
  constructor(private m: ChatMediator, public name: string){ m.register(this); }
  send(msg: string){ this.m.broadcast(this, msg); }
  receive(msg: string){}
}
```

## Refactor tip
Untangles spaghetti by introducing one coordinator. Watch: the mediator can
become the new god class — extract tiny collaborators to keep it lean.
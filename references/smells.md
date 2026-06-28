# Code Smell Catalog (refactor triggers)

Heuristic smells that justify a GoF pattern. Not exhaustive — pair with the
`patterns-index.md` map.

## Within class
- **God class / Large class** — one class does too many things. → Facade, Extract Class.
- **Long method** — a method that should be 3–7 logical steps. → Extract Method first, then maybe Strategy / Template Method.
- **Long parameter list** — many params smell of missing object / context. → Parameter Object / Builder.
- **Switch statements / type checks** — `switch`/`if` on a type field. → Strategy, State, Command.
- **Feature envy** — a method uses another class's data more than its own. → Move Method, maybe Visitor.
- **Primitive obsession** — primitives used where small objects clarify intent. → Value Object.

## Between classes
- **Shotgun surgery** — one logical change forces edits in many classes. → Observer, Mediator.
- **Divergent change** — one class changes for different reasons. → Strategy, Facade split.
- **Parallel inheritance hierarchies** — subclasses mirror each other. → Strategy, Template Method, Visitor.
- **Lazy class / data class** — class does too little. → Inline Class, or assign responsibilities.
- **Speculative generality** — unused abstraction "for the future". → Remove the abstraction.
- **Temporary field** — fields set only in some states. → State, Null Object.

## Coupling
- **Tight coupling** — hard dependency on concrete classes. → Factory, Dependency Injection, Adapter.
- **Inappropriate intimacy** — classes dig into each other's internals. → Move Method, Facade boundary.
- **Message chains / Train wrecks** — `a.b().c().d()`. → Hide Delegate, then Facade Candidate.
- **Middle man** — class only delegates, no real behavior. → Remove Middle Man.

## Smell → Pattern snippet (most common)

```
switch(type)                    → Strategy
state-dependent behavior        → State
god class                       → Facade
notify many on change           → Observer
gather many params / build      → Builder
incompatible interface          → Adapter
undo / action recording         → Command
many variations of one algo     → Template Method
stable structure, growing ops   → Visitor
```

Always confirm via a manual read — heuristics produce false positives.
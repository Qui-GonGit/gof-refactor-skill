# GoF Pattern Index

The 23 Gang of Four patterns, grouped. Open the matching file in
`creational/`, `structural/`, or `behavioral/` for intent, structure,
when-to-use, when-NOT-to-use, and a tiny example.

## Creational — object construction
| Pattern            | Intent (one line)                                   | Use when                                    |
|--------------------|-----------------------------------------------------|---------------------------------------------|
| Abstract Factory   | Families of related objects without concrete classes| Multiple product families, stable interfaces |
| Builder            | Step-by-step construction of complex objects       | Many optional constructor params / parts    |
| Factory Method     | Defer instantiation to subclasses                  | Subclass decides which concrete to create    |
| Prototype          | Clone existing objects instead of building new     | Creating costly-to-build objects            |
| Singleton          | One shared instance, global access                  | Genuine single instance (warn: testability) |

## Structural — composition of classes/objects
| Pattern     | Intent (one line)                                  | Use when                                       |
|-------------|-----------------------------------------------------|-------------------------------------------------|
| Adapter     | Bridge incompatible interfaces                      | Integrate legacy/3rd-party code                  |
| Bridge       | Decouple abstraction from implementation            | Vary abstraction and impl independently          |
| Composite   | Treat part-whole hierarchies uniformly              | Tree structures, uniform child/node handling     |
| Decorator    | Add responsibilities without subclassing           | Stackable optional behaviors                     |
| Facade       | Unified simple interface to complex subsystem      | Simplify a tangled subsystem, reduce coupling    |
| Flyweight    | Share fine-grained objects to save memory           | Many near-identical small objects                 |
| Proxy        | Placeholder controlling access to another object   | Lazy load, access control, remote                |

## Behavioral — object interaction & responsibility
| Pattern          | Intent (one line)                                     | Use when                                       |
|------------------|--------------------------------------------------------|------------------------------------------------|
| Chain of Responsibility | Pass request along handlers until one handles it | Decouple sender from receiver; layered handling |
| Command          | Encapsulate an action as an object                    | Undo, queueing, parameterizing actions          |
| Interpreter      | Define grammar + interpreter (rare in business code)  | Mini-DSLs, rule engines                         |
| Iterator         | Sequential access to elements without exposing insides| Custom collections, uniform traversal          |
| Mediator         | Centralizes complex communication between colleagues | Many-to-many object interactions               |
| Memento          | Capture + restore internal state                      | Undo/rollback without breaking encapsulation   |
| Observer         | One-to-many dependency, auto notify                   | Events, reactive updates, monitoring           |
| State            | Behavior changes when state changes                    | Objects whose behavior depends on mode          |
| Strategy         | Interchangeable algorithms behind same interface      | Eliminate switch-on-type                      |
| Template Method  | Algorithm skeleton, steps overridden by subclasses   | Shared algorithm structure, varying steps       |
| Visitor          | Separate operations from object structure            | Stable structure, frequently changing ops      |

## Choosing cheaply

- Plain extraction (Extract Method / Extract Class) often beats a pattern.
- Reach for a pattern when the **structure** of a smell (type switch, growing
  constructors, fan-out notifications) genuinely matches its intent.
- Two patterns that remove the most "real" legacy smells in practice:
  **Strategy** (kills switch-on-type) and **Facade** (tames god classes).
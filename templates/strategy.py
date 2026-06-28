# Strategy — Python skeleton
# Replaces `if kind == ...` chains with a Protocol + registry.
from typing import Protocol, Any, Callable

class Strategy(Protocol):
    def run(self, input: Any) -> Any: ...

class StrategyA:
    def run(self, input):
        return input

class StrategyB:
    def run(self, input):
        return input

# Plain function strategies also work; simplest registry:
STRATEGIES: dict[str, Strategy] = {
    "a": StrategyA(),
    "b": StrategyB(),
}

def run_strategy(kind: str, input):
    s = STRATEGIES.get(kind)
    if s is None:
        raise ValueError(f"Unknown strategy: {kind}")
    return s.run(input)
// Strategy — Java skeleton
// Replace `switch (kind)` over many alternatives with one interface + a Map registry.
public interface Strategy {
    Object run(Object input);
}

public class StrategyA implements Strategy {
    @Override public Object run(Object input) { return input; }
}

public class StrategyB implements Strategy {
    @Override public Object run(Object input) { return input; }
}

import java.util.Map;
public final class Strategies {
    private static final Map<String, Strategy> REGISTRY = Map.of(
        "a", new StrategyA(),
        "b", new StrategyB()
    );
    public static Object run(String kind, Object input) {
        Strategy s = REGISTRY.get(kind);
        if (s == null) throw new IllegalArgumentException("Unknown strategy: " + kind);
        return s.run(input);
    }
    private Strategies() {}
}
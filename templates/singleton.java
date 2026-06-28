// Singleton — Java skeleton
// Prefer the enum-singleton idiom (thread-safe, serialization-safe).
public enum Config {
    INSTANCE;

    private String value = "default";

    public String get() { return value; }
    public void set(String v) { this.value = v; }
}

// Usage: String v = Config.INSTANCE.get();

// Alternative classic eager form (if you can't use enum):
/*
public final class Config2 {
    private static final Config2 INSTANCE = new Config2();
    private Config2() {}
    public static Config2 get() { return INSTANCE; }
}
*/
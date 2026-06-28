// Factory Method — Java skeleton
// Subclasses decide which concrete type to create.
public interface Transport {
    void deliver();
}

public class Truck implements Transport {
    @Override public void deliver() { /* by road */ }
}

public class Ship implements Transport {
    @Override public void deliver() { /* by sea */ }
}

public abstract class Logistics {
    public abstract Transport createTransport();

    public void planDelivery() {
        Transport t = createTransport();
        t.deliver();
    }
}

public class RoadLogistics extends Logistics {
    @Override public Transport createTransport() { return new Truck(); }
}

public class SeaLogistics extends Logistics {
    @Override public Transport createTransport() { return new Ship(); }
}
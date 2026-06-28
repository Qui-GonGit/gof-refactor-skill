// Decorator — TypeScript skeleton
// Same interface; each decorator wraps another instance and forwards + adds behavior.
export interface Component {
  operation(): string;
}

export class ConcreteComponent implements Component {
  operation(): string { return "core"; }
}

export class BaseDecorator implements Component {
  constructor(protected wrapped: Component) {}
  operation(): string { return this.wrapped.operation(); }
}

export class LoggingDecorator extends BaseDecorator {
  operation(): string {
    const r = super.operation();
    console.log("[log]", r);
    return r;
  }
}

export class UpperCaseDecorator extends BaseDecorator {
  operation(): string { return super.operation().toUpperCase(); }
}

// new UpperCaseDecorator(new LoggingDecorator(new ConcreteComponent())).operation()
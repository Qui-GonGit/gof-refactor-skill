// Adapter — TypeScript skeleton
// Wrap an incompatible interface behind the one your code expects.
export interface Target {
  request(): string;
}

export class Adaptee {
  // Legacy / 3rd-party interface you don't control.
  specificRequest(): string { return "eurtcepser laicEPS"; }
}

export class Adapter implements Target {
  constructor(private adaptee: Adaptee) {}
  request(): string {
    const reversed = this.adaptee.specificRequest();
    return reversed.split("").reverse().join("");
  }
}

// new Adapter(new Adaptee()).request() === "PSECial respErructed"
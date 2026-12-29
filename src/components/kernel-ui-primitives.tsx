// Reconstructed from tracked OS bundle functions M and nn (2f9568b).
// Stateful KernelPulse/useHydratedNode deliberately NOT implemented here.
import type { ReactNode } from "react";
export function Meter({ label, value }: {label: string; value: ReactNode}) {
  return <div className="tile text-center"><p className="mono text-[0.75rem] text-accent">{label}</p><p className="serif mt-1 text-xl tabular-nums text-fg">{value}</p></div>;
}
export function LabFrame({ children }: {children: ReactNode}) {
  return <section className="macro"><div className="body !border-t-0">{children}</div></section>;
}

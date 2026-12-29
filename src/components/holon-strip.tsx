// Reconstructed from tracked OS bundle function ie (2f9568b), not original source.
import { HOLONS, type HolonId } from "@/lib/holons";
const labels: Record<HolonId, string> = { trd: "TRD", no: "NÓ", so: "SO", dv: "DV", ma: "MA", cgu: "CGU" };
export function HolonStrip({ lang, active, onPick }: { lang: "pt" | "en"; active?: HolonId; onPick?: (id: HolonId) => void }) {
  return <nav className="holon-stack" aria-label={lang === "pt" ? "Pilha holónica" : "Holonic stack"}>
    {HOLONS.map(h => <button key={h.id} type="button" className={active === h.id ? "on" : ""} onClick={() => onPick?.(h.id)} title={h[lang].title}>{h.n} {labels[h.id]}</button>)}
  </nav>;
}

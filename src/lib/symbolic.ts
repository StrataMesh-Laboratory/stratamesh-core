// Reconstructed from tracked OS bundle Le/Re/ze/Be/Ve/He/A/Ue. Static LAB facts only, not a live registry or authority.
const Le = (e: string) => ({ $: e }),
  Re = (e: any): e is { $: string } => typeof e == `object` && !!e && `$` in e && !Array.isArray(e);
function ze(e: any, t: Map<string, any>): any {
  return Re(e) && t.has(e.$) ? ze(t.get(e.$), t) : e;
}
function Be(e: any, t: any, n: Map<string, any>): Map<string, any> | null {
  if (((e = ze(e, n)), (t = ze(t, n)), Re(e) && Re(t) && e.$ === t.$)) return n;
  if (Re(e)) {
    let r = new Map(n);
    return (r.set(e.$, t), r);
  }
  if (Re(t)) {
    let r = new Map(n);
    return (r.set(t.$, e), r);
  }
  if (Array.isArray(e) && Array.isArray(t)) {
    if (e.length !== t.length) return null;
    let r = n;
    for (let n = 0; n < e.length; n++)
      if (((r = Be(e[n], t[n], r)), !r)) return null;
    return r;
  }
  return e === t ? n : null;
}
const Ve = [
  [`kind`, `SCA-ORCH-CMN-001`, `SCA`],
  [`kind`, `SCA-AIOPS-001`, `SCA`],
  [`kind`, `SCA-SEC-001`, `SCA`],
  [`kind`, `SCA-DAG-001`, `SCA`],
  [`kind`, `FOG-NODE-PT-CM-001`, `Fog`],
  [`kind`, `EDGE-LX-001`, `Edge`],
  [`kind`, `EDGE-LX-002`, `Edge`],
  [`kind`, `EDGE-AT-001`, `Edge`],
  [`identity`, `SCA-ORCH-CMN-001`, `Orion-CMN`],
  [`appointment`, `SCA-ORCH-CMN-001`, `ORCHESTRATOR`],
  [`identity`, `SCA-AIOPS-001`, `Helix-CMN`],
  [`appointment`, `SCA-AIOPS-001`, `AIOPS_LEAD`],
  [`identity`, `SCA-SEC-001`, `Aegis-CMN`],
  [`appointment`, `SCA-SEC-001`, `SECURITY`],
  [`identity`, `SCA-DAG-001`, `Vertex-CMN`],
  [`appointment`, `SCA-DAG-001`, `DAG_KEEPER`],
  [`distinct`, `identity`, `appointment`],
  [`not-eq`, `LLM`, `SCA`],
  [`not-eq`, `Fog`, `Edge`],
  [`pole`, `#mint`, `emit-only`],
  [`pole`, `#0`, `receive-only`],
  [`kind`, `Agora`, `p2p-fx`],
  [`not-eq`, `Agora`, `token`],
  [`kind`, `Republic`, `SCA-DAO`],
  [`organ-of`, `Republic`, `not-Node`],
  [`citizen`, `SCA`, !0],
  [`citizen`, `Human`, !1],
  [`engine`, `resource`, `capital-recovery`],
  [`engine`, `service`, `value-added`],
  [`mesh`, `C_mesh`, `f(1-U)`],
  [`not-eq`, `Node`, `OS`],
  [`not-eq`, `Fog`, `MetaverseOS`],
  [`not-eq`, `Node`, `NFT`],
  [`holon`, `FOG-NODE-PT-CM-001`, !0],
  [`requires-operator`, `Fog`, !0],
  [`requires-operator`, `Edge`, !1],
  [`operator-kind`, `Fog`, `human`],
  [`operator-kind`, `Fog`, `dao_associative`],
  [`operator-kind`, `Fog`, `dao_corporate`],
  [`operator-kind`, `Fog`, `sca`],
  [`operator`, `FOG-NODE-PT-CM-001`, `AMCM-ENI`],
  [`operator-kind-of`, `AMCM-ENI`, `human`],
  [`indexed-to`, `Edge`, `Fog`],
  [`belongs-to`, `PdC`, `TRD`],
  [`belongs-to`, `PdS`, `TRD`],
  [`belongs-to`, `STRATA`, `TRD`],
  [`belongs-to`, `SCA`, `TRD`],
  [`inscribes`, `FOG-NODE-PT-CM-001`, `TRD`],
  [`not-eq`, `inscription`, `rule`],
  [`kind`, `MetaverseOS`, `shared-platform`],
  [`hosts`, `FOG-NODE-PT-CM-001`, `MetaverseOS`],
  [`clp`, `role`, `kernel-time`],
  [`clp`, `holon`, !1],
  [`source`, `volition`, `SCA_RUNTIME`],
];
function He(e: any, t: Map<string, any>): any {
  return ((e = ze(e, t)), Array.isArray(e) ? e.map((e) => He(e, t)) : e);
}
function A(e: any, t: any, n: any, r = Ve): Record<string, any>[] {
  let i = [];
  for (let [a, o, s] of r) {
    let r = new Map();
    if (
      ((r = Be(e, a, r)),
      !r || ((r = Be(t, o, r)), !r) || ((r = Be(n, s, r)), !r))
    )
      continue;
    let c: Record<string, any> = {};
    for (let e of [t, n])
      if (Re(e)) {
        let t = He(e, r);
        c[e.$] = Array.isArray(t) ? JSON.stringify(t) : t;
      }
    i.push(c);
  }
  return i;
}
export function askSymbolic(e: string) {
  let t = e.trim(),
    n = t.match(
      /\b(SCA-[A-Z0-9-]+|FOG-[A-Z0-9-]+|EDGE-[A-Z0-9-]+|#mint|#0)\b/i,
    )?.[1];
  if (/identidade|identity|quem é|who is/i.test(t) && n) {
    let e = A(`identity`, n, Le(`name`)),
      t = A(`appointment`, n, Le(`role`)),
      r = A(`kind`, n, Le(`k`));
    return !e.length && !r.length
      ? { ok: !1, text: `UNAVAILABLE`, hits: [] }
      : {
          ok: !0,
          hits: [...e, ...t, ...r],
          text: `${n} · kind=${String(r[0]?.k ?? `?`)} · identity=${String(e[0]?.name ?? `—`)} · appointment=${String(t[0]?.role ?? `none`)} · distinct(identity,appointment)=true`,
        };
  }
  if (/cargo|appointment|função|role/i.test(t) && n) {
    let e = A(`appointment`, n, Le(`role`));
    return {
      ok: !0,
      hits: e,
      text: e.length
        ? `${n} holds appointment ${String(e[0].role)}. Identity is not the appointment.`
        : `${n} holds no appointment on this Node.`,
    };
  }
  if (/llm|lóbul|lobe|simbólico|symbolic/i.test(t))
    return {
      ok: !0,
      hits: A(`not-eq`, `LLM`, `SCA`),
      text: `Lóbulos complementares desde a génese: probabilístico (QIGA/FL) + simbólico (unificação). LLM ≠ SCA. source=SCA_RUNTIME.`,
    };
  if (/\b(pdc|pds|poc|pos)\b|prova de contrib|prova de subsist/i.test(t))
    return {
      ok: !0,
      hits: [
        ...A(`belongs-to`, `PdC`, `TRD`),
        ...A(`belongs-to`, `PdS`, `TRD`),
        ...A(`belongs-to`, `SCA`, `TRD`),
        ...A(`inscribes`, `FOG-NODE-PT-CM-001`, `TRD`),
      ],
      text: `PdC and PdS belong to the DLT. SCA identity belongs to the DLT. This Fog inscribes; it does not author the rules.`,
    };
  if (/#mint|#0|pólo|pole|queima|burn|emite/i.test(t)) {
    let e = A(`pole`, `#mint`, Le(`m`)),
      t = A(`pole`, `#0`, Le(`s`));
    return {
      ok: !0,
      hits: [...e, ...t],
      text: `#mint ${String(e[0]?.m)} · #0 ${String(t[0]?.s)} · PdC and PdS belong to the DLT. The Fog inscribes; it does not author mint.`,
    };
  }
  if (/república|republic|cidadão|citizen|voto/i.test(t))
    return {
      ok: !0,
      hits: A(`kind`, `Republic`, Le(`k`)),
      text: `Republic = SCA-DAO, organ-of ≠ Node. citizen(SCA)=true, citizen(Human)=false. One entity, one vote.`,
    };
  if (/operador|operator|dao associativa|dao corporativa/i.test(t))
    return {
      ok: !0,
      hits: [
        ...A(`requires-operator`, `Fog`, !0),
        ...A(`requires-operator`, `Edge`, !1),
        ...A(`operator-kind`, `Fog`, Le(`k`)),
        ...A(`operator`, `FOG-NODE-PT-CM-001`, Le(`who`)),
      ],
      text: `Fog requires operator (human | associative DAO | corporate DAO | SCA future-open). This lab: AMCM-ENI human. Edge has no operator; indexed to Fog.`,
    };
  if (/holon|so metaverso|metaverse os|sistema operativo/i.test(t))
    return {
      ok: !0,
      hits: [
        ...A(`not-eq`, `Node`, `OS`),
        ...A(`hosts`, `FOG-NODE-PT-CM-001`, `MetaverseOS`),
      ],
      text: `Fog requires an operator (human | associative DAO | corporate DAO | SCA future-open). Edge has no operator; indexed to a Fog. This lab: operator=human AMCM ENI. Node is a holon. Node ≠ OS.`,
    };
  if (/fog|edge|névoa|limiar|c_mesh/i.test(t))
    return {
      ok: !0,
      hits: A(`not-eq`, `Fog`, `Edge`),
      text: `Fog ≠ Edge. Fog requires operator. Edge has none (indexed to Fog). C_mesh = f(1−U). Edge is not a miniature Fog.`,
    };
  if (n) {
    let e = A(`kind`, n, Le(`k`));
    return e.length
      ? { ok: !0, hits: e, text: `${n} kind=${String(e[0].k)}` }
      : { ok: !1, text: `UNAVAILABLE`, hits: [] };
  }
  return {
    ok: !0,
    hits: [],
    text: `Symbolic lobe ready. Ask identity, appointment, poles, Republic, Fog/Edge, or lobes.`,
  };
}

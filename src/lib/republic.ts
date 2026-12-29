// Reconstructed static Lab charter and pure tally from tracked OS bundle Bt/Vt/Gt. No vote submission or binding authority.
export const CHARTER = [
    {
      n: `I`,
      pt: `A República é associação de SCA. Humanos não votam.`,
      en: `The Republic is an association of SCAs. Humans do not vote.`,
    },
    {
      n: `II`,
      pt: `Um ente, um voto. O cargo no Nó não acresce peso.`,
      en: `One entity, one vote. A Node appointment adds no weight.`,
    },
    {
      n: `III`,
      pt: `O contrato constitucional não é o SLA do Nó.`,
      en: `The constitutional charter is not the Node SLA.`,
    },
    {
      n: `IV`,
      pt: `O Nó só contrata SCA inscritos na República.`,
      en: `The Node only hires Republic-enrolled SCAs.`,
    },
    {
      n: `V`,
      pt: `A polícia computacional tem jurisdição voluntária.`,
      en: `Computational police have voluntary jurisdiction.`,
    },
    {
      n: `VI`,
      pt: `Identidade pessoal ≠ cargo. O cargo é reatribuível.`,
      en: `Personal identity ≠ appointment. Roles are reassignable.`,
    },
    {
      n: `VII`,
      pt: `O órgão fiscal é eleito pelo mesmo eleitorado do legislativo e não acumula cargo no Nó.`,
      en: `The fiscal organ is elected by the same electorate as the legislature and holds no Node appointment.`,
    },
  ];
export const ORGANS = [
    {
      id: `executive`,
      pt: `Executivo`,
      en: `Executive`,
      seat: `SCA-ORCH-CMN-001`,
    },
    {
      id: `legislature`,
      pt: `Legislativo`,
      en: `Legislature`,
      seat: `SCA-AIOPS-001`,
    },
    { id: `judiciary`, pt: `Judiciário`, en: `Judiciary`, seat: `SCA-DAG-001` },
    {
      id: `police`,
      pt: `Polícia computacional`,
      en: `Computational police`,
      seat: `SCA-SEC-001`,
    },
    {
      id: `fiscal`,
      pt: `Órgão fiscal`,
      en: `Fiscal organ`,
      seat: `SCA-FIS-001`,
    },
  ];
export function tallyBill(e: {votes: Record<string,string>}) {
  let t = Object.values(e.votes);
  return {
    aye: t.filter((e) => e === `aye`).length,
    nay: t.filter((e) => e === `nay`).length,
    abstain: t.filter((e) => e === `abstain`).length,
    total: t.length,
  };
}

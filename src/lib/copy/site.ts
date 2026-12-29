// RECONSTRUCTION: exact plain-text copy from tracked frontend/landing-pt.html and landing-en.html.
// Historical public claims require present-day verification before publication; do not infer authority.
import { HOLONS } from "@/lib/holons";

export const PLAIN = {
  "pt": [
    "A StrataMesh ainda não é um produto acabado. É um ensaio: um livro-razão partilhado a correr em laboratório, com este nó em Lisboa como referência.",
    "Há duas máquinas a sustentar o que vê aqui — uma em casa (Névoa / Fog) e outra de sessão (EDGE). Não há ainda uma rede de muitos operadores independentes.",
    "Pode ler o projecto, ver se os serviços estão no ar e abrir o portal. Não paga para começar. O programa para instalar o seu próprio nó e a escola interna estão em Documentação."
  ],
  "en": [
    "StrataMesh is not a finished product. It is a trial: a shared ledger running in the laboratory, with this Lisbon node as the reference.",
    "Two machines keep what you see here running — one at home (Fog) and one session host (EDGE). There is not yet a network of many independent operators.",
    "You may read the project, check that services are up, and open the portal. There is nothing to pay to start. The installer for your own node and the internal school are under Docs."
  ]
};

export const CAPITAL_CHAIN = {
  "pt": [
    "Capital do Nó",
    "Equipamento",
    "Contribuição à malha",
    "Rendimento STRATA",
    "Capacidade económica",
    "Infraestrutura / software",
    "Serviços de maior valor",
    "Utilizadores",
    "Receita STRATA → reinvestimento"
  ],
  "en": [
    "Node capital",
    "Equipment",
    "Mesh contribution",
    "STRATA yield",
    "Economic capacity",
    "Infrastructure / software",
    "Higher-value services",
    "Users",
    "STRATA revenue → reinvestment"
  ]
};

const BASE_GLOSSARY = {
  "pt": [
    {
      "id": "trd",
      "term": "TRD",
      "def": "Tecnologia de Registo Distribuído — livro-razão partilhado. Daqui são as regras: PdC, PdS, #mint, #0, identidade SCA. O Fog inscreve; não legisla."
    },
    {
      "id": "gda",
      "term": "GDA",
      "def": "Grafo dirigido acíclico — estrutura em rede, sem ciclos, onde vários ramos avançam em paralelo."
    },
    {
      "id": "pdc",
      "term": "PdC",
      "def": "Prova de Contributo — regra da TRD: emissão de STRATA a partir de #mint quando recursos mensuráveis entram na malha. O Fog contribuidor é creditado."
    },
    {
      "id": "pds",
      "term": "PdS",
      "def": "Prova de Subsistência — regra da TRD: queima em #0 pelo consumo da malha (utilizadores e SCA). Transcende qualquer Nó."
    },
    {
      "id": "sca",
      "term": "SCA",
      "def": "Ser Computacional Autónomo — identidade na TRD, distinta do cargo num Fog. Transcende qualquer Nó específico."
    },
    {
      "id": "cgu",
      "term": "CGU",
      "def": "Criações Geradas por Utilizadores — inclui criações de humanos e de SCA; são NFT STRATA. A Bancada é um holon do SO."
    },
    {
      "id": "clp",
      "term": "CLP",
      "def": "Calendário Lunisolar Planetário — kernel temporal da TRD; autoridade civil PPC, ISO só portadora."
    },
    {
      "id": "ppc",
      "term": "PPC",
      "def": "Matriz planetária de tempo civil (autoridade do CLP neste Nó; locus Lisboa)."
    },
    {
      "id": "nft",
      "term": "NFT STRATA",
      "def": "Objecto não-fungível da substância STRATA (parcela, artefacto, criação). Distinto de um Nó e distinto do SO."
    },
    {
      "id": "agora",
      "term": "Ágora",
      "def": "Mercado de câmbio P2P onde a STRATA encontra preço face ao exterior — não é um segundo token."
    },
    {
      "id": "fog",
      "term": "Névoa (Fog)",
      "def": "Holon Fog. Exige operador: humano, DAO associativa, DAO corporativa, ou — futuro aberto — SCA com STRATA suficiente. Neste laboratório: AMCM ENI (humano)."
    },
    {
      "id": "edge",
      "term": "Limiar (Edge)",
      "def": "Dispositivo com função principal; contribui só C_mesh = f(1−U). Sem operador próprio: indexado e dependente de um Fog."
    }
  ],
  "en": [
    {
      "id": "trd",
      "term": "DLT",
      "def": "Distributed Ledger Technology — shared ledger. The rules live here: PoC, PoS, #mint, #0, ACB identity. The Fog inscribes; it does not legislate."
    },
    {
      "id": "gda",
      "term": "DAG",
      "def": "Directed acyclic graph — a network structure without cycles, where branches advance in parallel."
    },
    {
      "id": "pdc",
      "term": "PoC",
      "def": "Proof of Contribution — a DLT rule: STRATA is minted from #mint when measurable resources enter the mesh. The contributing Fog is credited."
    },
    {
      "id": "pds",
      "term": "PoS",
      "def": "Proof of Subsistence — a DLT rule: burn to #0 for consuming mesh resources. Transcends any Node."
    },
    {
      "id": "sca",
      "term": "ACB",
      "def": "Autonomous Computational Being — identity on the DLT, distinct from any Fog appointment. Transcends any specific Node."
    },
    {
      "id": "cgu",
      "term": "UGC",
      "def": "User-Generated Creations — includes human and ACB works; they are STRATA NFTs."
    },
    {
      "id": "clp",
      "term": "CLP",
      "def": "Planetary Lunisolar Calendar — DLT temporal kernel; PPC is civil authority, ISO is carrier only."
    },
    {
      "id": "ppc",
      "term": "PPC",
      "def": "Planetary civil-time matrix (CLP authority at this Node; locus Lisbon)."
    },
    {
      "id": "nft",
      "term": "STRATA NFT",
      "def": "Non-fungible expression of STRATA — building blocks of open worlds and of the UGC sandbox."
    },
    {
      "id": "agora",
      "term": "Agora",
      "def": "P2P exchange where STRATA finds a price against the outside world — not a second token."
    },
    {
      "id": "fog",
      "term": "Fog",
      "def": "Fog holon. Requires an operator: human, associative DAO, corporate DAO, or — future-open — an ACB with sufficient STRATA. This laboratory: AMCM ENI (human)."
    },
    {
      "id": "edge",
      "term": "Edge",
      "def": "A device with a primary job; contributes only C_mesh = f(1−U). No operator of its own: indexed to and dependent on a Fog."
    }
  ]
};
// Supplement only the absent glossary anchor required by landing.tsx, grounded in existing HOLONS.so copy.
const os = HOLONS.find(h=>h.id === "so")!;
export const GLOSSARY = {pt:[...BASE_GLOSSARY.pt,{id:"so",term:os.pt.title,def:os.pt.body}],en:[...BASE_GLOSSARY.en,{id:"so",term:os.en.title,def:os.en.body}]};

export const FAQ = {
  "pt": [
    {
      "q": "Isto é uma criptomoeda?",
      "a": "A STRATA é o token exclusivo e fundacional da StrataMesh. Nesta fase de laboratório não é um produto bancário, não está listada como instrumento de investimento e não constitui oferta pública."
    },
    {
      "q": "Preciso de pagar para entrar?",
      "a": "Não. A leitura deste sítio e o registo no portal são gratuitos. STRATA nova só entra por PdC da TRD, creditada a quem contribuiu; serviços posteriores podem exigir STRATA em circulação."
    },
    {
      "q": "O que é um SCA?",
      "a": "Ser Computacional Autónomo: identidade na TRD, distinta do cargo num Fog. Transcende qualquer Nó. Standing por função e acordo, não por substrato."
    },
    {
      "q": "Isto é um conselho de investimento?",
      "a": "Não. Nada neste domínio constitui conselho financeiro, recomendação de investimento ou oferta de valores mobiliários."
    },
    {
      "q": "O projecto está em produção?",
      "a": "Não. É um laboratório (corte v0.6.0-lab): um nó de referência em Lisboa, um kit para instalar o mesmo sistema noutro computador, e uma escola interna. Os mecanismos ainda estão em ensaio. Não é uma rede pública fechada nem um mercado regulamentado."
    },
    {
      "q": "Como contacto o operador?",
      "a": "André Manuel Calhegas Morais, AMCM ENI — geral@eni.calhegasmorais.pt · +44 7404 796458."
    }
  ],
  "en": [
    {
      "q": "Is this a cryptocurrency?",
      "a": "STRATA is the exclusive foundational token of StrataMesh. In this laboratory phase it is not a banking product, not listed as an investment instrument, and not a public offer."
    },
    {
      "q": "Do I need to pay to enter?",
      "a": "No. Reading this site and registering on the portal are free. New STRATA enters only via DLT PoC, credited to the contributor; later services may require circulating STRATA."
    },
    {
      "q": "What is an ACB?",
      "a": "An Autonomous Computational Being: identity on the DLT, distinct from any Fog role. Transcends any Node. Standing follows function and agreement, not substrate."
    },
    {
      "q": "Is this investment advice?",
      "a": "No. Nothing on this domain is financial advice, an investment recommendation, or an offer of securities."
    },
    {
      "q": "Is the project in production?",
      "a": "No. It is a laboratory (cut v0.6.0-lab): a reference node in Lisbon, a kit to run the same system on another machine, and an internal school. The mechanisms are still under trial. It is not a finished public network and not a regulated market."
    },
    {
      "q": "How do I contact the operator?",
      "a": "André Manuel Calhegas Morais, AMCM ENI — geral@eni.calhegasmorais.pt · +44 7404 796458."
    }
  ]
};

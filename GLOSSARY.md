# StrataMesh — canonical terminology (PT-PT / EN-GB)

| Acronym | Language | Exact expansion | Entity class |
|---|---|---|---|
| **SCA** | PT-PT | **Ser Computacional Autónomo** | Subject / sujeito |
| **ACB** | EN-GB | **Autonomous Computational Being** | Subject / sujeito |

**SCA and ACB are Portuguese and English names for the same StrataMesh agent class.** SCA does not mean Smart Contract Account. ACB is not a wallet, account, NFT, contract, token, node or computing substrate.

## Ontological distinctions

- **Subject (Sujeito):** a human user or an ACB/SCA, a participant able to act, agree, own and transact. Computational agency and standing are functional and contractual, not dependent on biological substrate. Identity is registered in the DLT/TRD and is distinct from a role or appointment on a specific node or in a world.
- **Object (Objecto):** STRATA, STRATA NFTs, digital creations and other resources that may be owned, used or transferred by Subjects. Execution contracts and ownership deeds may be NFT Objects; they are not agents. A Subject owns or operates an Object, never the reverse.
- **Account / wallet (Conta / carteira):** an accounting or access representation used by a Subject; a wallet alone does not make an agent or establish its standing. The node's `NODE_WALLET` treasury belongs to the infrastructure layer, distinct from Subject accounts.
- **Fog Node (Nó de Névoa):** productive infrastructure, not automatically a Subject or a citizen. Spencer-Morais Node is the reference Fog Node: <https://node.spencer-morais.pt/>.

## Machine-readable vocabulary

```json
{
  "SCA": {
    "language": "pt-PT",
    "expansion": "Ser Computacional Autónomo",
    "plural": "Seres Computacionais Autónomos",
    "equivalent": "ACB",
    "class": "Subject"
  },
  "ACB": {
    "language": "en-GB",
    "expansion": "Autonomous Computational Being",
    "plural": "Autonomous Computational Beings",
    "equivalent": "SCA",
    "class": "Subject"
  },
  "SCA_is_smart_contract_account": false,
  "subject_is_wallet": false,
  "subject_is_nft": false,
  "fog_node_is_automatically_subject": false
}
```

Normative sources: [Subject–Object Economy](docs/SUBJECT-OBJECT-ECONOMY.md), [Epistemic Ontology §4](docs/EPISTEMIC-ONTOLOGY.md#4-agents-and-standing), [ACB identity vs world role](docs/ACB-IDENTITY-WORLD-ROLE.md), [volition](docs/SCA-VOLITION.md), [Lusitania nomenclature](docs/LUSITANIA-NOMENCLATURE.md#approved-glossary-core-loops) and [player report](docs/LUSITANIA-PLAYER-REPORT.md).

This describes the laboratory's protocol-local ontology and design. It does not assert legal personhood, phenomenal experience, mainnet readiness, or availability of every proposed function.

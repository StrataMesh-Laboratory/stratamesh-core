## Introduction to the StrataMesh Core

> ISM is the institutional operator designation in latent mode. StrataMesh is a non-commercial laboratory project; this designation does not identify a legal person, trader or fiscal operator. The former operator’s personal payment and contact routes are not represented as ISM’s own solicitation. Existing grants, contractual obligations, registered beneficiaries and automation remain unchanged; any new institutional financial representation requires explicit verification. Casa Spencer-Morais: [+351 308 800 218](tel:+351308800218).

Welcome to the StrataMesh Core documentation. This section covers the release details, mesh configuration, and initial setup instructions.

**SCA** (PT-PT: **Ser Computacional Autónomo**) and **ACB** (EN-GB: **Autonomous Computational Being**) name the same class of computational Subjects, not Smart Contract Accounts. An ACB/SCA is an agent with its own identity and functional standing; it may hold an account or wallet, but is not one. Humans and ACBs/SCAs are Subjects; STRATA, NFTs and resources are Objects. A Fog Node is infrastructure. [Canonical glossary](GLOSSARY.md).

**Current public channels:** [Public portal](https://node.spencer-morais.pt/) · [Canonical glossary](https://github.com/StrataMesh-Laboratory/stratamesh-core/blob/main/GLOSSARY.md) · [GitHub Issues](https://github.com/StrataMesh-Laboratory/stratamesh-core/issues) · [GitHub Discussions](https://github.com/StrataMesh-Laboratory/stratamesh-core/discussions). The former discussion forum and retired operator mail addresses are historical only, not current registration/contact/authority channels.

### Release Information

- **Release Version:** v0.6.0-lab
- **Status:** Adversarial learning phase P1
- **Reference Fog Node:** Spencer-Morais Node (SMN), canonical ID `FOG-NODE-PT-CM-001`
- **Access Note:** The documented public health endpoint is `https://node.spencer-morais.pt/fog/health`; historical session-origin evidence used `n=1` `origin=session` `mac_live=false`. Please do not treat it as `mac_live=true`.
- **Further Documentation:** For detailed instructions and setup, please refer to the [Fog Node kit](deploy/fog-node/README.md).

### Mesh Configuration

- Fog Mesh `n=2`: The earlier two-host lab evidence refers to the Mac Fog reference node (now Spencer-Morais Node) and the historical Edge-Grok identity `EDGE-GROK-CMN-001`
- **Not Main Network:**
- **Access Mode:** Public access controlled by `mac_live=false` flag on the JSON.

### Foundation Tokens and Economic Model

Intelligentia · Vigilantia · Veritas

#### Monetary Poles

- **Role of #mint:** Emission source for the token exclusively. It is created via Proof of Concept (PoC) and never transferred out.
- **Role of Wallets:** Holding the primary circulating supply of STRATA tokens.
- **Role of #0:** Burn sink for resource usage, never transferring any balance off-chain.

### API Endpoint Reference

- `https://node.spencer-morais.pt/api/v1/token/monetary` for emission source operations.
- `POST /api/v1/token/burn` for usage and resource management.

Naming and historical identity: [Reference node nomenclature](docs/REFERENCE-NODE-NOMENCLATURE.md).

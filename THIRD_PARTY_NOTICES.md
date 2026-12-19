# Third-Party Notices & Attributions

`agy-skripsi-universal` follows strict permissive open-source licensing and upstream attribution norms. Original orchestration, universal university-profile schema, multi-template builders, and documentation authored by Adam Fadhlurahman (`@adamfadhlurahman`) are licensed under the **MIT License** ([`LICENSE`](./LICENSE)).

When the core engine (`v1.0.0`) is ported into this repository, every bundled third-party skill will keep its original copyright header and `LICENSE` / `NOTICE` file intact inside its own directory:

| Upstream Project | Author / Maintainer | License | Planned Role in `v1.0.0` |
| :--- | :--- | :--- | :--- |
| [`adhiprib/humanizer-indonesia`](https://github.com/adhiprib/humanizer-indonesia) | Pribadi Mumpuni Adhi (`@adhiprib`) | **MIT License** | Indonesian academic prose refinement & AI-tell audit |
| [`blader/humanizer`](https://github.com/blader/humanizer) | Siqi Chen (`@blader`) | **MIT License** | Optional English prose humanizer (for English-track theses) |
| [`WenyuChiou/ai-research-skills`](https://github.com/WenyuChiou/ai-research-skills) | Wenyu Chiou (`@WenyuChiou`) | **MIT License** | Gap-to-topic, study design, literature triage, paper review & summary |
| [`JonasWeinert/EconAgentSkills`](https://github.com/JonasWeinert/EconAgentSkills) | Jonas Weinert (`@JonasWeinert`) | **CC0 1.0 Universal** | Quantitative data, panel/R/Stata econometrics, and publication plots |
| [`canva-sdks/canva-skills`](https://github.com/canva-sdks/canva-skills) | Canva | **Apache License 2.0** | Optional Canva link editing & design feedback (`NOTICE` preserved) |

## Optional External Software & MCP Servers (Not Bundled)

These tools are installed separately by users under their own licenses:
* **Zotero Desktop & Local API** (AGPL-3.0, Corporation for Digital Scholarship)
* **Mendeley / EndNote / JabRef** (via `.bib` / `.ris` / CSL-JSON export)
* **`paper-search-mcp`**, **`zotero-mcp`**, **`notebooklm-mcp`**, **`openecon-data`**

> Note: In `v0.1.0-alpha`, no third-party skill code has been copied into this repository yet. This file documents the planned attribution contract for `v1.0.0`.

# Third-Party Notices & Attributions

`agy-skripsi-gent` combines original universal thesis orchestration, multi-template builders, and verification scripts authored by Adam Fadhlurahman (`@adamfadhlurahman`, **MIT License**, see [`LICENSE`](./LICENSE)) with permissive open-source agent skills licensed under **MIT**, **Apache License 2.0**, and **CC0 1.0 Universal**. Every upstream `LICENSE` and `NOTICE` file is preserved unmodified inside its component folder.

## Bundled Third-Party Skills

| Upstream Project | Author / Maintainer | License | Bundled Modules |
| :--- | :--- | :--- | :--- |
| [`adhiprib/humanizer-indonesia`](https://github.com/adhiprib/humanizer-indonesia) | Pribadi Mumpuni Adhi (`@adhiprib`) | **MIT License** | `.agents/skills/humanizer-indonesia/` |
| [`blader/humanizer`](https://github.com/blader/humanizer) | Siqi Chen (`@blader`) | **MIT License** | `.agents/skills/humanizer-english/` |
| [`K-Dense-AI/scientific-agent-skills`](https://github.com/K-Dense-AI/scientific-agent-skills) | K-Dense Inc. (`@K-Dense-AI`) | **MIT License** | `literature-review`, `scientific-visualization`, `scientific-writing`, `statistical-analysis` |
| [`WenyuChiou/ai-research-skills`](https://github.com/WenyuChiou/ai-research-skills) | Wenyu Chiou (`@WenyuChiou`) | **MIT License** | `gap-to-topic`, `research-design-helper`, `literature-triage-matrix`, `paper-review`, `paper-summarize`, `research-hub/references/` |
| [`JonasWeinert/EconAgentSkills`](https://github.com/JonasWeinert/EconAgentSkills) | Jonas Weinert (`@JonasWeinert`) | **CC0 1.0 Universal** | `.agents/AGENT_POLICY.md`, `research-ideation`, `lit-review-assistant`, `working-with-data`, `python-panel-data`, `r-econometrics`, `stata-data-cleaning`, `stata-regression`, `econ-visualization` |
| [`canva-sdks/canva-skills`](https://github.com/canva-sdks/canva-skills) | Canva | **Apache License 2.0** | `.agents/skills/canva-thesis-studio/` (`LICENSE` & `NOTICE` preserved) |

## Optional External Software & MCP Servers (Not Bundled)

* **Zotero Desktop & Local API** (AGPL-3.0, Corporation for Digital Scholarship)
* **Mendeley / EndNote / JabRef / Paperpile** (via `.bib` / `.ris` / CSL-JSON export)
* **`paper-search-mcp`**, **`zotero-mcp`**, **`mendeley-mcp`**, **`notebooklm-mcp`**, **`openecon-data`**

## External PDF Dependencies (Installed via pip, Not Bundled)
- `pdfplumber` (MIT License) for structured Markdown table extraction.
- `pypdf` (BSD-3-Clause License) as pure-Python fallback.
- `pymupdf` & optional `pymupdf4llm` (AGPL-3.0, Artifex Software) listed separately in `requirements-agpl-optional.txt` and invoked strictly as optional external user-installed Python packages (no AGPL source code is copied or vendored in this MIT repository).

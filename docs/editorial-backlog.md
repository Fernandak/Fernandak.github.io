# Editorial backlog / Backlog editorial (PORT-11)

All topics require equivalent PT-BR/EN text, public or synthetic sources, exact source and candidate SHAs, reproducible commands and limitations. Human review before merge/publication. No proprietary information, unsupported claims, or real credentials.

| ID | PT-BR / EN topic | Source and method | Limitation / status |
|---|---|---|---|
| ART-01 | Isolamento de testes / Test isolation | techManage PR #12, 2c6c9ec6b7f7208d984bb71800b8071e61ba7e80; CI review | Draft case; no production coverage claim |
| ART-02 | Contratos HTTP / HTTP contracts | ProductAPI #8, df0e5746e5c3f45ca61480f5c00afa2a2be35cde; isolated WireMock | Draft case; upstream simulated |
| ART-03 | Segurança MVC / MVC security | gerenciador #11, 9fe745c6302d6e4ab4e98fe9178acc44a14158c3; MockMvc and disposable DB | Draft case; no full authorization |
| ART-04 | Resiliência / Resilience | ProductAPI #8; timeout/error contracts | Draft case; no production SLA |
| ART-05 | Estoque idempotente / Idempotent stock | E-commerce #23, 35a893cd97dc9e5bd6eea2d99d990ab3f70e9f03; synthetic SQL/JPA replay | Planned; no full E2E |
| ART-06 | Precisão monetária / Exact money | E-commerce #22, 9f6b0acf6b77d5d0415bfe02eb564ac09e212f8e; decimal boundary tests | Planned; no historical reconciliation |
| ART-07 | Migrações / Migrations | E-commerce #23; disposable compatible and rejected fixtures | Planned; no production migration |
| ART-08 | Auditoria de dependências / Dependency audit | techManage #12; OSV/Trivy and build inventory | Planned; no zero-vulnerability claim |
| ART-09 | Recuperação lexical / Lexical retrieval | lab/retrieval-baseline; synthetic labels, overlap, TF-IDF and metrics | Implemented candidate; not LLM |
| ART-10 | Embeddings e RAG / Embeddings and RAG | Future fixed synthetic corpus; compare against ART-09 | Planned; model/version and evidence required |
| ART-11 | Segurança de agentes / Agent safety | Future offline synthetic tool authorization and prompt-injection fixtures | Planned; no external access |
| ART-12 | Decisões arquiteturais / Architectural decisions | Public draft ADRs; trade-off analysis | Planned; distinguish current/proposed |

Candidate results must be linked to exact CI SHA in the PR and issue. Review sources, methods, results and both translations before publication.

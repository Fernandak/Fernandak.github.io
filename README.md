# Fernanda Pereira Ferreira — portfolio / portfólio

Bilingual static portfolio (PT-BR and English) with the approved FPF executive monogram, shared CSS, accessible navigation and a local terminal inspired by the original site. See [governance](GOVERNANCE.md).

## Local preview / Prévia local

Run `python3 -m http.server 8000 --bind 127.0.0.1` in the repository root and visit http://127.0.0.1:8000/. Do not expose the development server publicly.

`python3 tools/validate_site.py` verifies static structure, language parity, local links, SEO alternates and absence of external runtime resources. `node --check js/site.js` verifies JavaScript syntax. Browser, accessibility and Lighthouse gates remain pending PORT-07/08/09. No dependencies or trackers are required. The original terminal implementation is preserved in Git history; the current site uses a bounded, non-executing local terminal without personal contact data.

- [ADR 0001](docs/adr/0001-static-mvp.md)
- [Proposed profile README](docs/profile/README.proposed.md) — draft for the separate empty profile repository; not published to that repository.

Case studies, articles, AI experiments and verified credentials are future work. No private project or confidential corporate data is included. Publication requires explicit human approval of the PR revision.

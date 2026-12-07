# ADR 0001 — Static bilingual MVP

**Status:** proposed for human review (DEC-013, PORT-03/04/10).

## Context
A public GitHub Pages site previously consisted of a terminal-style presentation. The approved identity is FPF executive, corporate technology, Portuguese/English. The first increment should be fast, accessible and maintainable without exposing private or unnecessary personal data.

## Decision
Use plain semantic HTML, shared CSS and small vanilla JS for the initial static MVP. PT and EN use the same section IDs; root is PT with canonical /pt-br/. No external fonts, trackers, dependencies or remote scripts. System fonts are an initial fallback pending separately approved local font assets. Preserve the terminal concept using fixed read-only commands, not the original contact-bearing script. Historical code remains in Git history. No user input is executed.

## Alternatives
Astro/TypeScript were proposed earlier and remain a viable evolution when case studies/articles require shared content templates and a build pipeline. For this initial two-language single-page MVP, introducing a build framework adds dependency and deployment overhead without a demonstrated need. Revisit when content duplication becomes a material maintenance risk.

## Consequences and validation
Simple Pages hosting and rollback by reviewed revert; manually maintained translations must stay in parity. Static tests and JS syntax checks do not prove WCAG conformance, browser behavior, performance or deployment success. Browser/CI/Lighthouse gates, articles, case studies, AI Lab content, local licensed fonts and profile first commit remain separate work.

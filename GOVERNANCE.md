# Governança adaptativa / Adaptive governance

DEC-011 — Política proposta para este repositório público. Em vigor após revisão e merge autorizado. Não concede acesso ou autorização sobre outros repositórios.

## Fluxo / Workflow
Issue → branch específica → implementação e testes → PR → revisão humana do SHA exato → merge autorizado → validação e encerramento. Não alterar a branch principal diretamente; sem auto-merge, publicação ou fechamento automático sem critérios comprovados. Não usar `Closes` em PR antes da validação final.

## Controles proporcionais / Risk-based controls
| Risco | Controles |
| --- | --- |
| Baixo | Issue simplificada, branch, PR, testes quando aplicáveis, revisão humana e rollback simples. |
| Médio | Issue detalhada, testes automatizados, análise de segurança, evidências e rollback. ADR quando aplicável. |
| Alto | Controles anteriores mais ADR para decisões arquiteturais, análise de ameaça e revisão humana explícita; credenciais reais sob custódia humana. |

## Prioridades / Priorities
P0: risco crítico (condicional quando a exposição/atividade não foi confirmada). P1: qualidade, segurança e funcionalidade prioritárias. P2: evolução planejada.

## Gates / Definition of done
Critérios de aceitação verificados; build e testes aplicáveis; análise de riscos; documentação; evidências com SHA; aprovação humana vinculada ao SHA; merge autorizado; validação posterior. Registre bloqueios e testes não executados. Não confunda resultados sintéticos com produção.

## Segurança / Security
Ambientes descartáveis, credenciais sintéticas, permissões mínimas, sem produção ou dados de clientes. Não publique segredos, dados pessoais, código privado ou detalhes exploráveis. Não reescreva histórico, não rotacione credenciais reais nem publique releases sem autorização. Versões e CVEs exigem evidência e avaliação de aplicabilidade.

## Reversão / Rollback
Antes do merge, abandonar o PR mantém a branch principal intacta. Após merge autorizado, propor revert em PR, com validação de impacto e aprovação humana. Não use force-push.

Esta política é documental; não constitui proteção de branch tecnicamente habilitada. A configuração de gates e CI é demanda posterior.

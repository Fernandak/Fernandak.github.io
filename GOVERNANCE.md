# Governan?a adaptativa / Adaptive governance

DEC-011 ? Pol?tica proposta para este reposit?rio p?blico. Em vigor ap?s revis?o e merge autorizado. N?o concede acesso ou autoriza??o sobre outros reposit?rios.

## Fluxo / Workflow
Issue ? branch espec?fica ? implementa??o e testes ? PR ? revis?o humana do SHA exato ? merge autorizado ? valida??o e encerramento. N?o alterar a branch principal diretamente; sem auto-merge, publica??o ou fechamento autom?tico sem crit?rios comprovados. N?o usar `Closes` em PR antes da valida??o final.

## Controles proporcionais / Risk-based controls
| Risco | Controles |
| --- | --- |
| Baixo | Issue simplificada, branch, PR, testes quando aplic?veis, revis?o humana e rollback simples. |
| M?dio | Issue detalhada, testes automatizados, an?lise de seguran?a, evid?ncias e rollback. ADR quando aplic?vel. |
| Alto | Controles anteriores mais ADR para decis?es arquiteturais, an?lise de amea?a e revis?o humana expl?cita; credenciais reais sob cust?dia humana. |

## Prioridades / Priorities
P0: risco cr?tico (condicional quando a exposi??o/atividade n?o foi confirmada). P1: qualidade, seguran?a e funcionalidade priorit?rias. P2: evolu??o planejada.

## Gates / Definition of done
Crit?rios de aceita??o verificados; build e testes aplic?veis; an?lise de riscos; documenta??o; evid?ncias com SHA; aprova??o humana vinculada ao SHA; merge autorizado; valida??o posterior. Registre bloqueios e testes n?o executados. N?o confunda resultados sint?ticos com produ??o.

## Seguran?a / Security
Ambientes descart?veis, credenciais sint?ticas, permiss?es m?nimas, sem produ??o ou dados de clientes. N?o publique segredos, dados pessoais, c?digo privado ou detalhes explor?veis. N?o reescreva hist?rico, n?o rotacione credenciais reais nem publique releases sem autoriza??o. Vers?es e CVEs exigem evid?ncia e avalia??o de aplicabilidade.

## Revers?o / Rollback
Antes do merge, abandonar o PR mant?m a branch principal intacta. Ap?s merge autorizado, propor revert em PR, com valida??o de impacto e aprova??o humana. N?o use force-push.

Esta pol?tica ? documental; n?o constitui prote??o de branch tecnicamente habilitada. A configura??o de gates e CI ? demanda posterior.

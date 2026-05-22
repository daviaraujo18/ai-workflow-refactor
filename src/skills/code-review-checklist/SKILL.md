---
name: code-review-checklist
description: >
  Checklist de revisão de código usado pelo Code Reviewer.
  Abrange funcionalidade, arquitetura, qualidade e segurança.
  Complementa a skill structural-conformity-checklist.
---

# Code Review Checklist

## Funcionalidade

- [ ] Critérios de aceite da tarefa atendidos?
- [ ] Edge cases cobertos?
- [ ] Fluxos alternativos tratados?

## Arquitetura

- [ ] Segue `architecture.md`?
- [ ] Boundaries de domínio respeitados?
- [ ] Não há vazamento de responsabilidade entre camadas?

## Qualidade

- [ ] Testes significativos (não apenas happy path)?
- [ ] Sem duplicação de código ou lógica?
- [ ] Nomes claros e consistentes com o domínio?
- [ ] Métodos curtos e com responsabilidade única?

## Segurança

- [ ] Dados sensíveis protegidos (PII, secrets)?
- [ ] Inputs validados e sanitizados?
- [ ] Autorização verificada em todas as ações sensíveis?
- [ ] SQL injection / XSS / CSRF protegidos?

## Itens Especializados

Aplicar também a skill **structural-conformity-checklist** para validação de FSM, transações e guards.

## Classificação de Apontamentos

| Tipo | Ícone | Ação |
|------|-------|------|
| Blocker | 🔴 | Deve ser corrigido antes de prosseguir |
| Sugestão de Melhoria | 🟡 | Correção recomendada (respeita `SUGGESTION_LEVEL`) |
| Sugestão de Qualidade | 🟠 | Débito técnico (respeita `SUGGESTION_LEVEL`) |
| Elogio | 🟢 | Boa prática identificada — registro opcional |

> Ver skill `service-level-config` para detalhes de `SUGGESTION_LEVEL`.

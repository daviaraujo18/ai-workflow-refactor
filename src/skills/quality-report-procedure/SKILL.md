---
name: quality-report-procedure
description: >
  Procedimento compartilhado para salvar relatórios de qualidade em docs/quality/
  e referenciá-los no iteration_N.md. Usado por Code Reviewer e Bug Finder.
---

# Quality Report Procedure

## Procedimento

1. **Salve o relatório em `[DOCS_PATH]quality/`** com o nome canônico:
   - Code Reviewer: `review_report_[ITERACAO]_[DEV].md`
   - Bug Finder: `bug_report_[ITERACAO]_[DEV].md`
2. **Referencie no `iteration_N.md`** — adicione seção `## 📋 Relatório de [Revisão / Bugs] — [Dev/Papel]` com link para o arquivo em `quality/`
3. **Atualize status das tarefas** no quadro de distribuição do `iteration_N.md`:
   - Aprovado: `✅ Implementado, ✅ Aprovado`
   - Rejeitado: `✅ Implementado, ❌ Rejeitado (B1, B2...)`
4. **Commit semântico** conforme skill `semantic-commit-convention`:
   - `docs: registra relatório de revisão no quality/review_report_[ITER]_[DEV].md`
   - `docs: registra relatório de bugs no quality/bug_report_[ITER]_[DEV].md`

## Metadados Obrigatórios (todo relatório)

```markdown
> **Branch:** [branch]
> **Data:** [data]
> **Propósito:** [descrição]
> **Tarefas revisadas/testadas:** [lista]
> **Arquivos alterados:** [lista]
```

## Seções por Tipo de Relatório

### Review Report (Code Reviewer)

| Seção | Conteúdo |
|-------|----------|
| Blockers (🔴) | Tabela: ID, descrição, tarefa(s) afetada(s), impacto |
| Sugestões (🟡) | Tabela: ID, descrição, tarefa(s) afetada(s) |
| Elogios (🟢) | Tabela: ID, elogio, tarefa(s) relacionadas |
| Ações Corretivas | Checklist do que precisa ser feito para desbloquear a entrega |

### Bug Report (Bug Finder)

| Seção | Conteúdo |
|-------|----------|
| Resumo | Tabela: métricas (cenários testados, bugs por severidade) |
| Bugs por Severidade | Relatório completo de cada bug (ver skill `bug-report-format`) |
| Cenários Testados (sem bugs) | Lista de cenários testados sem problemas |
| Veredito Final | Resumo e prioridade de correção |

## Regra

> **Não basta exibir o relatório no chat — ele deve persistir** tanto no arquivo de qualidade quanto na documentação da iteração. Sem ele, a rastreabilidade está incompleta.

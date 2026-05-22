---
name: semantic-commit-convention
description: >
  Convenção de commits semânticos para todo o projeto.
  Define prefixos, idioma e filosofia de commits atômicos.
---

# Semantic Commit Convention

## Prefixos

| Prefixo | Uso | Exemplo |
|---------|-----|---------|
| `feat:` | Nova funcionalidade | `feat: adiciona autenticação via OAuth` |
| `fix:` | Correção de bug | `fix: corrige validação de CPF duplicado` |
| `refactor:` | Refatoração sem mudança de comportamento | `refactor: extrai service object de importação` |
| `test:` | Adição ou correção de testes | `test: adiciona specs de edge case para desconto` |
| `docs:` | Atualização de documentação | `docs: atualiza memória do projeto (pasta inception)` |
| `chore:` | Tarefas de manutenção (deps, config) | `chore: atualiza Rails para 7.1` |
| `style:` | Formatação, sem mudança lógica | `style: remove trailing whitespace` |
| `ci:` | Configuração de CI/CD | `ci: adiciona step de lint no pipeline` |

## Idioma

- **Mensagens em pt-BR** (ou conforme definido no projeto)
- Mensagem no imperativo: "adiciona", "corrige", "remove" — não "adicionado", "corrigido"

## Filosofia

- **Um commit = uma ideia** — nunca agrupe mudanças não relacionadas
- **Commits atômicos** — cada commit deve deixar o projeto em estado funcional
- **Commits semânticos** — o prefixo comunica a intenção sem abrir o diff
- **Rastreabilidade** — referencie a tarefa quando relevante: `feat: implementa RF-05 (N.X)`

## Padrões Especiais

### Atualização de memória (_context.md)
```
docs: atualiza memória do projeto (pasta [nome])
```

### Relatório de qualidade
```
docs: registra relatório de revisão no quality/review_report_[ITER]_[DEV].md
docs: registra relatório de bugs no quality/bug_report_[ITER]_[DEV].md
```

### Entrega de rastreabilidade
```
feat: entrega tarefa N.X — [título curto]
```

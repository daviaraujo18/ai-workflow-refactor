---
name: source-code-delivery-protocol
description: >
  Protocolo de entrega de código-fonte: consolidação de execução paralela,
  padrões de commit, documentação pré-entrega, push & MR via git push options,
  e garantia de qualidade. Usado pelo Code Specialist e Orchestrator.
---

# Source Code Delivery Protocol — Entrega de Código-Fonte

## 1. Consolidação de Execução Paralela (Opcional)

Quando o desenvolvimento foi executado em paralelo via worktrees (conforme skill **parallel-execution**), a primeira etapa é consolidar o código.

> **PROIBIDO:** Merge automático ou local para `develop`.
> A consolidação ocorre **APENAS** na branch da demanda (`feature/demanda-[N]-[slug]`). A integração na `develop` é feita exclusivamente via MR após push.

1. Colete todas as branches de trilha: `feature/demanda-[N]-[trilha-id]`.
2. Faça merge de cada trilha **na branch da demanda** com `--no-ff`:
```bash
git checkout feature/demanda-[N]-[slug]
git merge --no-ff feature/demanda-[N]-trilha-a -m "merge: consolida trilha A na demanda [N]"
git merge --no-ff feature/demanda-[N]-trilha-b -m "merge: consolida trilha B na demanda [N]"
```
3. Resolva conflitos se houver, registrando no execution log.
4. Limpeza das trilhas locais:
```bash
git worktree remove ../[projeto]-trilha-a
git worktree remove ../[projeto]-trilha-b
git branch -d feature/demanda-[N]-trilha-a
git branch -d feature/demanda-[N]-trilha-b
```

## 2. Padrões de Commit

Com o código consolidado na branch da demanda, garanta que o histórico está aderente aos padrões.

- **Commits Convencionais:** Siga a skill **semantic-commit-convention**.
- **Commits Atômicos:** Agrupe as mudanças por tarefa. Evite "megacommits".
- **Referência:** Inclua o identificador da tarefa na mensagem do commit quando aplicável.

## 3. Documentação Pré-Entrega

Antes do push final, toda documentação de memória e progresso deve ser atualizada:

- **Plano de Iteração:** Atualize o status das tarefas no `docs/progress/iteration_N.md` (conforme skill **iteration-plan-format**).
- **Plano de Implementação:** Garanta que `docs/progress/implementation_plan.md` reflita o progresso atual (conforme skill **implementation-plan-format**).
- **Atualização de Memória:** Chame o **Summarizer** para atualizar os `_context.md` das pastas afetadas.
- **Verificação de Conclusão:** Se todas as tarefas da iteração foram finalizadas, marque o status da iteração como `finalizada`.

## 4. Execução da Entrega (Push & Merge Request)

Entrega e gestão de MR executadas **exclusivamente via comandos puros do Git** — **NUNCA utilize `glab` ou outras CLIs de terceiros**.

### Estratégia de Push
- Sempre faça push para a branch remota de rastreamento.
- Utilize opções de push do Git (`-o`) para gestão automatizada de MR.
- **PROIBIDO:** `glab mr create`, `glab mr update` ou qualquer CLI não-Git para gestão de MR.

> **Antes de executar o push**, verifique se já existe um MR aberto para a branch atual.
> - **MR não existe:** Use o **Cenário 1** (criação).
> - **MR já existe:** Use o **Cenário 2** (atualização).

### Cenário 1 — Criação de MR (primeira entrega da branch)

Use `\n` para quebras de linha na descrição, envolta em `$'...'` (strings ANSI-C do bash):

```bash
git push origin feature/demanda-[N]-[slug]:feature/demanda-[N]-[slug] \
  -o merge_request.create \
  -o merge_request.target=develop \
  -o merge_request.title="[Título da entrega]" \
  -o merge_request.description=$'## Resumo da entrega\n\n### Seção\n- [x] Item concluído\n- [ ] Item pendente'
```

### Cenário 2 — Atualização de MR existente (entregas subsequentes)

**NÃO** envie `merge_request.create` nem `merge_request.title`. A `description` **NÃO deve ser substituída** — apenas acrescente (append) as novas mudanças:

```bash
git push origin feature/demanda-[N]-[slug]:feature/demanda-[N]-[slug] \
  -o merge_request.target=develop \
  -o merge_request.description=$'\n\n---\n\n## 🔄 Atualização — [Data/Hora da entrega]\n\n### Novas mudanças realizadas nesta entrega\n- [x] [Descrição da mudança 1]\n- [x] [Descrição da mudança 2]\n\n### Status atualizado das tarefas\n- [x] **N.X** Título da tarefa (pontos)\n\n### Observações\n[Qualquer nota relevante sobre esta entrega específica]'
```

> **Template de Append:** Sempre inicie a descrição com `\n\n---\n\n` para separar as entregas, seguido do cabeçalho `## 🔄 Atualização — [Data/Hora]`.

### Template de Descrição do MR

```markdown
## Resumo da entrega
[Descrição concisa do que este MR consolida]

### 🧑‍💻 Dev N (Papel) — X Pontos
- [x] **N.X** Título da tarefa (pontos)
- [x] **N.X.1** Subtarefa concluída
- [x] **N.X.2** Subtarefa concluída
- [ ] **N.X.3** Subtarefa pendente
- [ ] **N.Y** Tarefa pendente (pontos) [Depende de N.Z]

### Correção de bugs
- [x] Descrição do bug corrigido 1
- [x] Descrição do bug corrigido 2

### Checklist de Qualidade
- [x] Testes de regressão validados
- [x] Memória do projeto atualizada pelo Summarizer
- [x] Protocolo de desenvolvimento incluído na governança
```

### Regras de Gestão de MR

> **Merge automático PROIBIDO.** A branch `develop` **NUNCA** deve receber merge direto. Toda entrega deve passar por MR para revisão humana e aprovação do pipeline CI/CD.

- **Branch Alvo:** `develop`, a menos que instruído de outra forma.
- **Via Obrigatória:** Entrega na `develop` só via MR criado por `git push -o merge_request.create`. Nunca via merge local.
- **Preservação de Conteúdo:** Em MRs existentes, apenas append — nunca sobrescrever a descrição.
- **Preservação de Título:** Em MRs existentes, o título **NUNCA** deve ser alterado via push options.

## 5. Garantia de Qualidade

- Assegure-se de que o pipeline de CI/CD é acionado corretamente após a entrega.
- Nenhum código com "WIP", `TODO:` esquecidos na revisão final, ou logs de debug soltos na entrega final.
- O Execution Log deve ser anexado ao MR em todas as entregas multi-tarefa (ver skill **parallel-execution**).

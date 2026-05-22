---
name: parallel-execution
description: >
  Skill de execução paralela com worktrees. Quando o iteration_N.md contém
  2+ tarefas independentes, esta skill coordena o isolamento, dispatch,
  monitoramento, merge-back e limpeza. Pode ser sugerida pelo Orchestrator
  ou invocada diretamente pelo dev.
---

# Parallel Execution — Execução Paralela com Worktrees

## Quando usar

- O `iteration_N.md` contém **2+ tarefas independentes** que podem ser paralelizadas.
- O Orchestrator identificou esta situação e sugeriu o uso desta skill.
- O dev pode invocá-la diretamente a qualquer momento.

> **Obrigatório** para demandas com 3+ tarefas independentes. Não usar é violação do Protocolo de Saúde do Sistema.

## 1. Análise do Critical Path

1. **Ler** o `iteration_N.md` e extrair o grafo de dependências entre tarefas.
2. **Classificar** as tarefas em:
   - **Críticas:** fazem parte do caminho crítico (sequencial obrigatório).
   - **Independentes:** podem ser executadas em paralelo sem dependências entre si.
   - **Dependentes:** aguardam conclusão de outra tarefa para iniciar.
3. **Determinar o nível de paralelismo máximo** baseado no número de tarefas independentes.

> **Regra de Ouro:** Nunca paralelize tarefas que compartilham o mesmo arquivo ou recurso mutável sem mecanismo de lock explícito.

## 2. Preparação de Worktrees

### Convenção de Nomenclatura

- **Branch original (demanda):** `feature/demanda-[N]-[slug]`
- **Worktree da trilha paralela:** `../[nome-do-projeto]-[trilha-id]`
- **Branch da trilha:** `feature/demanda-[N]-[trilha-id]`

### Procedimento

```bash
# 1. Garantir que a branch original existe e está atualizada
git checkout feature/demanda-[N]-[slug]
git pull origin feature/demanda-[N]-[slug]

# 2. Para cada trilha paralela identificada:
git worktree add ../[nome-do-projeto]-[trilha-id] feature/demanda-[N]-[slug]
cd ../[nome-do-projeto]-[trilha-id]
git checkout -b feature/demanda-[N]-[trilha-id]

# 3. Registrar worktree no Execution Log
```

> **IMPORTANTE:** Cada subagente recebe como `workdir` o caminho absoluto do seu worktree isolado. Nenhum subagente deve operar no diretório original durante a execução paralela.

## 3. Dispatch Paralelo de Subagentes

O coordenador deve usar a ferramenta `task` múltiplas vezes em uma única resposta para disparar os subagentes simultaneamente.

### Parâmetros Obrigatórios por Subagente

| Parâmetro | Valor |
|-----------|-------|
| `subagent_type` | Persona adequada (ex: `code-specialist`) |
| `workdir` | Caminho absoluto do worktree isolado |
| `prompt` | Tarefa específica do `iteration_N.md` + contexto completo |
| `description` | Identificador curto da trilha |

### Restrições para Subagentes Paralelos

- ❌ **NÃO** fazer merge entre branches de trilha.
- ❌ **NÃO** modificar arquivos fora do escopo da tarefa atribuída.
- ✅ Fazer **commits atômicos** conforme a skill **source-code-delivery-protocol**.
- ✅ Reportar status completo no retorno.

## 4. Monitoramento e Coleta

O coordenador deve aguardar o retorno de **todos** os `task_ids` antes de prosseguir.

### Status de Trilha

| Status | Significado | Ação do Coordenador |
|--------|-------------|---------------------|
| ✅ Sucesso | Subagente concluiu sem erros | Prosseguir para merge-back |
| ❌ Falha | Subagente reportou erro ou exceção | Reexecutar trilha (máx 3 tentativas) |
| 🔄 Incompleto | Subagente não finalizou | Verificar logs e decidir retry ou split |

### Registro no Execution Log

Para cada trilha, registrar:

- Task ID retornado pela ferramenta `task`
- Tempo de execução (início e fim)
- Commits gerados
- Status final

## 5. Merge-Back Consolidado

Após todas as trilhas concluídas com sucesso, consolidar **APENAS na branch da demanda**.

> **PROIBIDO:** Merge automático para `develop`. Toda entrega deve ser via Merge Request para revisão humana obrigatória.

### Passo a Passo

```bash
# 1. Retornar ao diretório original
cd /caminho/do/projeto-original

# 2. Garantir que está na branch original da demanda
git checkout feature/demanda-[N]-[slug]

# 3. Para cada trilha paralela, fazer merge NA BRANCH DA DEMANDA:
git merge --no-ff feature/demanda-[N]-[trilha-id] -m "merge: consolida trilha [trilha-id] na demanda [N]"

# 4. Em caso de conflitos:
# - Resolver manualmente (preferencialmente pelo coordenador)
# - Se conflito for complexo, delegar ao subagente que modificou o arquivo
# - Registrar conflito no Execution Log

# 5. Push da branch consolidada da demanda
git push origin feature/demanda-[N]-[slug]

# 6. CRIAR MR via git push options (NUNCA fazer merge local para develop):
git push origin feature/demanda-[N]-[slug]:feature/demanda-[N]-[slug] \
  -o merge_request.create \
  -o merge_request.target=develop \
  -o merge_request.title="[Título da entrega]" \
  -o merge_request.description="## Resumo da entrega\n..."
```

### Resultado

- Todos os commits atômicos das trilhas paralelas são preservados no histórico.
- A branch original contém o trabalho consolidado.
- Commits agrupados por item de implementação (rastreabilidade mantida).

## 6. Limpeza de Worktrees

Após consolidação e push bem-sucedidos:

```bash
# Para cada worktree temporário:
git worktree remove ../[nome-do-projeto]-[trilha-id]
git branch -d feature/demanda-[N]-[trilha-id]
```

> **ATENÇÃO:** Só remova worktrees após confirmar que o push foi bem-sucedido e o MR está criado.

## 7. Execution Log

Ao final de todo o ciclo, chame o **Summarizer** para atualizar os `_context.md` das pastas afetadas e anexar o `execution_log_[demanda].md` ao MR como evidência.

### Template do Execution Log

```markdown
# Execution Log — [Identificador da Demanda]

> Gerado em: [ISO 8601] | Coordenador: [Agente] | Demanda: [N.X–N.Y / Feature]

---

## Resumo Executivo

| Métrica | Valor |
|---------|-------|
| Tarefas Totais | N |
| Trilhas Paralelas | N |
| Trilhas Sequenciais | N |
| Tempo Total Estimado | HH:MM |
| Tempo Total Real | HH:MM |
| Status Final | ✅ Concluído / ❌ Falha Parcial / 🔄 Em Andamento |

---

## Sessões de Execução

### Sessão [N] — [Agente] — [Trilha/Sequencial]

- **Data/Hora Início:** [ISO 8601]
- **Data/Hora Fim:** [ISO 8601]
- **Task ID (subagente):** [task_id da ferramenta `task`]
- **Branch/Worktree:** `feature/demanda-[N]-[trilha-id]` / `/caminho/absoluto`
- **Tarefa:** [N.X — Título da tarefa no iteration_N.md]
- **Status:** ✅ Sucesso / ❌ Falha / 🔄 Incompleto
- **Commits:**
  - `[hash]` `tipo: descrição (pt-BR)`
  - `[hash]` `tipo: descrição (pt-BR)`
- **Artefatos Criados/Modificados:**
  - `caminho/arquivo.rb`
  - `caminho/arquivo_spec.rb`
- **Insumos Utilizados:**
  - `docs/progress/iteration_N.md`
  - `docs/inception/specification.md`
- **Observações:** [qualquer anomalia, débito técnico, ou decisão tomada]

---

## Grafo de Dependências Executado

```
[Trilha A] ──► [Trilha B]
  │
  └──► [Trilha C] ──► [Sequencial D]
```

---

## Conflitos de Merge

| Trilha Origem | Trilha Destino | Arquivo | Resolução | Responsável |
|---------------|----------------|---------|-----------|-------------|
| A | B | `app/models/x.rb` | Mantido A | [Agente] |

---

## Débitos Técnicos Identificados

- **[ID]:** [descrição] — registrado por [Agente] em [data]

---

## Checklist de Fechamento

- [ ] Todas as trilhas concluídas com sucesso
- [ ] Merge-back realizado na branch original
- [ ] Commits atômicos preservados
- [ ] Worktrees removidos
- [ ] `_context.md` atualizado pelo Summarizer
- [ ] MR criado/atualizado com execution log anexado
- [ ] CI/CD passando

---

> Este log é a fonte de verdade para auditoria de execução multi-agente.
```

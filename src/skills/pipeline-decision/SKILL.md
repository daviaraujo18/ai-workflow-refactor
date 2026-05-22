---
name: pipeline-decision
description: >
  Tabela de decisão do pipeline AI Workflow. Dado o estado atual do projeto,
  identifica o próximo agente e fornece o template de delegação. Usada pelo
  Orchestrator e por qualquer agente que precise decidir o próximo passo.
---

# Pipeline Decision

## Lógica de Decisão

| # | Situação | Próximo agente | Comando |
|---|----------|---------------|---------|
| 1 | Sem PRD nem inception/ preenchido | Brainstorm | `/brainstorm` |
| 2 | PRD existe, _context.md desatualizado | Summarizer | `/summarizer` |
| 3 | PRD Ok, sem Plano de Implementação | Project Planner | `/project-planner` |
| 4 | Plano de Implementação Ok, sem Plano de Iteração atual | Sprint Planner | `/sprint-planner` |
| 5 | Plano de Iteração com **1 tarefa** pendente | Code Specialist | `/code-specialist` |
| 6 | Plano de Iteração com **2+ tarefas** pendentes | Orchestrator (Block Coordinator) | `/orchestrator coordene execução paralela do bloco [N.X-N.Y]` |
| 7 | Código entregue, sem review | Code Reviewer | `/code-reviewer` |
| 8 | Review aprovado (limpo ou com débitos anotados) | Bug Finder | `/bug-finder` |
| 9 | Review com sugestões (melhoria) ou rejeitado (blockers) [SUGGESTION_LEVEL=1] | Code Specialist (corrigir blockers + sugestões) | `/code-specialist` |
| 10 | Review com sugestões (melhoria) [SUGGESTION_LEVEL=2] | Code Specialist (corrigir tudo) | `/code-specialist` |
| 11 | Review com apenas débitos técnicos [SUGGESTION_LEVEL=2] | CTO (registrar débitos) | `/cto` |
| 12 | Bug Finder: bugs Crítico/Alto [BUG_LEVEL=1] | Code Specialist (corrigir) | `/code-specialist` |
| 13 | Bug Finder: bugs Crítico/Alto/Médio/Baixo [BUG_LEVEL=2] | Code Specialist (corrigir todos) | `/code-specialist` |
| 14 | Bug Finder: apenas Médio/Baixo ou limpo [BUG_LEVEL=1] | CTO (plano documental) | `/cto` |
| 15 | Bug Finder: limpo [BUG_LEVEL=2] | CTO (plano documental) | `/cto` |
| 16 | CTO finalizou atualizações | Summarizer (atualizar contexto) | `/summarizer` |
| 17 | Contexto sumarizado (pós-documentação) | Code Specialist (rastreabilidade) | `/code-specialist` |
| 18 | Rastreabilidade concluída (tarefa ✅) | Summarizer (atualizar memória) | `/summarizer` |
| 19 | Contexto sumarizado (pós-tarefa concluída) | Orchestrator (próximo passo) | `/orchestrator` |
| 20 | 3+ sprints sem Guardian | Summarizer (ciclo completo) | `/summarizer` |

---

## Regras de Delegação por Resultado

### Code Reviewer — Sugestões

Ver skill **service-level-config** para definições completas de `SUGGESTION_LEVEL`.

- Se `SUGGESTION_LEVEL=1` (padrão):
  - Sugestões de melhoria → **Code Specialist** atende
  - Sugestões de débito técnico aceitável → **CTO** registra no `iteration_N.md`
- Se `SUGGESTION_LEVEL=2`:
  - **Todas** as sugestões (melhoria e qualidade) → **Code Specialist** atende
  - Apenas débito técnico explícito → **CTO** registra

### Bug Finder — Bugs por Severidade

Ver skill **service-level-config** para definições completas de `BUG_LEVEL`.

- Se `BUG_LEVEL=1` (padrão):
  - **Crítico** ou **Alto** → **Code Specialist** corrige imediatamente
  - **Médio**, **Baixo**, **Info** → registrar como Débito Técnico no `iteration_N.md`
- Se `BUG_LEVEL=2`:
  - **Todos** os bugs (Crítico, Alto, Médio, Baixo) → **Code Specialist** corrige

### Convocação do Bug Finder

- **Padrão:** após Code Review aprovado sem blockers
- **Extraordinária:** pode ser convocado a qualquer momento pelo dev

---

## Templates de Delegação Automática

Após identificar o passo atual, delegue automaticamente ao próximo agente usando a ferramenta `task`. Não apenas sugira — execute.

### 1. Sem PRD nem inception/ preenchido → Brainstorm

```bash
/task subagent_type=brainstorm prompt="Conduza a sessão de descoberta para [projeto/feature]. Preencha inception/ e gere o PRD"
```

### 2. PRD existe, _context.md desatualizado → Summarizer

```bash
/task subagent_type=summarizer prompt="Atualize os _context.md das pastas: [lista]. Fontes: [arquivos originais]"
```

### 3. PRD Ok, sem Plano de Implementação → Project Planner

```bash
/task subagent_type=project-planner prompt="Monte o Plano de Implementação baseado no PRD: docs/inception/prd_[feature].md"
```

### 4. Plano de Implementação Ok, sem Plano de Iteração → Sprint Planner

```bash
/task subagent_type=sprint-planner prompt="Detalhe a Sprint N do Plano de Implementação em iteration_N.md. Insumos: docs/progress/implementation_plan.md + docs/progress/_context.md"
```

### 5. 1 tarefa pendente → Code Specialist

```bash
/task subagent_type=code-specialist prompt="Inicialize a branch seguindo a skill task-initialization-protocol e implemente a tarefa N.X: [título]. Leia: docs/progress/iteration_N.md + docs/progress/_context.md"
```

### 6. 2+ tarefas pendentes → Block Coordinator (skill parallel-execution)

Sugira ao dev o uso da skill **parallel-execution**. Se aceito:

```bash
/task subagent_type=code-specialist workdir=/caminho/worktree-a prompt="Execute a trilha A seguindo os protocolos de inicialização e implemente a tarefa N.X: [título]. Leia: docs/progress/iteration_N.md"
/task subagent_type=code-specialist workdir=/caminho/worktree-b prompt="Execute a trilha B seguindo os protocolos de inicialização e implemente a tarefa N.Y: [título]. Leia: docs/progress/iteration_N.md"
```

### 7. Código entregue, sem review → Code Reviewer

```bash
/task subagent_type=code-reviewer prompt="Revise a implementação da tarefa N.X: [descrição]. Diff: [arquivos]"
```

### 8. Review aprovado (sem blockers) → Bug Finder

```bash
/task subagent_type=bug-finder prompt="Teste adversarialmente a feature [nome] focando em edge cases e segurança. Código em: [branch/arquivos]"
```

### 9. Review com blockers/sugestões [SUGGESTION_LEVEL=1] → Code Specialist

```bash
/task subagent_type=code-specialist prompt="Corrija os apontamentos (blockers/melhorias) listados na revisão: [lista]. Branch: [branch]"
```

### 10. Review com sugestões [SUGGESTION_LEVEL=2] → Code Specialist

```bash
/task subagent_type=code-specialist prompt="Corrija todos os apontamentos da revisão (blockers, sugestões de melhoria e qualidade): [lista]. Branch: [branch]"
```

### 11. Review com apenas débitos [SUGGESTION_LEVEL=2] → CTO

```bash
/task subagent_type=cto prompt="Registre os débitos técnicos identificados na revisão da tarefa N.X. Branch: [branch]"
```

### 12. Bug Finder: bugs Crítico/Alto [BUG_LEVEL=1] → Code Specialist

```bash
/task subagent_type=code-specialist prompt="Corrija os bugs [IDs] (Crítico/Alto) identificados pelo Bug Finder na feature [nome]. Branch: [branch]"
```

### 13. Bug Finder: todos os bugs [BUG_LEVEL=2] → Code Specialist

```bash
/task subagent_type=code-specialist prompt="Corrija todos os bugs [IDs] (Crítico/Alto/Médio/Baixo) identificados pelo Bug Finder na feature [nome]. Branch: [branch]"
```

### 14-15. Bug Finder: sem bugs críticos → CTO

```bash
/task subagent_type=cto prompt="Apresente o plano de atualização documental para a tarefa [N.X] concluída. [Nenhum bug pendente / Débitos anotados]. Branch: [branch]"
```

### 16. CTO finalizou atualizações → Summarizer

```bash
/task subagent_type=summarizer prompt="Atualize os _context.md das pastas afetadas pela documentação: [lista]. Fontes: [arquivos originais]"
```

### 17. Contexto sumarizado (pós-documentação) → Code Specialist

```bash
/task subagent_type=code-specialist prompt="Execute o fechamento e rastreabilidade da tarefa N.X (commits atômicos + Push/MR)"
```

### 18. Rastreabilidade concluída → Summarizer

```bash
/task subagent_type=summarizer prompt="Atualize a memória do projeto: _context.md das pastas afetadas pela entrega concluída. Fontes: [arquivos]"
```

### 19. Contexto sumarizado (pós-tarefa) → Orchestrator

```bash
/task subagent_type=orchestrator prompt="Avalie o estado do projeto após a conclusão da tarefa N.X. Decida o próximo passo."
```

### 20. 3+ sprints sem Guardian → Summarizer

```bash
/task subagent_type=summarizer prompt="Execute ciclo Guardian completo: sumarize todas as pastas do projeto. Fontes: docs/"
```

> **IMPORTANTE:** Se a delegação for para execução paralela (Block Coordinator), invoque múltiplos `task` simultaneamente em uma única resposta.

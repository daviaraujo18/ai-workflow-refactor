---
name: task-initialization-protocol
description: >
  Protocolo de inicialização de tarefa: sincronização de ambiente (develop),
  criação de branch de demanda via git-flow, e preparação para execução paralela
  com worktrees quando aplicável. Usado pelo Code Specialist antes de qualquer
  implementação.
---

# Task Initialization Protocol — Inicialização de Tarefa

## 1. Sincronização de Ambiente (Develop)

O desenvolvimento **DEVE SEMPRE começar a partir da branch `develop` atualizada**. Nenhuma demanda deve ser iniciada a partir de outras branches em andamento.

```bash
git checkout develop
git pull origin develop
```

## 2. Criação da Branch de Demanda

Todas as novas demandas (features, correções ou tarefas de iteração) devem ser desenvolvidas em uma branch isolada utilizando o padrão `git-flow`.

- **Convenção de Nomenclatura:** Nome em formato **slug** (letras minúsculas, sem caracteres especiais, hifens em vez de espaços). Prefixar com o número da demanda se aplicável.
- **Estilo:** Curto e objetivo.

```bash
git flow feature start demanda-[N]-[slug]
```

## 3. Preparação para Execução Paralela (quando aplicável)

Se a demanda contiver **3+ tarefas independentes** no `iteration_N.md`, o coordenador deve preparar worktrees antes de delegar aos subagentes. Ver skill **parallel-execution** para o procedimento completo.

### Convenção de Worktree

- **Diretório original:** `/caminho/do/projeto`
- **Worktree da trilha:** `/caminho/do/projeto-[trilha-id]` (diretório irmão)
- **Branch da trilha:** `feature/demanda-[N]-[trilha-id]`

### Procedimento

```bash
# 1. Garantir branch original atualizada
git checkout feature/demanda-[N]-[slug]
git pull origin feature/demanda-[N]-[slug]

# 2. Para cada trilha paralela:
git worktree add ../[projeto]-[trilha-id] feature/demanda-[N]-[slug]
cd ../[projeto]-[trilha-id]
git checkout -b feature/demanda-[N]-[trilha-id]

# 3. Cada subagente receberá como workdir o caminho do seu worktree
```

> **IMPORTANTE:** Worktrees são obrigatórios para execução paralela. Nunca dispare subagentes simultâneos no mesmo working directory.

## 4. Execução do Desenvolvimento

Assim que a branch da funcionalidade for inicializada, continue todo o trabalho dentro dessa branch.

- Siga os padrões de codificação e arquitetura do projeto (ver skill **development-protocol**).
- Certifique-se de que todas as operações git sejam realizadas via console para auditabilidade.
- Se estiver operando dentro de um worktree, faça commits normalmente — o git worktree compartilha o mesmo repositório.

---

> Aderir estritamente ao modelo `git-flow` é obrigatório. Iniciar o desenvolvimento na branch errada é violação do Protocolo de Saúde do Sistema.

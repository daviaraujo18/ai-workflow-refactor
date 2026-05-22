# AI Workflow — Motor de Governança e Inteligência

Framework de automação de fluxo de trabalho para desenvolvimento de software assistido por IA. Atua como o **Source of Truth (SoC)** para a operação de agentes, garantindo inteligência operacional centralizada, agnóstica e escalável.

## 🎯 Objetivo

O **AI Workflow** define um pipeline de **9 agentes especializados** coordenados por um **Orchestrator**, com procedimentos operacionais extraídos em **22 skills reutilizáveis**. Toda delegação passa pelo Orchestrator — nenhum agente chama outro diretamente.

## 🛠️ Como Configurar

Para configurar o AI Workflow em um novo projeto:

1. Clone este repositório como um diretório oculto (ex: `.ai-workflow`):
```bash
git clone <URL_DO_REPOSITORIO> .ai-workflow
```
2. Execute o script de configuração:
```bash
./.ai-workflow/setup.sh
```
*Ou via Python diretamente:*
```bash
python3 .ai-workflow/src/scripts/setup_ai_workflow.py
```
3. O script solicitará:
- Qual ferramenta você deseja configurar (**OpenCode**, **Antigravity**, etc.).
- O diretório de documentação (padrão: `docs/`).
- A estratégia de geração de documentação (Ignorar, Sobrescrever ou Atualizar).
- O nível de atendimento de sugestões do Code Review — **SUGGESTION_LEVEL**:
  `1` (apenas Blockers) ou `2` (Blockers + Sugestões + Qualidade) — padrão: `1`.
- O nível de correção de bugs do Bug Finder — **BUG_LEVEL**:
  `1` (apenas Críticos/Altos) ou `2` (Críticos/Altos/Médio/Baixo) — padrão: `1`.

O script criará links simbólicos para agentes, comandos e skills, configurará o `AGENTS.md` na raiz do projeto e atualizará o `.gitignore` automaticamente.

## Estrutura do Repositório (Source of Truth)

```plaintext
ai-workflow/
├── src/
│   ├── agents/            # 9 agentes — identidade + comportamento ("o que faz")
│   ├── commands/          # Comandos slash (/implement, /review, etc.)
│   ├── skills/            # 22 skills — procedimentos ("como faz")
│   ├── templates/         # Templates de documento (scaffolds com placeholders)
│   │   ├── analysis/      # Domínios, entidades e fluxos
│   │   ├── governance/    # Protocolos de referência (system-health-protocol)
│   │   ├── inception/     # Architecture, Specification, Vision, PRD
│   │   ├── progress/      # Implementation Plan, Iteration Plan, Retrospectiva
│   │   ├── quality/       # Plano de Verificação
│   │   └── AGENTS.md      # Template do arquivo-âncora do projeto
│   └── scripts/           # Scripts de automação e setup
│       ├── adapters/      # Lógica de integração (OpenCode, Antigravity, Claude Code)
│       ├── utils.py       # Funções auxiliares
│       └── setup_ai_workflow.py  # Orquestrador principal
├── setup.sh               # Atalho para execução do setup
└── README.md
```

## 👥 Agentes e Responsabilidades

O fluxo segue o princípio: **Agente = identidade + comportamento**; **Skill = procedimento**. Todo agente (exceto Orchestrator) reporta ao Orchestrator ao concluir.

| Agente | Papel | Skills principais |
|--------|-------|-------------------|
| **Orchestrator** | Avalia estado, decide próximo agente, coordena paralelismo | `pipeline-decision`, `boot-protocol`, `guardian-trigger` |
| **Brainstorm** | Facilita descoberta, levanta requisitos, estrutura PRD | `project-discovery`, `feature-discovery`, `boot-protocol` |
| **Summarizer** | Comprime contexto em `_context.md` (máx 800 palavras) | `context-md-format`, `boot-protocol` |
| **Project Planner** | Planeja visão macro: roadmap, épicos, Gantt | `implementation-plan-format`, `estimation-scale`, `boot-protocol` |
| **Sprint Planner** | Detalha UMA sprint em tarefas atômicas | `iteration-plan-format`, `estimation-scale`, `boot-protocol` |
| **Code Specialist** | Implementa código + testes, commits semânticos | `task-initialization-protocol`, `development-protocol`, `source-code-delivery-protocol`, `semantic-commit-convention`, `service-level-config` |
| **Code Reviewer** | Revisa qualidade, arquitetura e segurança | `code-review-checklist`, `structural-conformity-checklist`, `service-level-config`, `quality-report-procedure` |
| **Bug Finder** | Testa adversarialmente, expõe edge cases | `adversarial-testing-strategy`, `structural-conformity-checklist`, `bug-report-format`, `quality-report-procedure` |
| **CTO** | Líder técnico, atualização documental, ADRs, guardião do AI Workflow | `boot-protocol` |

> **🚫 Nenhum agente altera arquivos do AI Workflow** — qualquer necessidade de mudança no `.ai-workflow/` é sinalizada ao Orchestrator, que delega ao CTO.

## 🔄 Fluxo de Trabalho (Pipeline)

```mermaid
stateDiagram-v2
direction TB

[*] --> Orchestrator

Orchestrator --> Brainstorm : Sem PRD
Brainstorm --> Orchestrator : Reporta conclusão

Orchestrator --> Project_Planner : Plano Macro
Project_Planner --> Orchestrator : Reporta conclusão

Orchestrator --> Sprint_Planner : Detalha Sprint
Sprint_Planner --> Orchestrator : Reporta conclusão

Orchestrator --> Code_Specialist : Implementa tarefa
Code_Specialist --> Orchestrator : Reporta conclusão

Orchestrator --> Code_Reviewer : Revisa entrega
Code_Reviewer --> Orchestrator : Reporta conclusão

Orchestrator --> Bug_Finder : Testa adversarialmente
Bug_Finder --> Orchestrator : Reporta conclusão

Orchestrator --> CTO : Atualização documental
CTO --> Orchestrator : Reporta conclusão

Orchestrator --> Summarizer : Atualiza _context.md
Summarizer --> Orchestrator : Reporta conclusão
```

> **Regra de ouro:** Todo agente reporta ao Orchestrator. O Orchestrator usa a skill `pipeline-decision` para decidir o próximo passo.

## 🧩 Skills (22)

Skills encapsulam procedimentos operacionais reutilizáveis. Agentes referenciam skills em vez de duplicar instruções inline.

| Skill | Descrição | Quando usar |
|-------|-----------|-------------|
| `boot-protocol` | Leitura hierárquica de `_context.md` e fallbacks | Ao iniciar qualquer sessão de agente |
| `pipeline-decision` | Tabela de decisão do pipeline + templates de delegação | Orchestrator decide o próximo passo |
| `parallel-execution` | Execução paralela com worktrees, dispatch e merge-back | 2+ tarefas independentes no iteration_N.md |
| `project-discovery` | Descoberta completa para projetos novos | Brainstorm em projeto sem documentação |
| `feature-discovery` | Descoberta de feature em projeto existente | Brainstorm em projeto com inception/ preenchido |
| `auto-delegation` | Reporte de resultado ao Orchestrator que chamou | Todo agente (exceto Orchestrator) ao concluir |
| `delivery-format` | Formato canônico de entrega (padrão, Brainstorm, Orchestrator) | Todo agente ao emitir relatório |
| `semantic-commit-convention` | Prefixos, idioma e filosofia de commits atômicos | Ao fazer qualquer commit |
| `quality-report-procedure` | Salvamento de relatórios em docs/quality/ | Code Reviewer e Bug Finder ao salvar relatórios |
| `context-md-format` | Formato canônico dos `_context.md` | Summarizer ao gerar; boot-protocol ao consumir |
| `structural-conformity-checklist` | Checklist de FSM, transações, guards e exceções | Code Reviewer e Bug Finder |
| `code-review-checklist` | Checklist de funcionalidade, arquitetura, qualidade e segurança | Code Reviewer ao revisar código |
| `adversarial-testing-strategy` | Metodologia de testes adversariais (4 categorias de ataque) | Bug Finder ao planejar e executar testes |
| `service-level-config` | Definições de SUGGESTION_LEVEL e BUG_LEVEL | Code Specialist, Orchestrator |
| `iteration-plan-format` | Formato canônico do iteration_N.md | Sprint Planner ao gerar; agentes ao ler/escrever |
| `implementation-plan-format` | Formato canônico do implementation_plan.md | Project Planner ao gerar |
| `bug-report-format` | Formato canônico de registro de bug individual | Bug Finder ao reportar cada bug |
| `estimation-scale` | Escala de pontos (1/2/3/5/8) e regra de quebra | Sprint Planner ao estimar tarefas |
| `development-protocol` | Ciclo de dev, padrões de código, padrões de teste, DoD | Code Specialist durante implementação |
| `source-code-delivery-protocol` | Push & MR via git push options, doc pré-entrega | Code Specialist e Orchestrator ao entregar código |
| `task-initialization-protocol` | Sincronização develop, branch via git-flow, worktrees | Code Specialist antes de qualquer implementação |
| `guardian-trigger` | Gatilhos de entropia, ações de estabilização, regra 3-5 sprints | Orchestrator ao detectar entropia |

## 🚦 Portões de Governança (Gates)

1. **PRD Enforcement Gate:** Nenhuma implementação pode ser iniciada sem um PRD validado em `docs/inception/`.
2. **Certificação de Rastreabilidade:** Após aprovação técnica, o Code Specialist deve realizar agrupamento de **Commits Atômicos** (skills `semantic-commit-convention` + `source-code-delivery-protocol`).
3. **Sincronia de Memória:** Antes de cada MR, o Summarizer atualiza os `_context.md` (skill `context-md-format`).

## 🏗️ Arquitetura de Gestão (SoC)

- **Repositório de Gestão (`.ai-workflow`):** Contém agentes, skills, comandos e templates (Inteligência).
- **Repositório da Aplicação:** Contém o código, arquitetura e progresso (Produto).
- **Projeção de Memória:** O Summarizer projeta a inteligência em `_context.md` dentro do projeto, servindo como "cache de contexto" para os agentes em tempo de execução.

## Adapters e Portabilidade

O AI Workflow utiliza o padrão **Adapter** para funcionar em diferentes IDEs e ferramentas de IA:

- **Antigravity Adapter**: Mapeia agentes para `.agents/workflows/`, comandos para `.agents/skills/`, e skills do AI Workflow para `.agents/ai-workflow-skills/`.
- **OpenCode Adapter**: Mapeia agentes, comandos, skills e templates via symlinks dentro de `.opencode/`.
- **Claude Code Adapter**: Mapeia agentes, comandos e skills via symlinks dentro de `.claude/`.

## Comandos e Scripts

- `/orchestrator`: Inicia a orquestração ("Descrição da feature ou projeto")
- `/cto`: Inicia avaliação do líder técnico ("Atualização de arquitetura ou documentação")
- `/brainstorm`: Inicia descoberta e levantamento de requisitos ("O que construir")
- `/summarize`: Atualiza os arquivos de contexto `_context.md`
- `/project-plan`: Inicia planejamento macro ("Nome do projeto")
- `/sprint-plan`: Inicia planejamento de uma iteração ("Sprint N")
- `/implement`: Inicia tarefa de código e testes ("Tarefa N.X")
- `/review`: Inicia revisão técnica e arquitetural ("Diff ou arquivos")
- `/bug-finder`: Inicia testes adversariais ("Feature ou branch")
- `setup_ai_workflow.py`: Script interativo de instalação e configuração

## Templates

Localizados em `src/templates/`, são **scaffolds com placeholders** que agentes copiam e preenchem:

- `inception/` — Vision, Specification, Architecture, PRD, Requirements, UI/UX
- `analysis/` — Models, Flows, Actors, Full Domain Model
- `progress/` — Implementation Plan, Iteration Plan, Retrospectiva
- `quality/` — Plano de Verificação
- `governance/` — System Health Protocol
- `AGENTS.md` — Template do arquivo-âncora do projeto

---

> [!IMPORTANT]
> Este repositório é protegido. Alterações em agentes, skills e protocolos são de responsabilidade exclusiva do agente **CTO**.

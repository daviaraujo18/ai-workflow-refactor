# PROTOCOLO DE SAÚDE DO SISTEMA

Este protocolo define os indicadores de saúde e verificações para cada fase do ciclo de desenvolvimento, garantindo integridade, qualidade e adesão estrita ao AI Workflow.

## 1. Saúde da Descoberta e Requisitos (Agente: Brainstorm)
- **Indicadores:**
    - A "Visão do Projeto" está claramente definida e documentada no `AGENTS.md`?
    - Os Requisitos Funcionais (RF) e Não-Funcionais (RN) estão explícitos e validados?
    - O PRD contém critérios de aceite claros e dependências mapeadas?
    - O "feature creep" (aumento descontrolado de escopo) está sendo identificado e contido durante a descoberta?

## 2. Saúde do Planejamento e Roadmap (Agentes: Project & Sprint Planners)
- **Indicadores:**
    - O `implementation_plan.md` está atualizado com o status atual do projeto?
    - As iterações de sprint (`iteration_N.md`) estão dimensionadas corretamente para o tempo estipulado?
    - As tarefas são atômicas, independentes e ligadas a "user stories" claras?
    - Os bloqueios e dependências de épicos estão claramente visíveis na documentação?

## 3. Saúde da Arquitetura e Modelagem (Agentes: Brainstorm & Orchestrator)
- **Indicadores:**
    - Os limites do domínio (Bounded Contexts) estão claros e sendo respeitados?
    - A filosofia arquitetural definida pelo Brainstorm (ex: Monólito Evolutivo, Microsserviços) está sendo seguida adequadamente?
    - A lógica de negócios está vazando para camadas inapropriadas (ex., roteadores, controladores ou helpers)?
    - Os esquemas de dados (models) estão crescendo descontroladamente ou carecem de normalização?

## 4. Saúde da Implementação e Qualidade (Agentes: Code Specialist & Reviewer)
- **Indicadores:**
    - O código segue as **Regras de Idioma** (código e commits em `en-US`, docs em `pt-BR`) conforme definidas nos agentes Code Specialist e Summarizer?
    - As mensagens de commit estão em conformidade com o **Protocolo de Entrega de Código-Fonte**?
    - O **Code Reviewer** está identificando violações arquiteturais ou dívida técnica adequadamente?
    - Os "PORQUÊS" (motivações/decisões técnicas) estão sendo devidamente documentados nos comentários do código?

## 5. Saúde de Testes e Resiliência (Agente: Bug Finder)
- **Indicadores:**
    - Os cenários limites (edge cases) e cenários adversariais foram mapeados e testados pelo **Bug Finder**?
    - A suíte de testes automatizados cobre os fluxos principais e regras de negócio críticas (entregues pelo Code Specialist)?
    - A compilação/suíte de testes está passando consistentemente no ambiente de CI?
    - Existem regressões recorrentes que sugerem uma arquitetura frágil?

## 6. Saúde da Documentação e Contexto (Agente: Summarizer)
- **Indicadores:**
    - Os arquivos `_context.md` são atualizados sempre que o estado de uma pasta muda?
    - O **Summarizer** está mantendo os resumos dentro do limite de palavras (máx 800) para eficiência?
    - Os agentes estão experimentando "perda de contexto" ou exigindo re-explicações frequentes?
    - A documentação está servindo como a "Fonte da Verdade" absoluta?

## 7. Saúde de CI/CD e Entrega (Agente: Orchestrator)
- **Indicadores:**
    - O **Protocolo de Entrega** está sendo seguido para todos os Merge Requests?
    - Os pipelines de CI/CD estão estáveis e fornecendo loops de feedback rápidos?
    - A branch `develop` está sempre em um estado "saudável" e pronto para implantação?

## 8. Saúde do Fluxo de Trabalho e Cognitiva (Todos os Agentes)
- **Indicadores:**
    - Existe "confusão de papéis" (ex., Code Specialist redesenhando a arquitetura por conta própria)?
    - Os agentes estão seguindo seus **Protocolos de Inicialização (Boot Protocol)** e **Regras Universais** específicos?
    - O ciclo **Guardian** está sendo acionado a cada 3-5 sprints para uma revisão profunda anti-entropia?

---
> [!CAUTION]
> Se mais de 3 indicadores em qualquer seção única forem sinalizados como "Em Risco", o **Orchestrator** DEVE interromper as tarefas atuais e acionar uma sessão **GUARDIAN** para restaurar a saúde do sistema.
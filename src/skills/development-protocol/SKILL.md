---
name: development-protocol
description: >
  Protocolo de desenvolvimento: ciclo de vida, padrões de código,
  padrões de teste obrigatórios e Definition of Done. Usado pelo Code Specialist
  durante toda implementação.
---

# Development Protocol — Protocolo de Desenvolvimento

## 1. Ciclo de Desenvolvimento (Padrão de Operação)

Todo ciclo de implementação de feature ou refatoração deve seguir:

1. **Proposal:** Proposta da solução técnica.
2. **PRD Verification:** Validação obrigatória de requisitos detalhados (PRD) em `docs/inception/`.
3. **Specification Update:** Atualização das especificações técnicas se necessário.
4. **Implementation:** Codificação acompanhada de testes.
5. **Validation:** Verificação técnica e revisão.
6. **Refinement:** Ajustes finais e polimento.

## 2. Desenvolvimento Orientado a Testes

O Code Specialist entrega código de produção e testes juntos:

- Código de produção acompanhado de seus respectivos testes automatizados.
- Implementação e testes gerados em conjunto — código deve rodar e passar nos testes antes da entrega.
- Refinamento (Refactor) para garantir padrões do projeto, mantendo testes passando.

## 3. Requisitos Técnicos de Implementação

### Camada de Domínio / Dados
- Defina entidades, validações e lógicas conforme as especificações do projeto.
- Consulte a documentação de referência (`docs/knowledge/_context.md` ou originais) para regras de negócio específicas do domínio.

### Controladores & APIs / UI
- Desenvolva controladores, rotas ou interfaces (CRUD) seguindo os padrões definidos pelo projeto.
- Utilize as ferramentas nativas de CLI do framework adotado para garantir consistência na implementação (se aplicável).
- **Formatação de Campos:** Aplique máscaras de entrada em campos com formatos específicos para garantir integridade de dados e UX (ex: CPF, CNPJ, PIS, CEP, Telefones e Dados Bancários).

### Controle de Acesso & Segurança
- Atualize a lógica de controle de acesso de acordo com as especificações.
- Crie testes automatizados para validar permissões de cada perfil de usuário.

## 4. Padrões de Código e Princípios

### Princípios Essenciais
- **Clean Code:** Priorize legibilidade, manutenibilidade e simplicidade.
- **Idiomático:** Use as melhores práticas e recursos nativos da linguagem principal (definida no `AGENTS.md`).

### Preferências de Design
- Extraia lógicas de negócios complexas para camadas de serviço apropriadas (ex: PORO Service Objects, Use Cases).
- Utilize módulos/namespaces de domínio para organização lógica.
- Mantenha alta coesão e baixo acoplamento com classes/módulos pequenos e focados.
- Use nomenclatura explícita e descritiva para variáveis, funções e classes.

### Anti-Padrões a Evitar
- **Lógica na Camada de Roteamento:** Controladores mínimos (apenas roteamento e resposta).
- **Efeitos Colaterais Ocultos:** Evite fluxos implícitos ou eventos que obscureçam as regras de negócio.
- **Hidden Magic:** Evite callbacks implícitos que gerem comportamentos colaterais inesperados.

### Padrões de Resiliência
- **Rescue Explícito em Service Objects:** Nunca usar `rescue => e`. Sempre `rescue StandardError => e`. Documentar via comentário quando exceções do framework são silenciadas (ex: rollbacks de transação).

## 5. Padrões de Teste Obrigatórios

### 5.1 — Máquinas de Estado (FSM)
- Testar TODAS as transições declaradas, incluindo as negativas (transições inválidas).
- Para predicados derivados do estado (ex: `was_validated?`), criar spec de contrato por estado.

### 5.2 — Guards de Acesso (Request Specs)
- Cobrir TODOS os estados de negócio relevantes para o guard.
- Incluir contextos de bypass legítimo (impersonation, admin, health check).
- Validar destino do redirecionamento e mensagem de feedback.

### 5.3 — Services com Transações
- Validar rollback: confirmar que nenhuma entidade é persistida parcialmente em falha.
- Mockar clientes externos com double para isolamento.

### 5.4 — Rescue Explícito
- Validar que o tratamento de erro captura `StandardError` e possui documentação sobre comportamentos específicos do framework (ex: silenciamento de `ActiveRecord::Rollback`).

Ver também a skill **structural-conformity-checklist** para checklist complementar de FSM, transações, guards e exceções.

## 6. Filosofia de Commit e Entrega

Ver skills **semantic-commit-convention** e **source-code-delivery-protocol**.

### Definition of Done (DoD)

Uma tarefa só é considerada finalizada quando:
- A funcionalidade está operacional e atende a todos os requisitos.
- **Todos os testes automatizados estão passando.**
- A rastreabilidade (commits atômicos) e a memória (Summarize) estão concluídas conforme a skill **source-code-delivery-protocol**.

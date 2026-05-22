---
name: structural-conformity-checklist
description: >
  Checklist técnico de conformidade estrutural para revisão e testes.
  Valida máquina de estados, integridade transacional e guards de acesso.
  Usado por Code Reviewer e Bug Finder.
---

# Structural Conformity Checklist

## Máquina de Estados (se existir FSM no domínio)

- [ ] Todos os estados de negócio estão declarados na FSM?
- [ ] O predicado de validação do estado usa a coluna da FSM como única fonte de verdade, e não uma FK de tabela auxiliar?
- [ ] Transições inválidas levantam erros corretamente?

## Integridade Transacional

- [ ] Operações multi-etapa estão dentro de uma transação?
- [ ] Saídas antecipadas dentro de transações garantem rollback explícito (sem persistência parcial)?

## Guard Loops e Acesso

- [ ] Guards de acesso distinguem os diferentes estados de negócio e redirecionam para destinos semanticamente corretos?
- [ ] Rotas de sistema (health check, diagnóstico) estão excluídas dos guards?
- [ ] Contextos especiais de acesso (ex: impersonation) estão isentos do guard?

## Tratamento de Exceções em Services

- [ ] Cláusulas rescue são explícitas sobre quais exceções capturam?
- [ ] Exceções silenciadas pelo framework estão documentadas via comentário?

## Formulários Aninhados e Parâmetros

- [ ] Em formulários com dados aninhados de entidades sensíveis, o controller garante que identificadores de associação (IDs) não podem ser sobrescritos por parâmetros externos?

## Uso

- **Code Reviewer:** aplique este checklist durante a revisão de código
- **Bug Finder:** aplique este checklist durante testes adversariais
- **CTO:** referencie ao registrar padrões técnicos no `docs/inception/`

---
name: adversarial-testing-strategy
description: >
  Metodologia de testes adversariais usada pelo Bug Finder.
  Define as 4 categorias de ataque e como aplicá-las.
---

# Adversarial Testing Strategy

## Categorias de Ataque

### 1. Fluxos Alternativos
- Ordem errada de operações (ex: confirmar antes de criar)
- Dados inválidos (tipos incorretos, formatos errados)
- Campos ausentes ou nulos onde são obrigatórios
- Duplicação de dados únicos (ex: email já cadastrado)

### 2. Edge Cases
- Limites de campos (string vazia, máximo de caracteres, zero, negativo)
- Concorrência (duas requisições simultâneas para o mesmo recurso)
- Permissões negadas (usuário sem role tentando ação restrita)
- Estados boundary (saldo zero, lista vazia, último item)

### 3. Integrações
- API externa fora do ar (timeout, connection refused)
- Resposta malformada da API (JSON inválido, campos faltando)
- Rate limiting atingido
- Dados de retorno inconsistentes com o contrato

### 4. Regressões
- Funcionalidades anteriores ainda funcionam após a mudança?
- Dados existentes permanecem consistentes?
- Rotas e redirecionamentos preservados?

## Aplicação

1. Para cada RF/RN da tarefa, identifique qual categoria de ataque é mais relevante
2. Crie cenários de teste específicos por categoria
3. Execute os testes e registre os resultados
4. Reporte bugs encontrados usando a skill `bug-report-format`
5. Salve o relatório usando a skill `quality-report-procedure`

## Intensidade

- **BUG_LEVEL=1:** Foque em fluxos alternativos e edge cases (alto impacto)
- **BUG_LEVEL=2:** Adicione integrações e regressões (cobertura completa)

> Ver skill `service-level-config` para detalhes de `BUG_LEVEL`.

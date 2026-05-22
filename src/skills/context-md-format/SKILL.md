---
name: context-md-format
description: >
  Formato canônico dos arquivos _context.md gerados pelo Summarizer.
  Este é o formato que a skill boot-protocol consome ao inicializar agentes.
---

# Context MD Format — Formato Canônico do _context.md

## Template

```markdown
# _context.md — [pasta_ou_projeto]
> Gerado em: [data] | Fontes: [caminhos_completos_das_fontes] | Palavras: ~N
> Atualizar quando: [trigger]

## O que esta pasta/projeção contém
[2-3 frases]

## Pontos-chave para agentes
### [arquivo.md]
- [ponto — máx 3 bullets por arquivo]

## Estado atual
- [máx 5 bullets]

## Referências para aprofundamento
- Para [tópico] → `[caminho/arquivo.md]`
```

## Regras

- **Máximo 800 palavras** por `_context.md`
- **Prioridade na sumarização:** decisões ativas > estado atual > histórico
- **Máximo 3 bullets por arquivo** na seção de pontos-chave
- **Máximo 5 bullets** na seção de estado atual
- **Referências** devem apontar para caminhos absolutos ou relativos dos arquivos originais

## Projeção de Memória

Quando as fontes estão em `.ai-workflow/`:

- **PROIBIDO** gerar `_context.md` dentro de `.ai-workflow/`
- A sumarização DEVE ser **projetada** para um diretório externo (ex: `projeto/docs/governance/_context.md`)
- As referências de aprofundamento devem apontar para os caminhos corretos dos arquivos originais no `.ai-workflow/`

## Quando Atualizar

O campo `Atualizar quando` define o trigger. Exemplos:
- `Novo PRD gerado`
- `Sprint concluída`
- `ADR registrada`
- `Relatório de revisão salvo`

---
name: meu-produto-mcp
description: Consultar dados oficiais auditados do Meu Produto via servidor MCP remoto com proveniencia verificavel e baixo consumo de tokens.
---

# Guia de Uso do Plugin (Progressive Disclosure)

Use o servidor MCP **`meu-produto-mcp`** (`https://api.exemplo.com.br/mcp`) sempre que o usuario solicitar indicadores, buscas ou relatorios auditados do dominio.

## Regras Obrigatorias de Qualidade
1. **Comece pelas tools eager:** use `meu_produto_resumo` ou `meu_produto_buscar` antes de carregar tools especializadas sob demanda.
2. **Proveniência obrigatoria:** cite sempre a fonte oficial, a data de coleta (`coletado_em`) e o link clicavel retornado pela tool.
3. **Sem alucinacao:** se um registro nao estiver disponivel na API, informe explicitamente a ausencia do dado em vez de estimar valores.

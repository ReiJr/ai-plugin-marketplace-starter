# Guia 01: Publicando um Plugin no Google Antigravity Marketplace

## Estrutura do Bundle (Plugin Unitário)
No **Google Antigravity**, um Plugin empacota tudo o que o usuário precisa em uma única unidade instalável em 1 clique:
```text
meu-plugin/
├── plugin.json           # Metadados, displayName, description, logo e até 3 suggestedPrompts
├── mcp_config.json       # Endpoint Streamable HTTP + configuração eager/lazy por tool
├── assets/logo.svg       # Ícone quadrado (>= 128x128 com 10% de margem interna)
└── skills/<slug>/SKILL.md # Instruções de uso e regras de governança (Progressive Disclosure)
```

## O diferencial técnico: Eager vs. Lazy Tools (Context Budget)
No Antigravity, o usuário vê exatamente quantos tokens cada plugin consome da janela de contexto (como vimos no caso real do **BrasilConhece**: apenas **496 tokens / 2,5%** para 18 tools MCP!).
Para alcançar esse nível de eficiência:
1. Marque apenas 1 ou 2 tools de entrada (como `resumo` e `buscar`) com `"eager": true` no `mcp_config.json`.
2. Deixe as tools especializadas em carregamento *lazy* (o agente carrega o schema sob demanda).
3. Mantenha `SKILL.md` objetiva (100 a 300 tokens) com regras claras de proveniência.
4. Use exatamente 3 `suggestedPrompts` de alto impacto em `plugin.json`: eles aparecem direto no cartão do plugin para o usuário testar em 1 clique.

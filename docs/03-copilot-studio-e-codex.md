# Guia 03: Microsoft Copilot Studio, OpenAI Codex e Cursor

## 1. Microsoft Copilot Studio (Ecossistema Corporativo M365)
O **Copilot Studio** oferece suporte nativo para **MCP Connectors**, permitindo que empresas publiquem seus servidores MCP internos ou públicos e os disponibilizem para agentes corporativos integrados ao Teams e Microsoft 365 com governança do **Entra ID**, DLP policies e controle centralizado de permissões.
- O mesmo servidor `/mcp` usado no Antigravity e no Claude entra no Copilot Studio via Power Platform Custom Connector (MCP), reaproveitando 100% da lógica de negócio e proveniência.

## 2. OpenAI Codex, ChatGPT Apps/Connectors e IDEs Agênticas (Cursor / VS Code)
- **Codex / Cursor / VS Code:** consomem servidores MCP remotos diretamente via URL HTTPS e arquivos `SKILL.md` / `AGENTS.md` padronizados no repositório.
- **ChatGPT Apps / Connectors:** seguem o mesmo padrão aberto MCP + OAuth 2.1 para expor ações e consultas verificadas dentro da interface conversacional.

## A tese central: Build Once, Distribute Everywhere
Ao investir em um **Servidor MCP remoto bem projetado** + uma **Skill (`SKILL.md`) enxuta**, você não fica preso a um único fornecedor de IA. Seu produto ganha distribuição simultânea nos principais marketplaces de agentes do mercado.

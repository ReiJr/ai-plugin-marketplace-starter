# AI Plugin Marketplace Starter (MCP + Skills): Build Once, Distribute Everywhere

Repositório prático e template reutilizável que acompanha o artigo **A Nova App Store da Era da IA: Como Plugins e Servidores MCP Estão Criando o Novo Ecossistema de Distribuição (com Caso Real)**, escrito por **Reinaldo Inacio** no LinkedIn.

Inspirado na arquitetura real do plugin **[Movimento Brasil Conhece (MBC)](https://brasilconhece.com.br/sobre/index.html)** (`https://api.brasilconhece.com.br/mcp`), este repositório traz tudo o que você precisa para empacotar suas APIs e publicar um Plugin leve, seguro e compatível com **Google Antigravity**, **Claude Desktop & Mobile**, **Microsoft Copilot Studio** e **Codex / Cursor**.

---

## Estrutura do Repositório

```text
ai-plugin-marketplace-starter/
├── plugin-template/
│   ├── plugin.json                     # Manifesto oficial (displayName, description, logo, 3 suggestedPrompts)
│   ├── mcp_config.json                 # Endpoint HTTPS Streamable HTTP + estrategia Eager (2) vs Lazy
│   ├── skills/meu-produto/SKILL.md     # Progressive Disclosure + protocolo de proveniencia
│   └── assets/logo.svg                 # Icone SVG quadrado pronto para cards de Marketplace
├── mcp-server/
│   ├── server.py                       # Servidor MCP Remoto (FastAPI Streamable HTTP + SHA-256 + readOnlyHint)
│   └── Dockerfile                      # Container Non-Root hardened para Cloud Run / Azure Container Apps / AKS
├── scripts/
│   └── validate_plugin_marketplace.py  # Validador de CI para schema, HTTPS, logo e Context Budget
├── docs/
│   ├── 01-antigravity-marketplace.md
│   ├── 02-claude-desktop-mobile-connectors.md
│   ├── 03-copilot-studio-e-codex.md
│   └── 04-caso-real-brasilconhece-mcp.md
├── tests/
│   └── test_marketplace_validator.py
└── requirements.txt
```

---

## Como Testar Localmente em 1 Minuto

```bash
pip install -r requirements.txt

# 1. Validar o bundle do plugin (schema, HTTPS, Context Budget e Skills)
python scripts/validate_plugin_marketplace.py plugin-template

# 2. Subir o servidor MCP Streamable HTTP localmente
uvicorn mcp-server.server:app --reload --port 8080

# 3. Rodar testes automatizados
pytest -q tests/
```

---

## Caso Real em Produção: Movimento Brasil Conhece (MBC)

- **Portal Oficial:** [brasilconhece.com.br/sobre/](https://brasilconhece.com.br/sobre/index.html)
- **Servidor MCP Público (Streamable HTTP):** `https://api.brasilconhece.com.br/mcp`
- **Arquitetura em destaque:** 18 tools MCP determinísticas e apartidárias consumindo apenas **496 tokens (2,5% da janela)** via carregamento Eager/Lazy, funcionando simultaneamente no **Antigravity** e no **Claude Desktop/Mobile**.

---

## Outros Repositórios da Série de Engenharia de GenAI, MLOps & Infraestrutura

- **GPUs na Cloud e On-Premise para Bancos e Seguradoras:** [github.com/ReiJr/gpu-ia-servicos-financeiros](https://github.com/ReiJr/gpu-ia-servicos-financeiros)
- **FinOps para Agentes de IA em Produção:** [github.com/ReiJr/finops-agentes-ia-producao](https://github.com/ReiJr/finops-agentes-ia-producao)
- **CI/CD para Agentes de IA (Jenkins, Azure DevOps, GitHub Actions -> AKS):** [github.com/ReiJr/cicd-mlops-agents-pipelines](https://github.com/ReiJr/cicd-mlops-agents-pipelines)
- **Glossário Sem Hype de GenAI & Agentes (12 Buzzwords):** [github.com/ReiJr/genai-agents-buzzwords-handbook](https://github.com/ReiJr/genai-agents-buzzwords-handbook)
- **Migração Low-Code para Agente Habilitador Pro-Code:** [github.com/ReiJr/migracao-lowcode-para-agente-habilitador](https://github.com/ReiJr/migracao-lowcode-para-agente-habilitador)
- **MCP Enterprise em Produção (Parte II):** [github.com/ReiJr/mcp-enterprise-producao](https://github.com/ReiJr/mcp-enterprise-producao)
- **MCP na Prática (Parte I):** [github.com/ReiJr/mcp-na-pratica-api-interna](https://github.com/ReiJr/mcp-na-pratica-api-interna)

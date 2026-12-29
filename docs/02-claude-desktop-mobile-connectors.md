# Guia 02: Conectores & Plugins no Claude Desktop e Claude Mobile

## Como o mesmo servidor MCP entra no Claude
O **Claude Desktop** e o **Claude Mobile** oferecem a aba **Plugins / Conectores**, onde usuários conectam ferramentas oficiais (Google Drive, Gmail, Microsoft 365, Slack, Notion, Canva) e **Conectores Personalizados Remotos** via protocolo MCP (Streamable HTTP sobre HTTPS).

## Passo a passo para conectar seu Servidor MCP Remoto
1. Publique seu servidor MCP em uma URL HTTPS pública estável (ex.: `https://api.brasilconhece.com.br/mcp` ou via Azure Container Apps / Cloud Run).
2. No Claude Desktop (**Plugins -> Adicionar -> Conector personalizado**), informe o nome do plugin e a URL do endpoint `/mcp`.
3. Uma vez adicionado na sua conta, o conector fica disponível automaticamente no **Claude Desktop, Web e Mobile**, sem que o usuário precise instalar Python, Node.js ou editar arquivos JSON locais.

## Requisitos para submissão ao Diretório Oficial de Conectores
- Transporte **Streamable HTTP** estável com TLS válido e baixa latência.
- **OAuth 2.1 com PKCE** obrigatório caso o conector acesse dados privados do usuário.
- Annotations claras nas tools (`readOnlyHint`, `destructiveHint`, `openWorldHint`) para que o cliente saiba quando pedir confirmação humana (HITL).
- Política de privacidade e página de documentação pública (como `https://brasilconhece.com.br/sobre/`).

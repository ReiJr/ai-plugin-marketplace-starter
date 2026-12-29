# Guia 04: Caso Real em Produção: Movimento Brasil Conhece (MBC)

- **Portal público:** https://brasilconhece.com.br/sobre/index.html
- **Endpoint MCP Remoto (Streamable HTTP):** `https://api.brasilconhece.com.br/mcp`

## O problema resolvido
Dados públicos brasileiros oficiais (IBGE, Banco Central, Tesouro Nacional, Câmara dos Deputados, Senado Federal, Transferegov/CGU, ANA, INPE e TSE) estão espalhados em dezenas de portais com formatos incompatíveis. Quando um cidadão ou analista faz perguntas sobre dívida pública, emendas parlamentares ou votações no Congresso para uma IA genérica, o modelo frequentemente alucina números desatualizados.

## Como o Plugin BrasilConhece (MBC) foi arquitetado
1. **18 tools MCP determinísticas e apartidárias** cobrindo 5 pilares auditados:
   - **Economia Brasileira (1989 a 2026+):** 12 estudos oficiais, simulador interativo e glossário de 52 termos.
   - **Radar de Emendas Parlamentares:** 27 UFs, 2.205 emendas rastreadas, execução municipal, contratos PNCP e minutas LAI.
   - **Congresso Nacional:** pautas, 196 votações e 12.075 votos individuais na Câmara e no Senado.
   - **Meio Ambiente:** dados de ANA, SEEG, INPE e IBAMA (mitos vs. verdades com fonte oficial).
   - **Propor Lei:** rastreador de 76 Sugestões Legislativas (SUGs) no Senado e calculadora TSE.
2. **Proveniência Criptográfica (SHA-256):** cada resposta JSON inclui `coletado_em`, `fonte_sistema`, `raw_sha256` e link clicável para o portal.
3. **Context Budget de Elite (496 tokens / 2,5% da janela):** apenas 2 tools (`mbc_resumo_portal` e `mbc_buscar_geral`) carregam como `eager`, enquanto as outras 16 carregam sob demanda (*lazy*), mantendo o plugin ultraleve no Antigravity e no Claude Desktop/Mobile.

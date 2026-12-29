"""
Servidor MCP Remoto (Streamable HTTP JSON-RPC) pronto para Marketplaces de IA.

Funciona simultaneamente no Google Antigravity, Claude Desktop/Mobile,
Microsoft Copilot Studio e Codex/Cursor atraves de um unico endpoint HTTPS `/mcp`.
Inclui:
- Annotations explicitas (`readOnlyHint`, `destructiveHint`) exigidas por marketplaces.
- Proveniencia rastreavel com `raw_sha256` e `coletado_em` (inspirado no BrasilConhece MBC).
- Endpoint `/healthz` para AKS / Cloud Run / Azure Container Apps.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Marketplace MCP Server Starter", version="1.0.0")

TOOLS_CATALOG = [
    {
        "name": "meu_produto_resumo",
        "description": "Retorna visao geral com KPIs auditados, fonte oficial e hash SHA-256 de proveniencia.",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True},
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "meu_produto_buscar",
        "description": "Busca registros por termo retornando payload enxuto otimizado para janela de contexto de LLMs.",
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True},
        "inputSchema": {
            "type": "object",
            "properties": {
                "termo": {"type": "string", "description": "Termo de busca (ex.: cidade, indicador ou categoria)"}
            },
            "required": ["termo"],
            "additionalProperties": False,
        },
    },
]


class JsonRpcRequest(BaseModel):
    jsonrpc: str = "2.0"
    id: int | str | None = None
    method: str
    params: dict[str, Any] = {}


def with_provenance(payload: dict[str, Any]) -> dict[str, Any]:
    raw_bytes = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return {
        "dados": payload,
        "proveniencia": {
            "coletado_em_utc": datetime.now(timezone.utc).isoformat(),
            "raw_sha256": hashlib.sha256(raw_bytes).hexdigest(),
            "fonte_url": "https://exemplo.com.br/sobre/",
        },
    }


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok", "protocol": "mcp-streamable-http"}


@app.post("/mcp")
def mcp_endpoint(req: JsonRpcRequest) -> dict[str, Any]:
    if req.method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req.id,
            "result": {
                "protocolVersion": "2025-03-26",
                "serverInfo": {"name": "meu-produto-mcp", "version": "1.0.0"},
                "capabilities": {"tools": {}},
            },
        }

    if req.method == "tools/list":
        return {"jsonrpc": "2.0", "id": req.id, "result": {"tools": TOOLS_CATALOG}}

    if req.method == "tools/call":
        tool_name = req.params.get("name")
        arguments = req.params.get("arguments", {})
        if tool_name == "meu_produto_resumo":
            data = with_provenance({"status": "ativo", "total_registros": 2205, "pilares": 5})
        elif tool_name == "meu_produto_buscar":
            termo = str(arguments.get("termo", "")).strip()
            data = with_provenance({"termo": termo, "matches": [{"titulo": f"Resultado oficial para {termo}"}]})
        else:
            return {"jsonrpc": "2.0", "id": req.id, "error": {"code": -32601, "message": "Tool nao encontrada"}}

        return {
            "jsonrpc": "2.0",
            "id": req.id,
            "result": {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False)}]},
        }

    return {"jsonrpc": "2.0", "id": req.id, "error": {"code": -32601, "message": f"Metodo desconhecido: {req.method}"}}

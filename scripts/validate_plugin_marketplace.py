"""
Validador de Prontidao para Marketplaces de IA (Antigravity, Claude, Copilot Studio e Codex).

Verifica localmente no CI ou antes da submissao ao Marketplace:
1. Schema valido de `plugin.json` (campos permitidos, kebab-case, ate 3 suggestedPrompts, logo relativo).
2. `mcp_config.json` usando HTTPS (Streamable HTTP remoto) e limite saudavel de tools `eager` (Context Budget).
3. `skills/*/SKILL.md` com frontmatter YAML valido e tamanho enxuto (Progressive Disclosure).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ALLOWED_PLUGIN_FIELDS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "suggestedPrompts",
    "author",
    "homepage",
    "repository",
    "disabled",
}

ALLOWED_LOGO_EXTS = {".svg", ".png", ".jpg", ".jpeg", ".webp"}


def validate_plugin_bundle(plugin_dir: Path) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    stats = {"skill_tokens": 0, "eager_tools": 0}

    manifest_path = plugin_dir / "plugin.json"
    if not manifest_path.exists():
        return ["plugin.json ausente na raiz do bundle."], stats

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    # 1. Campos desconhecidos (carregadores ignoram silenciosamente)
    unknown = set(manifest.keys()) - ALLOWED_PLUGIN_FIELDS
    if unknown:
        errors.append(f"Campos desconhecidos no topo de plugin.json: {sorted(unknown)}")

    name = manifest.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append(f"Campo 'name' ('{name}') deve estar em kebab-case minusculo.")

    if len(manifest.get("description", "").strip()) < 25:
        errors.append("Campo 'description' muito curto (usado na busca dos Marketplaces).")

    prompts = manifest.get("suggestedPrompts", [])
    if len(prompts) > 3:
        errors.append(f"suggestedPrompts tem {len(prompts)} itens; o ideal para cards de Marketplace e ate 3.")

    logo = manifest.get("logo")
    if logo:
        if logo.startswith(("http://", "https://", "/")):
            errors.append("Campo 'logo' deve ser caminho relativo ao diretorio do plugin (ex.: assets/logo.svg).")
        elif Path(logo).suffix.lower() not in ALLOWED_LOGO_EXTS:
            errors.append(f"Extensao de logo nao suportada: {logo}")
        elif not (plugin_dir / logo).exists():
            errors.append(f"Arquivo de logo nao encontrado: {logo}")

    # 2. mcp_config.json (HTTPS + Eager Budget)
    mcp_path = plugin_dir / "mcp_config.json"
    if mcp_path.exists():
        mcp_cfg = json.loads(mcp_path.read_text(encoding="utf-8"))
        for srv_name, srv in mcp_cfg.get("mcpServers", {}).items():
            url = srv.get("serverUrl", "")
            if url and not url.startswith("https://"):
                errors.append(f"Servidor MCP '{srv_name}' deve usar HTTPS em producao (atual: {url}).")
            eager_count = sum(1 for t in srv.get("tools", {}).values() if t.get("eager") is True)
            stats["eager_tools"] += eager_count
            if eager_count > 4:
                errors.append(
                    f"Servidor '{srv_name}' marca {eager_count} tools como eager; "
                    "mantenha <= 4 para preservar o Context Budget (ex.: BrasilConhece usa apenas 2)."
                )

    # 3. Skills (Progressive Disclosure)
    for skill_file in sorted(plugin_dir.glob("skills/*/SKILL.md")):
        text = skill_file.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append(f"{skill_file.parent.name}/SKILL.md sem frontmatter YAML.")
        est_tokens = int(len(text.split()) * 1.35)
        stats["skill_tokens"] += est_tokens
        if est_tokens > 800:
            errors.append(f"{skill_file.parent.name}/SKILL.md muito grande (~{est_tokens} tokens > 800).")

    return errors, stats


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "plugin-template"
    print(f"[Marketplace Validator] Inspecionando plugin em: {target}")
    errors, stats = validate_plugin_bundle(target)
    print(f"  Skills estimadas : ~{stats['skill_tokens']} tokens")
    print(f"  Tools Eager      : {stats['eager_tools']} (restante carregado sob demanda / lazy)")

    if errors:
        print("\n[FAIL] Ajustes necessarios antes de submeter ao Marketplace:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)

    print("\n[PASS] Plugin aprovado no checklist de Context Budget, HTTPS e Manifesto para Marketplaces de IA!")


if __name__ == "__main__":
    main()

# e-sbirka-mcp

MCP server pro Veřejné API e-Sbírky a e-Legislativy. Vystavuje **123 endpointů** ze dvou OpenAPI specifikací jako MCP tools:

- **e-Sbírka** (66 tools) — `daver.json`, hostname `api.e-sbirka.gov.cz`.
- **e-Legislativa** (57 tools) — `lever.json`, hostname `api.e-legislativa.gov.cz`.

## Konfigurace

Vytvoř `.env` v kořeni projektu (vzor v `.env.example`):

```
TOKEN=tvuj-api-klic
ESBIRKA_API_BASE_URL=https://api.e-sbirka.gov.cz
ELEG_API_BASE_URL=
```

- `TOKEN` se posílá v hlavičce `esel-api-access-key` u každého requestu.
- `ESBIRKA_API_BASE_URL` — hostname pro e-Sbírka tools (defaultně `https://api.e-sbirka.gov.cz`).
- `ELEG_API_BASE_URL` — hostname pro e-Legislativa tools. Dokud není vyplněn, volání těchto 57 toolů selže s jasnou chybou; e-Sbírka tools fungují i bez něj.

## Spuštění

```bash
uv run e-sbirka-mcp
```

Nebo přes pip:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
e-sbirka-mcp
```

## Registrace v Claude Code

```bash
claude mcp add e-sbirka -- uv run --project /absolute/path/to/e-sbirka-mcp e-sbirka-mcp
```

Nebo ručně do `.mcp.json` / `~/.claude.json`:

```json
{
  "mcpServers": {
    "e-sbirka": {
      "command": "uv",
      "args": ["run", "--project", "/absolute/path/to/e-sbirka-mcp", "e-sbirka-mcp"]
    }
  }
}
```

## Struktura

- `src/e_sbirka_mcp/server.py` — FastMCP server, registrace tools.
- `src/e_sbirka_mcp/client.py` — HTTP klient (httpx), routing přes `api='esbirka'|'eleg'`.
- `src/e_sbirka_mcp/tools.py` — 123 auto-generovaných tool funkcí.
- `scripts/generate_tools.py` — generátor `tools.py` z obou OpenAPI spec souborů.
- `lever.json`, `daver.json` — OpenAPI 3 specifikace.

## Regenerace tools po změně specifikací

```bash
python scripts/generate_tools.py
```

## Pojmenování a konvence

- Názvy toolů = `operationId` z OpenAPI převedený do `snake_case` (např. `vypisDetailDokumentuSbirky` → `vypis_detail_dokumentu_sbirky`).
- Popis toolu začíná tagem `[e-Sbírka]` nebo `[e-Legislativa]`, aby agent rozpoznal zdroj.
- Path parametry obsahující lomítka (např. `staleUrl='/sb/2012/89'`) jsou automaticky URL-enkódovány.
- POST search endpointy přijímají `body: dict[str, Any]` — strukturu najde uživatel v OpenAPI specifikaci u příslušného schématu.
- Binární obsah (`*/*`, `application/octet-stream`) vracen jako `{content_type, size_bytes, content_base64}`.

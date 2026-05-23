"""Generátor src/e_sbirka_mcp/tools.py z OpenAPI 3 specifikací.

Generuje tools.py kombinující obě API:
- lever.json -> e-Legislativa (api='eleg')
- daver.json -> e-Sbírka       (api='esbirka')

Spuštění: python scripts/generate_tools.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "e_sbirka_mcp" / "tools.py"

# (soubor, api identifier pro client, lidský label)
SPECS = [
    (ROOT / "lever.json", "eleg", "e-Legislativa"),
    (ROOT / "daver.json", "esbirka", "e-Sbírka"),
]

# Operation IDs vracející binární obsah (octet-stream / */*)
BINARY_OPERATION_IDS = {
    "vratObsahSouborovehoDokumentu",
    "vratObsahVerzeSouborovehoDokumentu",
    "vypisObsahSouborovehoDokumentu",
    "vypisOvereneZneni",
    "vypisUplneZneniEditoruElegislativy",
}

PY_TYPE = {
    "string": "str",
    "integer": "int",
    "number": "float",
    "boolean": "bool",
    "array": "list",
    "object": "dict",
}


def to_snake(name: str) -> str:
    s = name.replace("-", "_")
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", s)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s).lower()
    return s


def py_type(schema: dict) -> str:
    if not schema:
        return "str"
    if "$ref" in schema:
        return "str"
    return PY_TYPE.get(schema.get("type"), "str")


def docstring(text: str) -> str:
    return (text or "").strip().replace('"""', "'''")


def generate() -> str:
    lines: list[str] = []
    lines.append('"""Auto-generated MCP tools z OpenAPI specifikací.')
    lines.append("")
    lines.append("Neupravuj ručně - regeneruj přes scripts/generate_tools.py.")
    lines.append("Zdroje: doc.json (e-Legislativa), daver.json (e-Sbírka).")
    lines.append('"""')
    lines.append("")
    lines.append("from __future__ import annotations")
    lines.append("")
    lines.append("from typing import Any")
    lines.append("")
    lines.append("from .client import encode_path_param, request_bytes, request_json")
    lines.append("")
    lines.append("")
    lines.append("TOOLS: list = []")
    lines.append("")
    lines.append("")
    lines.append("def _register(fn):")
    lines.append("    TOOLS.append(fn)")
    lines.append("    return fn")
    lines.append("")
    lines.append("")

    used_names: set[str] = set()

    for spec_path, api_id, api_label in SPECS:
        with spec_path.open() as f:
            doc = json.load(f)

        lines.append(f"# {'=' * 70}")
        lines.append(f"# {api_label} API (zdroj: {spec_path.name}, api='{api_id}')")
        lines.append(f"# {'=' * 70}")
        lines.append("")
        lines.append("")

        for path, methods in doc["paths"].items():
            for method, op in methods.items():
                if method not in ("get", "post", "put", "delete", "patch"):
                    continue
                op_id = op["operationId"]
                fn_name = to_snake(op_id)
                if fn_name in used_names:
                    fn_name = f"{api_id}_{fn_name}"
                used_names.add(fn_name)

                desc = docstring(op.get("description", "") or op.get("summary", ""))
                full_desc = f"[{api_label}] {desc}" if desc else f"[{api_label}] {op_id}"

                parameters = op.get("parameters", [])
                path_params = [p for p in parameters if p.get("in") == "path"]
                query_params = [p for p in parameters if p.get("in") == "query"]
                body = op.get("requestBody")

                # Signature
                sig_parts: list[str] = []
                for p in path_params:
                    pname = to_snake(p["name"])
                    t = py_type(p.get("schema", {}))
                    sig_parts.append(f"{pname}: {t}")
                for p in query_params:
                    pname = to_snake(p["name"])
                    t = py_type(p.get("schema", {}))
                    if t == "list":
                        sig_parts.append(f"{pname}: list[str] | None = None")
                    else:
                        sig_parts.append(f"{pname}: {t} | None = None")
                if body is not None:
                    sig_parts.append("body: dict[str, Any] | None = None")

                # Path interpolation with URL encoding
                py_path = path
                for p in path_params:
                    orig = "{" + p["name"] + "}"
                    py_var = to_snake(p["name"])
                    py_path = py_path.replace(
                        orig, "{" + f"encode_path_param({py_var})" + "}"
                    )

                # Query dict
                query_assigns: list[str] = []
                for p in query_params:
                    pname = to_snake(p["name"])
                    api_key = p["name"]
                    query_assigns.append(f'        "{api_key}": {pname},')

                is_binary = op_id in BINARY_OPERATION_IDS
                ret_type = "dict[str, Any]" if is_binary else "Any"

                lines.append("@_register")
                lines.append(f"def {fn_name}({', '.join(sig_parts)}) -> {ret_type}:")
                lines.append('    """' + full_desc + '"""')

                if query_assigns:
                    lines.append("    query = {")
                    lines.extend(query_assigns)
                    lines.append("    }")
                else:
                    lines.append("    query = None")

                if path_params:
                    lines.append(f'    path = f"{py_path}"')
                else:
                    lines.append(f'    path = "{py_path}"')

                if is_binary:
                    lines.append(
                        f'    return request_bytes("{api_id}", "{method.upper()}", path, query=query)'
                    )
                elif body is not None:
                    lines.append(
                        f'    return request_json("{api_id}", "{method.upper()}", path, query=query, body=body)'
                    )
                else:
                    lines.append(
                        f'    return request_json("{api_id}", "{method.upper()}", path, query=query)'
                    )
                lines.append("")
                lines.append("")

    return "\n".join(lines)


if __name__ == "__main__":
    OUT.write_text(generate())
    print(f"Wrote {OUT}")

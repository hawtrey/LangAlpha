"""Genera catalog.c4 desde docs/review/stack-inventory.json: proveedores, MCP, dependencias clave,
lenguajes y programas necesarios. Regenerar con: python docs/architecture/gen_catalog.py"""
import json
import re
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
INV = json.loads((HERE.parent / "review" / "stack-inventory.json").read_text(encoding="utf-8"))
out: list[str] = []


def ident(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def q(s):
    return "'" + str(s).replace("\\", "/").replace("'", "’") + "'"


def prov_group(p):
    a = p.get("access_type")
    if a == "local":
        return "local"
    if a == "oauth" or p["name"].endswith("-oauth") or p["name"] == "claude-code":
        return "oauth"
    if a == "coding_plan" or "coding" in p["name"] or p["name"].startswith("opencode"):
        return "coding"
    return "api"


# ---- 1. servidores MCP
out.append("model {\n  extend la.tools.mcp {")
for s in INV["mcp_servers"]:
    cred = ", ".join(s.get("credentials") or []) or "sin credenciales"
    out.append(
        f"    mcp_{ident(s['name'])} = service {q(s['name'])} {{ technology {q(s['group'] + ' · ' + s['transport'])}\n"
        f"      description {q(f'{len(s.get(chr(116)+chr(111)+chr(111)+chr(108)+chr(115)) or [])} tools · vía {s['route']} · credenciales: {cred}')} }}"
    )
out.append("  }")

# ---- 2. proveedores LLM
groups = {"api": "Clave de API", "oauth": "Suscripción / OAuth", "coding": "Planes de código", "local": "Modelos locales"}
seen = set()
out.append("  extend llmv {")
for g, label in groups.items():
    out.append(f"    llm_{g} = external {q(label)} {{")
    for p in INV["external_providers"]:
        if p.get("kind") not in ("LLM", "variante LLM") or prov_group(p) != g or p["name"] in seen:
            continue
        seen.add(p["name"])
        sdk = p.get("sdk") or "?"
        out.append(f"      llm_{ident(p['name'])} = external {q(p.get('display_name') or p['name'])} {{ technology {q(sdk)} description {q(p.get('base_url') or p.get('source'))} }}")
    out.append("    }")
out.append("  }")

# ---- 3. integraciones por tipo
def block(target, kind, prefix):
    out.append(f"  extend {target} {{")
    done = set()
    for p in INV["external_providers"]:
        if p.get("kind") in kind and p["name"] not in done:
            done.add(p["name"])
            out.append(f"    {prefix}_{ident(p['name'])} = external {q(p['name'])} {{ description {q(p.get('source'))} }}")
    out.append("  }")

block("brokers", {"MCP de bróker"}, "broker")
block("mkt", {"mercado", "filings", "clave documentada"}, "mkt")
block("search", {"búsqueda", "extracción"}, "srch")
block("channelGateway", {"chat por gateway"}, "chan")

out.append("  x_social = external 'X (red social)' { description 'API de X vía X_BEARER_TOKEN (plugins/alternative_data).' }")
out.append("  apns = external 'APNs' { description 'Notificaciones push (src/config/env.py).' }")
out.append("  la.tools.mcp.mcp_x_api -> x_social 'bearer token'")
out.append("  la.tools.mcp.mcp_firecrawl -> search.srch_firecrawl 'HTTP'")
out.append("  la.server.api -> apns 'push'")

# ---- 4. almacenamiento y observabilidad
out.append("  extend objectStore {\n    st_s3 = external 'AWS S3'\n    st_r2 = external 'Cloudflare R2' { description 'Compatible con S3. OJO: .env.example habla de R2_*, pero el código lee STORAGE_*/S3_*.' }\n    st_minio = external 'MinIO' { description 'Estilo path.' }\n    st_oss = external 'Alibaba OSS' { description 'Cliente independiente (OSS_*).' }\n  }")
out.append("  extend la.obs {\n    ob_sentry = external 'Sentry'\n    ob_otel = external 'OpenTelemetry (OTLP)'\n    ob_langsmith = external 'LangSmith'\n  }")

# ---- 5. dependencias clave
KEY = {
    "PyPI": {
        "la.harness": ["langchain", "langgraph", "langgraph-checkpoint-postgres", "langchain-anthropic", "langchain-openai", "langchain_google_genai", "deepagents", "mcp"],
        "la.server": ["fastapi", "uvicorn", "psycopg", "alembic", "redis", "PyJWT", "sentry-sdk", "structlog", "httpx", "websockets", "croniter"],
        "la.sandbox": ["daytona", "e2b", "aiodocker", "asyncssh", "playwright"],
        "la.tools": ["scrapling", "tavily-python", "yfinance", "edgartools", "pandas", "numpy", "exchange-calendars", "boto3", "pydantic"],
    },
    "npm:web": {"la.web": ["react", "react-dom", "vite", "tailwindcss", "@tanstack/react-query", "react-router", "lightweight-charts", "recharts", "@monaco-editor/react", "i18next", "zod", "framer-motion", "mermaid", "@supabase/supabase-js", "@sentry/react", "vitest", "@playwright/test", "typescript", "eslint"]},
    "npm:desktop": {"la.desktop": ["electron", "electron-builder", "electron-updater"]},
    "npm:cli": {"la.cli": ["esbuild", "typescript", "vitest"]},
    "Cargo": {"la.helper": ["tokio", "russh", "rustls", "clap", "serde", "ureq", "tracing"]},
}


def norm(n):
    return re.sub(r"[-_.]+", "-", n).lower()


def find(eco_key, name):
    for d in INV["dependencies"]:
        m = d.get("manifest") or d.get("source", "")
        eco = d["ecosystem"]
        key = "PyPI" if eco == "PyPI" else ("Cargo" if eco == "Cargo" else "npm:" + m.split("/")[0])
        if key == eco_key and norm(d["name"]) == norm(name):
            lock = (d.get("locked") or [{}])[0].get("version")
            return d, lock or d.get("version")
    return None, None


out.append("  deps = system 'Dependencias clave' {\n    description 'Las librerías más importantes por componente, con la versión bloqueada en uv.lock/pnpm-lock/Cargo.lock cuando existe (de stack-inventory.json).'")
seen_dep = set()
dep_rel = []
for eco, comps in KEY.items():
    for comp, names in comps.items():
        for n in names:
            d, ver = find(eco, n)
            if not d:
                continue
            did = f"dep_{ident(eco)}_{ident(n)}"
            if did in seen_dep:
                continue
            seen_dep.add(did)
            pin = " (fijada a propósito)" if d.get("exact_pin") else ""
            out.append(f"    {did} = lib {q(n)} {{ technology {q(str(ver))} description {q((d.get('purpose') or '') + pin)} }}")
            dep_rel.append(f"  deps.{did} -> {comp} 'usada por'")
out.append("  }")
out.extend(dep_rel)

# ---- 6. lenguajes
agg = {}
for l in INV["languages"]:
    if l["folder"] == "TOTAL":
        agg[l["name"]] = (l["files"], l["lines"])
top = sorted(agg.items(), key=lambda kv: -kv[1][1])[:10]
out.append("  langs = system 'Lenguajes del repo' {\n    description 'Archivos y líneas por lenguaje en la rama custom (stack-inventory.json).'")
for n, (f, ln) in top:
    out.append(f"    lang_{ident(n)} = lib {q(n)} {{ technology {q(f'{ln:,} líneas · {f:,} archivos'.replace(',', '.'))} }}")
out.append("  }")

# ---- 7. programas necesarios
def ver(cmd):
    if cmd[0] == "likec4":
        pkg = HERE / "node_modules" / "likec4" / "package.json"
        return "likec4 " + json.loads(pkg.read_text(encoding="utf-8"))["version"] if pkg.exists() else None
    exe = shutil.which(cmd[0])
    if not exe:
        return None
    try:
        r = subprocess.run([exe, *cmd[1:]], capture_output=True, text=True, timeout=15)
        return (r.stdout or r.stderr).strip().splitlines()[0][:60]
    except Exception:
        return "?"

PROGS = [
    ("docker", ["docker", "--version"], "Ejecuta Postgres, Redis, backend, frontend y sandboxes (make up). Obligatorio.", "la.pg"),
    ("python", ["python", "--version"], "Backend ≥3.13.", "la.server"),
    ("uv", ["uv", "--version"], "Gestor de dependencias Python (uv.lock).", "la.server"),
    ("node", ["node", "--version"], "Web, CLI y desktop (≥22).", "la.web"),
    ("pnpm", ["pnpm", "--version"], "Gestor JS del monorrepo.", "la.web"),
    ("make", ["make", "--version"], "Atajos: make up/down/test/lint/migrate.", "la.server"),
    ("git", ["git", "--version"], "Fork y sincronización con upstream.", "la.server"),
    ("cargo", ["cargo", "--version"], "Compila el helper Rust.", "la.helper"),
    ("ollama", ["ollama", "--version"], "Modelos locales (opcional).", "llmv"),
    ("gh", ["gh", "--version"], "GitHub CLI: fork, Actions.", "dev.gh"),
    ("likec4", ["likec4"], "Genera este diagrama (en docs/architecture).", "la"),
]
out.append("  tools_env = system 'Programas necesarios' {\n    description 'Programas del entorno local y si están instalados en la máquina donde se generó este catálogo.'")
prog_rel = []
for pid, cmd, why, target in PROGS:
    v = ver(cmd)
    state = v if v else "NO ENCONTRADO"
    out.append(f"    prog_{pid} = tool {q(pid)} {{ technology {q(state)} description {q(why)} }}")
    prog_rel.append(f"  tools_env.prog_{pid} -> {target} 'necesario para'")
out.append("  }")
out.extend(prog_rel)


# ---- 8. huecos detectados por la auditoría contra el inventario
out.append("  extend la { caddy = service 'Caddy (imagen web de producción)' { technology 'caddy 2.10 · puerto 8080 · uid 65532' description 'Sirve la SPA y enruta /api, /v1/egress, /ws y /health al backend (deploy/Dockerfile.web, target serve).' } }")
out.append("  la.caddy -> la.server.api 'proxy'")
out.append("  la.caddy -> la.web 'sirve los estáticos'")

out.append("  extend dev.ci {")
for w in INV["workflows"]:
    out.append(f"    wf_{ident(w['name'])} = tool {q(w['name'])} {{ description {q(w.get('source') or '')} }}")
out.append("  }")

out.append("  extend la.sandbox.runtimes.toolset {")
for u in INV["runtime_units"]:
    out.append(f"    unit_{ident(u['name'])} = lib {q(u['name'])} {{ description {q(u.get('purpose') or u.get('source') or '')} }}")
out.append("  }")
pk = ", ".join(sorted({x["name"] for x in INV["sandbox_packages"]}))[:900]
out.append(f"  extend la.sandbox {{ image_packages = lib 'Paquetes de la imagen del sandbox' {{ technology 'Dockerfile.sandbox' description {q(str(len(INV['sandbox_packages'])) + ' paquetes: ' + pk)} }} }}")

out.append("  extend la.tools {")
for pl in INV["plugins"]:
    skills = ", ".join(sk["name"] for sk in pl.get("skills", []))
    servers = ", ".join(pl.get("servers", [])) or "sin servidores"
    out.append(f"    plugin_{ident(pl['name'])} = service {q('Plugin ' + pl['name'])} {{ technology 'plugins/{pl['name']}' description {q('Servidores: ' + servers + '. Skills: ' + (skills or 'ninguna'))} }}")
out.append("  }")

out.append("  k8s = system 'Kubernetes (deploy/k8s)' {\n    description 'Kit kustomize: backend uid 10001 y web (Caddy) uid 65532, ambos con raíz de solo lectura.'")
k8s_seen = set()
for r in INV["kubernetes"]:
    kid = f"k8s_{ident(r['kind'])}_{ident(r['name'])}"
    if r.get("kind") in ("Deployment", "StatefulSet", "Service", "Ingress", "HTTPRoute", "NetworkPolicy", "PodDisruptionBudget") and kid not in k8s_seen:
        k8s_seen.add(kid)
        out.append(f"    {kid} = tool {q(r['kind'] + ' ' + r['name'])} {{ description {q(r.get('source'))} }}")
out.append("  }")
out.append("  k8s -> la.server.api 'despliega el backend'")
out.append("  k8s -> la.caddy 'despliega la web'")

out.append("}")

# ---- vistas
out.append("""views {
  view llm_providers of llmv { title 'Proveedores LLM por tipo de acceso'  include *, llmv.* }
  view mcp_servers of la.tools.mcp { title 'Servidores MCP (11) y sus credenciales'  include *, x_social, mkt, search }
  view integrations {
    title 'Integraciones externas'
    include brokers, mkt, search, channelGateway, objectStore, apns, x_social, brokers.*, mkt.*, search.*, channelGateway.*, objectStore.*
  }
  view observability { title 'Observabilidad'  include la.obs, la.obs.*, la.server.api }
  view dependencies { title 'Dependencias clave por componente'  include deps, deps.*, la.web, la.desktop, la.cli, la.helper, la.server, la.harness, la.tools, la.sandbox }
  view languages { title 'Lenguajes'  include langs, langs.* }
  view k8s_view { title 'Kubernetes'  include k8s, k8s.*, la.caddy, la.server.api, la.pg }
  view plugins_view of la.tools { title 'Plugins y skills'  include * }
  view programs { title 'Programas necesarios'  include tools_env, tools_env.*, la.server, la.web, la.helper, la.pg, llmv, dev.gh }
}
""")
(HERE / "catalog.c4").write_text("\n".join(out), encoding="utf-8")
print("catalog.c4:", len(out), "líneas")

# Montar el stack de LangAlpha en esta máquina

Fuentes: `README.md` (Get started), `Makefile`, `docker-compose.yml`, `.env.example`, `scripts/ensure_env.sh`, `src/llms/manifest/providers.json`, y las webs langalpha.ai y docs.langalpha.ai. **No ejecuté `make up`**: solo comprobé requisitos. Lo marcado "sin probar" no lo he ejecutado.

## 1. Estado de tu máquina (comprobado)

| Requisito | Estado |
|---|---|
| Docker CLI | 29.10.1 instalado, **pero el demonio no está arrancado** (`docker ps` falla con `npipe:////./pipe/docker_engine`). Arranca Docker Desktop. |
| Python | 3.13.12 (el proyecto exige ≥3.13) |
| uv | 0.13.13 |
| Node / pnpm | 24.22.3 / 11.25.0 (CONTRIBUTING pide Node ≥22) |
| make / git / cargo | GNU Make 4.4.1 / 2.56.1 / 1.100.1 |
| Ollama + `qwen3.5:9b` | Instalado y descargado (6,6 GB), ahora parado. |

## 2. Camino recomendado: todo en Docker

```bash
cd C:\Users\IVANCHO\Desktop\langalpha
make up          # crea .env si falta (con BYOK_ENCRYPTION_KEY aleatoria), construye y arranca
```

`make up` ejecuta `docker compose up --build`: **postgres 18, redis 7, backend (uvicorn con recarga), frontend (node 22, Vite)**. El backend ejecuta `python -m src.packs.migrate upgrade` al arrancar. Después:

- Web: http://localhost:5173 · API: http://localhost:8000 · Docs de la API: http://localhost:8000/docs
- La primera vez la app pide dónde corre el agente, qué instalar y qué claves añadir (pantalla Setup, `HOST_MODE=oss`). `make config` hace lo mismo por terminal.
- Con `PROVIDER=docker make up` construye antes la imagen `langalpha-sandbox` (`Dockerfile.sandbox`); sin claves de Daytona/E2B el sandbox es un contenedor Docker local.
- Parar: `make down`; limpiar sandboxes huérfanos: `make clean`.

**Windows:** el README dice que la app de escritorio con servidor propio ("Run on this computer") es solo para macOS y Linux; en Windows la app se conecta a un servidor que tú corres. `make` funciona en tu Git Bash. Sin probar que `make up` complete en Windows (el compose monta `/var/run/docker.sock`; `.env.example` define `DOCKER_HOST_SOCKET`).

## 3. Camino alternativo: backend y web en el host

Para desarrollar sin contenedores del código (`CONTRIBUTING.md`): `make setup-db` (Postgres y Redis en Docker), `make install`, `make dev` (backend en :8000, necesita DB y Redis) y `make dev-web` (Vite en 127.0.0.1:5173). Pruebas: `make test`, `make test-web`, `make test-all`.

## 4. Claves y qué desbloquea cada una

Obligatorias: **ninguna** para arrancar. Con cero claves tienes precios de Yahoo Finance, fundamentales, análisis, screener, filings de SEC EDGAR y sandbox Docker local; para que el agente responda necesitas **al menos un proveedor de modelo**.

| Qué | Cómo |
|---|---|
| Modelo | Una clave (Anthropic, OpenAI, Gemini, DeepSeek, Qwen/DashScope, Moonshot, Zhipu, MiniMax, OpenRouter, Groq, Cerebras), suscripción (Claude Code o ChatGPT/Codex), plan de código (Kimi, GLM, MiniMax, OpenCode Go) o **modelo local**. |
| Modelo local | `providers.json` trae `ollama` (`http://{HOST_IP}:11434/v1`), `lmstudio` y `vllm`, con modelos dinámicos y solo en modo OSS. `HOST_IP` es `localhost` fuera de Docker y `host.docker.internal` dentro (`src/config/env.py`). **Sin probar** que el backend en Docker alcance tu Ollama de Windows; recuerda que ya probamos que `qwen3.5:9b` necesita `reasoning_effort: none` para no quedarse sin respuesta en agentes. |
| `FMP_API_KEY` | Fundamentales, estados financieros, macro y analistas (hay plan gratuito). |
| `DAYTONA_API_KEY` / `E2B_API_KEY` | Sandboxes en la nube; si no, Docker local. `make daytona-snapshots` / `make e2b-templates` los prepara. |
| Búsqueda web | `TAVILY_API_KEY` (por defecto), `SERPER`, `EXA`, `PARALLEL`, `BOCHA`, `DEEPSEEK`; `FIRECRAWL_API_KEY` para rastreo mejor (el rastreador integrado no necesita clave). |
| `X_BEARER_TOKEN` | Búsqueda en X; se añade como secreto del vault en la página Plugins. |
| `BYOK_ENCRYPTION_KEY` | Cifra claves de usuario; `ensure_env.sh` la genera al crear `.env`. **No la cambies** con datos ya guardados: quedarían ilegibles. |
| Almacenamiento de objetos | `R2_*`, `S3_*` u `OSS_*` con `storage.provider` (snapshots, Drive, adjuntos). Sin él, los bytes van a Postgres. |
| Observabilidad | `LANGSMITH_API_KEY`, `OTEL_EXPORTER_OTLP_ENDPOINT`, Sentry. |
| Computers SSH propios | `sandbox.offered_providers: ["ssh"]` en `agent_config.yaml` + `BYOK_ENCRYPTION_KEY` + `PREVIEW_PROXY_BASE_URL`; opcional el perfil `ssh-gateway` del compose y el binario `helper`. |

## 5. Qué pierdes al auto-hospedar (según el README)

- Datos de mercado: Yahoo o FMP con retraso (~60 s) en lugar de tiempo real; **sin** cadenas de opciones, short interest, float ni top movers.
- Triggers de precio: sondeo cada 30 s, no por tick.
- Canales: solo web y escritorio; los resultados de automatizaciones van a un webhook tuyo (`AUTOMATION_WEBHOOK_URL`). Slack, Discord, Telegram, Feishu e iMessage son del servicio alojado.
- Cuentas: un único usuario local sin login.
- Disponibilidad: solo mientras tu máquina y Docker estén encendidos.

## 6. Riesgos al montarlo

1. **Sin login:** en `HOST_MODE=oss` (el valor por defecto, con o sin `SUPABASE_URL`) la API trata a quien llegue como el usuario local, con tus brókers conectados. Mantenlo en tu máquina o red privada.
2. **Puerto 8000:** con `make up` la API escucha en todas las interfaces (los sandboxes Docker en Linux la alcanzan por el puente). La web solo en tu máquina. Bloquea el 8000 en el firewall.
3. **Trading:** las órdenes son herramientas directas con aprobación por orden y un token de un solo uso verificado en el relay; los brókers que lista la web son Robinhood, Interactive Brokers, moomoo y Webull. No conectes brókers reales hasta haber probado en papel.
4. **Recursos:** los sandboxes Docker comparten CPU, memoria y disco de tu PC; con tu RTX 3080 casi llena (~9,6 de 10 GB) por Ollama a 64 k de contexto, para un modelo local grande y Docker a la vez conviene cargar uno solo.

## 7. Kubernetes (si algún día lo quieres en servidor)

`deploy/k8s/README.md` (kustomize: `base/backend.yaml`, `base/web.yaml`, `settings.env`, componente opcional `ssh-gateway`). El backend corre como uid 10001 con raíz de solo lectura; solo escribe en `/tmp` y `$HOME`. Un segundo pod o `--workers` exige el WriterGuard (apartado 6 de `REVIEW.md`).

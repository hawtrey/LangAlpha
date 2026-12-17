# Pasada profunda (hecha por Claude, no por Codex)

Cubre los puntos 2 a 6 del prompt que Codex no pudo terminar. Marcas: **[código]** leído en el repo, **[vivo]** probado contra el stack local de esta máquina (`make up`, solo lecturas), **[deducido]**. Fecha: 2026-12-17.

---

## 1. Hallazgo principal: la API local no pide credenciales a quien llegue por red

**Qué probé [vivo]** contra tu backend (`0.0.0.0:8000`, `HOST_MODE=oss` por defecto, sin `LANGALPHA_OWNER_SECRET`):

| Petición | Resultado |
|---|---|
| `GET /api/v1/workspaces`, `/computers`, `/mcp/servers`, `/orders`, `/features` por `localhost` | **200** con datos, sin ninguna credencial |
| Las mismas por `http://172.19.176.1:8000` (una IP de tu máquina distinta de loopback) | **200** |
| Con `Host: evil.example.com` | **403** |
| Con `Origin: https://evil.example.com` (como una página web ajena) | **403** |

**Por qué [código]:**
- `verify_jwt_token` devuelve la identidad local si `HOST_MODE == "oss"` (`src/server/auth/jwt_bearer.py:288`) tras `refuse_unless_owner`.
- `is_owner` (`src/server/auth/owner_requests.py:71-79`): sin `LANGALPHA_OWNER_SECRET` y fuera de la app de escritorio, **cualquier** petición cuyo `Host` no sea el del sandbox es "propietaria".
- El `loopback_guard` (`src/server/app/loopback_guard.py`, docstring líneas 1-31) protege contra **páginas web de otros sitios** y contra DNS rebinding: exige `Host` de loopback, **una IP**, o un nombre de red local, y `Origin` de la app donde haya Origin. Una IP pasa **a propósito**; un cliente que no es navegador (curl, un script, otro PC) no envía Origin y pasa.

**Conclusión:** el guard no es una autenticación. Quien alcance el puerto 8000 por red con un cliente no navegador actúa como tú. La documentación del repo ya lo dice ("un servidor OSS sin sesión: quien llegue actúa como el propietario"), y el propio docstring habla de "código ejecutándose como el usuario".

**Alcance real:** con `make up` el puerto se publica en `0.0.0.0:8000` (visto con `docker ps` y `netstat`). Que otro dispositivo llegue **depende del Firewall de Windows y de tu red**, que no he probado desde fuera. No intenté nada contra otras máquinas.

**Qué hacer (propuesto, no aplicado):**
1. Regla del Firewall de Windows que bloquee la entrada al 8000 salvo desde 127.0.0.1 (requiere administrador; si quieres, te la preparo).
2. Poner `LANGALPHA_OWNER_SECRET` en el entorno del backend: con él solo es propietaria una petición que lo lleve (`owner_requests.py:73-79`). La app web local habría que arrancarla con ese secreto; no he probado cómo lo haría la SPA fuera del escritorio.
3. Publicar el puerto solo en loopback (`127.0.0.1:8000:8000` en `docker-compose.yml:109`). **Riesgo sin probar:** los sandboxes Docker llaman al servidor como `host.docker.internal:8000`; el README dice que la API escucha en todas las interfaces justamente para ello en Linux. En Docker Desktop de Windows puede o no funcionar.

---

## 2. Seguridad, en detalle

### 2.1 Órdenes de trading **[código]**
Ya verificado en `REVIEW.md` §24: reclamo único `claim_dispatch` (`order_attempts.py:270-295`), token de ejecución ligado a intento, herramienta y hash de argumentos (README, "Governed orders"), reintento tras 401 solo con credencial rotada (`relay.py:877`), reapertura si el bróker pregunta (`order_attempts.py:298`). Ambos fallan cerrado. No probado contra un bróker real.

### 2.2 Saneado de resultados de herramientas MCP **[código]**
`src/harness/core/mcp_sanitize.py` limita nombres de tools, parámetros y descripciones de **servidores no confiables** (los que añade el usuario, `source="user"`), con tope de 2.048 caracteres para texto que entra en docstrings y prompt (`DEFAULT_TOOL_TEXT_MAX_LEN`). Define una sola sintaxis `${vault:NOMBRE}` para referencias a secretos. **Lo que no hace:** sanear el **contenido de los resultados** de una tool, es decir, el texto que devuelve una web o una fuente de datos. Eso es inyección de prompt por resultados y aquí solo lo mitigan las guardas de herramientas, no un filtro de contenido. [deducido: no encontré un filtro de contenido de resultados; no leí el módulo entero].

### 2.3 Redacción de secretos **[código]**
`LeakDetectionMiddleware` (`src/harness/agent/middleware/tool/leak_detection.py:33`) redacta en los **resultados de herramientas**: valores exactos de secretos que el agente puede ver (variables de entorno de servidores MCP y secretos del vault), tokens de acceso del sandbox (`gxsa_`, `gxsr_`) y tokens de Claude Code (`sk-ant-oat…`). Coincide por **valor exacto o patrón**: un secreto transformado (base64, troceado) no se detecta. No cubre por sí sola logs ni SSE, y **hay un punto sin redactar:** cuando falla una tool MCP, el cliente del sandbox imprime `Arguments: {arguments}` completos en stderr (`mcp_client_runtime.py:778 y 801`), y ese stderr es lo único que ve el agente.

### 2.4 Sandbox Docker: límites de recursos **[código]**
`agent_config.yaml:131-136` y `providers/docker.py`: memoria 4 g, 2 CPU, `no-new-privileges`, `pids_limit` 4096 (`docker.py:267-268`), red `bridge` (o `none`). Hay un hueco para cuota de disco (`_apply_disk_quota`, `docker.py:1108`) **opcional**: el propio código dice que sin cuota "el disco de un contenedor es el del host" (`docker.py:996-997`). Los previews se publican en loopback salvo configuración.

### 2.5 Rutas **[código + vivo]**
505 decoradores de ruta en `src/server/app/`. En modo OSS todas pasan por la misma identidad local (§1), así que **no hay rutas "más protegidas" que otras**; el límite es de red y de Host/Origin, no de ruta. En modo plataforma exige JWT de Supabase (`jwt_bearer.py:290-293`). Rutas que no existen en OSS devolvieron 404 (`/api/v1/account`, `/api-keys`, `/vault`: otros prefijos).

---

## 3. Modelos locales (Ollama)

- **Se conecta bien desde Docker [vivo].** Dentro del contenedor del backend, `host.docker.internal:11434/v1/models` devuelve `qwen3.5:9b`. `HOST_IP` no está definida; el código usa `host.docker.internal` automáticamente si existe `/.dockerenv` (`src/config/env.py:323-326`). El compose añade `host.docker.internal:host-gateway` (`docker-compose.yml:94`).
- **Cómo lo ve LangAlpha [código]:** `providers.json` define `ollama` con `sdk: openai`, `base_url: http://{HOST_IP}:11434/v1`, `access_type: local`, `dynamic_models: true`. Los modelos se listan de `GET /v1/models` y solo se conserva `{id, name}` (`provider_models/service.py:371-387`). La clave es `EMPTY` (`llm.py:976-990`).
- **El riesgo con Qwen3.5 [código + prueba previa]:** un modelo dinámico no trae bloque de razonamiento, así que `apply_reasoning_effort` no escribe nada (`reasoning.py:222`, "ausente significa que el modelo no ofrece control de esfuerzo"). Qwen3.5 piensa por defecto; en mi prueba directa con `max_tokens=300` gastó todo en pensar y devolvió contenido vacío, y con `reasoning_effort:"none"` respondió. **No probé LangAlpha con Ollama de extremo a extremo**, y su `max_tokens` real puede ser mayor y evitar el vacío.
- **Cambio mínimo, sin tocar código [código]:** crear un *modelo personalizado* (`ModelSpec.from_custom`, `src/llms/model_spec.py:373`) para el proveedor `ollama`, declarando `extra_body: {"reasoning_effort": "none"}` o una escalera `reasoning` con su superficie de escritura. La entrada propia manda sobre lo heredado. Eso se hace en Ajustes, no en el repo, así que no choca con upstream.
- **Contexto:** Ollama usa el que pongas (`OLLAMA_CONTEXT_LENGTH`; yo dejé 65.536 con ~9,6 GB de VRAM). Un 9B no se ha probado en LangAlpha con su prompt completo; los modelos pequeños reciben el prompt "detallado" (README, "Prompt guidance").

---

## 4. Qué construir encima sin chocar con upstream (de más barato a más caro)

| # | Idea | Archivos exactos | Riesgo de conflicto |
|---|---|---|---|
| 1 | **Skill propia** (la más barata) | Una carpeta con `SKILL.md` (frontmatter `name`, `description`) en un bundle propio, p. ej. `plugins/mi_bundle/skills/<nombre>/SKILL.md` + `plugins/mi_bundle/plugin.json`. Modelo: `plugins/langalpha_research/skills/3-statements/SKILL.md`. Se puede además guardar por la CLI `la skills save` (el repo prefiere la CLI a código) | Ninguno: carpeta nueva |
| 2 | **Plugin MCP local** con una fuente gratuita | `plugins/<mi>/plugin.json` (`extensions["ai.langalpha"].servers` con `description`, `instruction`, `tool_exposure_mode`), `plugins/<mi>/mcp.json` (`type: stdio`, `command: uv`, `args: run python plugins/<mi>/<x>_mcp_server.py`), el servidor `.py`. Modelo exacto: `plugins/yfinance/` (4 servidores). Las tools del grupo `langalpha_market_data` están bloqueadas por snapshot: no copies sus docstrings | Bajo: carpeta nueva; respeta `mcp_servers/AGENT_CONTRACT.md` |
| 3 | **Pack nuevo** (diario de operaciones, watchlist propia) | `src/packs/<n>/pack.py` + `agent.py`, `routes.py`, `tool.py`, `user_data.py`, `migrations/versions/`; y `web/src/packs/<n>/`. Copiar `examples/packs/example/` (13 archivos, ~1.450 líneas) | Bajo si no tocas la base; **cuidado:** `tests/unit/test_layer_boundaries.py` y `src/packs/CONTRACT.txt` cambian a menudo (42 commits en 30 días), hay que releer `src/packs/REVIEW.md` y `UPGRADING.md` antes de cada actualización |
| 4 | **Proveedor de datos extra** | `src/data_client/<nombre>/`, implementar los protocolos de `src/data_client/base.py` y registrarlo en `registry.py` (hay funciones `_xxx_available()` por proveedor), y añadirlo a `config.yaml` bajo `providers` | **Medio:** `registry.py` y `config.yaml` son archivos de base que upstream toca; el conflicto de fusión es probable |
| 5 | **Proveedor de sandbox** | `src/harness/core/sandbox/providers/` (ver `daytona.py`, `docker.py`, `e2b.py`) y su registro | **Alto:** es el área más densa de `AGENTS.md` y más contratos entre versiones |

Recomendación: empieza por 1 y 2; el 3 cuando necesites persistir datos propios.

---

## 5. Documentación frente a código (casos concretos)

1. **`jwt_bearer.py:9-11, 285-286`** dice que sin `SUPABASE_URL` se omite la auth; el código decide por `HOST_MODE` (`:288`). *Contradice.*
2. **README y `scripts/configure.sh:516`** piden configurar `R2_*`; ningún `.py` de `src/` lee `R2_*`, solo `STORAGE_*`/`S3_*`/`OSS_*` (`utils/storage/__init__.py:55-71`). *Contradice.*
3. **Doc del CLI** (docs.langalpha.ai/cli/overview) apunta a una RC; `cli/package.json:3` declara `0.1.0`. *Desfasada* (según Codex, no recomprobé la web).
4. **`mcp_client_runtime.py:778,801`** imprime argumentos completos al fallar una tool, cuando `AGENTS.md` y el README insisten en que "los secretos no llegan al modelo". *Contradice el espíritu.*
5. **README "Remote access"** dice que con `make up` "el puerto de la web escucha solo en esta máquina" y el 8000 en todas las interfaces: **correcto** (`docker ps`: `127.0.0.1:5173` y `0.0.0.0:8000`). *Confirmada.*
6. **`web/AGENTS.md`** dice que `VITE_SUPABASE_URL` no fija el modo; **confirmado** en `AuthContext.tsx:96-112`, que además avisa por consola. *Confirmada.*
7. **README (tabla de modelos)** lista Groq y Cerebras como "API key"; `models.json` no trae modelos de esos dos y el selector (47 entradas, 16 proveedores) no los incluye; aparecen solo como proveedor (`providers.json`). *Matizable.*
8. **`REVIEW.md` previo (mío)** decía "176 migraciones"; la cabeza de la cadena base es la **177**. *Corregido.*
9. **`AGENTS.md` raíz** dice que `ptc_agent` es un alias "durante una release"; el árbol sigue teniendo `src/ptc_agent/` (alias) y el historial de 30 días muestra 779 cambios de archivo bajo esa ruta: son del traslado `af82486cd` (1.506 archivos). *No es contradicción, pero engaña al medir actividad.*
10. **`pyproject.toml:57`** fija `scrapling==0.4.7` con comentario ("fijado porque importamos módulos privados") y **`Dockerfile.sandbox:170`** instala `scrapling[all]==0.4.15`: dos versiones en el mismo producto. *Inconsistencia real.*
11. **README** habla de `make daytona-snapshots` y `make e2b-templates`; ambos objetivos existen en el `.PHONY` (`Makefile:1`). *Confirmada.*
12. **`config.yaml:31`** y `src/server/AGENTS.md`: `workflow_timeout: 21600` y keepalive 15 s: *Confirmadas.*

No encontré contradicción en: subagentes propios (`research`, `report-builder`, `general-purpose`, `builtins.py:19,36,57`), cifrado con `pgp_sym_encrypt` AES-256 (`encrypted_columns.py:3,17-18`), versión de Python (3.13), uid 10001/65532.

La cifra "workflows de hasta 64 agentes" que anuncia la web **no la encontré en el código**: el tope sale de `WorkflowOrchestrationConfig` (`driver.py:241`, `caps.max_concurrent_children`) y de `get_workflow_orchestration_config()`, que no leí. *No verificada.*

---

## 6. Evolución (git, últimos 30 días, hasta el 17-dic-2026)

- **1.427 commits** en 30 días: 567 `feat`, 411 `fix`, 199 `test`, 138 `refactor`, 37 `docs`, 31 `perf`. Ritmo ~48 commits al día.
- **Dónde cambia más (archivos tocados):** `web/src` (6.865), `tests/unit` (3.708), `src/server` (3.185), `src/harness` (1.137), `src/packs` (311), `libs/edgar-engine` (278), `src/tools` (247), `helper/src` (166), `src/data_client` (105), `desktop/src` (99), `cli/src` (77). El 40 % del cambio es la web.
- **Archivos más tocados:** traducciones (`web/src/locales/zh-CN.json` 100 veces, `en-US.json` 99), `AGENTS.md` raíz (53), `tests/unit/test_layer_boundaries.py` (51), `ChatView.tsx` (46), `src/server/app/setup.py` (44), `src/packs/CONTRACT.txt` (42), `src/packs/__init__.py` (37), `src/packs/finance/pack.py` (29).
- **Qué se está reescribiendo:** el contrato de packs (`CONTRACT.txt`, `__init__.py`, tests de límites) y la composición del servidor (`setup.py`). **No toques en tu fork:** `src/packs/__init__.py`, `CONTRACT.txt`, `test_layer_boundaries.py`, `server/app/setup.py`, `AGENTS.md` ni `web/src/locales/*.json`: cambian varias veces por semana y te darían conflictos continuos. **Zona segura:** carpetas nuevas (`plugins/<tuyo>/`, `docs/`, un pack propio con sus tests).
- **Releases:** `desktop-v0.5.0` el 14-dic y nightly diario (de `gh release list`).

---

## 7. Sin verificar / límites

- No ejecuté tests, ni `multiworker_gate`, ni ningún bróker.
- La accesibilidad **desde otro dispositivo** del puerto 8000 no la probé: solo desde tu propia máquina, incluida una IP no loopback. El Firewall de Windows puede bloquearla.
- No probé LangAlpha con Ollama de extremo a extremo (solo la conexión y el listado de modelos).
- Sin leer: `mcp_sanitize.py` completo, el cuerpo de `LeakDetectionMiddleware`, `WorkflowOrchestrationConfig`.
- Las filas 3 y 7 de §5 vienen en parte de lo que leyó Codex o de la web; no las recomprobé.

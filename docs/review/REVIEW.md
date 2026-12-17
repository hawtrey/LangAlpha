# Revisión completa de LangAlpha (upstream 409b908, 2026-12-17)

Cada punto indica su fuente: **[código]** = lo abrí y lo comprobé; **[doc]** = lo leí en un `AGENTS.md`/README del repo y no lo contrasté con el código. Al final, lo que no hice.

Índice: 19 Producto y web oficial (al final) · 20 Montar el stack (ver `STACK-SETUP.md`) · 1 Capas · 2 Un turno de chat · 3 El agente · 4 PTC y MCP · 5 Sandboxes y computers · 6 Multi-worker · 7 Base de datos · 8 Packs · 9 Lo que el agente "ve" · 10 Clientes · 11 Seguridad · 12 Modelos LLM · 13 Datos de mercado · 14 Toolchain, CI y despliegue · 15 Cómo trabaja el creador · 16 Extender sin conflictos · 17 Puntos frágiles · 18 Qué no verifiqué

---

## 1. Capas

| Capa | Dónde | Regla |
|---|---|---|
| Harness | `src/harness/` + `src/llms/`, `config/`, `utils/`, `observability/` | No importa servidor, tools, packs ni data clients. Lo recibe por `AgentPart` (`agent/parts.py:363`), el host (`agent/host.py`) o su llamador. |
| Servidor | `src/server/` | `app/` rutas → `handlers/` → `services/` → `database/`; `models/` Pydantic; `dependencies/` gates. |
| Packs | `src/packs/<n>/pack.py`, `web/src/packs/<n>/` | Hoy solo `finance`. Ejemplo en `examples/packs/example/`. |

Se hace cumplir con `tests/unit/test_layer_boundaries.py` (cada import) y `tests/unit/test_harness_alone.py` (un turno con esos paquetes prohibidos). `src/ptc_agent` es un alias temporal y nada bajo `src/` puede importarlo. **[doc]**; los archivos de test existen **[código]**, no los ejecuté.

## 2. Un turno de chat **[código]**

1. `POST /{thread_id}/messages` → `send_thread_message`, `src/server/app/threads/messaging.py:291`. La dependencia `_admit_thread_turn` (`:268`) admite el turno; `_SERVER_ONLY_FIELDS` (`:310`) borra campos que solo el servidor puede poner (un usuario no puede falsificar un report-back, un wakeup o un `steer_job_id`).
2. `_handle_send_message` → `astream_agent_workflow` (`messaging.py:718`; definida en `src/server/handlers/chat/agent_run.py:230`).
3. Admisión de la ejecución: `begin_run`, `src/server/services/runs/admission.py:478`.
4. Grafo del turno: `build_agent_graph_with_session`, `src/server/services/agent_build.py:160`. Lee lo que solo el servidor tiene (computers, workspace, vault).
5. `AgentBuilder.build`, `src/harness/agent/agent.py:347`, acaba en `create_agent(...)` de `langchain.agents` (`agent.py:1685`) con `system_prompt`, `tools`, `checkpointer`, `store`.
6. Ejecución: `RunCoordinator` (`runs/coordinator.py:179`), `LocalRunExecutor` (`runs/executor.py:133`), finalización por CAS (`runs/finalization.py:397`), `RecoveryScanner` (`runs/recovery.py:64`). Las transiciones terminales pasan por un único finalize.
7. SSE: `runs/sse_producer.py`; buffer en Redis para reconectar; replay desde el checkpoint de LangGraph; sentinelas de subagentes en `runs/executor.py` y `handlers/chat/run_stream_reader.py`. El índice de eventos que obliga CI es `tests/unit/server/services/history/test_event_ledger.py` **[doc]**.

## 3. El agente

**Roles** (`harness/agent/roles.py`) **[código]**: `analyst` (dentro de un workspace) y `chief_of_staff` (carpeta Home; lee workspaces e hilos y delega con `delegate_to_analyst`, `src/tools/secretary/chief_of_staff.py`). El rol se elige por turno (`turn_route`, `services/turn_runtime.py`) **[doc]**.

**Middleware** **[código]** (nombres de clase tal como se instancian en `agent.py`, líneas 833–1610): AssetGate, LeakDetection, CreditGate, RepeatCallGuard, ComputerUnreachableStop, ToolArgumentParsing, ComputerArgumentGuard, ProtectedPath, CodeValidation, ToolErrorHandling, ToolResultNormalization, FileOperation, Provenance; solo del agente principal: Steering, CommentGuidance, WakeupCancelNotice, SubagentSwitch, BackgroundSubagent, AskUser, PlanState/PlanOff, NotesDue/NotesOff, Multimodal, ImageCapture; comunes: FrozenPrompt, TimeUpToolStop, LargeResultEviction, WakeupQuietGuard, StreamHeartbeat, AnthropicPromptCaching, SystemPromptCache, ToolSurface, EmptyToolCallRetry, PatchToolCalls, FileMountNotice, SenderNaming, SystemPin, ReasoningCompatibility, MemberContext. Parte de ellas vienen de `deepagents`.

**Herramientas base** (`agent/tools/`) **[código]**: `bash`, `code_execution` (ExecuteCode), `file_ops`, `grep`, `glob`, `plan`, `think`, `copy_file`, `computer_reach`, `waiting`.

**Subagentes** **[doc]**: tres propios (`research`, `general-purpose`, `report-builder`) y dos de finance (`data-prep`, `equity-analyst`, en `src/packs/finance/subagents.py`); más los definidos por el usuario en `agent_config.yaml`. El agente principal los detiene con `Task(action="stop")` y los reanuda con `Task(action="resume")`.

**Ejecución de comandos** **[código en el docstring, doc]**: cada llamada a Bash o ExecuteCode corre como un *job* desacoplado en el computer (`core/sandbox/jobs`). El agente principal espera 5 minutos y, si el job sigue, lo "entrega" al hilo (`command_handoff`); un subagente espera hasta que acabe. El job queda como fila `command_runs` y su fin llega al turno vivo o inicia uno nuevo (vigilancia de ~1 s, o pase de 15 s).

## 4. PTC y MCP **[código]**

- El cliente MCP del sandbox **no se genera**: se sube tal cual desde `core/sandbox/mcp_client_runtime.py`; `tool_generator.py` solo genera los módulos *wrapper* por servidor y su documentación, más un epílogo JSON con la configuración por workspace.
- `ToolFunctionGenerator` (`src/harness/core/tool_generator.py:113`) convierte los esquemas de tools MCP en funciones Python con firma, docstring y ejemplo. `_WRAPPER_CODEGEN_MAJOR = "5"`; la versión incluye un hash del runtime y de una muestra de la emisión, para que un cambio llegue a los sandboxes ya creados.
- `mcp_sanitize.py` sanea nombres y textos de tools y distingue servidores no confiables (`is_untrusted_server`). `mcp_registry.py` (1422 líneas) descubre y compone servidores; `mcp_diagnostics.py` diagnostica arranques fallidos.
- Por defecto el modelo no llama MCP directo: escribe Python en `ExecuteCode` y los datos crudos se quedan en el sandbox. Una tool puede ir por la vía directa (una llamada JSON sin sandbox); el grupo `trading` solo admite la directa, y un servidor solo-stdio siempre va por wrapper **[doc]**.
- Servidores built-in: `plugins/` (alternative_data, firecrawl, langalpha_deliverables, langalpha_market_data, langalpha_research, langalpha_service, yfinance) y `mcp_servers/` (utilidades comunes). `mcp.json` es cerrado; la descripción, instrucción y exposición viven en `plugin.json` bajo `extensions["ai.langalpha"]` **[doc]**.

## 5. Sandboxes y computers

**Jerarquía** Usuario → Computer → Workspace → Hilo → Turnos; un workspace es una carpeta del computer **[doc]**.

**Proveedores** `core/sandbox/providers/` **[código]**: `daytona.py`, `e2b.py`, `docker.py`, `local.py`, `ssh.py` (+ helpers `_ssh_*`, `_docker_*`, `_daytona_*`, `_e2b_*`). Selección en `agent_config.yaml` → `sandbox.provider`; si no está, autodetección por clave (Daytona, luego E2B, luego Docker); `SANDBOX_PROVIDER` lo anula; `ssh` solo se ofrece como opción por usuario **[código en el yaml]**.

**Runtimes dentro del computer** **[doc]**:
- *jobs*: comandos en segundo plano con log en `.agents/threads/<thread8>/commands/<id>.log`; el vigilante atiende hasta 32 computers por worker.
- *browser_runtime*: un Chrome por computer, compartido por todos los hilos; el agente lo maneja con `agent-browser` y la persona lo ve en la pestaña Browser. Política administrada que lo aleja de hosts de metadatos cloud y puertos de servicio del computer (una barrera, no un aislamiento).
- *livefs_runtime*: demonio FUSE por computer que sirve archivos del servidor (memoria, perfil, automatizaciones, workflows; transcripciones en solo lectura) como ficheros normales, bajo `/mnt/livefs`, autenticado con un token opaco (~1 h). Si no hay FUSE (Docker sin `/dev/fuse`, máquina SSH) las tools de archivos acceden por proceso y el código se rechaza.
- *toolset_runtime*: herramientas de la imagen que cambian sin reconstruirla, fijadas en `units.json` (binarios o wheels con digest); un pack puede añadir wheels (`AgentPart.sandbox_wheels`).
- *supervisor_runtime* (`daemon.py`, `protocol.py`): existe como demonio del sandbox; por su nombre y archivos es el supervisor, pero no leí su código.

**Computers SSH** **[doc]**: el agente corre como el usuario de login bajo `root_dir` (`~/langalpha`); una máquina que el servidor no puede alcanzar sale hacia el *tunnel gateway* (`src/server/ssh_gateway/`); el runtime Python vive en `~/.langalpha/runtime/<id>/` y su disposición es un contrato entre versiones (existe `ssh-downgrade.md`).

## 6. Multi-worker **[doc]**

Verdad en Postgres (ledger de runs + locks advisory); Redis solo coordinación y transporte; memoria del proceso solo contexto de ejecución. Prohibido: dict/set a nivel de módulo que consulte una ruta, tratar el estado local del executor como verdad, señales solo-Redis sin respaldo durable, lectura-modificación-escritura sin CAS o lock, escrituras de checkpoint fuera de `WriterGuard`. Liveness = lock advisory; estado = fila del ledger. El síntoma típico de un fallo: "funciona si productor y consumidor caen en el mismo worker, falla ~50 % con `--workers 2`". Verificación: `scripts/multiworker_gate/`. Cada proceso toma un lock de presencia (`services/runs/fence_presence.py`); un segundo pod, host o `--workers` exige el fence.

## 7. Base de datos **[código]**

- `psycopg3` async, sin ORM; dos pools (datos de app y checkpointer de LangGraph). `langgraph-checkpoint-postgres>=3.2.0,<4`.
- 176 archivos en `migrations/versions/` y la cabeza de la cadena base es la revisión 177 (Alembic con SQL crudo) y una cadena propia por pack con su tabla de versión. `python -m src.packs.migrate upgrade` corre la base y luego los packs bajo un lock advisory; el servidor no arranca con revisiones pendientes. La imagen backend migra al arrancar salvo `SKIP_MIGRATIONS=1`.
- Tablas (extraídas de los `CREATE TABLE`, lista parcial), agrupadas:
  - **Conversación**: `conversation_threads`, `conversation_queries`, `conversation_responses`, `conversation_usages`, `conversation_feedback`, `thread_transcripts`, `thread_transcript_files`, `thread_search_turns`, `thread_handles`, `turn_slices`.
  - **Ejecución**: `computer_runs`, `command_runs`, `subagent_runs`, `subagent_tasks`, `task_run_slices`, `hook_outbox`, `hook_executor_presence`, `idle_compactions`.
  - **Computers y acceso**: `computers`, `computer_cli_tokens`, `computer_cli_calls`, `computer_data_tokens`, `livefs_tokens`, `livefs_links`, `ssh_tunnels`, `ssh_gateway_keys`, `ssh_gateway_state`, `sandbox_egress_grants`, `server_keys`, `abandoned_sandboxes`.
  - **Producto**: `automations`, `automation_executions`, `drive_*`, `kb_entries`, `kb_publications`, `shared_workspaces*`, `share_links`, `artifact_*`, `bots`, `home_*`, `provenance_records`.
  - **Integraciones**: `mcp_server_profiles`, `user_mcp_*`, `user_api_keys`, `user_firecrawl_accounts`, `org_catalog_*`, `deployment_settings`, `platform_secret_rollouts`.
  - **Trading**: `trading_permissions`, `trading_permission_events`, `order_attempts`; de finance: `finance_market_layouts`.
- Las columnas sensibles se cifran (`src/server/database/encrypted_columns.py`); las claves del setup en la app viven cifradas en `deployment_settings`.

## 8. Packs

- Un pack declara rutas, comprobaciones de arranque, ejecutores de outbox, servicios de fondo, tipos de wakeup, triggers de automatización, familias de conectores, archivos de perfil, anclas de comentarios, subagentes, skills, prompts, migraciones y su parte web **[doc]**. Clases: `Pack`, `ServerPart`, `HttpPart` (en `src/packs/`), `AgentPart` (`harness/agent/parts.py:363`) **[código]**.
- `finance` (`src/packs/finance/pack.py`) aporta mercado, SEC, órdenes gobernadas, capas de mercado y los subagentes `data-prep` y `equity-analyst` **[código]**.
- Selección: clave `packs` de `config.yaml` (ausente → finance; lista vacía → ninguno) y `VITE_PACKS` en la web **[doc]**.
- Contrato: `src/packs/CONTRACT.txt`, `MIGRATIONS.md`, `UPGRADING.md`, `REVIEW.md`; un cambio incompatible sube `CONTRACT_VERSION` (`tests/unit/packs/test_contract_catalog.py`) **[doc]**. CI corre el servidor y la web sin packs y con solo el pack de ejemplo (`backend-unit-no-packs`, `pnpm build:no-packs`, `pnpm build:example`).
- Para añadir uno: copiar `examples/packs/example/` (contiene `pack.py`, `agent.py`, `routes.py`, `tool.py`, `plugins/`, `prompts/`, `reading_list.py`…), seguir `src/packs/REVIEW.md` y correr la suite en ambos modos **[código]**.

## 9. Lo que el agente "ve" **[doc]**

- **Memoria** (niveles usuario y workspace) en el `BaseStore` de LangGraph; su índice entra en la línea base por hilo del *runtime context*, congelada al inicio del turno para la caché de prompt y reconstruida en la compactación.
- **Scratchpad** (`middleware/compaction/notes.py`): carpeta por hilo `.agents/scratchpad/<thread8>/` con notas de checkpoint; pide un checkpoint cuando el margen bajo el umbral de resumen cae a 40 k tokens o 15 %, y tras 30 llamadas sin escribir notas.
- **Wakeups** (`schedule_wakeup`, solo el agente principal): se programa un turno futuro por hora, cron, movimiento de precio o fin de una orden; un wake sin novedades termina con `quiet`. Registro de tipos en `src/tools/wakeups/kinds.py`; almacenamiento en `src/server/database/wakeups/`.
- **Forks** (`POST /threads/{id}/fork`, `src/server/services/forks/`): un hilo nuevo con un checkpoint propio y el resto prestado de sus ancestros.
- **Memos y Drive** (`src/server/services/drive/`), **transcripciones** (`src/harness/agent/transcript/`), contexto de miembro en workspaces compartidos (`middleware/member_context/`), **bots** (`src/server/services/bots/`) y **automatizaciones** (`services/automation_*`).

## 10. Clientes

- **Web** **[doc + código]**: React 19, Vite 8, Tailwind 4, TanStack Query. `api/client.ts` es un `fetch` fino que conserva la forma de axios; el SSE del chat usa `fetch()` + `ReadableStream` crudo (`streamFetch()` en `pages/ChatAgent/utils/api/transport.ts`), no el cliente. Auth dual por `VITE_HOST_MODE`: `platform` → Supabase, `oss` → usuario local `local-dev-user`. Páginas: ChatAgent, Dashboard, Drive, Knowledge, Automations, Bots, Orders, MarketView, Plugins, Settings, Setup, Onboarding, SharedChat, Detail, Legal, Login. `pnpm build` ejecuta `tsc -b`, `vite build` y `check-critical-path` (presupuesto de primera carga).
- **Desktop** **[doc]**: Electron 43 como *wrapper* de URL remota (no lleva el bundle web); en macOS/Linux OSS puede llevar su propio stack (Python, backend, web, Postgres y Valkey). Eligieron Electron sobre Tauri por control del motor de render y coste del shell (~2000 líneas JS); el documento dice que la decisión es de esta etapa.
- **CLI `la`/`langalpha`** **[código]**: Node ≥20, un solo archivo `dist/la.mjs` sin dependencias; comandos en `cli/src/commands/`: apps, auth, automations, catalog, computers, drive, knowledge, models, skills, threads, vault, workspaces. TLS híbrido post-cuántico (X25519MLKEM768) si el Node lo trae.
- **Helper** **[doc]**: binario Rust que mantiene el túnel de una máquina sin servidor SSH hacia el gateway y responde a los logins SSH del backend; canal de control `langalpha-control`; se empaqueta como *login item* en la app de Mac (vista previa "Remote control").

## 11. Seguridad y confianza

**Modelo de confianza [doc]:** los workspaces de un computer comparten usuario del SO y se confían entre sí; computers distintos separan archivos y código pero **no del Chief of Staff**, que los alcanza todos; los servidores MCP y secretos son por usuario, así que un secreto llega a todos sus computers.

**Controles que encontré [código]:**
- **Aprobación en la app** (`src/server/dependencies/cli_approval/`): borrados, workspaces nuevos, quitar un computer, iniciar trabajo en otro computer, entregar un secreto o publicar en una base de conocimiento esperan la respuesta del usuario; el valor de un secreto nunca viaja en la petición ni por Redis.
- **Auth** (`src/server/auth/`): `jwt_bearer.py` verifica JWT asimétricos (RS256/ES256) con JWKS de Supabase; además `pats.py` (tokens personales), `computer_token_core.py`, `oauth_resource.py`, `ws_auth.py`.
- **Egress relay** (`src/server/services/egress/`): concesiones, autenticación del sandbox y paso de streaming; las tools directas de trading pasan por aquí.
- **Cifrado de columnas**: `database/encrypted_columns.py`.
- **Sandbox**: barrera de Chrome contra hosts de metadatos cloud; `mcp_sanitize.py` y `LeakDetectionMiddleware`.

**Riesgo real a tener en cuenta [código, corregido tras revisión de Codex]:** la autenticación se omite según `HOST_MODE`, **no** según `SUPABASE_URL`. `verify_jwt_token` (`src/server/auth/jwt_bearer.py:288`) devuelve la identidad local `LOCAL_DEV_USER_ID` siempre que `HOST_MODE == "oss"`, que es el valor por defecto si la variable no está definida (`src/config/env.py:98-111`); poner `SUPABASE_URL` por sí solo no cambia el modo. El docstring del mismo archivo (líneas 9-11 y 285-286) dice lo contrario y está desfasado. En modo OSS se aplica además un control de propietario (`owner_requests.refuse_unless_owner`, `src/server/auth/owner_requests.py:71-79`): sin `OWNER_SECRET` y fuera de la app de escritorio, cualquier petición que no nombre el host del sandbox pasa por propietaria. No expongas una instancia OSS a Internet.

## 12. Modelos LLM **[código]**

`src/llms/manifest/models.json` lista **47 modelos** de **16 proveedores**: openai (4), anthropic (4), gemini (4), deepseek (1), z-ai (2), z-ai-cn (2), minimax (2), dashscope (3), dashscope-intl (3), moonshot (2), moonshot-coding (2), codex-oauth (4), xai (3), grok-oauth (3), claude-oauth (4), claude-code (4). Hay vías OAuth (Codex, Grok, Claude) y soporte de Claude Code gestionado (`harness/core/claude_code_managed.py`). Las llamadas del servidor pasan por `LLMService.complete`, nunca por `create_llm()` (lo fija `test_llm_constructor_boundary.py`) **[doc]**.

## 13. Datos de mercado **[código en config.yaml]**

- Para barras diarias/intradía de mercado: `langalpha-data` para EE. UU.; `tushare` para A-shares (barras diarias ajustadas, con instantáneas en tiempo real); el resto cae en la cadena de fallbacks. La cadena de proveedores por defecto es `langalpha-data` → `fmp` → `yfinance`.
- `src/data_client/` implementa el protocolo con `fmp/`, `yfinance/`, `tickertick/`, `langalpha_data/`, EDGAR (13F, Form 144), caché TTL y SWR. `libs/market-protocol` define claves `SYMBOL.MIC`, calendarios y enrutado; `libs/edgar-engine` los filings; `libs/chartkit` los gráficos del sandbox.
- Un poller de noticias mantiene calientes los feeds globales en Redis.

## 14. Toolchain, CI y despliegue

- **Python** ≥3.13 (`pyproject.toml`; comentario: 3.13 arregla un bug de `asyncio.Condition` en los pools de Redis). Gestor `uv`; `ruff`, `black`, `pytest` (+ xdist, asyncio, socket, rerunfailures). Fijados a propósito: `scrapling==0.4.7` (módulos privados), `mcp==2.0.0`, `langgraph>=1.2.19,<2` (los checkpoints en formato delta no los lee langgraph<1.2), `aiodocker<0.27`, `e2b<2.54`.
- **JS**: pnpm, ESLint 10, Vitest 5, Playwright, TypeScript, Vite 8.
- **Tests**: 1825 archivos `test_*.py` en `tests/` (por defecto solo `tests/unit/`; `-m integration` y `-m regression` necesitan APIs reales) y 1499 archivos de test web.
- **Makefile** **[código]**: `up`/`down`/`clean` (stack Docker), `config` (asistente), `dev`/`dev-web`, `test`, `test-web`, `test-sandbox`, `test-market-protocol|chartkit|edgar-engine`, `test-all`, `lint`, `data-probe`, `setup-db`, `migrate`, `daytona-snapshots`.
- **CI** (`.github/workflows/`, 13 en upstream) **[código en cabeceras]**: `test` (push/PR a `main`), `claude-code-review` (revisión con Claude en cada PR), `claude` (responde a `@claude`), `fork-integration` y `sandbox-integration` (se activan por rutas del harness), `sandbox-image` (reconstruye la imagen al tocar `Dockerfile.sandbox` o el toolset), `yahoo-live` (al tocar yfinance), `helper`, `cli-release` (tags `cli-v*`), `release` (manual, versión CalVer), `desktop-build|nightly|release` (nightly 07:17 UTC). Actions fijadas por SHA; Dependabot semanal con 7 días de enfriamiento.
- **Despliegue**: `docker-compose.yml` (postgres 18, redis 7, backend, frontend node 22, cli node 24, `ssh-gateway` opcional), `deploy/Dockerfile.backend|web`, `Dockerfile.sandbox`, kit Kubernetes (`deploy/k8s/`, kustomize) con raíz de solo lectura y uid 10001; OpenSSL ≥3.5 comprobado en la construcción (`deploy/check_openssl`) **[doc]**.

## 15. Cómo trabaja el creador (deducido; no hay lista oficial)

- Revisión con IA en cada PR (`anthropics/claude-code-action`) y `AGENTS.md` en cada módulo, escritos para agentes; `CLAUDE.md` solo importa `AGENTS.md`. Principios propios: verificar con llamadas reales antes de fijar con tests; los docstrings de tools son prompt y están bloqueados por snapshot (`tests/unit/mcp_servers/agent_docstring_lock.json`).
- Ritmo: ~500 `feat`, 376 `fix`, 177 `test` desde el 20-nov; Desktop v0.5.0 el 14-dic; nightly diario.
- Roadmap público (README): agentes afinados para cripto y mercados de predicción; que tu propio agente (ChatGPT, Claude) entregue operaciones a LangAlpha. Hecho: harness, app desktop, brokers con órdenes gobernadas.
- Lo que **no** se puede saber desde el repo: su editor, su máquina, sus agentes locales.

## 16. Para añadir cosas propias sin pelearte con upstream

1. **Pack nuevo** (`src/packs/<n>/` + `web/src/packs/<n>/`): el camino previsto; añade rutas, tools, subagentes, skills y migraciones sin tocar la base.
2. **Plugin MCP** (`plugins/<n>/` con `plugin.json` + `mcp.json`).
3. **Skills y `la`**: el repo prefiere un comando `la` a una tool nueva (no cuesta contexto).
4. **Proveedores** (búsqueda, datos, sandbox): las issues abiertas piden Floo, boxd, You.com, Adanos, etc.; hay manifiestos y catálogos para ello.
5. Mantén tus cambios en archivos nuevos: así la fusión automática de tu fork casi nunca da conflicto.

## 17. Puntos frágiles o con regla estricta

- **Lifecycle de turnos, streaming, propiedad de subagentes**: reglas multi-worker estrictas; verificar con `scripts/multiworker_gate/` y con 2 workers.
- **Contrato de runtimes SSH** entre versiones y su downgrade.
- **Docstrings de tools MCP y de market_data directas**: bloqueados por snapshot.
- **Fronteras de capas**: cualquier import cruzado rompe CI.
- **Dependencias con pin deliberado** (apartado 14). Subir `langgraph` y bajar luego deja hilos sin poder resumir.
- **Imagen backend**: raíz de solo lectura; todo lo que escriba fuera de `/tmp` y `$HOME` falla en Kubernetes.
- **Auth omitida en `HOST_MODE=oss`** (por defecto), sin depender de `SUPABASE_URL` (apartado 11).

## 18. Qué no verifiqué

- No ejecuté tests, `multiworker_gate` ni la app.
- No leí `mcp_registry.py` ni los middleware por dentro, ni el código de la auth y el vault más allá de cabeceras; no busqué vulnerabilidades. Esto es un mapa, no una auditoría.
- Lo marcado **[doc]** viene de los `AGENTS.md`, que el propio repo advierte que pueden envejecer.
- La lista de tablas es parcial, de una búsqueda de texto (no de una base viva). Los recuentos de workflows y tests son de archivos, no de casos.
- Las tecnologías del creador son una deducción del repo.

## 19. Producto y web oficial (langalpha.ai, docs.langalpha.ai) **[web, 2026-12-17]**

Fuente: lo que devolvieron las páginas; no verifiqué precios ni cifras con otra fuente.

- **Qué dicen que es:** "el harness open source para trading agéntico". Agentes con workspace (notas y archivos) que pueden trabajar días o semanas; despiertan por alertas de precio, horas programadas o ejecución de órdenes; un Chief of Staff reparte trabajo a analistas por workspace, con workflows de hasta **64 agentes**; un panel *Sources* registra cada llamada a datos con un SHA-256 del resultado.
- **Canales (solo alojado):** iMessage, Slack, Telegram, Discord, Feishu.
- **Brókers:** Robinhood, Interactive Brokers, moomoo, Webull; las capacidades varían (Webull no ofrece órdenes reales). Permisos de trading desde "sin trading" hasta autonomía total; las órdenes reales piden aprobación por defecto.
- **Datos:** EE. UU. en directo; A-shares con cotización en tiempo real; resto del mundo y opciones de EE. UU. con 15 min de retraso. **53 tools integradas, 26 vendors conectables, ~500 fuentes de catálogo.**
- **Precios (alojado):** Free $0 (1.000 créditos/mes), Plus $20 (18.000), Pro $40 (38.000), Max $100 o $200 (100.000 o 220.000). Con tu propia suscripción (Claude, ChatGPT, Grok) o un plan de código (Kimi, GLM, MiniMax, OpenCode Go) el uso del modelo no consume créditos. 1 USD = 1.000 créditos (`providers.json`).
- **Dónde corre:** alojado en AWS US East con computers en la nube; auto-hospedado con Docker o en un Mac/Linux por SSH; app de escritorio para macOS, Windows y Linux (iOS "próximamente").
- **Búsqueda web:** Tavily, Exa, Serper y otros, más Firecrawl.
- **Enlaces:** plataforma `platform.langalpha.ai/login`, descargas `langalpha.ai/download`, docs `docs.langalpha.ai`, contacto `contact@ginlix.ai`.
- **Estructura de la documentación:** conceptos (Computers, Sandboxes y SSH, Workspaces, Hilos y turnos, Chief of Staff y Analistas, Archivos y persistencia, Memoria/memos/scratchpad, Skills, Plugins/MCP/PTC, Modelos y claves, modo Claude Code, Brókers y órdenes, Automatizaciones/wakeups, Apps de chat, Compartir), comparativas ("¿Automatización o wakeup?", "¿Skill, plugin o MCP?"), ejemplos (informe inicial, preview de resultados, modelos de valoración, portfolio) y referencia de CLI y API HTTP.
- **Diferencias alojado vs auto-hospedado:** ver `STACK-SETUP.md` §5.
- **Frontend `web/`** (la app, no la web comercial): ver §10.

## 20. Montar el stack

Ver [STACK-SETUP.md](STACK-SETUP.md): requisitos comprobados en esta máquina (el demonio de Docker no estaba arrancado), pasos de `make up`, claves, el proveedor local `ollama` y riesgos.

## 21. Segunda revisión (Codex) y su contraste

Informe completo: [CODEX-FINDINGS.md](CODEX-FINDINGS.md) (6 apartados, 13 hallazgos de seguridad, ~450 referencias a código; lo generó Codex, de solo lectura y sin ejecutar nada). Lo que contrasté yo con el código:

- **Confirmado y corregido:** la auth local depende de `HOST_MODE=oss` y no de `SUPABASE_URL` (`jwt_bearer.py:288`); el apartado 11 ya refleja esto.
- **Confirmado:** `mcp_client_runtime.py:778` y `:801` imprimen `Arguments: {arguments}` completos en stderr cuando falla una tool MCP; si un argumento lleva un secreto, llega al log y al agente.
- **Confirmado en vivo:** `docker-compose.yml:109` publica el backend en `0.0.0.0:8000` (lo vi con `docker ps`).
- **Sin contrastar por mí** (solo los leí en su informe): preview con cabeceras en Redis (`preview_capabilities.py`), vault materializado en la raíz compartida del computer (`assets.py:174-185`), política de órdenes (`trading_permission.py`) y excepción de `AuthContext` en la web que puede parecer sesión activa con llamadas 401.
- Los 5 hallazgos principales de Codex: (1) exposición del backend en modo OSS, (2) secretos en diagnósticos MCP, (3) confianza compartida entre workspaces y alcance del vault, (4) credenciales de preview en Redis, (5) órdenes gobernadas y su pregunta por orden configurable.

## 22. Tercera pasada (Codex): inventario completo

Informe: [CODEX-STACK.md](CODEX-STACK.md) (1.653 líneas, 22 tareas) y datos estructurados en [stack-inventory.json](stack-inventory.json) (227 dependencias directas, 404 variables de config, 47 modelos, 11 servidores MCP, 14 workflows, 5.876 commits de upstream). Su recuento de evidencia: 1.277 [código], 107 [web], 10 [deducido]; no pudo leer hosting, CDN ni analítica de la web comercial (HTTP 403).

Contrastado por mí con el repo: 5.876 commits en `upstream/main`, 14 workflows (13 de upstream + `sync-upstream.yml`), uid 10001 en backend y 65532 en web (`deploy/k8s/base/*.yaml`), el traslado `af82486cd` (1.506 archivos) y el comportamiento de `_configured_bucket` (`src/utils/storage/__init__.py:55-71`: sin bucket el almacenamiento se desactiva con un aviso).
Aplicado: sus 7 correcciones al C4 y el arreglo de `sync-upstream.yml` (su hallazgo 3 era real: con HEAD ya merge y upstream sin novedades, el `--amend` reescribía el commit y el push fallaba; ahora solo actúa si el merge acaba de ocurrir).
Sin contrastar: el resto de sus 10 hallazgos (R2 vs `STORAGE_*`, imagen web que solo exporta, Scrapling fijado distinto en backend y sandbox, CLI en RC en la doc, 20 computers SSH por usuario por defecto).

## 23. Cómo está montada la web comercial (pasivo, 2026-12-17)

Fuente: una petición GET normal a `https://langalpha.ai/`, `https://docs.langalpha.ai/` y `https://platform.langalpha.ai/login`, leyendo solo cabeceras y HTML públicos. Sin pruebas activas. Codex no pudo hacerlo por HTTP 403; con un `curl` normal respondieron 200.

| Qué | Dato | Certeza |
|---|---|---|
| CDN y hosting | **Cloudflare** en las tres (`Server: cloudflare`, `CF-RAY`, `CF-Cache-Status: HIT`, `Speculation-Rules: /cdn-cgi/speculation`). La home además lleva `x-worker-version`, lo que apunta a un **Cloudflare Worker** | [web] cabeceras; "Worker" es [deducido] |
| Web principal (`langalpha.ai`) | **SPA con React + Vite**: `modulepreload` y `/assets/app-*.js`, chunks `react`, `react-dom`, `i18n`, `client`, `uiMotion`; marcadores `__VITE`. Cabeceras por contexto (`Vary: Cookie, Accept-Language`). Datos estructurados `ld+json` | [web] HTML |
| Docs (`docs.langalpha.ai`) | **Astro v7.4.4 + Starlight v0.42.8** (`<meta name="generator">`), búsqueda con **Pagefind**. Estático (`Content-Type: text/html`) | [web] HTML |
| Fuentes | **Geist** (home y docs) y **Sora** (docs), servidas desde su propio dominio, no desde Google Fonts | [web] CSS |
| Analítica y scripts de terceros | **Ninguno detectado** en el HTML inicial (sin Google Analytics/GTM, PostHog, Plausible, Hotjar, Sentry ni Cloudflare Web Analytics). Puede cargarse después de ejecutar JS | [web]; ausencia solo en la carga estática |
| Login | `platform.langalpha.ai/login` responde 200 tras Cloudflare; el CSP `frame-ancestors 'self' https://app.langalpha.ai` revela un host `app.langalpha.ai` que puede incrustar la página | [web] cabecera |
| Región AWS | **No determinable**: Cloudflare oculta el origen. La cifra "AWS US East" que cité en §19 viene del texto de la propia web, no de una señal técnica | — |

Coherencia con el repo: la home usa React + Vite, igual que `web/` (React 19, Vite 8), aunque no puedo afirmar que sea el mismo código. No se leyó nada autenticado.

## 24. Contraste propio de los hallazgos pendientes (tras agotarse los tokens de Codex)

Codex solo llegó a dos párrafos de la cuarta pasada (no existe `CODEX-DEEP.md`). Esto lo comprobé yo abriendo el código.

**Órdenes gobernadas, dos excepciones a "un solo envío" [código]**
- *Reintento tras 401* (`src/server/services/egress/relay.py:836-892`): el reclamo del envío se toma antes (`governed.claim()`, `:845`) y el reintento reusa ese reclamo, con la hipótesis escrita en el comentario de que "un proveedor que rechazó el bearer no ejecutó la llamada". Solo reintenta **una vez** y **solo si la credencial rotó** (`current.generation > rejected.generation`, `:877`); si no, marca `needs_reauth`. Es una hipótesis sobre el comportamiento del bróker, no una garantía del sistema.
- *Reapertura si el bróker pide más datos* (`governed_reply.py:83-100`, `order_frames.py:65-85`, `order_attempts.py:298-325`): si la respuesta es una pregunta (`asks_for_input`), `reopen_dispatch` devuelve `dispatched_at` a nulo para que la continuación lo reclame. Si la aprobación caducó mientras tanto, la orden pasa a `refused` en vez de reabrirse. Si falla la reapertura, la continuación encuentra el envío tomado y se rechaza: **falla cerrado**.
- Matiz: ambos mecanismos dependen de interpretar la respuesta del bróker (un 401, o el texto que `asks_for_input` reconoce). Un bróker que ejecutara y aun así devolviera 401 o una pregunta rompería la hipótesis. Esto no lo he podido probar contra ningún bróker real.

**Otros hallazgos verificados**
- **g) Scrapling distinto [CONFIRMADO]:** backend `scrapling[fetchers]==0.4.7` (`pyproject.toml:57`, fijado por importar módulos privados) y sandbox `scrapling[all]==0.4.15` (`Dockerfile.sandbox:170`). Dos versiones y dos conjuntos de extras.
- **f) Imagen web [CONFIRMADO]:** el último `FROM` de `deploy/Dockerfile.web` es una etapa `alpine` que solo exporta `/dist`; el servidor Caddy es el target `serve`. Hay que construir con `--target serve` (`deploy/k8s/README.md:199-204`); sin él se obtiene una imagen que no sirve HTTP.
- **d) AuthContext [CONFIRMADO, y está documentado en el propio código]:** con `VITE_HOST_MODE=platform` y sin `VITE_SUPABASE_URL/_KEY`, `AuthProvider` muestra la UI "local-dev" firmada y escribe un `console.error`; las peticiones salen sin autenticar y el backend las rechaza (`web/src/contexts/AuthContext.tsx:96-112`).
- **e) R2 [CONFIRMADO]:** ningún `.py` de `src/` lee `R2_*`; `_configured_bucket` solo mira `STORAGE_BUCKET_NAME`, `S3_BUCKET_NAME` u `OSS_BUCKET_NAME` (`src/utils/storage/__init__.py:55-71`). Rellenar solo las `R2_*` de `.env.example` deja el almacenamiento desactivado con un aviso. El README y `scripts/configure.sh:516` dicen "pon R2_*", así que **la documentación contradice al código**.
- **Sin contrastar aún:** a) credenciales de preview en Redis, b) vault en la raíz compartida, c) política de pregunta por orden completa, y los puntos 2-6 del prompt de la cuarta pasada.

## 25. Auditoría de completitud del C4 contra el inventario

`docs/architecture/catalog.c4` se **genera** con `python docs/architecture/gen_catalog.py` a partir de `stack-inventory.json` y de los programas instalados; se regenera tras cada actualización del inventario. Cubre: 11 servidores MCP con transporte, ruta y credenciales; ~35 proveedores LLM agrupados por tipo de acceso (clave, suscripción, plan de código, local); 4 brókers; fuentes de mercado, búsqueda y 5 canales de chat; 4 almacenes de objetos; observabilidad; ~90 dependencias clave con su versión bloqueada; 10 lenguajes con sus líneas; 7 bundles de plugins con sus skills; Caddy; los 14 workflows uno a uno; las 4 unidades del toolset; el kit de Kubernetes; y los programas necesarios (Docker, Python 3.13, uv, Node, pnpm, make, git, cargo, Ollama, gh, LikeC4) con su versión en esta máquina.

Resultado de comparar inventario y modelo: **servicios, workflows, unidades del toolset, plugins, servidores MCP y proveedores, todos presentes**. Huecos que se cerraron: Caddy, 5 workflows, 3 unidades del toolset, 3 bundles de plugins, Kubernetes. Quedan sin elemento propio: las 404 variables de configuración (están en el JSON) y los 41 paquetes del sandbox (un solo elemento con la lista). Estado del modelo: 317 elementos, 190 relaciones, 23 vistas.

Programas necesarios, comprobados aquí: todos instalados (Docker 29.10.1, Python 3.13.12, uv 0.13.13, Node 24.22.3, pnpm 11.25.0, make 4.4.1, git 2.56.1, cargo 1.100.1, Ollama 0.40.23, gh 2.106.1). Para correr el stack solo hace falta Docker con el demonio arrancado.

## 26. Pasada profunda de Claude (puntos 2-6 que Codex no terminó)

Informe: [DEEP-PASS.md](DEEP-PASS.md). Lo más importante, **probado en vivo contra el stack local**: con `make up` la API escucha en `0.0.0.0:8000` y responde 200 con datos a una petición sin credenciales, tanto por `localhost` como por una IP no loopback; el guard solo bloquea `Host` ajeno y `Origin` de otras webs (403), no a un cliente que no sea navegador. Incluye: seguridad en detalle, modelos locales (Ollama alcanzable desde el contenedor, y el riesgo del razonamiento de Qwen3.5), cinco ideas propias de más barata a más cara, 12 casos documentación-frente-a-código y la evolución de los últimos 30 días con qué archivos no tocar en el fork.

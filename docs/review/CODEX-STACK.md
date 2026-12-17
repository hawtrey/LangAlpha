# LangAlpha · Inventario de construcción, distribución y evolución

## Resumen ejecutivo

1. [código] La foto de `custom` es `343894a9a` y la referencia local de `upstream/main` es `409b90816`, con corte el 17 de diciembre de 2026.
2. [código] En `343894a9a` hay 9.574 archivos de texto con 2.207.925 líneas físicas, de ellas 1.321.037 de Python.
3. [código] Los manifiestos contienen 227 declaraciones directas entre Python, npm y Cargo, contando grupos y proyectos por separado (`pyproject.toml:2`, `web/package.json:6`, `helper/Cargo.toml:1` y tabla A2).
4. [código] El selector incluye 47 entradas con 16 identificadores de proveedor. Hay 17 configuraciones base y 15 variantes (`src/llms/manifest/models.json:2` y `src/llms/manifest/providers.json:2,822`, tablas A4).
5. [código] El catálogo de precios tiene 36 filas. El cálculo admite proveedor padre y diferencias de caja (`src/llms/pricing_utils.py:220-259`).
6. [código] Siete paquetes distribuyen 42 skills y 11 servidores MCP. El inventario separa 69 registros locales y siete permisos remotos (`src/harness/config/plugins.py:276-277` y A5).
7. [deducido] Configurar solo los nombres R2 de la plantilla puede dejar inactivo el almacenamiento (`.env.example:197-201` y `src/utils/storage/__init__.py:55-71`).
8. [código] La imagen web distingue el target HTTP `serve` y una etapa final de exportación (`deploy/Dockerfile.web:58-74`).
9. [código] La aplicación empaqueta dos renderizadores y la CLI en la imagen Python (`deploy/Dockerfile.backend:130-147`).
10. [código] Kubernetes usa 10001 para el backend y 65532 para Caddy, ambos con raíz de solo lectura (`deploy/k8s/base/backend.yaml:47,136` y `deploy/k8s/base/web.yaml:36,65`).
11. [código] A los 13 workflows del upstream se añade la sincronización horaria del fork (`409b90816` y `.github/workflows/sync-upstream.yml:2-26`).
12. [código] La publicación de escritorio OSS está separada de CLI y CalVer (`.github/workflows/desktop-release.yml:82,346`, `.github/workflows/cli-release.yml:38-43`, `.github/workflows/release.yml:45`).
13. [código] El historial de upstream reúne 5.876 commits. El traslado de 2.140 rutas en `af82486cd` condiciona las comparaciones de crecimiento (`409b90816`).
14. [web] La [tarifa pública](https://langalpha.ai/pricing) va de 1.000 a 220.000 créditos al mes y marca el acceso API comercial como próximo.
15. [web] La [edición OSS 0.5.0](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-oss-v0.5.0) ofrece ejecución local en macOS y Linux, además de abrir un servidor existente.

**Cómo leer la evidencia.** [código] se refiere a fuentes versionadas, incluidos comentarios y manifiestos cuando se indica la intención. [web] identifica contenido de páginas públicas. [deducido] señala interpretación o propuesta. En tablas, la marca de la cabecera o del párrafo inmediatamente anterior cubre todas sus filas. Las rutas parten de la raíz del fork. Los hashes remiten al repositorio local. Cada tabla conserva la ubicación o el corte de sus datos.

El [inventario JSON](stack-inventory.json) contiene las series completas. Una observación equivale a un objeto de una lista raíz. Los identificadores de versión, elementos anidados y las vistas de este informe no vuelven a sumarse. La marca principal describe la procedencia del registro. Las finalidades sintetizadas, la exigencia por escenario y los efectos previstos son [deducido]. Una declaración de código no demuestra que esa opción esté activa en producción.

## A. Inventario del stack

### A1. Lenguajes y carpetas

[código] Árbol de `343894a9a`. Líneas físicas con blancos, comentarios, artefactos generados y locks. Clasificación por extensión, nombre de fichero y shebang. TSX va separado de TypeScript. Los YAML de pnpm cuentan como YAML. Se excluyeron los 44 binarios PNG, WebP, OTF y XLSX. «Otros» agrupa la raíz y los directorios fuera de las nueve columnas pedidas. `languages` guarda además el número de ficheros por celda.

| Lenguaje o formato | src | web | desktop | cli | helper | libs | plugins | mcp_servers | tests | otros | TOTAL |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Python | 551909 | 0 | 491 | 0 | 0 | 28029 | 19364 | 2239 | 678100 | 40905 | 1321037 |
| TSX | 0 | 330173 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 330173 |
| TypeScript | 2419 | 307571 | 0 | 10408 | 0 | 0 | 0 | 0 | 0 | 0 | 320398 |
| JSON | 3610 | 27978 | 4529 | 49 | 0 | 0 | 416 | 2794 | 19287 | 1903 | 60566 |
| JavaScript | 4878 | 17788 | 32042 | 174 | 0 | 0 | 1932 | 0 | 0 | 1080 | 57894 |
| Markdown | 1552 | 373 | 1246 | 345 | 323 | 736 | 20913 | 210 | 32 | 3816 | 29546 |
| CSS | 0 | 29207 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 29207 |
| YAML | 287 | 9119 | 3967 | 1466 | 0 | 78 | 0 | 0 | 0 | 5684 | 20601 |
| Lock | 0 | 0 | 0 | 0 | 2699 | 2735 | 0 | 0 | 0 | 6347 | 11781 |
| Rust | 0 | 0 | 0 | 0 | 10578 | 0 | 0 | 0 | 0 | 0 | 10578 |
| HTML | 0 | 2577 | 274 | 0 | 0 | 0 | 51 | 0 | 4 | 322 | 3228 |
| Texto | 1430 | 0 | 0 | 190 | 66 | 713 | 2 | 0 | 322 | 190 | 2913 |
| Shell | 778 | 0 | 351 | 16 | 129 | 0 | 33 | 0 | 0 | 914 | 2221 |
| Jinja | 2168 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 2171 |
| Swift | 0 | 0 | 2018 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2018 |
| Config | 0 | 48 | 0 | 2 | 1 | 4 | 0 | 0 | 0 | 1085 | 1140 |
| Dockerfile | 0 | 0 | 0 | 0 | 0 | 0 | 43 | 0 | 98 | 657 | 798 |
| TOML | 12 | 0 | 0 | 0 | 38 | 149 | 0 | 0 | 0 | 258 | 457 |
| Perl | 341 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 341 |
| LikeC4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 280 | 280 |
| SVG | 0 | 182 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 182 |
| Diff | 0 | 129 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 129 |
| Make | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 110 | 110 |
| Mako | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 26 | 48 |
| Plist | 0 | 0 | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 47 |
| INI | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45 | 45 |
| PowerShell | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 16 |
| **Total** | 569406 | 725145 | 44965 | 12650 | 13834 | 32444 | 42754 | 5243 | 697843 | 63641 | 2207925 |

### A2. Dependencias directas

[código] Se cuentan 115 declaraciones Python, 95 npm y 17 Cargo. Un mismo paquete puede ser dependencia de dos bibliotecas o de producción y pruebas. Se incluyen build, extras y autorreferencias como `langalpha-core[test,claude-code]` (`pyproject.toml:252-255`). El campo `locked` conserva la fuente de cada resolución. Cuatro entradas de Hatchling carecen de resolución en los locks de proyecto. NumPy admite dos resoluciones en Chartkit (`libs/chartkit/uv.lock:204,288`). El asterisco representa ausencia de restricción expresa.

[código] **Restricciones justificadas.** Python 3.13 por la condición de asyncio en los pools Redis (`pyproject.toml:11-15`). LangGraph y el saver deben conservar el formato delta y la lectura de checkpoints (`pyproject.toml:30-46`). Scrapling se importa por módulos privados (`pyproject.toml:52-57`). Claude Code extiende un transporte del SDK (`pyproject.toml:186-191`). `graceful-fs` pone en cola aperturas durante el empaquetado (`desktop/scripts/graceful-fs-preload.cjs:1-6`). Este uso no justifica por sí solo el número de versión elegido.

[código] En las tablas, «=» denota fijación exacta. La última columna añade el motivo cuando está documentado. Sin motivo explícito, el porqué de esa versión es **no determinable**, también para el número concreto de versión de MCP en el backend, mplfinance y aiofiles (`pyproject.toml:78,84,92`). No se proyecta una rotura concreta por subir un límite sin documentación. Los usos son [deducido] a partir de la declaración, ámbito y consumidores.

#### `pyproject.toml`

| Paquete · ámbito | Requisito | Lock | Uso | Fijación o restricción | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `hatchling` · build | `*` | — | empaquetado Python | — | `pyproject.toml:2` |
| `httpx` · main | `>=0.28.1` | 0.28.1 | cliente HTTP | — | `pyproject.toml:17` |
| `langchain` · main | `>=1.4.0` | 1.5.2 | agentes, mensajes y middleware | — | `pyproject.toml:19` |
| `langchain-core` · main | `>=1.6.11` | 1.8.4 | agentes, mensajes y middleware | API privada para inicializar trazas `pyproject.toml:20` | `pyproject.toml:22` |
| `langchain-openai` · main | `>=1.8.1` | 1.8.3 | adaptador de modelos | — | `pyproject.toml:23` |
| `openai` · main | `>=3.8.0` | 3.8.0 | adaptador de modelos | adaptador Z.ai y cliente HTTPX2 `pyproject.toml:24` | `pyproject.toml:25` |
| `langchain-anthropic` · main | `>=1.0.0` | 1.7.11 | adaptador de modelos | — | `pyproject.toml:26` |
| `langchain_google_genai` · main | `>=4.5.1` | 4.5.2 | adaptador de modelos | — | `pyproject.toml:27` |
| `langchain-deepseek` · main | `>=0.1.4` | 1.2.1 | adaptador de modelos | — | `pyproject.toml:28` |
| `langchain-openrouter` · main | `>=0.2.9` | 0.2.9 | adaptador de modelos | — | `pyproject.toml:29` |
| `langgraph` · main | `>=1.2.19,<2` | 1.2.23 | estado y ejecución del grafo | persistencia delta, ID, ramas y streaming `pyproject.toml:30` | `pyproject.toml:43` |
| `langgraph-checkpoint-postgres` · main | `>=3.2.0,<4` | 3.2.1 | checkpoints en Postgres | serialización delta y orden de replay `pyproject.toml:44` | `pyproject.toml:49` |
| `python-dotenv` · main | `>=1.2.0` | 1.2.2 | carga de configuración del entorno | — | `pyproject.toml:51` |
| `scrapling` · main | `==0.4.7` | 0.4.7 | navegación y extracción automatizada | = imports privados del navegador `pyproject.toml:52` | `pyproject.toml:57` |
| `html-to-markdown` · main | `>=3.5.0` | 3.5.7 | extracción de texto web | — | `pyproject.toml:58` |
| `trafilatura` · main | `>=2.0.0` | 2.1.0 | extracción de texto web | — | `pyproject.toml:59` |
| `pdfplumber` · main | `>=0.10.0` | 0.11.9 | lectura de PDF | — | `pyproject.toml:60` |
| `pypdf` · main | `>=4.0.0` | 6.12.1 | lectura de PDF | — | `pyproject.toml:61` |
| `youtube-transcript-api` · main | `>=1.0.0` | 1.2.4 | transcripciones de vídeo | — | `pyproject.toml:62` |
| `playwright` · main | `*` | 1.58.0 | navegación y extracción automatizada | — | `pyproject.toml:63` |
| `fastapi` · main | `>=0.115.0` | 0.136.3 | API HTTP | — | `pyproject.toml:64` |
| `anyio` · main | `>=4.0.0` | 4.16.0 | ejecución asíncrona | — | `pyproject.toml:65` |
| `uvicorn` · main | `>=0.27.1` | 0.47.0 | servidor ASGI | — | `pyproject.toml:66` |
| `uvloop` · main | `>=0.22.1; sys_platform != 'win32'` | 0.22.1 | ejecución asíncrona | — | `pyproject.toml:69` |
| `websockets` · main | `>=15.0` | 15.0.1 | canales WebSocket | — | `pyproject.toml:71` |
| `tld` · main | `>=0.13` | 0.13.2 | separación de dominios del proxy | — | `pyproject.toml:73` |
| `pandas` · main | `>=2.2.3` | 3.0.3 | cálculo y datos tabulares | — | `pyproject.toml:74` |
| `numpy` · main | `>=1.24,<3.0` | 2.4.6 | cálculo y datos tabulares | — | `pyproject.toml:75` |
| `json-repair` · main | `>=0.7.0` | 0.53.1 | reparación de JSON | — | `pyproject.toml:76` |
| `jinja2` · main | `>=3.1.3` | 3.1.6 | renderizado de plantillas | — | `pyproject.toml:77` |
| `mcp` · main | `==2.0.0` | 2.0.0 | cliente y servidores MCP | = | `pyproject.toml:78` |
| `psycopg` · main | `>=3.2.9` | 3.3.4 | acceso PostgreSQL y pools | — | `pyproject.toml:79` |
| `alembic` · main | `>=1.15.0` | 1.18.4 | migraciones SQL | — | `pyproject.toml:80` |
| `sqlalchemy` · main | `>=2.0.0` | 2.0.49 | migraciones SQL | — | `pyproject.toml:81` |
| `yfinance` · main | `>=1.8.0` | 1.8.0 | datos de Yahoo Finance | — | `pyproject.toml:82` |
| `matplotlib` · main | `*` | 3.10.9 | gráficos y visualización | — | `pyproject.toml:83` |
| `mplfinance` · main | `==0.12.10b0` | 0.12.10b0 | gráficos y visualización | = | `pyproject.toml:84` |
| `tabulate` · main | `*` | 0.10.0 | formato de resultados y consola | — | `pyproject.toml:85` |
| `scikit-learn` · main | `*` | 1.8.0 | modelado y estadística | — | `pyproject.toml:86` |
| `scipy` · main | `*` | 1.17.1 | modelado y estadística | — | `pyproject.toml:87` |
| `statsmodels` · main | `*` | 0.14.6 | modelado y estadística | — | `pyproject.toml:88` |
| `seaborn` · main | `*` | 0.13.2 | gráficos y visualización | — | `pyproject.toml:89` |
| `plotly` · main | `*` | 6.7.0 | gráficos y visualización | — | `pyproject.toml:90` |
| `alibabacloud_oss_v2` · main | `*` | 1.3.0 | objetos Alibaba OSS | — | `pyproject.toml:91` |
| `aiofiles` · main | `==24.1.0` | 24.1.0 | E/S asíncrona de archivos | = | `pyproject.toml:92` |
| `setuptools` · main | `*` | 82.0.1 | empaquetado Python | — | `pyproject.toml:93` |
| `rich` · main | `>=14.2.0` | 15.0.0 | formato de resultados y consola | — | `pyproject.toml:94` |
| `redis` · main | `>=5.0.0` | 7.4.0 | caché y streams Redis | — | `pyproject.toml:95` |
| `langchain-qwq` · main | `>=0.3.0` | 0.4.0 | adaptador de modelos | — | `pyproject.toml:96` |
| `edgartools` · main | `>=5.62.1` | 5.62.1 | documentos y estados de la SEC | — | `pyproject.toml:97` |
| `langsmith-fetch` · main | `>=0.3.1` | 0.3.1 | consulta de trazas | — | `pyproject.toml:98` |
| `structlog` · main | `*` | 25.5.0 | registro estructurado y trazas | — | `pyproject.toml:99` |
| `deepagents` · main | `>=0.6.11,<0.8` | 0.7.40 | agentes, mensajes y middleware | reductor de mensajes y símbolos fuera de __all__ `pyproject.toml:100` | `pyproject.toml:109` |
| `daytona` · main | `>=0.210.0` | 0.210.0 | conexión con el proveedor de computer | — | `pyproject.toml:110` |
| `boto3` · main | `>=1.42.28` | 1.43.14 | almacenamiento compatible S3 | — | `pyproject.toml:111` |
| `tavily-python` · main | `>=0.7.18` | 0.7.24 | búsqueda web | — | `pyproject.toml:112` |
| `PyJWT` · main | `>=2.13` | 2.13.0 | tokens JWT | — | `pyproject.toml:113` |
| `langalpha-market-protocol` · main | `*` | 0.1.0 | instrumentos, calendarios y protocolos | — | `pyproject.toml:114` |
| `langalpha-chartkit` · main | `*` | 0.1.0 | capas de gráficos | — | `pyproject.toml:115` |
| `langalpha-edgar-engine` · main | `*` | 0.1.0 | documentos y estados de la SEC | — | `pyproject.toml:116` |
| `certifi` · main | `>=2026.1.4` | 2026.10.23 | certificados raíz | — | `pyproject.toml:117` |
| `requests` · main | `>=2.32.5` | 2.34.2 | cliente HTTP | — | `pyproject.toml:118` |
| `croniter` · main | `>=2.0.0` | 6.2.2 | recurrencias cron | — | `pyproject.toml:119` |
| `tzdata` · main | `>=2025.2` | 2026.2 | zonas horarias | — | `pyproject.toml:122` |
| `aiodocker` · main | `>=0.26,<0.27` | 0.26.0 | conexión con el proveedor de computer | — | `pyproject.toml:123` |
| `charset-normalizer` · main | `>=3.4.0` | 3.4.7 | detección de codificación | — | `pyproject.toml:124` |
| `opentelemetry-api` · main | `>=1.41.1` | 1.42.1 | instrumentación y exportación de telemetría | — | `pyproject.toml:125` |
| `exchange-calendars` · main | `>=4.13.2` | 4.13.2 | sesiones de mercados | — | `pyproject.toml:126` |
| `quickjs-rs` · main | `>=0.2.4,<0.3.0` | 0.2.4 | evaluación JavaScript | — | `pyproject.toml:127` |
| `jsonschema` · main | `>=4.0` | 4.26.0 | validación de esquema y referencias | — | `pyproject.toml:128` |
| `referencing` · main | `>=0.30` | 0.37.0 | validación de esquema y referencias | — | `pyproject.toml:131` |
| `e2b` · main | `>=2.53.1,<2.54` | 2.53.1 | conexión con el proveedor de computer | — | `pyproject.toml:132` |
| `asyncssh` · main | `>=2.24.1,<3` | 2.24.1 | conexión con el proveedor de computer | límites de paquete y de escritura SFTP `pyproject.toml:133` | `pyproject.toml:136` |
| `google-re2` · main | `>=1.1.20251105` | 1.1.20251105 | búsqueda por expresiones regulares | — | `pyproject.toml:139` |
| `sentry-sdk` · main | `>=2.62` | 2.74.0 | telemetría de errores | integración httpx2 `pyproject.toml:140` | `pyproject.toml:143` |
| `ruff` · extra:dev | `*` | 0.15.14 | análisis estático y formato | — | `pyproject.toml:153` |
| `black` · extra:dev | `>=24.2.0` | 26.5.1 | análisis estático y formato | — | `pyproject.toml:154` |
| `langgraph-cli` · extra:dev | `>=0.2.10` | 0.4.43 | ejecución local del grafo | — | `pyproject.toml:155` |
| `pytest` · extra:test | `>=9.0.1` | 9.0.3 | ejecución de pruebas | — | `pyproject.toml:158` |
| `pytest-cov` · extra:test | `>=4.1.0` | 7.1.0 | cobertura | — | `pyproject.toml:159` |
| `pytest-asyncio` · extra:test | `>=1.3.0` | 1.3.0 | pruebas asíncronas | — | `pyproject.toml:160` |
| `pytest-socket` · extra:test | `>=0.7.0` | 0.8.0 | control de red en pruebas | — | `pyproject.toml:161` |
| `pytest-xdist` · extra:test | `>=3.8.0` | 3.8.0 | paralelización de pruebas | — | `pyproject.toml:162` |
| `pytest-rerunfailures` · extra:test | `>=16.7,<17` | 16.7 | reintentos en pruebas | clasificación del último reintento de Daytona `pyproject.toml:163` | `pyproject.toml:165` |
| `openpyxl` · extra:test | `>=3.1.5` | 3.1.5 | hojas de cálculo | — | `pyproject.toml:167` |
| `opentelemetry-sdk` · extra:observability | `>=1.41.1` | 1.42.1 | instrumentación y exportación de telemetría | mantener versiones compatibles con el SDK `pyproject.toml:169` | `pyproject.toml:174` |
| `opentelemetry-exporter-otlp` · extra:observability | `>=1.41.1` | 1.42.1 | instrumentación y exportación de telemetría | mantener versiones compatibles con el SDK `pyproject.toml:169` | `pyproject.toml:175` |
| `opentelemetry-instrumentation-fastapi` · extra:observability | `>=0.62b1` | 0.63b1 | instrumentación y exportación de telemetría | mantener versiones compatibles con el SDK `pyproject.toml:169` | `pyproject.toml:176` |
| `opentelemetry-instrumentation-httpx` · extra:observability | `>=0.62b1` | 0.63b1 | instrumentación y exportación de telemetría | mantener versiones compatibles con el SDK `pyproject.toml:169` | `pyproject.toml:177` |
| `opentelemetry-instrumentation-psycopg` · extra:observability | `>=0.62b1` | 0.63b1 | instrumentación y exportación de telemetría | mantener versiones compatibles con el SDK `pyproject.toml:169` | `pyproject.toml:178` |
| `opentelemetry-instrumentation-redis` · extra:observability | `>=0.62b1` | 0.63b1 | instrumentación y exportación de telemetría | mantener versiones compatibles con el SDK `pyproject.toml:169` | `pyproject.toml:179` |
| `opentelemetry-instrumentation-logging` · extra:observability | `>=0.62b1` | 0.63b1 | instrumentación y exportación de telemetría | mantener versiones compatibles con el SDK `pyproject.toml:169` | `pyproject.toml:180` |
| `playwright` · extra:pdf | `>=1.49` | 1.58.0 | navegación y extracción automatizada | — | `pyproject.toml:185` |
| `claude-agent-sdk` · extra:claude-code | `==0.2.180` | 0.2.180 | runtime Claude Code | = Subclase de transporte interno del SDK `pyproject.toml:189` | `pyproject.toml:191` |
| `langalpha-core` · group:dev | `*` | 0.1.0 | selección de extras del propio paquete | — | `pyproject.toml:255` |
| `ruff` · group:dev | `*` | 0.15.14 | análisis estático y formato | — | `pyproject.toml:257` |

#### `libs/chartkit/pyproject.toml`

| Paquete · ámbito | Requisito | Lock | Uso | Fijación o restricción | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `hatchling` · build | `>=1.27` | — | empaquetado Python | — | `libs/chartkit/pyproject.toml:22` |
| `langalpha-market-protocol` · main | `*` | 0.1.0 | instrumentos, calendarios y protocolos | — | `libs/chartkit/pyproject.toml:10` |
| `numpy` · main | `>=1.26` | 2.4.6, 2.5.4 | cálculo y datos tabulares | — | `libs/chartkit/pyproject.toml:11` |
| `pandas` · main | `>=2.2.2` | 3.1.0 | cálculo y datos tabulares | — | `libs/chartkit/pyproject.toml:12` |
| `pydantic` · main | `>=2` | 2.14.2 | validación de modelos | — | `libs/chartkit/pyproject.toml:13` |
| `playwright` · extra:snapshot | `>=1.49` | 1.64.1 | navegación y extracción automatizada | — | `libs/chartkit/pyproject.toml:19` |
| `pytest` · group:dev | `>=8.0.0` | 9.2.0 | ejecución de pruebas | — | `libs/chartkit/pyproject.toml:36` |

#### `libs/edgar-engine/pyproject.toml`

| Paquete · ámbito | Requisito | Lock | Uso | Fijación o restricción | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `hatchling` · build | `>=1.27` | — | empaquetado Python | — | `libs/edgar-engine/pyproject.toml:21` |
| `edgartools` · main | `>=5.62.1,<7` | 6.2.0 | documentos y estados de la SEC | — | `libs/edgar-engine/pyproject.toml:12` |
| `lxml` · main | `>=5.3` | 6.1.3 | procesamiento XML | — | `libs/edgar-engine/pyproject.toml:13` |
| `pandas` · main | `>=2.2` | 3.1.0 | cálculo y datos tabulares | — | `libs/edgar-engine/pyproject.toml:14` |
| `pyarrow` · main | `>=23.0.1` | 26.0.1 | tablas Arrow y Parquet | — | `libs/edgar-engine/pyproject.toml:17` |
| `pytest` · group:dev | `>=8.0.0` | 9.2.0 | ejecución de pruebas | — | `libs/edgar-engine/pyproject.toml:31` |

#### `libs/market-protocol/pyproject.toml`

| Paquete · ámbito | Requisito | Lock | Uso | Fijación o restricción | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `hatchling` · build | `>=1.27` | — | empaquetado Python | — | `libs/market-protocol/pyproject.toml:22` |
| `pydantic` · main | `>=2.12` | 2.13.5 | validación de modelos | — | `libs/market-protocol/pyproject.toml:13` |
| `pyyaml` · main | `>=6.0.0` | 6.0.3 | lectura YAML | — | `libs/market-protocol/pyproject.toml:14` |
| `exchange-calendars` · main | `>=4.13.2,<5` | 4.13.2 | sesiones de mercados | — | `libs/market-protocol/pyproject.toml:17` |
| `pandas` · main | `>=2.2.2` | 3.0.6 | cálculo y datos tabulares | — | `libs/market-protocol/pyproject.toml:18` |
| `pytest` · group:dev | `>=8.0.0` | 9.1.1 | ejecución de pruebas | — | `libs/market-protocol/pyproject.toml:32` |

#### `helper/Cargo.toml`

| Paquete · ámbito | Requisito | Lock | Uso | Fijación o restricción | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `anyhow` · dependencies | `1` | 1.0.104 | propagación de errores | — | `helper/Cargo.toml:8` |
| `bytes` · dependencies | `1` | 1.12.1 | búferes binarios | — | `helper/Cargo.toml:9` |
| `clap` · dependencies | `4` | 4.6.7 | argumentos de terminal | — | `helper/Cargo.toml:10` |
| `data-encoding` · dependencies | `2` | 2.11.1 | codificaciones binarias | — | `helper/Cargo.toml:11` |
| `libc` · dependencies | `0.2` | 0.2.191 | llamadas al sistema | — | `helper/Cargo.toml:12` |
| `rand` · dependencies | `0.10` | 0.10.3 | aleatoriedad | — | `helper/Cargo.toml:13` |
| `serde` · dependencies | `1` | 1.0.229 | serialización | — | `helper/Cargo.toml:14` |
| `serde_json` · dependencies | `1` | 1.0.157 | serialización | — | `helper/Cargo.toml:15` |
| `sha2` · dependencies | `0.11` | 0.11.1 | hashes SHA-2 | — | `helper/Cargo.toml:16` |
| `russh` · dependencies | `0.64.1` | 0.64.1 | túnel y servidor SSH | — | `helper/Cargo.toml:17` |
| `rustls` · dependencies | `0.23.46` | 0.23.46 | transporte TLS | — | `helper/Cargo.toml:20` |
| `tokio` · dependencies | `1.54` | 1.54.1 | ejecución asíncrona | — | `helper/Cargo.toml:21` |
| `tracing` · dependencies | `0.1` | 0.1.44 | registro estructurado y trazas | — | `helper/Cargo.toml:22` |
| `tracing-subscriber` · dependencies | `0.3` | 0.3.23 | registro estructurado y trazas | — | `helper/Cargo.toml:23` |
| `ureq` · dependencies | `3` | 3.5.0 | cliente HTTP | — | `helper/Cargo.toml:24` |
| `tempfile` · dev-dependencies | `3` | 3.27.0 | archivos temporales en pruebas | — | `helper/Cargo.toml:27` |
| `tokio` · dev-dependencies | `1.54` | 1.54.1 | ejecución asíncrona | — | `helper/Cargo.toml:28` |

#### `web/package.json`

| Paquete · ámbito | Requisito | Lock | Uso | Fijación o restricción | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `@dnd-kit/core` · dependencies | `^6.3.1` | 6.3.1 | arrastrar y soltar | — | `web/package.json:23` |
| `@dnd-kit/sortable` · dependencies | `^10.0.0` | 10.0.0 | arrastrar y soltar | — | `web/package.json:24` |
| `@dnd-kit/utilities` · dependencies | `^3.2.2` | 3.2.2 | arrastrar y soltar | — | `web/package.json:25` |
| `@internationalized/date` · dependencies | `^3.12.0` | 3.12.4 | fechas internacionales | — | `web/package.json:26` |
| `@monaco-editor/react` · dependencies | `^4.7.0` | 4.7.0 | editor de código | — | `web/package.json:27` |
| `@radix-ui/react-context-menu` · dependencies | `^2.3.7` | 2.3.7 | controles UI accesibles | — | `web/package.json:28` |
| `@radix-ui/react-dialog` · dependencies | `^1.1.23` | 1.1.23 | controles UI accesibles | — | `web/package.json:29` |
| `@radix-ui/react-dropdown-menu` · dependencies | `^2.1.24` | 2.1.24 | controles UI accesibles | — | `web/package.json:30` |
| `@radix-ui/react-hover-card` · dependencies | `^1.1.23` | 1.1.23 | controles UI accesibles | — | `web/package.json:31` |
| `@radix-ui/react-popover` · dependencies | `^1.1.23` | 1.1.23 | controles UI accesibles | — | `web/package.json:32` |
| `@radix-ui/react-toast` · dependencies | `^1.2.23` | 1.2.23 | controles UI accesibles | — | `web/package.json:33` |
| `@radix-ui/react-tooltip` · dependencies | `^1.2.16` | 1.2.16 | controles UI accesibles | — | `web/package.json:34` |
| `@sentry/react` · dependencies | `^11.11.0` | 11.11.0 | telemetría de errores | — | `web/package.json:35` |
| `@supabase/ssr` · dependencies | `^0.12.7` | 0.12.7 | cliente y sesiones Supabase | — | `web/package.json:36` |
| `@supabase/supabase-js` · dependencies | `^2.117.2` | 2.117.2 | cliente y sesiones Supabase | — | `web/package.json:37` |
| `@tanstack/react-query` · dependencies | `^5.103.2` | 5.103.2 | estado y caché de peticiones | — | `web/package.json:38` |
| `class-variance-authority` · dependencies | `^0.7.1` | 0.7.1 | composición de clases CSS | — | `web/package.json:39` |
| `clsx` · dependencies | `^2.1.1` | 2.1.1 | composición de clases CSS | — | `web/package.json:40` |
| `exceljs` · dependencies | `^4.4.0` | 4.4.0 | hojas de cálculo | — | `web/package.json:41` |
| `framer-motion` · dependencies | `^13.4.4` | 13.4.4 | animación de interfaz | — | `web/package.json:42` |
| `html2canvas` · dependencies | `^1.4.1` | 1.4.1 | capturas del DOM | — | `web/package.json:43` |
| `i18next` · dependencies | `^26.4.2` | 26.4.2 | traducciones de interfaz | — | `web/package.json:44` |
| `jszip` · dependencies | `^3.10.2` | 3.10.2 | archivos ZIP | — | `web/package.json:45` |
| `katex` · dependencies | `^0.18.9` | 0.18.9 | fórmulas en Markdown | — | `web/package.json:46` |
| `lightweight-charts` · dependencies | `^5.2.1` | 5.2.1 | gráficos de cotizaciones y canvas | — | `web/package.json:47` |
| `lucide-react` · dependencies | `^1.48.0` | 1.48.0 | iconos | — | `web/package.json:48` |
| `mdast-util-from-markdown` · dependencies | `^2.0.3` | 2.0.3 | análisis y renderizado de Markdown | — | `web/package.json:49` |
| `mdast-util-math` · dependencies | `^3.0.0` | 3.0.0 | fórmulas en Markdown | — | `web/package.json:50` |
| `mermaid` · dependencies | `^12.2.0` | 12.2.0 | diagramas | — | `web/package.json:51` |
| `micromark-extension-math` · dependencies | `^3.1.0` | 3.1.0 | fórmulas en Markdown | — | `web/package.json:52` |
| `pagedjs` · dependencies | `^0.4.3` | 0.4.3 | paginación e impresión | — | `web/package.json:53` |
| `pdfjs-dist` · dependencies | `6.3.289` | 6.3.289 | visor PDF | = | `web/package.json:54` |
| `react` · dependencies | `^19.3.0` | 19.3.0 | renderizado web | — | `web/package.json:55` |
| `react-aria-components` · dependencies | `^1.21.1` | 1.21.1 | controles accesibles | — | `web/package.json:56` |
| `react-dom` · dependencies | `^19.3.0` | 19.3.0 | renderizado web | — | `web/package.json:57` |
| `react-grid-layout` · dependencies | `^2.2.4` | 2.2.4 | paneles reordenables | — | `web/package.json:58` |
| `react-i18next` · dependencies | `^17.0.15` | 17.0.15 | traducciones de interfaz | — | `web/package.json:59` |
| `react-markdown` · dependencies | `^10.1.0` | 10.1.0 | análisis y renderizado de Markdown | — | `web/package.json:60` |
| `react-pdf` · dependencies | `^11.0.0` | 11.0.0 | visor PDF | — | `web/package.json:61` |
| `react-router` · dependencies | `^8.4.0` | 8.4.0 | navegación de la SPA | — | `web/package.json:62` |
| `react-syntax-highlighter` · dependencies | `^16.1.1` | 16.1.1 | resaltado de sintaxis | — | `web/package.json:63` |
| `react-to-print` · dependencies | `^3.3.0` | 3.3.0 | paginación e impresión | — | `web/package.json:64` |
| `recharts` · dependencies | `^3.10.1` | 3.10.1 | visualización de datos | — | `web/package.json:65` |
| `rehype-katex` · dependencies | `^7.0.1` | 7.0.1 | fórmulas en Markdown | — | `web/package.json:66` |
| `rehype-raw` · dependencies | `^7.0.0` | 7.0.0 | procesamiento de HTML en Markdown | — | `web/package.json:67` |
| `rehype-sanitize` · dependencies | `^6.0.0` | 6.0.0 | saneamiento de HTML | — | `web/package.json:68` |
| `remark-cjk-friendly` · dependencies | `^2.3.1` | 2.3.1 | análisis y renderizado de Markdown | — | `web/package.json:69` |
| `remark-gfm` · dependencies | `^4.0.1` | 4.0.1 | análisis y renderizado de Markdown | — | `web/package.json:70` |
| `remark-math` · dependencies | `^6.0.0` | 6.0.0 | fórmulas en Markdown | — | `web/package.json:71` |
| `tailwind-merge` · dependencies | `^3.7.0` | 3.7.0 | composición de clases CSS | — | `web/package.json:72` |
| `zod` · dependencies | `^4.6.5` | 4.6.5 | validación de modelos | — | `web/package.json:73` |
| `@eslint-react/eslint-plugin` · devDependencies | `^5.20.8` | 5.20.8 | reglas de lint | — | `web/package.json:76` |
| `@eslint/js` · devDependencies | `^10.0.1` | 10.0.1 | análisis estático y formato | — | `web/package.json:77` |
| `@fontsource-variable/geist` · devDependencies | `^5.3.0` | 5.3.0 | fuentes tipográficas | — | `web/package.json:78` |
| `@fontsource-variable/jetbrains-mono` · devDependencies | `^5.3.0` | 5.3.0 | fuentes tipográficas | — | `web/package.json:79` |
| `@fontsource-variable/sora` · devDependencies | `^5.3.0` | 5.3.0 | fuentes tipográficas | — | `web/package.json:80` |
| `@playwright/test` · devDependencies | `^1.63.0` | 1.63.0 | pruebas de navegador | — | `web/package.json:81` |
| `@sentry/vite-plugin` · devDependencies | `^11.11.0` | 11.11.0 | integración de Sentry en la compilación | — | `web/package.json:82` |
| `@tailwindcss/postcss` · devDependencies | `^4.3.3` | 4.3.3 | compilación de estilos | — | `web/package.json:83` |
| `@testing-library/jest-dom` · devDependencies | `^7.0.1` | 7.0.1 | pruebas de componentes | — | `web/package.json:84` |
| `@testing-library/react` · devDependencies | `^16.3.3` | 16.3.3 | pruebas de componentes | — | `web/package.json:85` |
| `@testing-library/user-event` · devDependencies | `^14.6.7` | 14.6.7 | pruebas de componentes | — | `web/package.json:86` |
| `@types/dom-speech-recognition` · devDependencies | `^0.0.12` | 0.0.12 | tipos TypeScript | — | `web/package.json:87` |
| `@types/hast` · devDependencies | `^3.0.5` | 3.0.5 | tipos TypeScript | — | `web/package.json:88` |
| `@types/node` · devDependencies | `^24.19.0` | 24.19.0 | tipos TypeScript | — | `web/package.json:89` |
| `@types/react` · devDependencies | `^19.3.0` | 19.3.0 | tipos TypeScript | — | `web/package.json:90` |
| `@types/react-dom` · devDependencies | `^19.3.0` | 19.3.0 | tipos TypeScript | — | `web/package.json:91` |
| `@types/react-syntax-highlighter` · devDependencies | `^15.5.13` | 15.5.13 | tipos TypeScript | — | `web/package.json:92` |
| `@typescript-eslint/eslint-plugin` · devDependencies | `^8.70.1` | 8.70.1 | reglas de lint | — | `web/package.json:93` |
| `@typescript-eslint/parser` · devDependencies | `^8.70.1` | 8.70.1 | reglas de lint | — | `web/package.json:94` |
| `@typescript/native` · devDependencies | `npm:typescript@^7.0.2` | typescript@7.0.2 | compilación y tipos | — | `web/package.json:95` |
| `@vitejs/plugin-react` · devDependencies | `^6.1.1` | 6.1.1 | transformación de React | — | `web/package.json:96` |
| `eslint` · devDependencies | `^10.11.0` | 10.11.0 | análisis estático y formato | — | `web/package.json:97` |
| `eslint-plugin-react-hooks` · devDependencies | `^7.1.1` | 7.1.1 | reglas de lint | — | `web/package.json:98` |
| `eslint-plugin-react-refresh` · devDependencies | `^0.5.7` | 0.5.7 | reglas de lint | — | `web/package.json:99` |
| `fancy-canvas` · devDependencies | `^2.1.0` | 2.1.0 | gráficos de cotizaciones y canvas | — | `web/package.json:100` |
| `globals` · devDependencies | `^17.12.0` | 17.12.0 | globales para lint | — | `web/package.json:101` |
| `jsdom` · devDependencies | `^30.1.1` | 30.1.1 | DOM simulado | — | `web/package.json:102` |
| `monaco-editor` · devDependencies | `^0.57.0` | 0.57.0 | editor de código | — | `web/package.json:103` |
| `oxc-transform-react` · devDependencies | `0.145.0` | 0.145.0 | transformación de React | = | `web/package.json:104` |
| `postcss` · devDependencies | `^8.5.28` | 8.5.28 | compilación de estilos | — | `web/package.json:105` |
| `tailwindcss` · devDependencies | `^4.3.3` | 4.3.3 | compilación de estilos | — | `web/package.json:106` |
| `typescript` · devDependencies | `npm:@typescript/typescript6@^6.0.2` | @typescript/typescript6@6.0.2 | compilación y tipos | — | `web/package.json:107` |
| `vite` · devDependencies | `^8.3.1` | 8.3.1 | servidor de desarrollo y build | — | `web/package.json:108` |
| `vitest` · devDependencies | `^5.0.2` | 5.0.2 | ejecución de pruebas | — | `web/package.json:109` |

#### `desktop/package.json`

| Paquete · ámbito | Requisito | Lock | Uso | Fijación o restricción | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `electron-updater` · dependencies | `^6.8.9` | 6.8.9 | actualizaciones de escritorio | — | `desktop/package.json:24` |
| `ws` · dependencies | `^8.23.0` | 8.23.0 | canales WebSocket | — | `desktop/package.json:25` |
| `electron` · devDependencies | `^43.4.0` | 43.4.0 | runtime del escritorio | — | `desktop/package.json:28` |
| `electron-builder` · devDependencies | `^26.15.3` | 26.15.3 | instaladores de escritorio | — | `desktop/package.json:29` |
| `graceful-fs` · devDependencies | `4.2.11` | 4.2.11 | encolar aperturas al firmar bundles grandes | = | `desktop/package.json:30` |
| `sharp` · devDependencies | `^0.33.5` | 0.33.5 | procesamiento de imágenes e iconos | — | `desktop/package.json:31` |

#### `cli/package.json`

| Paquete · ámbito | Requisito | Lock | Uso | Fijación o restricción | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `@types/node` · devDependencies | `^22.10.0` | 22.20.5 | tipos TypeScript | — | `cli/package.json:30` |
| `esbuild` · devDependencies | `^0.25.0` | 0.25.12 | bundle del CLI | — | `cli/package.json:31` |
| `typescript` · devDependencies | `^5.7.0` | 5.9.3 | compilación y tipos | — | `cli/package.json:32` |
| `vitest` · devDependencies | `^3.0.0` | 3.2.7 | ejecución de pruebas | — | `cli/package.json:33` |

### A3. Infraestructura y límites de despliegue

[código] El catálogo siguiente reúne componentes y destinos alternativos. El servicio gestionado, el perfil de Compose, el bundle local y Kubernetes tienen composiciones distintas.

| Pieza | Responsabilidad | Fuente [código] |
| --- | --- | --- |
| PostgreSQL-18 | BD de aplicación y checkpoints | `docker-compose.yml:11` |
| Redis-7 | Caché, transporte y coordinación | `docker-compose.yml:35` |
| Valkey | Redis compatible en desktop local | `desktop/src/stack/plan.js:22` |
| API | Backend de turnos | `deploy/Dockerfile.backend:184` |
| Caddy | SPA y proxy | `deploy/Dockerfile.web:68` |
| S3 | Objetos compatibles con AWS | `src/utils/storage/s3_client.py:82` |
| R2 | Objetos mediante endpoint compatible | `src/utils/storage/s3_client.py:29` |
| MinIO | Objetos con estilo path | `src/utils/storage/s3_client.py:31` |
| Alibaba-OSS | Cliente independiente | `src/utils/storage/oss_uploader.py:76` |
| Sentry | Errores | `src/server/telemetry/sentry.py:38` |
| OpenTelemetry | Telemetría opcional | `src/observability/otel.py:241` |
| LangSmith | Trazas de cadenas | `src/observability/langsmith_tracer.py:127` |
| Supabase | Identidad alojada | `src/server/auth/jwt_bearer.py:288` |
| SSH-gateway | Túneles de máquinas | `src/server/ssh_gateway/login.py:243` |
| Egress | Salida MCP y políticas | `src/server/services/egress/relay.py:524` |
| Preview | Publicación de aplicaciones | `src/server/preview_proxy/app.py:148` |
| Gateway-chat | Configuración de canales | `src/server/services/channel_settings.py:427` |
| Platform | Servicio externo de plataforma | `src/config/env.py:128` |
| LangAlpha-Data | Datos HTTP y WS | `src/config/env.py:166` |
| GHCR | Registro de imágenes | `.github/workflows/sandbox-image.yml:18` |
| R2-updates | Feed de actualizaciones | `.github/workflows/desktop-release.yml:314` |
| npm | Distribución de CLI | `.github/workflows/cli-release.yml:133` |
| Daytona | Proveedor de ejecución | `src/harness/core/sandbox/providers/__init__.py:22` |
| Docker | Proveedor de ejecución | `src/harness/core/sandbox/providers/__init__.py:23` |
| E2B | Proveedor de ejecución | `src/harness/core/sandbox/providers/__init__.py:24` |
| Local | Proveedor de ejecución | `src/harness/core/sandbox/providers/__init__.py:25` |
| SSH | Proveedor de ejecución | `src/harness/core/sandbox/providers/__init__.py:26` |

[código] Postgres admite pools de aplicación y checkpoints separados. WriterGuard abre su propio pool contra la misma BD y el arranque con varios workers exige la guarda. Entre hosts, la sesión de presencia protege la combinación de modos (`src/server/app/lifespan.py:267-289,747-761` y `src/server/services/runs/fence_presence.py:199-202,359-392`). Redis transporta eventos. El servidor de Valkey es parte del plan local de escritorio (`desktop/src/stack/plan.js:16-22`).

[código] Sin bucket el selector de objetos deriva a `none`. OSS usa su propio cliente. S3, R2, COS y MinIO comparten el camino compatible. Las claves `STORAGE_*` preceden a AWS/S3. Para R2 se configura endpoint de cuenta y región `auto`, para MinIO el estilo `path` (`src/utils/storage/__init__.py:52-71,216-238` y `src/utils/storage/s3_client.py:29-35,65,82-105`). Las credenciales R2 del workflow de actualizaciones pertenecen a otro proceso (`.github/workflows/desktop-release.yml:314-321`).

[código] El modo OSS es la elección por defecto. El camino de propietario depende del modo y del origen de la petición. La URL Supabase es un ajuste independiente (`src/config/env.py:102-124`, `src/server/auth/owner_requests.py:71-79` y `src/server/auth/jwt_bearer.py:288`). El registro de proveedores incluye `local` además de los cuatro de uso habitual. La disponibilidad que ofrece una instalación depende de su configuración (`src/harness/core/sandbox/providers/__init__.py:21-29` y `agent_config.yaml:18-35`).

### A4. Proveedores externos, formatos y precios

[código] Configuraciones y variantes de `providers.json`. Las variantes muestran el valor del padre cuando se omite. «Responses» indica `use_response_api=true`. El identificador del SDK es el formato declarado por el adaptador. Para OpenAI y DashScope sin Responses se usa chat. El campo `api_format` del JSON sigue `wire_api` (`src/llms/model_spec.py:183-200`, `src/llms/llm.py:751-752,880-896`). Las URL y los parámetros declarados se conservan en `external_providers`. Un campo vacío en la base puede resolverse por variante.

| Identificador | Padre | SDK / API | Acceso | Clave o valor | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| openai | — | openai · Responses | api_key | OPENAI_API_KEY | `src/llms/manifest/providers.json:823` |
| codex-oauth | openai | codex · Responses | oauth | — | `src/llms/manifest/providers.json:836` |
| anthropic | — | anthropic | api_key | ANTHROPIC_API_KEY | `src/llms/manifest/providers.json:850` |
| claude-oauth | anthropic | anthropic | oauth | — | `src/llms/manifest/providers.json:860` |
| claude-code | — | claude-code | oauth | — | `src/llms/manifest/providers.json:875` |
| gemini | — | gemini | api_key | GEMINI_API_KEY | `src/llms/manifest/providers.json:887` |
| xai | — | openai · Responses | api_key | XAI_API_KEY | `src/llms/manifest/providers.json:895` |
| grok-oauth | xai | openai · Responses | oauth | — | `src/llms/manifest/providers.json:907` |
| dashscope | — | por variante | api_key | DASHSCOPE_API_KEY | `src/llms/manifest/providers.json:914` |
| dashscope | dashscope | dashscope · Responses | api_key | DASHSCOPE_API_KEY | `src/llms/manifest/providers.json:922` |
| dashscope-intl | dashscope | dashscope · Responses | api_key | DASHSCOPE_API_KEY_INT | `src/llms/manifest/providers.json:930` |
| moonshot | — | anthropic | api_key | MOONSHOT_API_KEY | `src/llms/manifest/providers.json:944` |
| moonshot-coding | moonshot | openai · Responses | coding_plan | MOONSHOT_CODING_API_KEY | `src/llms/manifest/providers.json:954` |
| moonshot-cn-coding | moonshot | openai · Responses | coding_plan | MOONSHOT_CN_CODING_API_KEY | `src/llms/manifest/providers.json:967` |
| z-ai | — | glm | api_key | ZAI_API_KEY | `src/llms/manifest/providers.json:983` |
| z-ai-cn | z-ai | glm | api_key | ZAI_CN_API_KEY | `src/llms/manifest/providers.json:992` |
| z-ai-coding | z-ai | anthropic | coding_plan | ZAI_CODING_API_KEY | `src/llms/manifest/providers.json:998` |
| z-ai-cn-coding | z-ai | anthropic | coding_plan | ZAI_CN_CODING_API_KEY | `src/llms/manifest/providers.json:1006` |
| minimax | — | anthropic | api_key | MINIMAX_API_KEY | `src/llms/manifest/providers.json:1018` |
| minimax-coding | minimax | anthropic | coding_plan | MINIMAX_CODING_API_KEY | `src/llms/manifest/providers.json:1028` |
| minimax-cn-coding | minimax | anthropic | coding_plan | MINIMAX_CN_CODING_API_KEY | `src/llms/manifest/providers.json:1035` |
| opencode-go | — | anthropic | coding_plan | OPENCODE_API_KEY | `src/llms/manifest/providers.json:1045` |
| opencode-go-chat | opencode-go | glm | coding_plan | OPENCODE_API_KEY | `src/llms/manifest/providers.json:1070` |
| opencode-go-responses | opencode-go | openai · Responses | coding_plan | OPENCODE_API_KEY | `src/llms/manifest/providers.json:1074` |
| opencode-go-google | opencode-go | gemini | coding_plan | OPENCODE_API_KEY | `src/llms/manifest/providers.json:1079` |
| openrouter | — | openrouter | api_key | OPENROUTER_API_KEY | `src/llms/manifest/providers.json:1085` |
| deepseek | — | anthropic | api_key | DEEPSEEK_API_KEY | `src/llms/manifest/providers.json:1094` |
| groq | — | openai · Responses | api_key | GROQ_API_KEY | `src/llms/manifest/providers.json:1106` |
| cerebras | — | openai | api_key | CEREBRAS_API_KEY | `src/llms/manifest/providers.json:1115` |
| lm-studio | — | openai · Responses | local | lm-studio | `src/llms/manifest/providers.json:1124` |
| vllm | — | openai · Responses | local | — | `src/llms/manifest/providers.json:1133` |
| ollama | — | openai | local | — | `src/llms/manifest/providers.json:1142` |

[código] **Tarifas del manifiesto.** Importes por millón de tokens de entrada, salida y caché en USD. Se conservan umbrales, descuentos, la matriz y los modos de cálculo en vez de promediarlos. `null` como tope deja abierto el último tramo. Conversión interna por defecto de 1.000 créditos/USD (`src/llms/pricing_utils.py:359,522,614-643` y `src/config/env.py:279`). No se verificaron precios comerciales de terceros.

| Proveedor | ID | Tarifa íntegra | Fuente [código] |
| --- | --- | --- | --- |
| openai | `gpt-6.1-terra` | `{"input_tiers":[{"max_tokens":272000,"rate":1.0,"cached_input":0.05,"cache_5m":1.25},{"max_tokens":null,"rate":2.0,"cached_input":0.1,"cache_5m":2.5}],"cache_5m":1.25,"output_tiers":[{"max_tokens":272000,"rate":5.0},{"max_tokens":null,"rate":7.5}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:5` |
| openai | `gpt-6.3-astra` | `{"input_tiers":[{"max_tokens":272000,"rate":8.0,"cached_input":0.4,"cache_5m":10.0},{"max_tokens":null,"rate":16.0,"cached_input":0.8,"cache_5m":20.0}],"cache_5m":10.0,"output_tiers":[{"max_tokens":272000,"rate":40.0},{"max_tokens":null,"rate":60.0}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:43` |
| openai | `gpt-6.2-sol` | `{"input_tiers":[{"max_tokens":272000,"rate":2.0,"cached_input":0.1,"cache_5m":2.5},{"max_tokens":null,"rate":4.0,"cached_input":0.2,"cache_5m":5.0}],"cache_5m":2.5,"output_tiers":[{"max_tokens":272000,"rate":10.0},{"max_tokens":null,"rate":15.0}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:81` |
| openai | `gpt-6-luna` | `{"input_tiers":[{"max_tokens":272000,"rate":0.1,"cached_input":0.01,"cache_5m":0.125},{"max_tokens":null,"rate":0.2,"cached_input":0.02,"cache_5m":0.25}],"cache_5m":0.125,"output_tiers":[{"max_tokens":272000,"rate":0.5},{"max_tokens":null,"rate":0.75}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:119` |
| openai | `gpt-6.2-astra` | `{"input_tiers":[{"max_tokens":272000,"rate":8.0,"cached_input":0.4,"cache_5m":10.0},{"max_tokens":null,"rate":16.0,"cached_input":0.8,"cache_5m":20.0}],"cache_5m":10.0,"output_tiers":[{"max_tokens":272000,"rate":40.0},{"max_tokens":null,"rate":60.0}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:157` |
| anthropic | `claude-fable-5-2` | `{"input":8.0,"cached_input":0.2,"cache_5m":10.0,"cache_1h":16.0,"output":40.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:197` |
| anthropic | `claude-opus-5-5` | `{"input":4.0,"cached_input":0.2,"cache_5m":5.0,"cache_1h":8.0,"output":20.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:211` |
| anthropic | `claude-sonnet-5-5` | `{"input":2.0,"cached_input":0.1,"cache_5m":2.5,"cache_1h":4.0,"output":10.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:225` |
| anthropic | `claude-haiku-5-5` | `{"input_tiers":[{"max_tokens":100000,"rate":0.1,"cached_input":0.01,"cache_5m":0.125,"cache_1h":0.2},{"max_tokens":null,"rate":0.5,"cached_input":0.05,"cache_5m":0.625,"cache_1h":1.0}],"output_tiers":[{"max_tokens":100000,"rate":0.5},{"max_tokens":null,"rate":2.5}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:239` |
| gemini | `gemini-3.1-flash-lite-preview` | `{"input":0.25,"cached_input":0.025,"output":1.5,"cache_storage":1.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:278` |
| gemini | `gemini-4-hydrogen` | `{"input":1.5,"cached_input":0.075,"output":7.5,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:291` |
| gemini | `gemini-4-neon` | `{"input":3.0,"cached_input":0.15,"output":15.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:303` |
| gemini | `gemini-4-carbon` | `{"input":4.0,"cached_input":0.2,"output":20.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:315` |
| xai | `grok-4.7` | `{"input_tiers":[{"max_tokens":200000,"rate":2.0,"cached_input":0.5},{"max_tokens":null,"rate":4.0,"cached_input":1.0}],"output_tiers":[{"max_tokens":200000,"rate":6.0},{"max_tokens":null,"rate":12.0}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:329` |
| xai | `grok-4.6` | `{"input_tiers":[{"max_tokens":200000,"rate":2.0,"cached_input":0.5},{"max_tokens":null,"rate":4.0,"cached_input":1.0}],"output_tiers":[{"max_tokens":200000,"rate":6.0},{"max_tokens":null,"rate":12.0}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:364` |
| xai | `grok-build-0.1` | `{"input_tiers":[{"max_tokens":200000,"rate":1.0,"cached_input":0.2},{"max_tokens":null,"rate":2.0,"cached_input":0.4}],"output_tiers":[{"max_tokens":200000,"rate":2.0},{"max_tokens":null,"rate":4.0}],"output_pricing_mode":"input_dependent","input_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:399` |
| deepseek | `deepseek-flash` | `{"input":0.3,"cached_input":0.006,"output":1.2,"unit":"per_1m_tokens","peak_utc":[[1,4],[6,10]],"peak_days":[1,2,3,4,5],"peak_days_utc_offset":8,"off_peak":{"input":0.15,"cached_input":0.003,"output":0.6}}` | `src/llms/manifest/providers.json:438` |
| z-ai | `glm-5.3` | `{"input":1.4,"cached_input":0.26,"output":4.4,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:483` |
| z-ai | `glm-5.3-flash` | `{"input":0.15,"cached_input":0.03,"output":0.5,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:495` |
| z-ai | `glm-4.7` | `{"input":0.6,"cached_input":0.11,"output":2.2,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:507` |
| z-ai-cn | `glm-5.3` | `{"input":1.14,"cached_input":0.29,"output":4.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:521` |
| z-ai-cn | `glm-5.3-flash` | `{"input":0.114,"cached_input":0.033,"output":0.4,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:533` |
| z-ai-cn | `glm-4.7` | `{"pricing_mode":"2d_matrix","discount":0.8,"matrix":[{"input_max":32000,"output_max":200,"input":0.29,"output":1.14,"cached_input":0.057},{"input_max":32000,"output_max":null,"input":0.43,"output":2.0,"cached_input":0.086},{"input_max":null,"output_max":null,"input":0.57,"output":2.29,"cached_input":0.11}],"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:545` |
| minimax | `minimax-m4` | `{"input":0.8,"output":3.1,"cached_input":0.05,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:581` |
| minimax | `minimax-m3.1-flash` | `{"input":0.15,"output":0.6,"cached_input":0.015,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:598` |
| dashscope | `qwen4-max` | `{"input":1.429,"cached_input":0.071,"cache_5m":1.786,"cache_1h":2.857,"output":4.286,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:617` |
| dashscope | `qwen3.8-flash` | `{"input":0.114,"cached_input":0.014,"cache_5m":0.179,"output":0.386,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:633` |
| dashscope | `qwen3.7-plus` | `{"input_tiers":[{"max_tokens":256000,"rate":0.286,"cached_input":0.057},{"max_tokens":1000000,"rate":0.857,"cached_input":0.171}],"output_tiers":[{"max_tokens":256000,"rate":1.143},{"max_tokens":1000000,"rate":3.429}],"output_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:648` |
| dashscope-intl | `qwen4-max` | `{"input":1.5,"cached_input":0.075,"cache_5m":1.875,"cache_1h":3.0,"output":4.5,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:684` |
| dashscope-intl | `qwen3.8-flash` | `{"input":0.156,"cached_input":0.017,"cache_5m":0.208,"output":0.49,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:700` |
| dashscope-intl | `qwen3.7-plus` | `{"input_tiers":[{"max_tokens":256000,"rate":0.428,"cached_input":0.086},{"max_tokens":1000000,"rate":1.285,"cached_input":0.257}],"output_tiers":[{"max_tokens":256000,"rate":1.713},{"max_tokens":1000000,"rate":5.139}],"output_pricing_mode":"input_dependent","unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:715` |
| moonshot | `kimi-k3.1-pro` | `{"input":2.0,"cached_input":0.2,"output":10.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:752` |
| moonshot | `kimi-k3.1-pro-highspeed` | `{"input":4.0,"cached_input":0.2,"output":20.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:765` |
| moonshot-coding | `k3.1-pro` | `{"input":2.0,"cached_input":0.2,"output":10.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:780` |
| moonshot-coding | `k3.1-pro-highspeed` | `{"input":4.0,"cached_input":0.2,"output":20.0,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:793` |
| cerebras | `zai-glm-4.7` | `{"input":0.35,"output":0.75,"unit":"per_1m_tokens"}` | `src/llms/manifest/providers.json:808` |

[código] **Selector.** Se cruza proveedor e ID ignorando mayúsculas. Así coinciden 32 de 47 entradas, incluidas las dos de MiniMax. Las otras 15 corresponden a OAuth o Claude Code. «Sin fila» solo describe esta unión. El buscador real admite normalización, proveedor padre, búsqueda global en ciertos casos y alias (`src/llms/pricing_utils.py:220-263`). La visibilidad declarada puede estar sujeta a permisos.

| Alias | Proveedor | ID remitido | Visible | Precio en providers.json | Fuente [código] |
| --- | --- | --- | --- | --- | --- |
| `gpt-6.1-terra` | openai | `gpt-6.1-terra` | true | 5 | `src/llms/manifest/models.json:2` |
| `gpt-6.3-astra` | openai | `gpt-6.3-astra` | true | 43 | `src/llms/manifest/models.json:38` |
| `gpt-6.2-sol` | openai | `gpt-6.2-sol` | true | 81 | `src/llms/manifest/models.json:73` |
| `gpt-6-luna` | openai | `gpt-6-luna` | true | 119 | `src/llms/manifest/models.json:108` |
| `claude-fable-5-2` | anthropic | `claude-fable-5-2` | true | 197 | `src/llms/manifest/models.json:143` |
| `claude-opus-5-5` | anthropic | `claude-opus-5-5` | true | 211 | `src/llms/manifest/models.json:184` |
| `claude-sonnet-5-5` | anthropic | `claude-sonnet-5-5` | true | 225 | `src/llms/manifest/models.json:225` |
| `claude-haiku-5-5` | anthropic | `claude-haiku-5-5` | true | 239 | `src/llms/manifest/models.json:266` |
| `gemini-4-carbon` | gemini | `gemini-4-carbon` | true | 315 | `src/llms/manifest/models.json:306` |
| `gemini-4-neon` | gemini | `gemini-4-neon` | true | 303 | `src/llms/manifest/models.json:334` |
| `gemini-4-hydrogen` | gemini | `gemini-4-hydrogen` | true | 291 | `src/llms/manifest/models.json:363` |
| `gemini-3.1-flash-lite` | gemini | `gemini-3.1-flash-lite-preview` | true | 278 | `src/llms/manifest/models.json:392` |
| `deepseek-flash` | deepseek | `deepseek-flash` | true | 438 | `src/llms/manifest/models.json:420` |
| `glm-5.3` | z-ai | `glm-5.3` | true | 483 | `src/llms/manifest/models.json:452` |
| `glm-5.3-flash` | z-ai | `glm-5.3-flash` | true | 495 | `src/llms/manifest/models.json:483` |
| `glm-5.3-cn` | z-ai-cn | `glm-5.3` | true | 521 | `src/llms/manifest/models.json:516` |
| `glm-5.3-flash-cn` | z-ai-cn | `glm-5.3-flash` | true | 533 | `src/llms/manifest/models.json:547` |
| `minimax-m4` | minimax | `MiniMax-M4` | true | 581 | `src/llms/manifest/models.json:580` |
| `minimax-m3.1-flash` | minimax | `MiniMax-M3.1-Flash` | true | 598 | `src/llms/manifest/models.json:608` |
| `qwen4-max` | dashscope | `qwen4-max` | true | 617 | `src/llms/manifest/models.json:636` |
| `qwen3.8-flash` | dashscope | `qwen3.8-flash` | true | 633 | `src/llms/manifest/models.json:660` |
| `qwen3.7-plus` | dashscope | `qwen3.7-plus` | true | 648 | `src/llms/manifest/models.json:686` |
| `qwen4-max-intl` | dashscope-intl | `qwen4-max` | true | 684 | `src/llms/manifest/models.json:712` |
| `qwen3.8-flash-intl` | dashscope-intl | `qwen3.8-flash` | true | 700 | `src/llms/manifest/models.json:736` |
| `qwen3.7-plus-intl` | dashscope-intl | `qwen3.7-plus` | true | 715 | `src/llms/manifest/models.json:762` |
| `kimi-k3.1-pro` | moonshot | `kimi-k3.1-pro` | true | 752 | `src/llms/manifest/models.json:788` |
| `kimi-k3.1-pro-highspeed` | moonshot | `kimi-k3.1-pro-highspeed` | true | 765 | `src/llms/manifest/models.json:811` |
| `kimi-k3.1-pro-coding` | moonshot-coding | `k3.1-pro` | true | 780 | `src/llms/manifest/models.json:834` |
| `kimi-k3.1-pro-highspeed-coding` | moonshot-coding | `k3.1-pro-highspeed` | true | 793 | `src/llms/manifest/models.json:862` |
| `gpt-6.1-terra-oauth` | codex-oauth | `gpt-6.1-terra` | true | sin fila | `src/llms/manifest/models.json:890` |
| `gpt-6.3-astra-oauth` | codex-oauth | `gpt-6.3-astra` | true | sin fila | `src/llms/manifest/models.json:948` |
| `gpt-6.2-sol-oauth` | codex-oauth | `gpt-6.2-sol` | true | sin fila | `src/llms/manifest/models.json:1005` |
| `gpt-6-luna-oauth` | codex-oauth | `gpt-6-luna` | true | sin fila | `src/llms/manifest/models.json:1062` |
| `grok-4.7` | xai | `grok-4.7` | true | 329 | `src/llms/manifest/models.json:1098` |
| `grok-4.6` | xai | `grok-4.6` | true | 364 | `src/llms/manifest/models.json:1131` |
| `grok-build` | xai | `grok-build-0.1` | true | 399 | `src/llms/manifest/models.json:1164` |
| `grok-4.7-oauth` | grok-oauth | `grok-4.7` | true | sin fila | `src/llms/manifest/models.json:1186` |
| `grok-4.6-oauth` | grok-oauth | `grok-4.6` | true | sin fila | `src/llms/manifest/models.json:1219` |
| `grok-build-oauth` | grok-oauth | `grok-build-0.1` | true | sin fila | `src/llms/manifest/models.json:1252` |
| `claude-fable-5-2-oauth` | claude-oauth | `claude-fable-5-2` | true | sin fila | `src/llms/manifest/models.json:1274` |
| `claude-opus-5-5-oauth` | claude-oauth | `claude-opus-5-5` | true | sin fila | `src/llms/manifest/models.json:1315` |
| `claude-sonnet-5-5-oauth` | claude-oauth | `claude-sonnet-5-5` | true | sin fila | `src/llms/manifest/models.json:1356` |
| `claude-haiku-5-5-oauth` | claude-oauth | `claude-haiku-5-5` | true | sin fila | `src/llms/manifest/models.json:1397` |
| `claude-fable-5-2-code` | claude-code | `claude-fable-5-2` | true | sin fila | `src/llms/manifest/models.json:1437` |
| `claude-opus-5-5-code` | claude-code | `claude-opus-5-5` | true | sin fila | `src/llms/manifest/models.json:1467` |
| `claude-sonnet-5-5-code` | claude-code | `claude-sonnet-5-5` | true | sin fila | `src/llms/manifest/models.json:1497` |
| `claude-haiku-5-5-code` | claude-code | `claude-haiku-5-5` | true | sin fila | `src/llms/manifest/models.json:1527` |

[código] **Mercados y búsqueda.** `docs/review/REVIEW.md:123` resume la cadena de noticias. Para precios hay cinco posiciones, con una prioridad adicional de Yahoo en intradía no estadounidense. Tushare sirve China a través de LangAlpha Data. Tickertick entra en el sondeo. Seis nombres están registrados para búsqueda, con Tavily preferido en el YAML. El catálogo de extracción es distinto (`config.yaml:327-365`, `agent_config.yaml:320-325`, `src/tools/web/search.py:30` y `src/tools/web/router.py:167-171`). La presencia de una clave en la plantilla solo acredita configuración. Para fundamentales, el registro selecciona FMP o, en su defecto, Yahoo. La inteligencia de mercado y la ruta para China se configuran aparte (`src/data_client/registry.py:79-85,533-559,594-597`).

| Grupo | Proveedor | Fuente [código] |
| --- | --- | --- |
| MCP de bróker | moomoo | `src/server/services/brokerages.py:111` |
| MCP de bróker | robinhood | `src/server/services/brokerages.py:71` |
| MCP de bróker | ibkr | `src/server/services/brokerages.py:84` |
| MCP de bróker | webull | `src/server/services/brokerages.py:97` |
| mercado | LangAlpha-Data | `config.yaml:329` |
| mercado | Tushare | `config.yaml:331` |
| mercado | YFinance | `config.yaml:338` |
| mercado | FMP | `config.yaml:341` |
| mercado | Tickertick | `config.yaml:364` |
| búsqueda | Tavily | `src/tools/web/search.py:30` |
| búsqueda | Serper | `src/tools/web/search.py:30` |
| búsqueda | Bocha | `src/tools/web/search.py:30` |
| búsqueda | Exa | `src/tools/web/search.py:30` |
| búsqueda | Parallel | `src/tools/web/search.py:30` |
| búsqueda | DeepSeek | `src/tools/web/search.py:30` |
| chat por gateway | Discord | `src/server/agent_files/channels.py:75` |
| chat por gateway | Feishu | `src/server/agent_files/channels.py:75` |
| chat por gateway | iMessage | `src/server/agent_files/channels.py:75` |
| chat por gateway | Telegram | `src/server/agent_files/channels.py:75` |
| chat por gateway | Slack | `src/server/agent_files/channels.py:76` |
| filings | SEC EDGAR | `.env.example:61` |
| clave documentada | Alpha Vantage | `.env.example:117` |
| red social | X | `plugins/alternative_data/x_mcp_server.py:133` |
| extracción | Firecrawl | `plugins/firecrawl/mcp.json:6` |
| notificaciones | APNs | `src/config/env.py:307` |

[código] **Servidores externos de bróker.** El JSON conserva en `external_providers[].groups` todos los nombres clasificados. Son reglas del cliente, sin llamar a descubrimiento en vivo. Conexión OAuth del titular. Robinhood exige retorno nativo (`src/server/services/brokerages.py:47-52,69-79`). `trading` solo admite directa y requiere cuenta, `paper_trading` prefiere directa. Las órdenes gobernadas tienen precedencia sobre los ajustes de enlace (`src/server/services/brokerage_capabilities.py:153-184` y `src/server/services/tool_binding.py:289-294,361-374`).

| Bróker | Endpoint | Nombres por grupo | Fuente [código] |
| --- | --- | --- | --- |
| moomoo | `https://mcp.moomoo.com/mcp` | market_data 68, watchlists 3, account 18, order_preview 1, paper_trading 8, trading 7 | `src/server/services/brokerages.py:111` · `src/server/services/brokerage_capabilities.py:200` |
| robinhood | `https://agent.robinhood.com/mcp/trading` | market_data 25, watchlists 12, scanners 8, alerts 6, charts 8, account 17, order_preview 4, trading 11 | `src/server/services/brokerages.py:71` · `src/server/services/brokerage_capabilities.py:324` |
| ibkr | `https://api.ibkr.com/v1/api/mcp-public` | market_data 12, watchlists 5, scanners 3, alerts 6, account 10, order_preview 1, staged_orders 3, trading 4 | `src/server/services/brokerages.py:84` · `src/server/services/brokerage_capabilities.py:443` |
| webull | `https://api.webull.com/mcp` | market_data 75, watchlists 8, account 8, staged_orders 8 | `src/server/services/brokerages.py:97` · `src/server/services/brokerage_capabilities.py:521` |

### A5. Paquetes y MCP

[código] El grupo de la tabla es la carpeta del paquete que aporta el servidor. El JSON conserva además el ID de `plugin.json` en `plugins[].id` y `mcp_servers[].plugin_id`. No equivale al grupo de permisos de un bróker. Las skills se cuentan por fichero `SKILL.md` y se enumeran con sus rutas en `plugins`. El pack financiero registra sus bundles en `src/packs/finance/agent.py:311-314`. El YAML puede modificar o añadir entradas (`agent_config.yaml:147-164`, `src/harness/config/plugins.py:276-277,448`).

| Paquete | Skills incluidas | Servidores | Fuente [código] |
| --- | --- | --- | --- |
| alternative_data | browser, web-scraping, x-api | x_api, scrape | `plugins/alternative_data/plugin.json:3` |
| firecrawl | data-catalog | firecrawl | `plugins/firecrawl/plugin.json:3` |
| langalpha_deliverables | chart-annotation, chart-layout, dashboard-page, docx, html-report, inline-widget, interactive-dashboard, pdf, pptx, ui-design, xlsx | — | `plugins/langalpha_deliverables/plugin.json:3` |
| langalpha_market_data | — | price_data, fundamentals, macro, options | `plugins/langalpha_market_data/plugin.json:3` |
| langalpha_research | 3-statements, catalyst-calendar, check-deck, check-model, company-profile, competitive-analysis, comps-analysis, dcf-model, earnings-analysis, earnings-preview, idea-generation, impact-analysis, initiating-coverage, market-watch, model-update, morning-note, portfolio-diagnosis, research-conventions, sector-overview, thesis-tracker, trade-pitch | — | `plugins/langalpha_research/plugin.json:3` |
| langalpha_service | knowledge-base, langalpha-doc, onboarding, order-execution, org-catalog, run-workflow | — | `plugins/langalpha_service/plugin.json:3` |
| yfinance | — | yf_price, yf_market, yf_fundamentals, yf_analysis | `plugins/yfinance/plugin.json:3` |

| Paquete / servidor | Transporte y vía | Credenciales y entorno | Tools por nombre | Fuente [código] |
| --- | --- | --- | --- | --- |
| alternative_data / `x_api` | stdio · PTC | bearer_token / X_BEARER_TOKEN | `search_posts`, `search_all_posts`, `get_user_by_username`, `get_tweet_by_id`, `get_conversation` | `plugins/alternative_data/mcp.json:4` · `plugins/alternative_data/x_mcp_server.py:310` |
| alternative_data / `scrape` | stdio · PTC | sin variable declarada | `scrape_page`, `scrape_pages` | `plugins/alternative_data/mcp.json:14` · `plugins/alternative_data/scrape_mcp_server.py:362` |
| firecrawl / `firecrawl` | streamable-http · PTC por defecto, directa o ambas si la política lo permite | FIRECRAWL_API_KEY, firecrawl_account | `alexandria_library_search`, `alexandria_library_read`, `firecrawl_scrape`, `firecrawl_search`, `firecrawl_map`, `firecrawl_crawl`, `firecrawl_check_crawl_status` | `plugins/firecrawl/mcp.json:4` · `plugins/firecrawl/plugin.json:32` |
| langalpha_market_data / `price_data` | stdio · PTC | FMP_API_KEY, LANGALPHA_DATA_URL, LANGALPHA_DATA_BARS_DAILY_MARKETS, LANGALPHA_DATA_BARS_INTRADAY_MARKETS | `get_stock_data`, `get_asset_data`, `get_short_data` | `plugins/langalpha_market_data/mcp.json:4` · `plugins/langalpha_market_data/price_data_mcp_server.py:613` |
| langalpha_market_data / `fundamentals` | stdio · PTC | FMP_API_KEY, LANGALPHA_DATA_URL, EDGAR_IDENTITY | `get_financial_statements`, `get_financial_ratios`, `get_growth_metrics`, `get_analyst_ratings`, `get_analyst_estimates`, `get_earnings_surprises`, `get_insider_trades`, `get_dividends_and_splits`, `get_shares_float`, `get_key_executives`, `get_technical_indicator`, `get_institutional_holders`, `get_manager_holdings`, `get_mutual_fund_holders`, `get_insider_roster`, `get_ownership_breakdown`, `get_proposed_insider_sales` | `plugins/langalpha_market_data/mcp.json:19` · `plugins/langalpha_market_data/fundamentals_mcp_server.py:271` |
| langalpha_market_data / `macro` | stdio · PTC | FMP_API_KEY | `get_economic_indicator`, `get_economic_calendar`, `get_treasury_rates`, `get_market_risk_premium`, `get_earnings_calendar` | `plugins/langalpha_market_data/mcp.json:33` · `plugins/langalpha_market_data/macro_mcp_server.py:162` |
| langalpha_market_data / `options` | stdio · PTC | LANGALPHA_DATA_URL | `get_options_chain`, `get_options_prices`, `get_options_snapshot` | `plugins/langalpha_market_data/mcp.json:45` · `plugins/langalpha_market_data/options_mcp_server.py:158` |
| yfinance / `yf_price` | stdio · PTC | sin variable declarada | `get_stock_history`, `get_multiple_stocks_history`, `get_dividends_and_splits`, `get_multiple_stocks_dividends` | `plugins/yfinance/mcp.json:4` · `plugins/yfinance/yf_price_mcp_server.py:277` |
| yfinance / `yf_market` | stdio · PTC | sin variable declarada | `search_tickers`, `get_market_status`, `screen_stocks`, `get_predefined_screen`, `get_earnings_calendar`, `get_sector_info`, `get_industry_info` | `plugins/yfinance/mcp.json:14` · `plugins/yfinance/yf_market_mcp_server.py:73` |
| yfinance / `yf_fundamentals` | stdio · PTC | sin variable declarada | `get_income_statement`, `get_balance_sheet`, `get_cash_flow`, `get_company_info`, `get_earnings_dates`, `get_earnings_data`, `compare_financials`, `compare_valuations`, `get_multiple_stocks_earnings` | `plugins/yfinance/mcp.json:24` · `plugins/yfinance/yf_fundamentals_mcp_server.py:131` |
| yfinance / `yf_analysis` | stdio · PTC | sin variable declarada | `get_analyst_recommendations`, `get_sustainability_data`, `get_institutional_holders`, `get_mutualfund_holders`, `get_insider_transactions`, `get_insider_roster`, `get_news`, `get_analyst_price_targets`, `get_upgrades_downgrades`, `get_earnings_history`, `get_earnings_estimates`, `get_revenue_estimates`, `get_growth_estimates`, `get_major_holders` | `plugins/yfinance/mcp.json:34` · `plugins/yfinance/yf_analysis_mcp_server.py:45` |

[código] Cada función tiene su propia línea en `mcp_servers[].tools`. Los 69 registros stdio incluyen seis importados por Fundamentals (`mcp_servers/_ownership_tools.py:388-394`). Los módulos de `mcp_servers/` dan soporte común. Firecrawl publica una lista permitida y admite una cuenta provisionada (`plugins/firecrawl/plugin.json:28-39`, `src/server/builtin/mcp.py:52-58`). X admite argumento explícito y variable del proceso (`plugins/alternative_data/x_mcp_server.py:133-137`). Sin dirección alcanzable por relay queda la vía del computer. En HTTP prevalecen restricciones, overrides, preset y grupo antes del valor por defecto (`src/harness/config/plugins.py:55` y `src/server/services/tool_binding.py:220,289-294,346-374,409-410`).

### A6. Variables y configuración distribuida

[código] La tabla toma las asignaciones activas y comentadas de `.env.example`, las hojas activas de los dos YAML raíz y `deploy/k8s/base/settings.env`. Se añadieron ajustes del lector de entorno y de objetos. Las listas simples se mantienen juntas, los índices de objetos empiezan en cero. En `343894a9a` no hay `data_routing.yaml` versionado. `DATA_ROUTING_RULESET` permite cambiar la ruta. Si no se encuentra el fichero de trabajo se usa la cadena estática de `config.yaml`. Si la regla contiene nombres de proveedor retirados, se valida antes de usarla (`config.yaml:335`, `src/data_client/registry.py:287-300,324-329,342-348`).

**Lectura de la tabla.** El valor es el de la plantilla activa, del YAML distribuido o del fallback citado. «—» significa que no hay valor utilizable declarado o que es nulo. «Comentada» indica que la plantilla no asigna la variable. Los ejemplos no se usan como valores efectivos. Se han omitido literales de contraseñas de desarrollo. [deducido] «Condicional» significa que la integración necesita una credencial, destino o alternativa equivalente al activarse. «Opcional sobrescribir» describe la intervención del operador sobre un archivo ya suministrado. No asegura que el parser acepte quitar la clave. En plataforma se requiere el token interno (`.env.example:360-364`, `src/config/settings.py:70`).

[código] El orden de selección de máquina es entorno, YAML y detección (`src/harness/config/utils.py:134-137`). En la mezcla por `APP_ENV` los mapas se combinan recursivamente, las listas sustituyen y un nulo no borra el valor base (`src/harness/config/file_utils.py:287-301,348-357`). Los ejemplos comentados de `sandbox.offered_providers` y `sandbox.platform_secrets` no están activos (`agent_config.yaml:29-35,122-125`). Los ajustes comentados se enumeran por opción o bloque. Las estructuras de ejemplo anidadas se agrupan bajo su clave padre. Las dos sobreescrituras base de producción aportan mapas vacíos (`deploy/k8s/base/config/config.production.yaml:4` y `deploy/k8s/base/config/agent_config.production.yaml:4`).

Los valores complementarios de URL y firma se localizan en `src/config/env.py:187-192,244-248,253-274,288-290`. Para objetos se usaron `src/utils/storage/__init__.py:79-87` y `src/utils/storage/s3_client.py:65-87`. Los valores propios de Compose figuran en `docker-compose.yml:117-121`. Los valores del modelo de sandbox y progreso proceden de `src/harness/config/core.py:1066-1084,1305-1318,1382-1387`. El lector toma por defecto 25 conexiones de checkpoints, 50 de aplicación y 90 días de retención si se habilita el log (`src/config/settings.py:341-346` y `src/observability/event_log.py:32,55,159`). El comentario sobre desactivar auth al dejar Supabase vacío en `.env.example:211` está desfasado respecto a `src/config/env.py:102-124` y `src/server/auth/jwt_bearer.py:288`.

#### `.env.example`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `DAYTONA_API_KEY` | Clave de Daytona | — | condicional | `.env.example:21` |
| `DAYTONA_SECRET_NAMESPACE` | Ámbito de secretos Daytona | — | condicional para secretos gestionados | `.env.example:25` |
| `E2B_API_KEY` | Clave E2B | — | condicional | `.env.example:30` |
| `E2B_SECRET_NAMESPACE` | Ámbito de secretos E2B | — | condicional para secretos gestionados | `.env.example:33` |
| `E2B_DOMAIN` | Dominio E2B | — | opcional · comentada | `.env.example:35` |
| `E2B_API_URL` | API E2B | — | opcional · comentada | `.env.example:36` |
| `E2B_SANDBOX_URL` | Dirección de máquinas E2B | — | opcional · comentada | `.env.example:37` |
| `SANDBOX_PROVIDER` | Proveedor de cómputo | `YAML, luego claves Daytona → E2B → Docker` | opcional | `.env.example:42` · `src/harness/config/core.py:1383` |
| `DOCKER_HOST_SOCKET` | Socket del daemon Docker | `/var/run/docker.sock` | opcional | `.env.example:46` |
| `FMP_API_KEY` | Datos Financial Modeling Prep | — | condicional | `.env.example:54` |
| `EDGAR_IDENTITY` | Identidad SEC servidor | — | condicional · comentada | `.env.example:61` |
| `EDGAR_SANDBOX_IDENTITY` | Identidad SEC sandbox | — | condicional · comentada | `.env.example:64` |
| `ANTHROPIC_API_KEY` | Clave Anthropic | — | condicional | `.env.example:72` |
| `OPENAI_API_KEY` | Clave OpenAI | — | condicional | `.env.example:73` |
| `GEMINI_API_KEY` | Clave Gemini | — | condicional | `.env.example:74` |
| `MINIMAX_API_KEY` | Clave MiniMax | — | condicional | `.env.example:75` |
| `ZAI_API_KEY` | Clave Z.ai | — | condicional | `.env.example:76` |
| `SERPER_API_KEY` | Búsqueda Serper | — | condicional | `.env.example:81` |
| `TAVILY_API_KEY` | Búsqueda Tavily | — | condicional | `.env.example:82` |
| `EXA_API_KEY` | Búsqueda Exa | — | condicional | `.env.example:83` |
| `PARALLEL_API_KEY` | Búsqueda Parallel | — | condicional | `.env.example:84` |
| `DEEPSEEK_API_KEY` | Clave DeepSeek | — | condicional | `.env.example:86` |
| `FIRECRAWL_API_KEY` | Clave individual Firecrawl | — | condicional | `.env.example:89` |
| `FIRECRAWL_PLATFORM_KEY` | Clave de socio Firecrawl | — | condicional | `.env.example:94` |
| `FIRECRAWL_ACCOUNT_EMAIL_DOMAIN` | Dominio para cuentas Firecrawl | — | opcional | `.env.example:109` |
| `FIRECRAWL_PARTNER_BASE_URL` | API de socio Firecrawl | `https://integrations.firecrawl.dev` | opcional · comentada | `.env.example:110` |
| `ALPHA_VANTAGE_API_KEY` | Datos Alpha Vantage | — | condicional | `.env.example:117` |
| `X_BEARER_TOKEN` | Lectura de X | — | condicional | `.env.example:126` |
| `LANGSMITH_TRACING` | Activar trazas | `false` | opcional | `.env.example:129` |
| `LANGSMITH_ENDPOINT` | Destino de trazas | `https://api.smith.langchain.com` | opcional | `.env.example:130` |
| `LANGSMITH_API_KEY` | Autenticación LangSmith | — | condicional | `.env.example:131` |
| `LANGSMITH_PROJECT` | Proyecto de trazas | `langalpha` | opcional | `.env.example:132` |
| `AWS_ACCESS_KEY_ID` | Identificador AWS | — | condicional · comentada | `.env.example:140` |
| `AWS_SECRET_ACCESS_KEY` | Secreto AWS | — | condicional · comentada | `.env.example:141` |
| `S3_BUCKET_NAME` | Bucket S3 | — | condicional · comentada | `.env.example:142` |
| `S3_REGION` | Región S3 | `us-east-1` | opcional · comentada | `.env.example:143` · `src/utils/storage/s3_client.py:85` |
| `S3_PUBLIC_URL_BASE` | Base de enlaces S3 | — | opcional · comentada | `.env.example:144` |
| `STORAGE_ADDRESSING_STYLE` | Estilo path o virtual | `virtual` | opcional · comentada | `.env.example:159` · `src/utils/storage/s3_client.py:65` |
| `STORAGE_ENDPOINT_URL` | Endpoint interno S3 compatible | `S3_ENDPOINT_URL o resolución AWS` | opcional · comentada | `.env.example:160` |
| `STORAGE_BROWSER_ENDPOINT_URL` | Endpoint visible al navegador | — | opcional · comentada | `.env.example:164` |
| `STORAGE_KEY_PREFIX` | Prefijo de objetos | — | condicional · comentada | `.env.example:172` |
| `STORAGE_BLOB_TRANSFER` | Transferencia directa o relay | `auto` | opcional · comentada | `.env.example:180` · `src/utils/storage/__init__.py:79` |
| `STORAGE_BROWSER_UPLOADS` | Subida del navegador | `false` | opcional · comentada | `.env.example:194` · `src/utils/storage/__init__.py:87` |
| `R2_ACCOUNT_ID` | Cuenta Cloudflare | — | ejemplo antiguo, comprobar STORAGE_* · comentada | `.env.example:197` |
| `R2_ACCESS_KEY_ID` | Identificador R2 | — | ejemplo antiguo, comprobar STORAGE_* · comentada | `.env.example:198` |
| `R2_SECRET_ACCESS_KEY` | Secreto R2 | — | ejemplo antiguo, comprobar STORAGE_* · comentada | `.env.example:199` |
| `R2_BUCKET_NAME` | Bucket R2 | — | ejemplo antiguo, comprobar STORAGE_* · comentada | `.env.example:200` |
| `R2_PUBLIC_URL_BASE` | Base pública R2 | — | ejemplo antiguo, comprobar STORAGE_* · comentada | `.env.example:201` |
| `OSS_ACCESS_KEY_ID` | Identificador Alibaba | — | condicional · comentada | `.env.example:204` |
| `OSS_ACCESS_KEY_SECRET` | Secreto Alibaba | — | condicional · comentada | `.env.example:205` |
| `OSS_BUCKET_NAME` | Bucket OSS | — | condicional · comentada | `.env.example:206` |
| `OSS_REGION` | Región OSS | — | opcional · comentada | `.env.example:207` |
| `OSS_ENDPOINT` | Destino OSS | — | opcional · comentada | `.env.example:208` |
| `HOST_MODE` | Modo de identidad | `oss` | opcional · comentada | `.env.example:214` |
| `AUTH_USER_ID` | Propietario local | `local-dev-user` | opcional | `.env.example:217` |
| `BYOK_ENCRYPTION_KEY` | Cifrado de credenciales | — | propia en multiusuario · comentada | `.env.example:221` |
| `SERVER_BASE_URL` | URL base del backend | `http://localhost:8000` | opcional · comentada | `.env.example:225` |
| `SERVER_LOOPBACK_URL` | Retorno interno al backend | `LANGALPHA_LISTEN_URL o http://127.0.0.1:8000` | opcional · comentada | `.env.example:230` |
| `LANGALPHA_RENDER_BROWSER_SANDBOX` | Aislamiento del navegador de render | `auto` | opcional · comentada | `.env.example:240` · `src/config/settings.py:652` |
| `PUBLIC_APP_URL` | Dirección para el usuario | `SERVER_BASE_URL` | opcional · comentada | `.env.example:249` |
| `SERVER_ALLOWED_HOSTS` | Hosts admitidos | — | opcional · comentada | `.env.example:257` |
| `PREVIEW_PROXY_BASE_URL` | Dominio aislado de previews | — | condicional para previews · comentada | `.env.example:277` |
| `PREVIEW_PROXY_FRAME_ANCESTORS` | Orígenes que pueden embeber | — | opcional · comentada | `.env.example:280` |
| `OLD_BYOK_ENCRYPTION_KEY` | Antigua clave en rotación | — | solo al rotar · comentada | `.env.example:293` |
| `SSH_GATEWAY_ADDRESS` | Gateway visto desde API | — | condicional · comentada | `.env.example:297` |
| `SSH_GATEWAY_PUBLIC_ADDRESS` | Destino del túnel del usuario | — | opcional · comentada | `.env.example:300` |
| `SSH_GATEWAY_LISTEN` | Escucha TCP | `0.0.0.0:2022` | opcional · comentada | `.env.example:304` |
| `SSH_GATEWAY_DIAL_LISTEN` | Escucha interna para conectar con el túnel | — | opcional · comentada | `.env.example:310` |
| `SSH_GATEWAY_PORT` | Puerto publicado | `2022` | opcional · comentada | `.env.example:313` |
| `SSH_GATEWAY_DB_POOL_MAX` | Pool del gateway | `15` | opcional · comentada | `.env.example:317` |
| `SSH_GATEWAY_MEM_LIMIT` | Memoria del gateway | `1g` | opcional · comentada | `.env.example:320` |
| `EGRESS_RELAY_SECRET` | Firma del relay | — | condicional para relay con secreto · comentada | `.env.example:328` |
| `EGRESS_RELAY_JWT_SIGNING` | Método de firma | `secret` | opcional · comentada | `.env.example:334` |
| `SERVER_SANDBOX_URL` | Retorno desde el sandbox | `adaptación de SERVER_BASE_URL` | opcional · comentada | `.env.example:356` |
| `INTERNAL_SERVICE_TOKEN` | Servicio a servicio | — | obligatoria en platform y para gateway de chat · comentada | `.env.example:364` |
| `INTERNAL_SERVICE_ROLLOVER_TOKEN` | Rotación del token interno | — | condicional · comentada | `.env.example:370` |
| `ORG_CONNECTOR_CREDENTIAL_TOKEN` | Conectores de organización | — | condicional · comentada | `.env.example:373` |
| `CHANNEL_GATEWAY_URL` | Adaptador de chat | — | opcional · comentada | `.env.example:380` |
| `APNS_KEY_ID` | Identificador Apple | — | condicional · comentada | `.env.example:388` |
| `APNS_TEAM_ID` | Equipo Apple | — | condicional · comentada | `.env.example:389` |
| `APNS_PRIVATE_KEY` | Clave push en línea | — | condicional · comentada | `.env.example:390` |
| `APNS_PRIVATE_KEY_PATH` | Archivo de clave push | — | condicional · comentada | `.env.example:391` |
| `APNS_BUNDLE_IDS` | Apps admitidas | — | condicional · comentada | `.env.example:394` |
| `AUTOMATION_WEBHOOK_URL` | Webhook de automatizaciones | — | opcional · comentada | `.env.example:403` |
| `AUTOMATION_WEBHOOK_SECRET` | Firma de automatizaciones | — | condicional · comentada | `.env.example:404` |
| `OAUTH_RESOURCE_ISSUER` | Emisor OAuth | — | condicional · comentada | `.env.example:410` |
| `OAUTH_RESOURCE_JWKS_URL` | Claves públicas OAuth | — | condicional · comentada | `.env.example:412` |
| `OAUTH_RESOURCE_AUDIENCE` | Audiencias OAuth | — | condicional · comentada | `.env.example:414` |
| `OAUTH_CLI_CLIENT_ID` | Cliente CLI | — | condicional · comentada | `.env.example:417` |
| `PLUGIN_MARKETPLACE_URL` | Catálogo de plugins | — | opcional · comentada | `.env.example:426` |
| `PLUGIN_MARKETPLACE_TOKEN` | Lectura del catálogo privado | — | condicional · comentada | `.env.example:433` |
| `APP_ENV` | Sufijo de overlay | — | opcional · comentada | `.env.example:443` |
| `COMPOSE_PROFILES` | Servicios de Compose | `infra` | opcional | `.env.example:450` |
| `DB_HOST` | Host de la BD | `postgres (Compose)` | condicional · comentada | `.env.example:462` · `docker-compose.yml:120` |
| `DB_TYPE` | Motor de BD | `postgres` | opcional | `.env.example:463` |
| `DB_PORT` | Puerto SQL | `5432` | condicional | `.env.example:464` |
| `DB_USER` | Rol SQL | `postgres` | condicional | `.env.example:465` |
| `DB_PASSWORD` | Contraseña SQL | `valor público de desarrollo en plantilla` | condicional | `.env.example:466` |
| `DB_NAME` | Base SQL | `postgres` | condicional | `.env.example:467` |
| `DB_SSLMODE` | Modo TLS | `prefer` | opcional · comentada | `.env.example:476` |
| `DB_SSLROOTCERT` | CA de la BD | — | opcional · comentada | `.env.example:477` |
| `REDIS_URL` | Conexión Redis | `servicio redis, puerto 6379, BD 0 (Compose)` | condicional · comentada | `.env.example:484` · `docker-compose.yml:121` |
| `REDIS_PASSWORD` | Contraseña Redis | `valor público de desarrollo en plantilla` | condicional | `.env.example:485` |
| `REDIS_MAX_CONNECTIONS` | Conexiones Redis | `150` | opcional · comentada | `.env.example:487` · `config.yaml:251` |
| `POSTGRES_CHECKPOINTER_POOL_MAX` | Pool del checkpointer | `25` | opcional · comentada | `.env.example:490` · `src/config/settings.py:341` |
| `POSTGRES_CONVERSATION_POOL_MAX` | Pool de aplicación | `50` | opcional · comentada | `.env.example:491` · `src/config/settings.py:346` |
| `MEMORY_DB_HOST` | Host de checkpoints | `DB_HOST` | opcional · comentada | `.env.example:497` |
| `MEMORY_DB_PORT` | Puerto de checkpoints | `DB_PORT` | opcional · comentada | `.env.example:498` |
| `MEMORY_DB_NAME` | BD de checkpoints | `DB_NAME` | opcional · comentada | `.env.example:499` |
| `MEMORY_DB_USER` | Usuario de checkpoints | `DB_USER` | opcional · comentada | `.env.example:500` |
| `MEMORY_DB_PASSWORD` | Clave de checkpoints | `DB_PASSWORD` | condicional · comentada | `.env.example:501` |
| `EVENT_LOG_DIR` | Directorio de eventos | — | opcional · comentada | `.env.example:508` |
| `EVENT_LOG_KEEP_DAYS` | Retención de eventos | `90` | opcional · comentada | `.env.example:509` · `src/observability/event_log.py:32` |

#### `deploy/k8s/base/settings.env`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `HOST_MODE` | Modo | `oss` | opcional | `deploy/k8s/base/settings.env:7` |
| `APP_ENV` | Sufijo de overlay | `production` | opcional | `deploy/k8s/base/settings.env:11` |
| `SERVER_BASE_URL` | URL base | `http://localhost:8080` | opcional | `deploy/k8s/base/settings.env:16` |
| `PUBLIC_APP_URL` | Acceso público | `http://localhost:8080` | opcional | `deploy/k8s/base/settings.env:17` |
| `SERVER_SANDBOX_URL` | Retorno desde sandbox | — | opcional | `deploy/k8s/base/settings.env:23` |
| `BACKEND_WORKERS` | Procesos API | `1` | opcional | `deploy/k8s/base/settings.env:31` |
| `LANGALPHA_GRACEFUL_SHUTDOWN_SECONDS` | Plazo de apagado | `60` | opcional | `deploy/k8s/base/settings.env:35` |
| `LANGALPHA_DOCKER_COMPUTERS` | Habilitar Docker | `0` | opcional | `deploy/k8s/base/settings.env:38` |

#### `src/config/env.py`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `SUPABASE_URL` | Emisor Supabase | — | opcional | `src/config/env.py:123` |
| `PLATFORM_SERVICE_URL` | Servicios alojados | — | opcional | `src/config/env.py:128` |
| `SIDE_CHAT_CREATION_ENABLED` | Chats laterales | `true` | opcional | `src/config/env.py:146` |
| `SEARCH_PROVIDER_MIN_TIER` | Umbral del proveedor de búsqueda | `1` | opcional | `src/config/env.py:160` |
| `LANGALPHA_DATA_URL` | Datos HTTP | — | condicional para LangAlpha Data | `src/config/env.py:166` |
| `LANGALPHA_DATA_WS_URL` | Datos en vivo | `LANGALPHA_DATA_URL con ws o wss` | opcional | `src/config/env.py:168` |
| `LANGALPHA_DATA_SEC_ENABLED` | Enrutamiento SEC | `true` | opcional | `src/config/env.py:177` |
| `LANGALPHA_DATA_SANDBOX_URL` | Datos en sandbox | `LANGALPHA_DATA_URL` | opcional | `src/config/env.py:182` |
| `MCP_CLIENT_METADATA_URL` | Cliente MCP | — | opcional | `src/config/env.py:221` |
| `LANGALPHA_LISTEN_URL` | Escucha del proceso | — | opcional | `src/config/env.py:243` |
| `USD_TO_CREDITS_RATE` | Conversión interna | `1000` | opcional | `src/config/env.py:279` |
| `HOST_IP` | Host de Docker | `host.docker.internal en Docker, localhost fuera` | opcional | `src/config/env.py:326` |

#### `config.yaml`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `cli.theme` | Tema de consola · theme | `auto` | opcional sobrescribir | `config.yaml:14` |
| `debug` | Depuración | `false` | opcional sobrescribir | `config.yaml:17` |
| `prompt.guidance` | Guía del agente · guidance | `auto` | opcional sobrescribir | `config.yaml:28` |
| `workflow_timeout` | Tiempo máximo de ejecución | `21600` | opcional sobrescribir | `config.yaml:31` |
| `sse_keepalive_interval` | Intervalo SSE | `15` | opcional sobrescribir | `config.yaml:32` |
| `result_log_db_enabled` | Persistir resultados | `true` | opcional sobrescribir | `config.yaml:35` |
| `redis_warm_on_startup` | Precalentar Redis | `true` | opcional sobrescribir | `config.yaml:36` |
| `brokerage_marks_warm_on_startup` | Precalentar valoraciones | `false` | opcional sobrescribir | `config.yaml:41` |
| `langsmith_tracing` | Trazas LangSmith | `false` | opcional sobrescribir | `config.yaml:42` |
| `langsmith_full_payloads` | Incluir contenido en trazas | `false` | opcional sobrescribir | `config.yaml:50` |
| `features.market_watch.enabled` | Disponibilidad por función · activación | `true` | opcional sobrescribir | `config.yaml:68` |
| `features.market_watch.gate` | Disponibilidad por función · modo de acceso | `opt_in` | opcional sobrescribir | `config.yaml:69` |
| `sse_event_log_enabled` | Registrar SSE | `false` | opcional sobrescribir | `config.yaml:131` |
| `sse_event_log_level` | Nivel SSE | `info` | opcional sobrescribir | `config.yaml:132` |
| `log_level` | Nivel de log | `info` | opcional sobrescribir | `config.yaml:135` |
| `log_format` | Formato de log | `%(asctime)s - %(name)s - %(levelname)s - %(message)s` | opcional sobrescribir | `config.yaml:136` |
| `module_log_levels.group:third_party_libraries` | Nivel por módulo · group:third party libraries | `WARNING` | opcional sobrescribir | `config.yaml:141` |
| `module_log_levels.group:langchain_libraries` | Nivel por módulo · group:langchain libraries | `WARNING` | opcional sobrescribir | `config.yaml:142` |
| `module_log_levels.yfinance` | Nivel por módulo · yfinance | `CRITICAL` | opcional sobrescribir | `config.yaml:149` |
| `module_log_levels.src.tools` | Nivel por módulo · tools | `INFO` | opcional sobrescribir | `config.yaml:152` |
| `module_log_levels.src.deep_research` | Nivel por módulo · deep research | `INFO` | opcional sobrescribir | `config.yaml:153` |
| `allowed_origins` | Orígenes CORS | `[]` | opcional sobrescribir | `config.yaml:160` |
| `packs` | Packs activos | `["finance"]` | opcional sobrescribir | `config.yaml:166` |
| `background_execution.max_concurrent_workflows` | Ejecución en segundo plano · max concurrent workflows | `100` | opcional sobrescribir | `config.yaml:201` |
| `background_execution.workflow_result_ttl` | Ejecución en segundo plano · workflow result ttl | `86400` | opcional sobrescribir | `config.yaml:202` |
| `background_execution.abandoned_workflow_timeout` | Ejecución en segundo plano · abandoned workflow timeout | `21600` | opcional sobrescribir | `config.yaml:211` |
| `background_execution.cleanup_interval` | Ejecución en segundo plano · cleanup interval | `300` | opcional sobrescribir | `config.yaml:212` |
| `background_execution.enable_intermediate_storage` | Ejecución en segundo plano · enable intermediate storage | `true` | opcional sobrescribir | `config.yaml:213` |
| `background_execution.max_stored_messages_per_agent` | Ejecución en segundo plano · max stored messages per agent | `150000` | opcional sobrescribir | `config.yaml:214` |
| `background_execution.event_storage_backend` | Ejecución en segundo plano · event storage backend | `redis` | opcional sobrescribir | `config.yaml:217` |
| `background_execution.subagent_collector_timeout` | Ejecución en segundo plano · subagent collector timeout | `120` | opcional sobrescribir | `config.yaml:220` |
| `background_execution.subagent_task_max_wait` | Ejecución en segundo plano · subagent task max wait | `30` | opcional sobrescribir | `config.yaml:223` |
| `background_execution.in_memory_event_tail_max_events` | Ejecución en segundo plano · in memory event tail max events | `1000` | opcional sobrescribir | `config.yaml:226` |
| `background_execution.spill_subagent_events_to_redis` | Ejecución en segundo plano · spill subagent events to redis | `true` | opcional sobrescribir | `config.yaml:227` |
| `background_execution.sse_drain_timeout` | Ejecución en segundo plano · sse drain timeout | `30` | opcional sobrescribir | `config.yaml:230` |
| `background_execution.shutdown_timeout` | Ejecución en segundo plano · shutdown timeout | `50` | opcional sobrescribir | `config.yaml:231` |
| `background_execution.checkpoint_flush_timeout` | Ejecución en segundo plano · checkpoint flush timeout | `10` | opcional sobrescribir | `config.yaml:232` |
| `background_execution.admission_compaction_wait_timeout` | Ejecución en segundo plano · admission compaction wait timeout | `260` | opcional sobrescribir | `config.yaml:233` |
| `background_execution.compaction_timeout` | Ejecución en segundo plano · compaction timeout | `240` | opcional sobrescribir | `config.yaml:234` |
| `background_execution.wait_for_persistence_timeout` | Ejecución en segundo plano · wait for persistence timeout | `30` | opcional sobrescribir | `config.yaml:235` |
| `background_execution.stop_drain_timeout` | Ejecución en segundo plano · stop drain timeout | `4` | opcional sobrescribir | `config.yaml:236` |
| `background_execution.max_workflow_retries` | Ejecución en segundo plano · max workflow retries | `3` | opcional sobrescribir | `config.yaml:237` |
| `redis.cache_enabled` | Conexiones y caché · cache enabled | `true` | opcional sobrescribir | `config.yaml:246` |
| `redis.max_connections` | Conexiones y caché · máximo de conexiones | `150` | opcional sobrescribir | `config.yaml:251` |
| `redis.stream_max_connections` | Conexiones y caché · conexiones de streams | `100` | opcional sobrescribir | `config.yaml:252` |
| `redis.pubsub_max_connections` | Conexiones y caché · conexiones pub/sub | `150` | opcional sobrescribir | `config.yaml:253` |
| `redis.pool_timeout` | Conexiones y caché · tiempo de espera del pool | `2` | opcional sobrescribir | `config.yaml:254` |
| `redis.socket_timeout` | Conexiones y caché · espera de socket | `5` | opcional sobrescribir | `config.yaml:255` |
| `redis.socket_connect_timeout` | Conexiones y caché · espera al conectar | `5` | opcional sobrescribir | `config.yaml:256` |
| `redis.ttl.results_list` | Caducidad en segundos de results list | `300` | opcional sobrescribir | `config.yaml:260` |
| `redis.ttl.result_detail` | Caducidad en segundos de result detail | `900` | opcional sobrescribir | `config.yaml:261` |
| `redis.ttl.metadata` | Caducidad en segundos de metadata | `900` | opcional sobrescribir | `config.yaml:262` |
| `redis.ttl.metadata_summary` | Caducidad en segundos de metadata summary | `600` | opcional sobrescribir | `config.yaml:263` |
| `redis.ttl.workflow_events` | Caducidad en segundos de workflow events | `86400` | opcional sobrescribir | `config.yaml:264` |
| `redis.ttl.workflow_status` | Caducidad en segundos de workflow status | `3600` | opcional sobrescribir | `config.yaml:265` |
| `redis.ttl.cancel_flag` | Caducidad en segundos de cancel flag | `300` | opcional sobrescribir | `config.yaml:266` |
| `redis.ttl.market_watch` | Caducidad en segundos de market watch | `21600` | opcional sobrescribir | `config.yaml:267` |
| `redis.ttl.ohlcv.1min` | Caducidad en segundos de ohlcv.1min | `90` | opcional sobrescribir | `config.yaml:272` |
| `redis.ttl.ohlcv.5min` | Caducidad en segundos de ohlcv.5min | `360` | opcional sobrescribir | `config.yaml:273` |
| `redis.ttl.ohlcv.15min` | Caducidad en segundos de ohlcv.15min | `1080` | opcional sobrescribir | `config.yaml:274` |
| `redis.ttl.ohlcv.30min` | Caducidad en segundos de ohlcv.30min | `2100` | opcional sobrescribir | `config.yaml:275` |
| `redis.ttl.ohlcv.1hour` | Caducidad en segundos de ohlcv.1hour | `4200` | opcional sobrescribir | `config.yaml:276` |
| `redis.ttl.ohlcv.4hour` | Caducidad en segundos de ohlcv.4hour | `16200` | opcional sobrescribir | `config.yaml:277` |
| `redis.ttl.ohlcv.1day` | Caducidad en segundos de ohlcv.1day | `86400` | opcional sobrescribir | `config.yaml:278` |
| `redis.swr.soft_ttl_ratio` | Conexiones y caché · soft ttl ratio | `0.6` | opcional sobrescribir | `config.yaml:283` |
| `market_data.providers.0.name` | Ruta de precios · nombre | `langalpha-data` | opcional sobrescribir | `config.yaml:329` |
| `market_data.providers.0.markets` | Ruta de precios · mercados | `["us"]` | opcional sobrescribir | `config.yaml:330` |
| `market_data.providers.1.name` | Ruta de precios · nombre | `tushare` | opcional sobrescribir | `config.yaml:331` |
| `market_data.providers.1.markets` | Ruta de precios · mercados | `["cn"]` | opcional sobrescribir | `config.yaml:332` |
| `market_data.providers.1.intraday_markets` | Ruta de precios · mercados intradía | `[]` | opcional sobrescribir | `config.yaml:333` |
| `market_data.providers.1.snapshot_markets` | Ruta de precios · mercados con instantáneas | `["cn"]` | opcional sobrescribir | `config.yaml:336` |
| `market_data.providers.2.name` | Ruta de precios · nombre | `yfinance` | opcional sobrescribir | `config.yaml:338` |
| `market_data.providers.2.markets` | Ruta de precios · mercados | `[]` | opcional sobrescribir | `config.yaml:339` |
| `market_data.providers.2.intraday_markets` | Ruta de precios · mercados intradía | `["non-us"]` | opcional sobrescribir | `config.yaml:340` |
| `market_data.providers.3.name` | Ruta de precios · nombre | `fmp` | opcional sobrescribir | `config.yaml:341` |
| `market_data.providers.3.markets` | Ruta de precios · mercados | `["all"]` | opcional sobrescribir | `config.yaml:342` |
| `market_data.providers.4.name` | Ruta de precios · nombre | `yfinance` | opcional sobrescribir | `config.yaml:343` |
| `market_data.providers.4.markets` | Ruta de precios · mercados | `["all"]` | opcional sobrescribir | `config.yaml:344` |
| `news_data.providers.0.name` | Ruta de noticias · nombre | `langalpha-data` | opcional sobrescribir | `config.yaml:349` |
| `news_data.providers.1.name` | Ruta de noticias · nombre | `fmp` | opcional sobrescribir | `config.yaml:350` |
| `news_data.providers.2.name` | Ruta de noticias · nombre | `yfinance` | opcional sobrescribir | `config.yaml:351` |
| `news_poll.enabled` | Sondeo de noticias · activación | `true` | opcional sobrescribir | `config.yaml:360` |
| `news_poll.interval_seconds` | Sondeo de noticias · intervalo en segundos | `60` | opcional sobrescribir | `config.yaml:361` |
| `news_poll.max_items` | Sondeo de noticias · max items | `100` | opcional sobrescribir | `config.yaml:362` |
| `news_poll.feeds.0.provider` | Sondeo de noticias · proveedor | `tickertick` | opcional sobrescribir | `config.yaml:364` |
| `news_poll.feeds.0.limit` | Sondeo de noticias · límite | `50` | opcional sobrescribir | `config.yaml:365` |
| `news_poll.feeds.1.provider` | Sondeo de noticias · proveedor | — | opcional sobrescribir | `config.yaml:366` |
| `news_poll.feeds.1.limit` | Sondeo de noticias · límite | `50` | opcional sobrescribir | `config.yaml:367` |
| `news_poll.feeds.2.provider` | Sondeo de noticias · proveedor | `tushare` | opcional sobrescribir | `config.yaml:368` |
| `news_poll.feeds.2.limit` | Sondeo de noticias · límite | `50` | opcional sobrescribir | `config.yaml:369` |
| `order_reconcile.enabled` | Conciliación de órdenes · activación | `true` | opcional sobrescribir | `config.yaml:376` |
| `order_reconcile.interval_seconds` | Conciliación de órdenes · intervalo en segundos | `60` | opcional sobrescribir | `config.yaml:377` |
| `order_reconcile.submitting_grace_seconds` | Conciliación de órdenes · submitting grace seconds | `120` | opcional sobrescribir | `config.yaml:378` |
| `order_reconcile.approved_grace_seconds` | Conciliación de órdenes · approved grace seconds | `600` | opcional sobrescribir | `config.yaml:379` |
| `order_reconcile.open_after_seconds` | Conciliación de órdenes · open after seconds | `60` | opcional sobrescribir | `config.yaml:380` |
| `order_reconcile.batch_limit` | Conciliación de órdenes · batch limit | `50` | opcional sobrescribir | `config.yaml:381` |
| `order_reconcile.match_window_seconds` | Conciliación de órdenes · match window seconds | `900` | opcional sobrescribir | `config.yaml:382` |
| `thread_search.enabled` | Índice de hilos · activación | `true` | opcional sobrescribir | `config.yaml:389` |
| `thread_search.interval_seconds` | Índice de hilos · intervalo en segundos | `120` | opcional sobrescribir | `config.yaml:390` |
| `thread_search.batch_threads` | Índice de hilos · batch threads | `10` | opcional sobrescribir | `config.yaml:391` |
| `thread_search.pause_seconds` | Índice de hilos · pause seconds | `0.5` | opcional sobrescribir | `config.yaml:392` |
| `workflow.enabled` | Límites de workflows · activación | `true` | opcional sobrescribir | `config.yaml:396` |
| `workflow.memory_limit_mb` | Límites de workflows · memory limit mb | `128` | opcional sobrescribir | `config.yaml:397` |
| `workflow.cpu_budget_s` | Límites de workflows · cpu budget s | `30` | opcional sobrescribir | `config.yaml:398` |
| `workflow.schema_max_bytes` | Límites de workflows · schema max bytes | `4096` | opcional sobrescribir | `config.yaml:399` |
| `workflow.schema_max_depth` | Límites de workflows · schema max depth | `5` | opcional sobrescribir | `config.yaml:400` |
| `workflow.schema_max_properties` | Límites de workflows · schema max properties | `32` | opcional sobrescribir | `config.yaml:401` |
| `workflow.max_dispatches_per_run` | Límites de workflows · max dispatches per run | `64` | opcional sobrescribir | `config.yaml:402` |
| `workflow.max_concurrent_children` | Límites de workflows · max concurrent children | `8` | opcional sobrescribir | `config.yaml:403` |
| `workflow.child_timeout` | Límites de workflows · child timeout | `1800` | opcional sobrescribir | `config.yaml:404` |
| `workflow.run_timeout` | Límites de workflows · run timeout | `16200` | opcional sobrescribir | `config.yaml:405` |
| `workflow.max_runs_per_thread` | Límites de workflows · max runs per thread | `2` | opcional sobrescribir | `config.yaml:406` |
| `workflow.max_result_bytes` | Límites de workflows · max result bytes | `1048576` | opcional sobrescribir | `config.yaml:407` |
| `workflow.max_summary_bytes` | Límites de workflows · max summary bytes | `98304` | opcional sobrescribir | `config.yaml:408` |
| `workflow.max_prompt_chars` | Límites de workflows · max prompt chars | `400000` | opcional sobrescribir | `config.yaml:409` |
| `workflow.max_script_bytes` | Límites de workflows · max script bytes | `204800` | opcional sobrescribir | `config.yaml:410` |
| `market_watch.min_interval_seconds` | Alertas de mercado · min interval seconds | `25` | opcional sobrescribir | `config.yaml:419` |
| `market_watch.max_symbols` | Alertas de mercado · max symbols | `10` | opcional sobrescribir | `config.yaml:420` |
| `market_watch.max_targets` | Alertas de mercado · max targets | `10` | opcional sobrescribir | `config.yaml:421` |
| `market_watch.target_warning_minutes` | Alertas de mercado · target warning minutes | `60` | opcional sobrescribir | `config.yaml:422` |
| `claude_code.stored_custody` | Sesión Claude Code · stored custody | `false` | opcional sobrescribir | `config.yaml:434` |
| `claude_code.sandbox_placement` | Sesión Claude Code · sandbox placement | `false` | opcional sobrescribir | `config.yaml:435` |
| `claude_code.hosted_turns_per_user` | Sesión Claude Code · hosted turns per user | `3` | opcional sobrescribir | `config.yaml:436` |
| `claude_code.cli_memory_mb` | Sesión Claude Code · cli memory mb | `800` | opcional sobrescribir | `config.yaml:443` |
| `claude_code.claude_oauth_ends_on` | Sesión Claude Code · claude oauth ends on | — | opcional sobrescribir | `config.yaml:447` |
| `cli_approvals.hold_seconds` | Consentimiento CLI · espera en segundos | `50` | opcional sobrescribir | `config.yaml:458` |
| `cli_approvals.pending_minutes` | Consentimiento CLI · vigencia pendiente en minutos | `30` | opcional sobrescribir | `config.yaml:459` |
| `cli_approvals.approved_minutes` | Consentimiento CLI · vigencia aprobada en minutos | `5` | opcional sobrescribir | `config.yaml:460` |
| `cli_approvals.max_pending` | Consentimiento CLI · máximo pendiente | `5` | opcional sobrescribir | `config.yaml:461` |
| `market_insight.enabled` | Informes de mercado · activación | `true` | opcional sobrescribir | `config.yaml:468` |
| `market_insight.timezone` | Informes de mercado · timezone | `America/New_York` | opcional sobrescribir | `config.yaml:469` |
| `market_insight.generation_timeout` | Informes de mercado · generation timeout | `600` | opcional sobrescribir | `config.yaml:470` |
| `market_insight.max_symbols_context` | Informes de mercado · max symbols context | `20` | opcional sobrescribir | `config.yaml:471` |
| `market_insight.dedup_window_minutes` | Informes de mercado · dedup window minutes | `5` | opcional sobrescribir | `config.yaml:472` |
| `market_insight.schedule.pre_market` | Informes de mercado · pre market | `09:00` | opcional sobrescribir | `config.yaml:474` |
| `market_insight.schedule.post_market` | Informes de mercado · post market | `20:30` | opcional sobrescribir | `config.yaml:475` |
| `market_insight.schedule.market_update_start` | Informes de mercado · market update start | `10:00` | opcional sobrescribir | `config.yaml:476` |
| `market_insight.schedule.market_update_end` | Informes de mercado · market update end | `20:00` | opcional sobrescribir | `config.yaml:477` |
| `market_insight.schedule.market_update_interval` | Informes de mercado · market update interval | `60` | opcional sobrescribir | `config.yaml:478` |

#### `agent_config.yaml`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `llm.name` | Modelo por tarea · nombre | `claude-opus-5-5` | opcional sobrescribir | `agent_config.yaml:10` |
| `llm.background` | Modelo por tarea · tareas de fondo | `claude-sonnet-5-5` | opcional sobrescribir | `agent_config.yaml:11` |
| `llm.compaction` | Modelo por tarea · resumen del contexto | — | opcional sobrescribir | `agent_config.yaml:12` |
| `llm.fetch` | Modelo por tarea · extracción | — | opcional sobrescribir | `agent_config.yaml:13` |
| `llm.fallback` | Modelo por tarea · orden de alternativas | `["deepseek-flash","glm-5.3"]` | opcional sobrescribir | `agent_config.yaml:14` |
| `sandbox.daytona.base_url` | Máquina y cuotas · base url | `https://app.daytona.io/api` | opcional sobrescribir | `agent_config.yaml:40` |
| `sandbox.daytona.auto_stop_interval` | Máquina y cuotas · parada automática | `1800` | opcional sobrescribir | `agent_config.yaml:41` |
| `sandbox.daytona.auto_archive_interval` | Máquina y cuotas · archivado automático | `604800` | opcional sobrescribir | `agent_config.yaml:42` |
| `sandbox.daytona.auto_delete_interval` | Máquina y cuotas · borrado automático | `7776000` | opcional sobrescribir | `agent_config.yaml:43` |
| `sandbox.daytona.host_unavailable_rebuild_after_minutes` | Máquina y cuotas · host unavailable rebuild after minutes | `60` | opcional sobrescribir | `agent_config.yaml:44` |
| `sandbox.daytona.create_timeout_seconds` | Máquina y cuotas · create timeout seconds | `180` | opcional sobrescribir | `agent_config.yaml:45` |
| `sandbox.daytona.python_version` | Máquina y cuotas · python version | `3.12` | opcional sobrescribir | `agent_config.yaml:46` |
| `sandbox.daytona.snapshot_enabled` | Máquina y cuotas · snapshot enabled | `true` | opcional sobrescribir | `agent_config.yaml:49` |
| `sandbox.daytona.snapshot_name` | Máquina y cuotas · snapshot name | `langalpha` | opcional sobrescribir | `agent_config.yaml:50` |
| `sandbox.daytona.snapshot_auto_create` | Máquina y cuotas · snapshot auto create | `true` | opcional sobrescribir | `agent_config.yaml:51` |
| `sandbox.e2b.auto_stop_interval` | Máquina y cuotas · parada automática | `1500` | opcional sobrescribir | `agent_config.yaml:56` |
| `sandbox.e2b.max_timeout` | Máquina y cuotas · max timeout | `3600` | opcional sobrescribir | `agent_config.yaml:57` |
| `sandbox.e2b.template_name` | Máquina y cuotas · template name | `langalpha` | opcional sobrescribir | `agent_config.yaml:58` |
| `sandbox.e2b.template_auto_create` | Máquina y cuotas · template auto create | `true` | opcional sobrescribir | `agent_config.yaml:59` |
| `sandbox.e2b.public_traffic` | Máquina y cuotas · public traffic | `true` | opcional sobrescribir | `agent_config.yaml:63` |
| `sandbox.ssh.auto_stop_interval` | Máquina y cuotas · parada automática | `7200` | opcional sobrescribir | `agent_config.yaml:80` |
| `sandbox.ssh.allow_private_addresses` | Máquina y cuotas · admitir direcciones privadas | `false` | opcional sobrescribir | `agent_config.yaml:81` |
| `sandbox.ssh.trusted_host` | Máquina y cuotas · trusted host | `false` | opcional sobrescribir | `agent_config.yaml:88` |
| `sandbox.ssh.dials_per_hour` | Máquina y cuotas · dials per hour | `60` | opcional sobrescribir | `agent_config.yaml:91` |
| `sandbox.ssh.login_from` | Máquina y cuotas · login from | `[]` | opcional sobrescribir | `agent_config.yaml:100` |
| `sandbox.ssh.connect_timeout` | Máquina y cuotas · connect timeout | `10` | opcional sobrescribir | `agent_config.yaml:101` |
| `sandbox.ssh.keepalive_interval` | Máquina y cuotas · intervalo de mantenimiento | `15` | opcional sobrescribir | `agent_config.yaml:102` |
| `sandbox.ssh.keepalive_count_max` | Máquina y cuotas · máximo de keepalives | `3` | opcional sobrescribir | `agent_config.yaml:103` |
| `sandbox.ssh.bootstrap_timeout` | Máquina y cuotas · bootstrap timeout | `1800` | opcional sobrescribir | `agent_config.yaml:104` |
| `sandbox.ssh.max_computers_per_user` | Máquina y cuotas · máquinas por usuario | `20` | opcional sobrescribir | `agent_config.yaml:105` |
| `sandbox.docker.image` | Máquina y cuotas · imagen | `langalpha-sandbox:latest` | opcional sobrescribir | `agent_config.yaml:133` |
| `sandbox.docker.memory_limit` | Máquina y cuotas · memoria | `4g` | opcional sobrescribir | `agent_config.yaml:134` |
| `sandbox.docker.cpu_count` | Máquina y cuotas · CPU | `2` | opcional sobrescribir | `agent_config.yaml:135` |
| `sandbox.docker.network_mode` | Máquina y cuotas · red | `bridge` | opcional sobrescribir | `agent_config.yaml:136` |
| `sandbox.docker.dev_mode` | Máquina y cuotas · dev mode | `false` | opcional sobrescribir | `agent_config.yaml:142` |
| `mcp.servers.0.name` | Herramientas remotas · nombre | `price_data` | opcional sobrescribir | `agent_config.yaml:180` |
| `mcp.servers.0.enabled` | Herramientas remotas · activación | `true` | opcional sobrescribir | `agent_config.yaml:181` |
| `mcp.tool_discovery_enabled` | Herramientas remotas · tool discovery enabled | `true` | opcional sobrescribir | `agent_config.yaml:206` |
| `mcp.lazy_load` | Herramientas remotas · lazy load | `true` | opcional sobrescribir | `agent_config.yaml:207` |
| `mcp.cache_duration` | Herramientas remotas · cache duration | `300` | opcional sobrescribir | `agent_config.yaml:208` |
| `filesystem.working_directory` | Rutas de trabajo · directorio de trabajo | `/home/workspace` | opcional sobrescribir | `agent_config.yaml:220` |
| `filesystem.enable_path_validation` | Rutas de trabajo · enable path validation | `true` | opcional sobrescribir | `agent_config.yaml:227` |
| `storage.provider` | Proveedor de objetos · proveedor | `s3` | opcional sobrescribir | `agent_config.yaml:233` |
| `logging.level` | Log del agente · level | `INFO` | opcional sobrescribir | `agent_config.yaml:237` |
| `logging.file` | Log del agente · file | `logs/agent.log` | opcional sobrescribir | `agent_config.yaml:238` |
| `agent.background_auto_wait` | Espera en segundo plano · background auto wait | `false` | opcional sobrescribir | `agent_config.yaml:241` |
| `subagents.enabled` | Agentes disponibles · activación | `["general-purpose","research","data-prep","equity-analyst","report-builder"]` | opcional sobrescribir | `agent_config.yaml:246` |
| `compaction.enabled` | Presupuesto de contexto · activación | `true` | opcional sobrescribir | `agent_config.yaml:271` |
| `compaction.token_threshold` | Presupuesto de contexto · umbral de tokens | `120000` | opcional sobrescribir | `agent_config.yaml:272` |
| `compaction.keep_tokens` | Presupuesto de contexto · tokens que se conservan | `20000` | opcional sobrescribir | `agent_config.yaml:273` |
| `compaction.claude_keep_tokens` | Presupuesto de contexto · claude keep tokens | `32000` | opcional sobrescribir | `agent_config.yaml:274` |
| `compaction.self_summary` | Presupuesto de contexto · self summary | `true` | opcional sobrescribir | `agent_config.yaml:279` |
| `compaction.truncate_args_idle_minutes` | Presupuesto de contexto · truncate args idle minutes | — | opcional sobrescribir | `agent_config.yaml:285` |
| `compaction.truncate_args_keep_messages` | Presupuesto de contexto · truncate args keep messages | `10` | opcional sobrescribir | `agent_config.yaml:286` |
| `compaction.truncate_args_max_length` | Presupuesto de contexto · truncate args max length | `2000` | opcional sobrescribir | `agent_config.yaml:287` |
| `compaction.rebuild_floor_tokens` | Presupuesto de contexto · rebuild floor tokens | `150000` | opcional sobrescribir | `agent_config.yaml:292` |
| `compaction.cold_compact_tokens` | Presupuesto de contexto · cold compact tokens | `300000` | opcional sobrescribir | `agent_config.yaml:297` |
| `compaction.idle_compact.lead_seconds` | Presupuesto de contexto · lead seconds | `900` | opcional sobrescribir | `agent_config.yaml:311` |
| `compaction.idle_compact.start_computer` | Presupuesto de contexto · start computer | `true` | opcional sobrescribir | `agent_config.yaml:312` |
| `search_api` | Buscador preferido | `tavily` | opcional sobrescribir | `agent_config.yaml:320` |
| `crawler.backend` | Extracción y cola · backend | `router` | opcional sobrescribir | `agent_config.yaml:326` |
| `crawler.http_concurrency` | Extracción y cola · http concurrency | `20` | opcional sobrescribir | `agent_config.yaml:329` |
| `crawler.browser_concurrency` | Extracción y cola · browser concurrency | `6` | opcional sobrescribir | `agent_config.yaml:330` |
| `crawler.page_timeout` | Extracción y cola · page timeout | `60000` | opcional sobrescribir | `agent_config.yaml:331` |
| `crawler.circuit_breaker.failure_threshold` | Extracción y cola · failure threshold | `5` | opcional sobrescribir | `agent_config.yaml:337` |
| `crawler.circuit_breaker.recovery_timeout` | Extracción y cola · recovery timeout | `60` | opcional sobrescribir | `agent_config.yaml:338` |
| `crawler.circuit_breaker.success_threshold` | Extracción y cola · success threshold | `2` | opcional sobrescribir | `agent_config.yaml:339` |
| `crawler.queue.max_size` | Extracción y cola · max size | `100` | opcional sobrescribir | `agent_config.yaml:344` |
| `web_fetch.sitemap_enabled` | Descubrimiento de páginas · sitemap enabled | `true` | opcional sobrescribir | `agent_config.yaml:349` |
| `web_fetch.sitemap_max_urls` | Descubrimiento de páginas · sitemap max urls | `100` | opcional sobrescribir | `agent_config.yaml:350` |
| `web_fetch.sitemap_max_examples` | Descubrimiento de páginas · sitemap max examples | `3` | opcional sobrescribir | `agent_config.yaml:351` |
| `web_fetch.sitemap_timeout` | Descubrimiento de páginas · sitemap timeout | `10` | opcional sobrescribir | `agent_config.yaml:352` |

#### `src/utils/storage/s3_client.py`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `STORAGE_ACCESS_KEY_ID` | Objetos · access key id | `AWS_ACCESS_KEY_ID` | condicional | `src/utils/storage/s3_client.py:82` |
| `STORAGE_SECRET_ACCESS_KEY` | Objetos · secret access key | `AWS_SECRET_ACCESS_KEY` | condicional | `src/utils/storage/s3_client.py:83` |
| `STORAGE_BUCKET_NAME` | Objetos · bucket name | `S3_BUCKET_NAME` | condicional | `src/utils/storage/s3_client.py:84` |
| `STORAGE_REGION` | Objetos · region | `S3_REGION` | opcional | `src/utils/storage/s3_client.py:85` |
| `S3_ENDPOINT_URL` | Endpoint compatible heredado | — | condicional | `src/utils/storage/s3_client.py:86` |
| `STORAGE_PUBLIC_URL_BASE` | Objetos · public url base | `S3_PUBLIC_URL_BASE` | opcional | `src/utils/storage/s3_client.py:87` |
| `STORAGE_MAX_UPLOAD_SIZE` | Objetos · max upload size | `10485760` | opcional | `src/utils/storage/s3_client.py:92` |
| `STORAGE_DEFAULT_IMAGE_PREFIX` | Objetos · default image prefix | `images/` | opcional | `src/utils/storage/s3_client.py:94` |
| `STORAGE_DEFAULT_CHART_PREFIX` | Objetos · default chart prefix | `charts/` | opcional | `src/utils/storage/s3_client.py:95` |
| `STORAGE_CONNECT_TIMEOUT_S` | Objetos · connect timeout s | `5` | opcional | `src/utils/storage/s3_client.py:97` |
| `STORAGE_READ_TIMEOUT_S` | Objetos · read timeout s | `30` | opcional | `src/utils/storage/s3_client.py:98` |
| `STORAGE_RANGE_READ_TIMEOUT_S` | Objetos · range read timeout s | `5` | opcional | `src/utils/storage/s3_client.py:99` |
| `STORAGE_MAX_POOL_CONNECTIONS` | Objetos · max pool connections | `32` | opcional | `src/utils/storage/s3_client.py:105` |

#### `src/tools/web/providers/bocha.py`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `BOCHA_API_KEY` | Búsqueda Bocha | — | condicional | `src/tools/web/providers/bocha.py:143` |

#### `src/server/telemetry/sentry.py`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `SENTRY_DSN` | Activar reporte de errores | `desactivado` | condicional | `src/server/telemetry/sentry.py:40` |

#### `src/observability/otel.py`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | Activar exportación OTLP | `desactivado` | condicional | `src/observability/otel.py:70` |

#### `src/utils/storage/__init__.py`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `STORAGE_PROVIDER` | Selección de almacén en ausencia de YAML | `none` | condicional | `src/utils/storage/__init__.py:52` |

#### `src/llms/manifest/providers.json`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `XAI_API_KEY` | Acceso a xai | — | condicional | `src/llms/manifest/providers.json:898` |
| `DASHSCOPE_API_KEY` | Acceso a dashscope | — | condicional | `src/llms/manifest/providers.json:916` |
| `DASHSCOPE_API_KEY_INT` | Acceso a dashscope-intl | — | condicional | `src/llms/manifest/providers.json:933` |
| `MOONSHOT_API_KEY` | Acceso a moonshot | — | condicional | `src/llms/manifest/providers.json:948` |
| `MOONSHOT_CODING_API_KEY` | Acceso a moonshot-coding | — | condicional | `src/llms/manifest/providers.json:956` |
| `MOONSHOT_CN_CODING_API_KEY` | Acceso a moonshot-cn-coding | — | condicional | `src/llms/manifest/providers.json:969` |
| `ZAI_CN_API_KEY` | Acceso a z-ai-cn | — | condicional | `src/llms/manifest/providers.json:995` |
| `ZAI_CODING_API_KEY` | Acceso a z-ai-coding | — | condicional | `src/llms/manifest/providers.json:1001` |
| `ZAI_CN_CODING_API_KEY` | Acceso a z-ai-cn-coding | — | condicional | `src/llms/manifest/providers.json:1009` |
| `MINIMAX_CODING_API_KEY` | Acceso a minimax-coding | — | condicional | `src/llms/manifest/providers.json:1030` |
| `MINIMAX_CN_CODING_API_KEY` | Acceso a minimax-cn-coding | — | condicional | `src/llms/manifest/providers.json:1037` |
| `OPENCODE_API_KEY` | Acceso a opencode-go | — | condicional | `src/llms/manifest/providers.json:1060` |
| `OPENROUTER_API_KEY` | Acceso a openrouter | — | condicional | `src/llms/manifest/providers.json:1088` |
| `GROQ_API_KEY` | Acceso a groq | — | condicional | `src/llms/manifest/providers.json:1109` |
| `CEREBRAS_API_KEY` | Acceso a cerebras | — | condicional | `src/llms/manifest/providers.json:1118` |

#### `config.yaml · ejemplos`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `cli.palette` | Paleta del terminal | — | opcional · comentada | `config.yaml:12` |
| `policy.models.allowed` | Lista permitida de modelos | — | opcional · comentada | `config.yaml:121` |
| `policy.own_model_access.api_keys` | Permitir BYOK | — | opcional · comentada | `config.yaml:123` |
| `policy.own_model_access.subscriptions` | Suscripciones propias | — | opcional · comentada | `config.yaml:124` |
| `policy.public_links` | Compartir enlaces | — | opcional · comentada | `config.yaml:125` |
| `policy.trading` | Operativa | — | opcional · comentada | `config.yaml:126` |
| `policy.own_machines` | Máquinas propias | — | opcional · comentada | `config.yaml:127` |
| `policy.user_connectors` | Conectores personales | — | opcional · comentada | `config.yaml:128` |
| `pack_roots` | Directorios de packs externos | — | opcional · comentada | `config.yaml:175` |
| `product.name` | Marca | — | opcional · comentada | `config.yaml:184` |
| `product.identity` | Identidad del agente | — | opcional · comentada | `config.yaml:185` |
| `product.links.docs` | Enlace a documentación | — | opcional · comentada | `config.yaml:189` |
| `product.links.download` | Página de descarga | — | opcional · comentada | `config.yaml:190` |
| `product.opening` | Página de entrada | — | opcional · comentada | `config.yaml:191` |

#### `agent_config.yaml · ejemplos`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `sandbox.provider` | Selección automática o explícita | `autodetección` | opcional · comentada | `agent_config.yaml:29` |
| `sandbox.offered_providers` | Proveedores ofrecidos | `[]` | opcional · comentada | `agent_config.yaml:33` |
| `sandbox.progress_exec_budget` | Lecturas de progreso por segundo | `20` | opcional · comentada | `agent_config.yaml:34` |
| `sandbox.progress_followers_max` | Máquinas seguidas por worker | `64` | opcional · comentada | `agent_config.yaml:35` |
| `sandbox.platform_secrets` | Definiciones de secretos y hosts | `[]` | opcional · comentada | `agent_config.yaml:122` |
| `sandbox.docker.publish_address` | IP de publicación Docker | `127.0.0.1` | opcional · comentada | `agent_config.yaml:141` |
| `sandbox.docker.host_work_dir` | Carpeta de desarrollo Docker | — | condicional en dev_mode · comentada | `agent_config.yaml:143` |
| `sandbox.docker.volumes` | Montajes adicionales | — | opcional · comentada | `agent_config.yaml:144` |
| `subagents.definitions` | Subagentes personalizados, herramientas, skills y secciones | — | opcional · comentada | `agent_config.yaml:254` |

#### `src/data_client/registry.py`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `DATA_ROUTING_RULESET` | Reglas de mercados generadas por despliegue | `data_routing.yaml en directorio de trabajo` | opcional | `src/data_client/registry.py:287` |

#### `src/config/settings.py`

| Nombre | Función | Valor base o fallback | Necesidad [deducido] | Fuente [código] |
| --- | --- | --- | --- | --- |
| `REDIS_STREAM_MAX_CONNECTIONS` | Pool de lectores de streams | `redis.stream_max_connections` | opcional | `src/config/settings.py:281` |
| `REDIS_PUBSUB_MAX_CONNECTIONS` | Pool de suscripciones | `redis.pubsub_max_connections` | opcional | `src/config/settings.py:290` |
| `REDIS_POOL_TIMEOUT` | Espera de conexión en segundos | `redis.pool_timeout` | opcional | `src/config/settings.py:303` |
| `RECOVERY_SCAN_INTERVAL` | Intervalo de escaneo de recuperación | `30` | opcional | `src/config/settings.py:363` |

## B. Construcción, despliegue y verificación

### B7. De la fuente al artefacto

[código] Las secuencias siguientes describen lo que ejecutan los scripts. No se ejecutó ninguna compilación.

| Componente | Pasos en orden y salida | Evidencia |
|---|---|---|
| Backend | Node 24, gestor fijado por `packageManager`, instalación con lock y builds `build:chart-render` y `build:widget-render`. Otra etapa instala CLI con lock y ejecuta `pnpm build`. Python 3.13 slim Trixie instala paquetes del sistema, copia uv y uvx y ejecuta `uv sync --frozen --no-dev --no-install-project --no-cache`. Los argumentos `INSTALL_OBSERVABILITY` e `INSTALL_CLAUDE_CODE` añaden extras. | `deploy/Dockerfile.backend:5-42,47-81` |
| Imagen API | Precarga tiktoken, instala Chromium con Patchright y el proyecto editable sin dependencias, copia los dos renderizadores y `cli/dist/la.mjs`. Valida OpenSSL ≥3.5. Usuario 10001, `tini -s --`, `uv run python server.py --host 0.0.0.0 --port 8000`. El binario uv procede de una imagen etiquetada `latest`. | `deploy/Dockerfile.backend:63,98-108,128-155,165-184`, `deploy/check_openssl:10` |
| Web | Node 24 Alpine y pnpm 12.6.0 con lock congelado. Se inyectan `VITE_*` en build, incluidos packs, URL de API y CDN. `tsc -b && vite build && node scripts/check-critical-path.mjs` produce `dist`. El target `serve` lo copia a `/srv`, Caddy 2.10 sirve en 8080, reenvía al backend y resuelve SPA. La etapa final Alpine deja `/dist` para extracción. | `web/package.json:6-9`, `web/vite.config.js:32-50,69`, `deploy/Dockerfile.web:1-74`, `deploy/web/Caddyfile:130,176` |
| Sandbox | Ubuntu 24.04 por digest, Node 24.22.0, Playwright 1.64.0 y uv 0.12.24. Paquetes de sistema, `uv pip install --system --compile-bytecode`, `scrapling install`, precálculo de fuentes y `python3 -IS /opt/langalpha/toolset_runtime converge --strict`. Resultado con usuario `workspace`, carpeta `/home/workspace` y `sleep infinity`. | `Dockerfile.sandbox:15-29,47-63,133,160-214` |
| Escritorio | pnpm 12.6.0. `write-build-config.mjs` y `make-icons.mjs` preceden a `build.mjs`. `pnpm build` añade `--dir`, `pnpm dist` genera instaladores. electron-builder recibe configuración resuelta, `--publish never` y el feed cuando procede. Salida `dist/<edición>`, DMG y ZIP arm64/x64, NSIS x64/arm64, AppImage y deb. | `desktop/package.json:12,20-21`, `desktop/scripts/build.mjs:30-33,60,102`, `desktop/electron-builder.yml:45,57,91-95,143-156` |
| Escritorio OSS | El stack local reúne Python, aplicación, SPA, render, Postgres y Valkey. CI fija edición OSS y compila en dos runners Mac, Windows y Ubuntu. La firma Mac y las credenciales Apple habilitan notarización de app y DMG y grapado del ticket. El updater distingue descarga automática y aviso, y decide instalación al salir. | `desktop/src/stack/plan.js:15-22`, `desktop/scripts/bundle-backend.mjs:553-570`, `desktop/scripts/build.mjs:48-51,420-443`, `desktop/src/updater.js:195,326-347`, `.github/workflows/desktop-build.yml:105-114,208,226-242` |
| CLI | `pnpm install --frozen-lockfile`, `pnpm run typecheck`, `pnpm test`, `pnpm run build`. esbuild empaqueta `src/main.ts` como módulo ESM para Node 22 en `dist/la.mjs`. El servidor de la distribución npm se inyecta por variable HTTPS. `npm pack` y SHA-256 producen `langalpha-<versión>.tgz` y `SHA256SUMS`. | `cli/package.json:24,35`, `cli/build.mjs:11-22`, `.github/workflows/cli-release.yml:52-74,89-96` |
| Helper macOS | Rustup instala targets ARM e Intel. `cargo build --release --locked --target` para ambos, `lipo -create` los une en `target/universal-apple-darwin/release/langalpha-helper`. Firma opcional, macOS mínimo 12. | `helper/scripts/build-macos.sh:9-33` |
| Helper Linux y WSL | Target `$(uname -m)-unknown-linux-musl`. Compilación release bloqueada, prepara SFTP, exporta con `scripts/linux_release.py --export`, incorpora `--helper`, corre `linux-smoke.sh` y sube `dist/linux/`. El emparejamiento local y la selección de paquetes pertenecen a la instalación. Comprueba SHA-256 de wheels. | `.github/workflows/helper.yml:108-139`, `helper/linux.md:3-14,26-36,84-88` |

[código] **Dos entornos Python.** `sandbox_packages` conserva las 41 entradas de instalación de la imagen. YFinance y edgartools se fijan para acompasarse con el servidor (`Dockerfile.sandbox:154-157`). Scrapling difiere entre servidor `0.4.7` y sandbox `0.4.15`, mientras MCP es `2.0.0` en ambos (`pyproject.toml:57,78` y `Dockerfile.sandbox:161,170`). [deducido] Una actualización exige validar los dos caminos de extracción por separado.

[código] Los comentarios de `src/harness/core/sandbox/_defaults.py:13-17,64-66,78-87,112-116` precisan las razones de la imagen. Se iguala Playwright de Node y Python para compartir Chromium. Se conserva Scrapling anterior a 0.5 por la capa Playwright y html-to-markdown desde 3.5 por `exclude_selectors`. El instalador de sandbox pide una versión exacta de MCP porque el signo menor que de un rango se puede interpretar como redirección de shell. Esto explica la fijación, sin establecer que 2.0.0 sea la única versión compatible. El bootstrap intenta `MCPServer` y conserva `FastMCP` para máquinas antiguas. La prueba de ida y vuelta documenta el objetivo 2.0.0 (`mcp_servers/_bootstrap.py:19-23` y `tests/unit/server/app/test_egress_relay_roundtrip.py:9-18`).

| Uso [deducido] | Requisitos Python en la imagen | Fuente [código] |
| --- | --- | --- |
| MCP y servicios HTTP | `mcp==2.0.0`, `fastapi` | `Dockerfile.sandbox:161` |
| datos y clientes HTTP | `pandas`, `requests`, `aiohttp`, `httpx[http2]` | `Dockerfile.sandbox:162` |
| análisis numérico | `numpy`, `scipy`, `scikit-learn`, `statsmodels` | `Dockerfile.sandbox:163` |
| mercados y SEC | `yfinance==1.8.0`, `exchange-calendars==4.13.2`, `edgartools==5.62.1` | `Dockerfile.sandbox:164` |
| gráficos | `matplotlib`, `seaborn`, `plotly` | `Dockerfile.sandbox:165` |
| imágenes | `pillow`, `opencv-python-headless`, `scikit-image` | `Dockerfile.sandbox:166` |
| documentos y hojas de cálculo | `openpyxl`, `xlrd`, `python-docx`, `pypdf` | `Dockerfile.sandbox:167` |
| HTML, XML y YAML | `beautifulsoup4`, `lxml`, `pyyaml` | `Dockerfile.sandbox:168` |
| informes y transformación documental | `defusedxml`, `pdfplumber`, `reportlab`, `python-pptx`, `ironcalc`, `firecrawl-anydoc`, `markitdown[docx,pptx,xlsx]` | `Dockerfile.sandbox:169` |
| extracción web | `scrapling[all]==0.4.15`, `html-to-markdown>=3.5,<4`, `trafilatura`, `youtube-transcript-api` | `Dockerfile.sandbox:170` |
| automatización del navegador | `playwright==1.64.0` | `Dockerfile.sandbox:171` |
| criptografía, progreso y tablas | `cryptography`, `tqdm`, `tabulate` | `Dockerfile.sandbox:172` |

[código] El catálogo de unidades usa esquema 1 y revisión 3 (`src/harness/core/sandbox/toolset_runtime/units.json:2-4`). Los identificadores de unidad se conservan literalmente.

| Unidad | Clase | Versión | Fuente [código] |
| --- | --- | --- | --- |
| chrome-policy | file | 10c960d2dbf3 | `src/harness/core/sandbox/toolset_runtime/units.json:6` |
| chrome-for-testing | link | 1 | `src/harness/core/sandbox/toolset_runtime/units.json:63` |
| agent-browser | binary | 0.41.1 | `src/harness/core/sandbox/toolset_runtime/units.json:73` |
| pyav | wheel | 19.0.2 | `src/harness/core/sandbox/toolset_runtime/units.json:101` |

### B8. CI/CD del upstream y del fork

[código] Los trece workflows de `409b90816` más `sync-upstream` en `343894a9a`. Los números detrás de los jobs son líneas de su propio fichero. En el JSON se conservan rutas, tipos de evento, inputs, condiciones, permisos, dependencias, matrices, versiones de actions y destinos de artefactos. «—» significa que no hay referencia explícita en ese campo. La acción puede recibir el token integrado de GitHub. `inherit` pasa secretos al workflow reutilizable. Se enumeran nombres, nunca valores.

| Workflow [código] | Eventos | Jobs y líneas | Secretos y variables | Artefactos Actions | Salida |
| --- | --- | --- | --- | --- | --- |
| `.github/workflows/claude-code-review.yml:23` | pull_request · opened, synchronize, ready_for_review, reopened + pull_request_target · opened, synchronize, ready_for_review, reopened | claude-review 40, claude-review-fork 173, post-fork-review 225 | CLAUDE_CODE_OAUTH_TOKEN, GITHUB_TOKEN | — | Revisión automática o informe de fork y comentario desde job separado |
| `.github/workflows/claude.yml:3` | issue_comment · created + pull_request_review_comment · created + issues · opened, assigned + pull_request_review · submitted | claude 21 | CLAUDE_CODE_OAUTH_TOKEN, GITHUB_TOKEN | — | Asistencia Claude por mención en GitHub |
| `.github/workflows/cli-release.yml:14` | push · cli-v* | check 22, publish 99 | vars.LANGALPHA_CLI_DEFAULT_SERVER | package | npm público por OIDC, tarball verificado |
| `.github/workflows/desktop-build.yml:26` | workflow_call | resolve 58, build 93 | APPLE_API_ISSUER, APPLE_API_KEY_ID, APPLE_API_KEY_P8, APPLE_APP_SPECIFIC_PASSWORD, APPLE_ID, APPLE_TEAM_ID, MAC_CSC_KEY_PASSWORD, MAC_CSC_LINK, WIN_CSC_KEY_PASSWORD, WIN_CSC_LINK, vars.DESKTOP_UPDATE_FEED | langalpha-desktop-${{ env.DESKTOP_EDITION }}-${{ matrix.os }} | Instaladores por SO y arquitectura para los llamadores |
| `.github/workflows/desktop-nightly.yml:20` | cron 17 7 * * * + workflow_dispatch | pick 39, build 144, publish 156 | GITHUB_TOKEN, MAC_CSC_LINK, R2_ACCESS_KEY_ID, R2_BUCKET, R2_ENDPOINT, R2_SECRET_ACCESS_KEY, WIN_CSC_LINK, vars.DESKTOP_UPDATE_FEED, vars.HOSTED_DOWNLOAD_PAGE, inherit | — | Reemplaza prerelease desktop-oss-nightly y actualiza feed R2 |
| `.github/workflows/desktop-release.yml:20` | workflow_dispatch | check 46, build 70, release 80 | GITHUB_TOKEN, MAC_CSC_LINK, R2_ACCESS_KEY_ID, R2_BUCKET, R2_ENDPOINT, R2_SECRET_ACCESS_KEY, WIN_CSC_LINK, vars.DESKTOP_UPDATE_FEED, vars.HOSTED_DOWNLOAD_PAGE, inherit | — | Solo OSS si publish=true, GitHub Release y feed R2 |
| `.github/workflows/fork-integration.yml:23` | pull_request_target · opened, synchronize, reopened / rutas filtradas | sandbox-daytona-fork 83 | DAYTONA_API_KEY, DAYTONA_BASE_URL | sandbox-daytona-fork-results | Daytona tras control del entorno de fork |
| `.github/workflows/helper.yml:9` | push · rutas filtradas + pull_request · rutas filtradas + workflow_dispatch | test 24, mac-binary 56, attest 87, linux-release 108 | — | langalpha-helper-macos-universal, linux-helper-${{ matrix.runner }} | Artefactos Actions y procedencia del binario macOS |
| `.github/workflows/release.yml:3` | workflow_dispatch | release 20 | GITHUB_TOKEN | — | Borrador de release en GitHub sobre main, salvo dry_run |
| `.github/workflows/sandbox-image.yml:3` | push · main / rutas filtradas + workflow_dispatch | build 21 | GITHUB_TOKEN | — | GHCR ghcr.io/ginlix-ai/langalpha/sandbox |
| `.github/workflows/sandbox-integration.yml:14` | pull_request · main / rutas filtradas + push · main / rutas filtradas + cron 23 7 * * * + workflow_dispatch | changes 101, sandbox-daytona 137, sandbox-docker 214, metrics-comment 294, hotpath-comment 349, sandbox-manual 379 | DAYTONA_API_KEY, DAYTONA_BASE_URL, FMP_API_KEY, GITHUB_TOKEN | sandbox-daytona-results, sandbox-docker-results, sandbox-manual-results | Integración, métricas y comentarios en PR |
| `.github/workflows/sync-upstream.yml:2` | cron 17 * * * * + workflow_dispatch | sync 9 | — | — | Merge y regeneración del mapa, push a origin/custom |
| `.github/workflows/test.yml:3` | push · main + pull_request · main | changes 28, backend-unit 88, backend-unit-no-packs 126, claude-code-scripts-macos 155, market-protocol 174, chartkit 209, edgar-engine 236, backend-integration 268, cli 328, frontend-unit 358, preview-bridge 422, desktop-unit 451, frontend-e2e 473 | — | backend-unit-results, backend-unit-no-packs-results, backend-integration-results, playwright-report, playwright-report-no-packs | Pruebas, informes y trazas en Actions |
| `.github/workflows/yahoo-live.yml:9` | push · main / rutas filtradas + pull_request · main / rutas filtradas + workflow_dispatch | yahoo-live 46 | — | — | Comprobación real de Yahoo |

[código] **Del commit a la distribución.** Las flechas muestran dependencias internas y disparadores independientes. Las comprobaciones de PR y la publicación no forman una cadena obligatoria para todos los productos.

```mermaid
flowchart TD
  PR["PR a main"] --> T["test y controles por rutas"]
  PR --> F["fork-integration con entorno protegido"]
  PR --> C["Claude si cumple las condiciones"]
  M["push a main"] --> T
  M --> S["sandbox-image si cambia la imagen o el toolset"]
  S --> G["GHCR sandbox latest y sha-*"]
  T --> N["nightly selecciona un push apto de main"]
  N --> B["desktop-build OSS"]
  D["desktop-release manual"] --> B
  B --> U["Artefactos de Actions por sistema"]
  U --> R["Nightly o release autorizada y feed R2"]
  A["release manual"] --> H["Borrador CalVer en GitHub"]
  V["tag cli-v*"] --> P["Verificación, tarball, suma y procedencia"]
  P --> Q["npm next o latest"]
  J["push o PR de helper"] --> K["Pruebas y binarios de Actions"]
  O["Cron del fork o manual"] --> Y["Merge de upstream y mapa en custom"]
```

- [código] `sandbox-image` escribe `ghcr.io/ginlix-ai/langalpha/sandbox` con etiquetas `latest` y `sha-*` (`.github/workflows/sandbox-image.yml:18,37-48`). `sandbox-integration` puede descargarla o construir una imagen local, con métricas y ejecución manual (`.github/workflows/sandbox-integration.yml:237-269,294-349,379`). En forks el job con credenciales usa el SHA revisado (`.github/workflows/fork-integration.yml:91,137-139`).
- [código] `desktop-release` solo publica si `publish` está activo. Gestiona borrador, adjuntos, tag, feed, publicación y verificación. `desktop-nightly` consulta `test.yml`, sustituye el tag móvil y depura el feed (`.github/workflows/desktop-release.yml:27-32,82,220-258,291-359` y `.github/workflows/desktop-nightly.yml:22,68,287-328`). El workflow reutilizable fija `DESKTOP_EDITION=oss` (`.github/workflows/desktop-build.yml:114`).
- [código] `cli-release` comprueba versión, transfiere el mismo paquete y emite procedencia antes de publicar por OIDC (`.github/workflows/cli-release.yml:10-16,37-44,84-96,112-133`). `helper` acredita el binario universal en un job aparte (`.github/workflows/helper.yml:87-105`). No se identificó un workflow que publique las imágenes de API y SPA. El kit ilustra la construcción por el operador (`deploy/k8s/README.md:199-204` y matriz de `343894a9a`).
- [código] `sync-upstream` ejecuta merge, recupera rutas del primer padre si existe `HEAD^2`, regenera `docs/stack-map` y empuja `custom` (`.github/workflows/sync-upstream.yml:2-26`). [deducido] La prueba de segundo padre no certifica que el paso actual haya creado un merge. Un avance rápido o una ruta nueva de upstream pueden requerir revisar el resultado. La acción `checkout@v4` del fork queda fuera del patrón de SHA del upstream.

### B9. Kubernetes por composición

[código] Base de Kustomize, componentes seleccionables y ejemplo de producción. Cada fila nombra los objetos definidos en el fichero. Un parche del ejemplo modifica su destino y no implica otro despliegue.

| Fichero [código] | Recursos y línea |
| --- | --- |
| `deploy/k8s/base/backend.yaml` | Deployment backend · 11, Service backend · 231, PodDisruptionBudget backend · 248 |
| `deploy/k8s/base/kustomization.yaml` | Kustomization kustomization · 7 |
| `deploy/k8s/base/web.yaml` | Deployment web · 8, Service web · 82 |
| `deploy/k8s/components/gateway-api/app.yaml` | HTTPRoute langalpha · 2 |
| `deploy/k8s/components/gateway-api/kustomization.yaml` | Component kustomization · 13 |
| `deploy/k8s/components/gateway-api/preview/kustomization.yaml` | Component kustomization · 6 |
| `deploy/k8s/components/gateway-api/preview/preview.yaml` | HTTPRoute langalpha-preview · 2 |
| `deploy/k8s/components/gateway-api/sandbox/kustomization.yaml` | Component kustomization · 5 |
| `deploy/k8s/components/gateway-api/sandbox/sandbox.yaml` | HTTPRoute langalpha-sandbox · 4 |
| `deploy/k8s/components/ingress/app.yaml` | Ingress langalpha · 2 |
| `deploy/k8s/components/ingress/kustomization.yaml` | Component kustomization · 12 |
| `deploy/k8s/components/ingress/preview/kustomization.yaml` | Component kustomization · 10 |
| `deploy/k8s/components/ingress/preview/preview.yaml` | Ingress langalpha-preview · 7 |
| `deploy/k8s/components/ingress/sandbox/kustomization.yaml` | Component kustomization · 9 |
| `deploy/k8s/components/ingress/sandbox/sandbox.yaml` | Ingress langalpha-sandbox · 5 |
| `deploy/k8s/components/network-policy/kustomization.yaml` | Component kustomization · 34 |
| `deploy/k8s/components/network-policy/policies.yaml` | NetworkPolicy langalpha-default-deny-ingress · 8, NetworkPolicy langalpha-from-edge · 21, NetworkPolicy langalpha-backend-ingress · 46, NetworkPolicy langalpha-ssh-gateway-ingress · 71, NetworkPolicy langalpha-postgres-ingress · 95, NetworkPolicy langalpha-redis-ingress · 118, NetworkPolicy langalpha-egress-in-cluster · 142, NetworkPolicy langalpha-backend-namespace-egress · 197, NetworkPolicy langalpha-external-data · 215, NetworkPolicy langalpha-external-redis · 239, NetworkPolicy langalpha-internet-egress · 261 |
| `deploy/k8s/components/ssh-gateway/kustomization.yaml` | Component kustomization · 16 |
| `deploy/k8s/components/ssh-gateway/ssh-gateway.yaml` | Deployment ssh-gateway · 2, Service ssh-gateway · 135, Service ssh-gateway-dial · 159 |
| `deploy/k8s/components/try-it-data/kustomization.yaml` | Component kustomization · 16 |
| `deploy/k8s/components/try-it-data/postgres.yaml` | StatefulSet postgres · 3, Service postgres · 104 |
| `deploy/k8s/components/try-it-data/redis.yaml` | Deployment redis · 3, Service redis · 79 |
| `deploy/k8s/examples/production/kustomization.yaml` | Kustomization kustomization · 16 |
| `deploy/k8s/examples/production/patches/app-host.yaml` | JSON patch app-host · 1 |
| `deploy/k8s/examples/production/patches/db-ca.yaml` | Deployment backend · 8 |
| `deploy/k8s/examples/production/patches/network-policy-data.yaml` | NetworkPolicy langalpha-external-data · 5 |
| `deploy/k8s/examples/production/patches/network-policy-edge.yaml` | NetworkPolicy langalpha-from-edge · 12 |
| `deploy/k8s/examples/production/patches/network-policy-redis.yaml` | NetworkPolicy langalpha-external-redis · 5 |
| `deploy/k8s/examples/production/patches/sandbox-host.yaml` | JSON patch sandbox-host · 1 |

- [código] El único `settings.env` versionado en el kit alimenta `langalpha-settings`. Sus ocho entradas están en A6. Establece OSS, overlay de producción, URLs públicas locales en 8080, retorno de sandbox vacío, un worker, 60 segundos de apagado y desactiva computers Docker. `langalpha-config-files` monta ambos overlays (`deploy/k8s/base/settings.env:7-38` y `deploy/k8s/base/kustomization.yaml:25-36`).
- [código] Se espera el Secret `langalpha-env` suministrado aparte. El init container invoca el entrypoint con `true` y migra. El contenedor principal utiliza `SKIP_MIGRATIONS=true` y `--workers $(BACKEND_WORKERS)`. El proceso de API usa UID/GID 10001, volúmenes para `/tmp`, `/home/langalpha` y `/dev/shm`, más sondas y drenaje. Caddy usa 65532, `/tmp` y servicio 8080 (`deploy/k8s/README.md:214-229`, `deploy/k8s/base/backend.yaml:46-48,70-99,110-144,159-216,242`, `deploy/k8s/base/web.yaml:35-76,93`).
- [código] El ejemplo de producción selecciona Ingress, el host de sandbox y políticas de red, cambia imágenes y tres URL. Otros componentes permiten HTTPRoute, preview, datos de prueba o SSH, con servicio TCP público 2022 y dial 2023 (`deploy/k8s/examples/production/kustomization.yaml:18-61`, `deploy/k8s/components/ssh-gateway/ssh-gateway.yaml:143-172` y recursos anteriores). [deducido] Los dominios de ejemplo, registro, CA, rangos de red y Secret requieren adaptación al clúster.

[código] **Aislamiento del navegador de render.** El lector del proceso devuelve `auto` si la variable no existe. La imagen de backend establece `LANGALPHA_RENDER_BROWSER_SANDBOX=0` por compatibilidad con los perfiles habituales de seccomp. Esto afecta al navegador de PDF y widgets. El pod aún tiene raíz de solo lectura y `allowPrivilegeEscalation: false`. Exigir el sandbox de Chromium con `1` requiere un entorno que permita arrancarlo (`src/config/settings.py:643-655`, `deploy/Dockerfile.backend:112-121`, `deploy/k8s/base/backend.yaml:50,135-137`, `deploy/k8s/README.md:937-940`).

### B10. Pruebas y contratos

| Cobertura | Qué comprueba | Fuente [código] |
|---|---|---|
| Python | 1.621 ficheros `test_*.py` en unit, 198 en integration y 6 en regression. El filtro por defecto excluye integration, slow y regression. Seleccionar explícitamente `tests/unit` restringe además el directorio. | `343894a9a`, `pyproject.toml:234-248` |
| Fixtures | Plugins, capacidad de loopback, sockets Unix y sistema, selección de niveles en vivo, dobles asíncronos de cursor y conexión. | `tests/conftest.py:8,30-70,148-184,298-316` |
| CI Python | Cuatro workers con packs y sin ellos, muestra `example`, scripts macOS, tres bibliotecas aisladas y una segunda ejecución EDGAR con 5.62.1. Integración excluye Yahoo y sandbox/providers, cubiertos en tareas aparte. | `.github/workflows/test.yml:103,137-145,167,196,231,258-261,318` |
| Interfaz y clientes | 1.499 `*.test.ts(x)` en `web/src` y seis más en `web/examples`. Se construyen variantes sin packs y con ejemplo. Hay pruebas de CLI, bridge, escritorio y Playwright, con dos informes E2E. Cargo pasa formato, Clippy y test bloqueado. | `343894a9a`, `.github/workflows/test.yml:328-350,358-422,451-519`, `.github/workflows/helper.yml:52-54` |
| Límites | Comprueba importaciones, que el harness se ejecuta aislado, que finance no invade la base y que un pack externo solo consume APIs exportadas. Contrasta catálogo, versión y notas de actualización. | `tests/unit/test_layer_boundaries.py:430-472,624-666`, `tests/unit/test_harness_alone.py:196-215`, `tests/unit/packs/test_contract_catalog.py:35-57,87-128` |
| Recorridos E2E específicos | Créditos, razonamiento conservado, eventos de subagentes, buscadores y un servidor simulado MCP. | `scripts/e2e/credit_family_pass.py:74`, `scripts/e2e/kept_thinking_pass.py:656`, `scripts/e2e/subagent_wire_pass.py:549`, `scripts/e2e/web_provider_pass.py:434`, `scripts/e2e/mcp_stub_server.py:247` |
| Concurrencia | Compactar o borrar con ejecución viva, repetición de clave, carrera de reintentos, SIGTERM, reemplazo de sandbox y colisiones entre mensajes, cierre y cancelación. | `scripts/multiworker_gate/gate.py:510-594,741-1073,1138` |

[deducido] `docs/review/REVIEW.md:131` cuenta correctamente el subconjunto `web/src`. Para todo `web` el total por ese patrón es 1.505. El filtro de pytest y el directorio que elige CI son controles distintos. Estos datos miden ficheros y escenarios previstos, no resultados de ejecución.

## C. Cómo evoluciona

### C11. Actividad del upstream

[código] Corte en `upstream/main@409b90816`, todos los ancestros alcanzables, fecha del commit y mes en su zona registrada. Clasificación por prefijo convencional del asunto, con ámbito y `!` opcionales. Se agrupan como merge los asuntos que empiezan por `Merge ` sin ese prefijo. El resto va a «otros». Diciembre es parcial. El fork difiere en 16 rutas en `409b90816..343894a9a`, concentradas en documentación, ignore y sincronización. No se suman esos commits a upstream.

| Mes | feat | fix | refactor | test | docs | chore | ci | perf | build | style | revert | merge | otros | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-01 | 35 | 4 | 10 | 0 | 1 | 7 | 0 | 0 | 0 | 0 | 1 | 12 | 9 | 79 |
| 2026-02 | 179 | 81 | 44 | 0 | 5 | 40 | 0 | 2 | 0 | 2 | 0 | 34 | 12 | 399 |
| 2026-03 | 167 | 182 | 80 | 30 | 13 | 29 | 5 | 8 | 1 | 0 | 0 | 40 | 5 | 560 |
| 2026-04 | 63 | 71 | 14 | 1 | 8 | 4 | 0 | 5 | 0 | 0 | 0 | 23 | 0 | 189 |
| 2026-05 | 11 | 22 | 4 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 41 |
| 2026-06 | 21 | 8 | 1 | 1 | 2 | 1 | 4 | 1 | 0 | 0 | 0 | 0 | 3 | 42 |
| 2026-07 | 99 | 76 | 40 | 21 | 13 | 5 | 1 | 8 | 1 | 0 | 0 | 17 | 1 | 282 |
| 2026-08 | 86 | 120 | 28 | 17 | 7 | 4 | 1 | 4 | 2 | 5 | 0 | 0 | 5 | 279 |
| 2026-09 | 185 | 167 | 27 | 28 | 3 | 9 | 0 | 6 | 0 | 5 | 0 | 0 | 0 | 430 |
| 2026-10 | 454 | 454 | 107 | 171 | 23 | 24 | 7 | 54 | 25 | 0 | 0 | 2 | 0 | 1321 |
| 2026-11 | 591 | 422 | 97 | 182 | 17 | 16 | 11 | 29 | 21 | 4 | 0 | 1 | 0 | 1391 |
| 2026-12 | 279 | 290 | 119 | 117 | 29 | 0 | 8 | 4 | 10 | 0 | 0 | 0 | 7 | 863 |
| **Total** | 2170 | 1897 | 571 | 568 | 122 | 140 | 38 | 121 | 60 | 16 | 1 | 129 | 43 | 5876 |

[código] `git log --numstat --no-renames` sobre `409b90816`. «Toques» suma rutas afectadas por commit. «Commits» cuenta una vez cada commit con cambios en esa carpeta. Los merges sin diff propio no añaden rutas. Las líneas binarias se computan como cero. Las dos ventanas son del 19 de octubre al 17 de noviembre y del 18 de noviembre al 17 de diciembre de 2026, ambas inclusive. El neto resta eliminaciones a adiciones. La actividad suma ambas, incluidas pruebas y archivos generados.

| Área | Toques | Commits | Commits antes → ahora | Neto antes → ahora | Actividad actual |
| --- | --- | --- | --- | --- | --- |
| `web` | 24828 | 2175 | 461 → 375 | 177238 → 167383 | 374537 |
| `src` | 17428 | 2440 | 541 → 567 | 127359 → 144145 | 561549 |
| `tests` | 10621 | 1893 | 483 → 549 | 150010 → 188563 | 363913 |
| `plugins` | 831 | 141 | 42 → 60 | 3038 → 1131 | 2895 |
| `skills` | 793 | 49 | 0 → 0 | 0 → 0 | 0 |
| `(root)` | 766 | 512 | 90 → 124 | 1592 → 541 | 1401 |
| `libs` | 687 | 121 | 33 → 41 | 2835 → 12023 | 13161 |
| `desktop` | 455 | 79 | 14 → 45 | 8211 → 23622 | 26356 |
| `docs` | 418 | 59 | 7 → 0 | -3976 → 0 | 0 |
| `scripts` | 332 | 185 | 18 → 47 | -36 → 9685 | 10339 |
| `helper` | 258 | 49 | 9 → 40 | 7028 → 6806 | 15046 |
| `migrations` | 234 | 186 | 58 → 38 | 4760 → 4516 | 4778 |
| `frontend` | 204 | 4 | 0 → 0 | 0 → 0 | 0 |
| `cli` | 197 | 50 | 16 → 34 | 5486 → 7164 | 8218 |
| `mcp_servers` | 163 | 75 | 18 → 16 | 2380 → 1922 | 2280 |
| `.github` | 148 | 91 | 14 → 33 | 500 → 1106 | 2810 |
| `deploy` | 148 | 64 | 5 → 30 | 58 → 3158 | 3378 |
| `examples` | 75 | 23 | 0 → 23 | 0 → 3037 | 3289 |
| `assets` | 30 | 1 | 1 → 0 | 0 → 0 | 0 |
| `workflows` | 1 | 1 | 0 → 0 | 0 → 0 | 0 |

**Mayor crecimiento neto y referencias de comparación** [código] · `409b90816`. La segunda granularidad usa dos niveles y tres bajo `web/src`. Cada nivel se calcula de forma independiente.

| Área | Toques | Commits | Commits antes → ahora | Neto antes → ahora | Actividad actual |
| --- | --- | --- | --- | --- | --- |
| `tests/unit` | 9682 | 1837 | 473 → 541 | 138770 → 169125 | 338625 |
| `src/harness` | 1138 | 138 | 0 → 138 | 0 → 148785 | 165861 |
| `src/server` | 9130 | 1616 | 356 → 388 | 84874 → 81496 | 166920 |
| `web/src/pages` | 17362 | 1795 | 385 → 309 | 117953 → 67361 | 218735 |
| `web/src/packs` | 715 | 52 | 0 → 52 | 0 → 52430 | 54474 |
| `tests/integration` | 850 | 355 | 83 → 119 | 11311 → 19164 | 24942 |
| `src/packs` | 311 | 117 | 0 → 117 | 0 → 16022 | 17388 |
| `web/src/lib` | 1160 | 461 | 151 → 144 | 14265 → 12494 | 16800 |
| `web/src/components` | 1915 | 531 | 158 → 102 | 23800 → 11995 | 23073 |
| `desktop/test` | 121 | 49 | 7 → 29 | 3864 → 11936 | 12592 |
| `libs/edgar-engine` | 278 | 40 | 24 → 16 | 6708 → 9046 | 9736 |
| `desktop/src` | 184 | 40 | 9 → 21 | 3794 → 6576 | 8018 |
| `src/data_client` | 345 | 121 | 38 → 31 | 1481 → 2076 | 9654 |
| `web/src/test` | 34 | 24 | 3 → 2 | 26 → 33 | 73 |
| `web/src/assets` | 74 | 11 | 4 → 0 | 57 → 0 | 0 |
| `src/ptc_agent` | 4592 | 920 | 234 → 121 | 31539 → -111354 | 180260 |

[deducido] En la última ventana, pruebas crece más en términos netos (+188.563), seguida de web (+167.383) y src (+144.145). El crecimiento de `src/harness` (+148.785) coincide con la contracción de `src/ptc_agent` (−111.354), influida por `af82486cd`. Desktop acelera de 14 a 45 commits y helper de 9 a 40. `mcp_servers` mantiene una frecuencia parecida (18 a 16). `web/src/assets` y `web/src/test` cambian poco. Una carpeta histórica sin actividad puede haber sido trasladada. Estas cifras no miden horas ni calidad (`409b90816`).

**Autoría identificable** [código] · `409b90816`. Solo se atribuyen los 1.154 commits que llevan un identificador público de GitHub reconocible en la dirección noreply del autor, tras eliminar el prefijo numérico. Se muestran bots identificados mediante su sufijo. Los otros 4.722 commits quedan sin atribuir en este ranking. Un mismo usuario podría figurar también entre ellos.

| Usuario público | Commits | Ejemplo de commit |
| --- | --- | --- |
| `Chen-zexi` | 1072 | `409b90816` |
| `capy-ai[bot]` | 35 | `409b90816` |
| `leo-Zhizhu` | 14 | `409b90816` |
| `monody0007` | 13 | `409b90816` |
| `yechen0704` | 12 | `409b90816` |
| `claude[bot]` | 4 | `409b90816` |
| `sscodeai` | 2 | `409b90816` |
| `dependabot[bot]` | 1 | `409b90816` |
| `alexferrari88` | 1 | `409b90816` |

**Cambios de estructura de mayor alcance** [código]. Se ordenan por rutas de los commits con prefijo `refactor`. `history_changes` ofrece también cambios grandes de otras clases.

| Día | Asunto de Git | Rutas | Commit |
| --- | --- | --- | --- |
| 2026-12-05 | refactor(agent): rename the ptc_agent package to harness | 2140 | `af82486cd` |
| 2026-08-26 | refactor(plugins): package the shipped servers and skills as bundles | 586 | `8da358a48` |
| 2026-12-05 | refactor(harness): rename the agent builder, sandbox and graph builders | 226 | `e6879af21` |
| 2026-10-02 | refactor(web): rename classes for Tailwind CSS 4 | 197 | `349e4ac21` |
| 2026-12-05 | refactor(web): let a pack bring the welcome flow, intros and checklist | 177 | `3abb62f30` |
| 2026-12-05 | refactor(agent): move wire names and six leaf utilities into the harness | 152 | `fdd73a1fa` |
| 2026-10-24 | refactor(web): move the app's motion onto the vocabulary | 152 | `098f6b6e8` |
| 2026-10-02 | refactor(web): declare node-environment tests in the file, not in a config list | 140 | `411c4c56b` |
| 2026-12-05 | refactor(web): name the analyst hand-off and the computer binding | 128 | `6b3945b54` |
| 2026-12-05 | refactor(web): move the base helpers out of the finance folders | 124 | `f8f1c2e06` |
| 2026-10-17 | refactor(web): show the Chief of Staff unconditionally | 119 | `a967188f8` |
| 2026-10-16 | refactor(server): retire the Flash agent and its flag | 110 | `0a1701a79` |
| 2026-12-05 | refactor(finance): move finance's SQL modules into the finance pack | 106 | `fd2fdbf57` |
| 2026-12-05 | refactor(web): let a pack add message blocks and comment anchors | 103 | `caf68a398` |
| 2026-09-28 | refactor(mcp): install MCP servers and vault secrets per user, select them per workspace | 99 | `de2d0b40b` |
| 2026-12-05 | refactor(web): let a pack register chat cards, panels and tool rows | 97 | `4bed63362` |

[código] La cadena de producto y la base evolucionan por separado desde `e6d67753f`. En la base hay 176 revisiones Python y el último ID es 177. El salto de 105 a 107 está declarado (`migrations/versions/107_holding_cost_precision.py:27-28`). La revisión 177 conserva la identidad de cuenta Firecrawl (`8ed5fe649`, `migrations/versions/177_firecrawl_external_user_id.py:14-15`). Finance adopta tablas en 0001 y añade diseños de mercado privados en 0002 (`src/packs/finance/migrations/versions/0001_adopt_tables.py:358-375`, `src/packs/finance/migrations/versions/0002_market_layouts.py:9-18` y `a34d410b1`). El número de migración, la versión del contrato y el tag público evolucionan independientemente.

### C12. Versiones y diez publicaciones recientes

- [código] `release.yml` forma `vAAAA.MM.DD` en UTC con sufijo numérico para colisiones o acepta una sustitución validada. Busca el tag anterior por fecha de creación **sin filtrar familia**. Salvo simulación crea un borrador sobre main (`.github/workflows/release.yml:33-62,90-100`). [deducido] El rango de notas puede comenzar en una etiqueta de escritorio o CLI.
- [código] Hay 43 referencias locales en `tags`, incluidas `cli-v0.1.0-rc.1`, `cli-v0.1.0-rc.2` y `cli-v0.1.0` (`b82de5354`, `3254c9809`, `cbe48e46d`). npm usa `next` en preliminares y `latest` en estables (`.github/workflows/cli-release.yml:37-44`).
- [web] [Releases de GitHub](https://github.com/ginlix-ai/LangAlpha/releases) distingue `desktop-v*`, `desktop-oss-v*` y la nightly OSS móvil. Se conserva el orden visible de la página, que agrupa algunas publicaciones fuera de su orden horario. La fecha es la publicada por GitHub. La del tag local puede corresponder al commit anterior a la publicación.

[deducido] Las notas de descarga describen sobre todo instaladores. La última columna sintetiza commits de `desktop/` y `helper/` entre versiones sucesivas. Es un cambio de fuente asociado a la versión. No acredita que todas sus funciones estén habilitadas en cada binario.

| Release [web] | Fecha publicada | Commit | Cambios en el árbol [deducido] |
| --- | --- | --- | --- |
| [desktop-oss-nightly](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-oss-nightly) | 17 Dec 08:36 2026 | `e926ef5` | Nightly 0.5.1-nightly.202612170720. Emparejamiento Linux y actualización del runtime mínimo (`c0420c588`), lotes SSH (`d51332b6d`). |
| [desktop-v0.5.0](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-v0.5.0) | 14 Dec 08:30 2026 | `be0649b` | Finder reconcilia movimientos por ID y se corrigen las llamadas al emparejamiento (`75bf08c00` y `62fa0593e`). |
| [desktop-oss-v0.5.0](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-oss-v0.5.0) | 14 Dec 10:39 2026 | `be0649b` | Mismo commit que la alojada. Ajuste del manifiesto de actualización Mac para imágenes con ticket (`488041881`). |
| [desktop-v0.4.2](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-v0.4.2) | 30 Nov 00:08 2026 | `57ac22f` | Pestañas nativas del navegador del agente con control de DevTools (`55a5ca652`). |
| [desktop-v0.4.1](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-v0.4.1) | 29 Nov 15:43 2026 | `c761fb5` | Retorno desde el portal de cuenta y aviso nativo de actualización (`1031683e4` y `217466bdb`). |
| [desktop-oss-v0.4.2](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-oss-v0.4.2) | 30 Nov 02:50 2026 | `57ac22f` | También incluye identificación de la aplicación y su carpeta al invocar el helper (`e015da51e`). |
| [desktop-oss-v0.4.1](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-oss-v0.4.1) | 29 Nov 17:40 2026 | `c761fb5` | Reintento de notarización si cae la conexión (`4f6bbff57`). |
| [desktop-v0.4.0](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-v0.4.0) | 24 Nov 02:39 2026 | `f3472e1` | Empaquetado Mac, control de aperturas al firmar y licencias de bibliotecas de Postgres (`1af19ad4e` y `5c2b313b2`). |
| [desktop-oss-v0.4.0](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-oss-v0.4.0) | 24 Nov 05:38 2026 | `cbd0a38` | Automatización de firma y publicación OSS (`faed1000e`). Tag distinto del alojado, sin commits extra de desktop/helper en `f3472e1..cbd0a38`. |
| [desktop-v0.3.2](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-v0.3.2) | 14 Nov 03:35 2026 | `8098ac2` | Nuevo emparejamiento de Mac conservando el previo hasta completar el cambio (`f3666c2fd` y `0e807671e`). |

### C13. Comunidad y horizontes

[web] Fotografía de las listas abiertas de [issues](https://github.com/ginlix-ai/LangAlpha/issues) y [PR](https://github.com/ginlix-ai/LangAlpha/pulls) el 17 de diciembre. Se resumen los títulos visibles, sin dar por reproducido un bug, aceptado un diseño o fusionada una PR. Cada enlace identifica la entrada vista en la lista.

| GitHub [web] | 22 incidencias y propuestas |
| --- | --- |
| [#977](https://github.com/ginlix-ai/LangAlpha/issues/977) | Recuento diario de menciones |
| [#966](https://github.com/ginlix-ai/LangAlpha/issues/966) | Sandbox Floo |
| [#927](https://github.com/ginlix-ai/LangAlpha/issues/927) | Sentimiento Adanos |
| [#779](https://github.com/ginlix-ai/LangAlpha/issues/779) | Búsqueda Keenable |
| [#778](https://github.com/ginlix-ai/LangAlpha/issues/778) | Sandbox boxd |
| [#638](https://github.com/ginlix-ai/LangAlpha/issues/638) | Retirar compatibilidad de razonamiento |
| [#515](https://github.com/ginlix-ai/LangAlpha/issues/515) | MCP Parallel sin clave |
| [#513](https://github.com/ginlix-ai/LangAlpha/issues/513) | You.com y análisis financiero |
| [#448](https://github.com/ginlix-ai/LangAlpha/issues/448) | Calendario FXMacroData |
| [#442](https://github.com/ginlix-ai/LangAlpha/issues/442) | Macro con Jawz |
| [#421](https://github.com/ginlix-ai/LangAlpha/issues/421) | AnySearch |
| [#415](https://github.com/ginlix-ai/LangAlpha/issues/415) | Webz.io |
| [#385](https://github.com/ginlix-ai/LangAlpha/issues/385) | ShowWidget omite ficheros al exceder el límite acumulado |
| [#376](https://github.com/ginlix-ai/LangAlpha/issues/376) | Mayúsculas en migración 030 |
| [#367](https://github.com/ginlix-ai/LangAlpha/issues/367) | Puerto de retorno OAuth en desktop |
| [#279](https://github.com/ginlix-ai/LangAlpha/issues/279) | Datos SEC con x402 |
| [#251](https://github.com/ginlix-ai/LangAlpha/issues/251) | Órdenes por agente |
| [#243](https://github.com/ginlix-ai/LangAlpha/issues/243) | Origen de GINLIX_DATA_URL |
| [#195](https://github.com/ginlix-ai/LangAlpha/issues/195) | Límites de peticiones en Market View |
| [#187](https://github.com/ginlix-ai/LangAlpha/issues/187) | Cambio a structlog |
| [#64](https://github.com/ginlix-ai/LangAlpha/issues/64) | Cómo verificar herramientas y skills |
| [#61](https://github.com/ginlix-ai/LangAlpha/issues/61) | Fundamentales trimestrales vacíos |

| GitHub [web] | 19 solicitudes de cambio |
| --- | --- |
| [#1048](https://github.com/ginlix-ai/LangAlpha/pull/1048) | Reanudar configuración entre clientes |
| [#1030](https://github.com/ginlix-ai/LangAlpha/pull/1030) | Prueba concurrente yfinance |
| [#967](https://github.com/ginlix-ai/LangAlpha/pull/967) | Sandbox Floo |
| [#963](https://github.com/ginlix-ai/LangAlpha/pull/963) | Cambios MCP y LinqAlpha |
| [#926](https://github.com/ginlix-ai/LangAlpha/pull/926) | Eliminar compatibilidad de compactación y épocas |
| [#905](https://github.com/ginlix-ai/LangAlpha/pull/905) | README turco |
| [#750](https://github.com/ginlix-ai/LangAlpha/pull/750) | Bots, salas y mensajes |
| [#494](https://github.com/ginlix-ai/LangAlpha/pull/494) | Correo en automatizaciones y listas |
| [#331](https://github.com/ginlix-ai/LangAlpha/pull/331) | Modelo Atlas Cloud |
| [#295](https://github.com/ginlix-ai/LangAlpha/pull/295) | Lectura y previsualización Robinhood |
| [#294](https://github.com/ginlix-ai/LangAlpha/pull/294) | HTTP en cliente generado |
| [#259](https://github.com/ginlix-ai/LangAlpha/pull/259) | Robinhood en borrador |
| [#249](https://github.com/ginlix-ai/LangAlpha/pull/249) | Lotes de acciones A y progreso |
| [#245](https://github.com/ginlix-ai/LangAlpha/pull/245) | Sugerencias siguientes |
| [#231](https://github.com/ginlix-ai/LangAlpha/pull/231) | Análisis EVI |
| [#228](https://github.com/ginlix-ai/LangAlpha/pull/228) | Sentimiento Adanos |
| [#193](https://github.com/ginlix-ai/LangAlpha/pull/193) | Docker por defecto |
| [#183](https://github.com/ginlix-ai/LangAlpha/pull/183) | Aviso de trimestres vacíos |
| [#121](https://github.com/ginlix-ai/LangAlpha/pull/121) | Sharesight |

[deducido] Tres demandas se repiten en las listas. La primera es ampliar la elección de proveedores de cómputo, búsqueda y datos. La segunda es mejorar continuidad entre clientes, comportamiento ante límites y explicaciones para resultados vacíos. La tercera es automatizar entregas y conectar cartera y ejecución. El caso de Robinhood muestra por qué una PR abierta no es una lista fiable de funciones ausentes. Ya hay integración en `src/server/services/brokerages.py:69-79` y permisos en `src/server/services/brokerage_capabilities.py:324-442`, aunque sigan visibles [#259](https://github.com/ginlix-ai/LangAlpha/pull/259) y [#295](https://github.com/ginlix-ai/LangAlpha/pull/295).

| Horizonte | Señales y alcance |
|---|---|
| Hecho [código] | El README marca investigación, espacios persistentes, equipos, web alojada, escritorio y órdenes gobernadas. Los cambios `21a9701fb`, `e7ff04eba`, `d83014887` y `409b90816` añaden colaboración, alcance de conectores, reparación SSH y conservación de borradores (`README.md:437-441`). |
| En curso [web] | Propuestas con código visible para [retomar setup](https://github.com/ginlix-ai/LangAlpha/pull/1048), [pruebas de Yahoo](https://github.com/ginlix-ai/LangAlpha/pull/1030), [Floo](https://github.com/ginlix-ai/LangAlpha/pull/967) y [retirada de compatibilidad temporal](https://github.com/ginlix-ai/LangAlpha/pull/926). Sin compromiso de inclusión. |
| Pendiente [código] y [web] | `README.md:442-443` deja abiertos agentes especializados en cripto y mercados de predicción y la delegación de operaciones desde agentes externos. La [tarifa pública](https://langalpha.ai/pricing) anticipa acceso comercial API, mayores límites y chat estándar adicional en Max. No indica fechas verificables. |

### C14. Convenciones y controles de cambio

[código] Hay 24 ficheros `AGENTS.md` versionados en `343894a9a`. La guía raíz distribuye instrucciones por módulo (`AGENTS.md:35-58`). La revisión de packs exige leer los ficheros de la rama y comparar contrato y límites. Controla si se debilita una prueba, si entra un nombre de producto en la base, si un nuevo punto de extensión es correcto y las configuraciones que el autor no ejecutó (`src/packs/REVIEW.md:5-31,48-133`).

[código] `src/packs/CONTRACT.txt:9` declara versión 3. La v2 convirtió los receptores de outbox en mapas y la v3 reserva `agent_message` y `automation_stopped`. Los cambios incompatibles necesitan incremento y guía de adaptación, incluso algunas adiciones obligatorias (`src/packs/UPGRADING.md:3-17`, `tests/unit/packs/test_contract_catalog.py:80-128`). El punto de comparación es la base de la rama (`src/packs/REVIEW.md:25-31`).

[código] Claude separa PR locales y forks, omite borradores y publica el resultado externo en un job aparte. En el workflow conversacional valida menciones, también al revisar (`.github/workflows/claude-code-review.yml:23-27,41-49,174-181,199,227-230` y `.github/workflows/claude.yml:23-27,52,80-88`). «Cada PR» en `docs/review/REVIEW.md:133,138` y `docs/architecture/model.c4:112` es demasiado amplio.

[código] Dependabot agrupa Actions y Docker de la raíz por separado, con revisión semanal y siete días de espera. Excluye saltos major/minor de Ubuntu. Ese fichero no programa actualizaciones de Python, npm o Cargo (`.github/dependabot.yml:8-34`). En la matriz leída, las acciones externas de upstream van por SHA. La excepción de `custom` está en `.github/workflows/sync-upstream.yml:12`.

## D. Web pública

### D15. Alojado y autoalojado

[web] Fotografía de la [tarifa mensual publicada](https://langalpha.ai/pricing) en beta. No se inició una compra. Las dos modalidades de Max aparecen en el mismo orden para cuota y créditos.

| Plan [web] | USD/mes | Créditos/mes | Modelos | Espacios | Automatizaciones programadas | Investigación y recursos |
| --- | --- | --- | --- | --- | --- | --- |
| Free | 0 | 1000 | base | 5 | 1 | Estándar, soporte comunitario |
| Plus | 20 | 18000 | avanzados | 10 | 5 | Estándar, recargas y soporte por correo |
| Pro | 40 | 38000 | frontera | 20 | 20 | Profunda, más cómputo y almacenamiento |
| Max | 100 / 200 | 100000 / 220000 | frontera | sin límite | sin límite | Profunda, capacidad superior |

[web] En la [comparativa oficial](https://docs.langalpha.ai/get-started/hosted-or-self-hosted/) y la [página de planes](https://langalpha.ai/pricing) se separan las prestaciones del servicio y las que aporta una instalación propia. Las celdas que dependen de un icono sin texto no permiten atribuir todos los canales o brókers a un plan individual.

| Dimensión | Alojado | Autoalojado |
|---|---|---|
| Cuenta y coste | Cuenta por persona, cuota y créditos. La tabla indica ausencia de tope diario general. | Propietario local en el modo OSS estándar. El operador aporta infraestructura y paga a sus proveedores. Sin bolsa de créditos alojada acreditada. |
| Datos | Durante la beta, acciones estadounidenses con horario ampliado, A-shares, Hong Kong, noticias, fundamentales y filings. La comparativa añade opciones estadounidenses. | Yahoo y FMP con clave. La documentación describe precios demorados y refresco cada 60 s. No incluye por defecto el servicio de opciones del alojado. |
| Alertas y continuidad | Reacción a ticks y ejecución en la nube aunque el portátil esté apagado. | Sondeo aproximado cada 30 s sobre precios demorados. El stack debe estar encendido. |
| Mensajería | Slack, Discord, Telegram, Feishu e iMessage. | Sin gateway de chat incluido. Es posible dirigir resultados a un webhook propio. |
| Brókers | Robinhood, IBKR, moomoo y Webull, sujetos a capacidades de la conexión. | La documentación comparte el mecanismo de órdenes gobernadas. El acceso a cada cuenta y los permisos dependen del proveedor. |
| Modelos | Catálogo del plan, API propia o acceso por suscripción. Con credencial propia el modelo no descuenta créditos, búsqueda y extracción sí pueden hacerlo. | Claves, planes de programación, acceso por suscripción y servidores locales como Ollama, LM Studio o vLLM. |
| Límites y operación | El plan puede limitar tamaño, número y disponibilidad continua de máquinas. Backups, capacidad y actualizaciones gestionados. | El operador mantiene y dimensiona el sistema. Persisten los topes técnicos de la configuración. |
| Escritorio | Abre la experiencia alojada. | URL propia o stack integrado en plataformas admitidas. |

[web] La [guía de brókers](https://docs.langalpha.ai/concepts/brokerages-and-orders/) explica el retorno nativo de Robinhood. [código] Webull tiene grupo de borradores y carece de grupo `trading` en la clasificación estudiada. IBKR ofrece ambos y moomoo separa simulación (`src/server/services/brokerages.py:69-112`, `src/server/services/brokerage_capabilities.py:304-324,499-521,624-651`). Estos permisos no equivalen a órdenes efectivamente enviadas.

### D16. Árbol de documentación y contrastes

[web] [Portada de documentación](https://docs.langalpha.ai/) y 49 destinos del menú de la [comparativa pública](https://docs.langalpha.ai/get-started/hosted-or-self-hosted/). Los rótulos se traducen para el informe. La URL identifica la página, incluidos los dos apartados de novedades. El listado cubre la navegación visible en inglés.

| Sección | Páginas [web] |
| --- | --- |
| General | [Novedades](https://docs.langalpha.ai/whats-new/) |
| Inicio | [Qué es LangAlpha](https://docs.langalpha.ai/get-started/what-is-langalpha/) · [Alojado o propio](https://docs.langalpha.ai/get-started/hosted-or-self-hosted/) · [Inicio rápido en servidor propio](https://docs.langalpha.ai/get-started/self-hosting-quickstart/) |
| Conceptos | [Cómo encajan las piezas](https://docs.langalpha.ai/concepts/overview/) · [Computadoras](https://docs.langalpha.ai/concepts/computers/) · [Sandboxes y SSH](https://docs.langalpha.ai/concepts/sandboxes-and-ssh/) · [Espacios de trabajo](https://docs.langalpha.ai/concepts/workspaces/) · [Hilos y turnos](https://docs.langalpha.ai/concepts/threads-and-turns/) · [Jefe de gabinete y analistas](https://docs.langalpha.ai/concepts/chief-of-staff-and-analysts/) · [Persistencia de ficheros](https://docs.langalpha.ai/concepts/files/) · [Memoria, memos y notas](https://docs.langalpha.ai/concepts/memory-memos-scratchpad/) · [Skills](https://docs.langalpha.ai/concepts/skills/) · [Plugins, MCP y PTC](https://docs.langalpha.ai/concepts/plugins-mcp-ptc/) · [Modelos y claves propias](https://docs.langalpha.ai/concepts/models-and-keys/) · [Modo Claude Code](https://docs.langalpha.ai/concepts/claude-code/) · [Brókers y órdenes](https://docs.langalpha.ai/concepts/brokerages-and-orders/) · [Automatizaciones, despertares y comandos](https://docs.langalpha.ai/concepts/automations-wakeups-commands/) · [Chat externo](https://docs.langalpha.ai/concepts/chat-apps/) · [Compartir](https://docs.langalpha.ai/concepts/sharing/) |
| Comparar | [Jefe de gabinete o analista](https://docs.langalpha.ai/compare/chief-of-staff-or-analyst/) · [Automatización o despertar](https://docs.langalpha.ai/compare/automation-or-wakeup/) · [Memoria, memo o notas](https://docs.langalpha.ai/compare/memory-memo-or-scratchpad/) · [Skill, plugin o MCP](https://docs.langalpha.ai/compare/skill-plugin-or-mcp-server/) · [Elegir máquina](https://docs.langalpha.ai/compare/which-computer/) |
| Explorar | [Informe de inicio de cobertura](https://docs.langalpha.ai/explore/initiation-report/) · [Preparar resultados](https://docs.langalpha.ai/explore/earnings-preview/) · [Modelos de valoración](https://docs.langalpha.ai/explore/valuation-models/) · [Vigilar un precio y reaccionar](https://docs.langalpha.ai/explore/price-move-automation/) · [Revisar cartera](https://docs.langalpha.ai/explore/portfolio-review/) · [Paneles y gráficos anotados](https://docs.langalpha.ai/explore/dashboards-and-charts/) · [Enviar a Slack y otros chats](https://docs.langalpha.ai/explore/deliver-to-slack/) |
| Buenas prácticas | [Organizar espacios](https://docs.langalpha.ai/best-practices/structuring-workspaces/) · [Delegar](https://docs.langalpha.ai/best-practices/when-to-delegate/) · [Escribir skills](https://docs.langalpha.ai/best-practices/writing-skills/) · [Calidad de investigación](https://docs.langalpha.ai/best-practices/research-output/) |
| CLI | [CLI](https://docs.langalpha.ai/cli/overview/) · [Inicio de sesión](https://docs.langalpha.ai/cli/signing-in/) · [Comandos de acceso](https://docs.langalpha.ai/cli/auth/) · [Máquinas](https://docs.langalpha.ai/cli/computers/) · [Espacios](https://docs.langalpha.ai/cli/workspaces/) · [Hilos](https://docs.langalpha.ai/cli/threads/) · [Automatizaciones](https://docs.langalpha.ai/cli/automations/) · [Modelos](https://docs.langalpha.ai/cli/models/) · [CLI dentro de una máquina](https://docs.langalpha.ai/cli/inside-a-computer/) · [Recetas para scripts](https://docs.langalpha.ai/cli/scripting/) |
| API | [API HTTP](https://docs.langalpha.ai/api/overview/) · [Autenticación](https://docs.langalpha.ai/api/authentication/) |
| General | [Historial de cambios](https://docs.langalpha.ai/changelog/) |

| Contraste | Evidencia y consecuencia |
|---|---|
| Cliente de línea de comandos | [web] La [introducción](https://docs.langalpha.ai/cli/overview/) describe `0.1.0-rc.1` y el canal `next`. [código] La fuente está en `0.1.0` y existe el tag estable `cbe48e46d` (`cli/package.json:3`). [deducido] Esa instrucción puede instalar una preliminar. El dist-tag actual de npm es no determinable. |
| Servidor predeterminado | [web] [Acceso CLI](https://docs.langalpha.ai/cli/signing-in/) termina la búsqueda en localhost. [código] El bundle puede incorporar una URL inyectada y la publicación de npm exige configurarla (`cli/src/credentials.ts:7-15`, `cli/build.mjs:20-22` y `.github/workflows/cli-release.yml:62-74`). |
| Instalación sin Docker externo | [web] La [comparativa](https://docs.langalpha.ai/get-started/hosted-or-self-hosted/) describe Docker y una pantalla inicial para indicar servidor. [web] [OSS 0.5.0](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-oss-v0.5.0) también ofrece un stack local en macOS y Linux. [código] Se empaqueta la web (`desktop/scripts/bundle-backend.mjs:553-570`). |
| Cantidad de computadoras | [web] La [comparativa](https://docs.langalpha.ai/get-started/hosted-or-self-hosted/) presenta capacidad propia sin límites comerciales. [código] Para SSH se rechaza otra alta al alcanzar 20 máquinas vivas por usuario con la configuración de fábrica. Cero elimina ese control (`agent_config.yaml:105`, `src/server/services/ssh_computers.py:311-319`, `src/server/app/computers_ssh.py:206,248`). |
| Precios en tiempo real | [web] La [comparativa](https://docs.langalpha.ai/get-started/hosted-or-self-hosted/) describe opciones en vivo. `docs/review/REVIEW.md:176` habla de 15 minutos. [deducido] La frescura efectiva de cada instrumento es no determinable. Tampoco se pueden igualar las «53 tools» de ese texto a registros MCP, porque hay distintos grupos, filtros y alias (`src/harness/config/plugins.py:276-277` y A5). |
| API | [web] Existe una [referencia HTTP](https://docs.langalpha.ai/api/overview/) con rutas bajo `/api/v1` y [autenticación](https://docs.langalpha.ai/api/authentication/). [web] [Precios](https://langalpha.ai/pricing) señala como futuro el acceso comercial con claves. [deducido] Disponer de endpoints para los clientes actuales no acredita una API pública de pago disponible en todos los planes. |
| Orquestación | [web] La [portada](https://langalpha.ai/) anuncia hasta 64 agentes y ocho simultáneos. [código] Los parámetros son 64 despachos por ejecución y ocho hijos concurrentes. El primero mide despachos, no identidades únicas (`config.yaml:402-403`). |

### D17. Señales técnicas pasivas

[web] La lectura pública devolvió texto de [portada](https://langalpha.ai/), [precios](https://langalpha.ai/pricing), [descarga](https://langalpha.ai/download) y [docs](https://docs.langalpha.ai/). El GET directo para consultar HTML y cabeceras devolvió 403 en esas direcciones y en [login](https://platform.langalpha.ai/login). Las vistas públicas indexadas no proporcionaron los originales completos. No se intentó eludir el rechazo.

| Señal visible [web] | Lectura [deducido] |
|---|---|
| [Docs](https://docs.langalpha.ai/) presenta búsqueda Ctrl+K, selector de tema, idioma, navegación anterior y siguiente y anclas por sección. | Compatible con un portal de documentación generado. Framework y generador concretos no determinables. |
| [Inicio](https://langalpha.ai/) y [precios](https://langalpha.ai/pricing) comparten navegación y enlazan con el dominio de plataforma. [Descargas](https://langalpha.ai/download) muestra destinos bajo `downloads.langalpha.ai`. | Hay separación de destinos públicos. Los dominios no identifican el proveedor de CDN ni la topología de despliegue. |
| [Releases](https://github.com/ginlix-ai/LangAlpha/releases), [issues](https://github.com/ginlix-ai/LangAlpha/issues) y [PR](https://github.com/ginlix-ai/LangAlpha/pulls) respondieron 200 con `Server: github.com`. | Solo acredita el servidor de esas páginas de GitHub. El hosting, región y CDN de la web comercial siguen sin determinarse. |
| [Descarga](https://langalpha.ai/download) advierte sobre firma en macOS y Windows. | El workflow OSS contempla certificados. No se puede deducir la firma de las descargas alojadas a partir de ese código (`.github/workflows/desktop-build.yml:208-226`). |
| En las vistas accesibles faltó el detalle completo de recursos, scripts, estilos y cabeceras de la marca. | Analítica, tipografías, scripts de terceros, framework de marketing y producto de login no determinables. El Caddy, Vite y Sentry del repositorio describen la aplicación distribuible (`deploy/Dockerfile.web:58-68` y `web/vite.config.js:48-69`). |

### D18. Alta, distribución y acceso

1. [web] Desde [langalpha.ai](https://langalpha.ai/) y [planes](https://langalpha.ai/pricing), los controles de alta y acceso apuntan al dominio `platform.langalpha.ai`. La dirección de [login indicada](https://platform.langalpha.ai/login) no permitió comprobar pantallas, cookies, redirecciones ni el alta efectiva.
2. [web] [Descarga alojada](https://langalpha.ai/download) ofrece Mac Apple Silicon e Intel, Windows de 64 bits y Linux AppImage. Su enlace de autoalojamiento dirige al [proyecto público](https://github.com/ginlix-ai/LangAlpha) y sus [releases](https://github.com/ginlix-ai/LangAlpha/releases). La edición OSS para Windows pide un servidor existente según [la publicación 0.5.0](https://github.com/ginlix-ai/LangAlpha/releases/tag/desktop-oss-v0.5.0).
3. [web] El [arranque propio](https://docs.langalpha.ai/get-started/self-hosting-quickstart/) da acceso a la app servida por el operador. [código] La SPA consume la API mediante proxy en la distribución Caddy (`deploy/web/Caddyfile:130,176`). El plan de escritorio local resuelve sus propios binarios y web (`desktop/src/stack/plan.js:15-22`).
4. [web] La [CLI de usuario](https://docs.langalpha.ai/cli/auth/) usa `langalpha login` y admite flujo sin abrir automáticamente el navegador. Una instalación sin autenticación registra el servidor. [Dentro de un computer](https://docs.langalpha.ai/cli/inside-a-computer/) hay una credencial propia. [código] La imagen de servidor distribuye la CLI empaquetada (`deploy/Dockerfile.backend:147`).



## E. Resultados y trazabilidad

### E19–20. Cómo consultar el inventario

[código] En [stack-inventory.json](stack-inventory.json), `snapshot` fija los dos SHA y el método. Cada lista raíz admite recorrido independiente. `source` es una referencia o lista de referencias y `evidence` es la marca principal del objeto. Los metadatos de agrupación no se cuentan. Una tarifa con varios tramos equivale a una fila, una dependencia repetida en dos manifiestos equivale a dos y cada workflow cuenta una vez con sus jobs anidados. Los totales son registros, no hechos independientes ni porcentaje de confianza.

| Lista raíz | Registros | [código] | [web] | [deducido] |
| --- | --- | --- | --- | --- |
| `languages` | 117 | 117 | 0 | 0 |
| `history_months` | 12 | 12 | 0 | 0 |
| `history_authors` | 9 | 9 | 0 | 0 |
| `history_areas` | 145 | 145 | 0 | 0 |
| `history_changes` | 30 | 30 | 0 | 0 |
| `tags` | 43 | 43 | 0 | 0 |
| `dependencies` | 227 | 227 | 0 | 0 |
| `workflows` | 14 | 14 | 0 | 0 |
| `kubernetes` | 46 | 46 | 0 | 0 |
| `env_vars` | 404 | 404 | 0 | 0 |
| `external_providers` | 57 | 57 | 0 | 0 |
| `llm_prices` | 36 | 36 | 0 | 0 |
| `llm_models` | 47 | 47 | 0 | 0 |
| `plugins` | 7 | 7 | 0 | 0 |
| `mcp_servers` | 11 | 11 | 0 | 0 |
| `issues` | 22 | 0 | 22 | 0 |
| `pull_requests` | 19 | 0 | 19 | 0 |
| `releases` | 10 | 0 | 10 | 0 |
| `docs_pages` | 49 | 0 | 49 | 0 |
| `plans` | 4 | 0 | 4 | 0 |
| `web_pages` | 3 | 0 | 3 | 0 |
| `services` | 27 | 27 | 0 | 0 |
| `runtime_units` | 4 | 4 | 0 | 0 |
| `inferences` | 10 | 0 | 0 | 10 |
| `sandbox_packages` | 41 | 41 | 0 | 0 |
| **Total** | 1394 | 1277 | 107 | 10 |

Consulta reproducible de solo lectura para obtener el mismo recuento en Python, desde la raíz del proyecto.

```python
from collections import Counter
import json
from pathlib import Path

datos = json.loads(Path("docs/review/stack-inventory.json").read_text(encoding="utf-8"))
filas = [fila for lista in datos.values() if isinstance(lista, list) for fila in lista]
print(Counter(fila["evidence"] for fila in filas))
```

### E21. Cambios que propones al modelo C4

[deducido] El modelo ya distingue el gateway SSH, el proxy y el relay (`docs/architecture/model.c4:28-29,41`). Se mantienen esos identificadores. Los cambios siguientes usan los tipos existentes (`docs/architecture/spec.c4:1-9`). Las líneas indicadas corresponden al modelo actual antes de cualquier edición.

| Ubicación | Motivo de la propuesta |
|---|---|
| `docs/architecture/model.c4:10-11,132` | La edición local puede incluir web, servidor y datos. Decir que todo despliegue web evita siempre una release desktop omite el bundle integrado (`desktop/src/stack/plan.js:15-22` y `desktop/scripts/bundle-backend.mjs:553-570`). |
| `docs/architecture/model.c4:67-68,171,190-191` | Research, service y deliverables aportan skills. Las órdenes gobernadas van por el relay. Quitar el atajo de servidores de plugins a brókers y conservar la salida de egress (`src/server/services/tool_binding.py:220,289-294`, `src/server/services/egress/relay.py:524,847,859` y A5). |
| `docs/architecture/model.c4:75-88` | Se admiten varias máquinas por usuario. El registro contiene además `local` (`src/server/services/ssh_computers.py:311-319` y `src/harness/core/sandbox/providers/__init__.py:21-29`). |
| `docs/architecture/model.c4:91-92,185-187` | Además de los dos pools habituales existe el de la guarda. Recovery llama a `RunCoordinator.finalize_detached_run`, que persiste mediante `tl_db.finalize_run` (`src/server/app/lifespan.py:287-289`, `src/server/services/runs/recovery.py:521`, `src/server/services/runs/coordinator.py:542` y `src/server/database/runs/lifecycle.py:744-782`). |
| `docs/architecture/model.c4:97-101` | Separar formatos de acceso, búsqueda y la frontera con el gateway de canales. No se pudo confirmar la región AWS indicada también en `docs/review/REVIEW.md:178`. Fuentes en A4, D17 y `src/server/services/channel_settings.py:427-430`. |
| `docs/architecture/model.c4:108-116,201-210` | Distinguir el workflow exclusivo de custom, GitHub Releases, GHCR, npm y el feed de actualización. El análisis automático omite borradores (`.github/workflows/claude-code-review.yml:41-43,174-176` y B8). |
| `docs/architecture/model.c4:197` | Además de metadatos en PostgreSQL, Drive maneja carga de objetos por partes (`src/server/services/drive/uploads.py:64-69,277,432`). |

**Bloque de altas.** Pegar dentro de `model` antes del cierre de `docs/architecture/model.c4:219`. Los nombres nuevos se definen en raíz para que el bloque no requiera reabrir contenedores. Eliminar las relaciones de las líneas 171 y 186. Conservar la relación de la línea 191.

```likec4
objectStore = store 'Objetos del usuario' {
  technology 'S3 compatible o Alibaba OSS'
}
channelGateway = external 'Gateway de canales'
writerGuard = service 'WriterGuard y presencia de procesos'
localRuntime = service 'Proveedor local'
desktopStack = service 'Stack integrado en escritorio OSS'
desktopCache = store 'Valkey de escritorio'
syncCustom = tool 'Sincronización del fork custom'
sandboxRegistry = external 'GitHub Container Registry'
npmRegistry = external 'npm'
githubReleases = external 'GitHub Releases'
updatesR2 = store 'Feed de actualizaciones OSS en R2'

la.server.drive -> objectStore 'Subidas multipart cuando hay bucket'
la.server.api -> channelGateway 'Configuración de canales habilitados'
la.server.runs.coordinator -> writerGuard 'Protección de escrituras de la ejecución'
writerGuard -> la.pg 'Pool de escritura y locks de presencia'
la.server.runs.recovery -> la.server.runs.coordinator 'finalize_detached_run'
la.server.runs.coordinator -> la.pg 'finalize_run para ejecuciones sin dueño'
la.server.api -> la.server.egress 'MCP directo sobre HTTP'
la.sandbox.runtimes -> localRuntime 'Ejecución local cuando se ofrece'
la.desktop -> desktopStack 'Opción local en macOS y Linux'
desktopStack -> la.web 'Sirve la SPA empaquetada'
desktopStack -> la.server.api 'Arranca el backend incluido'
desktopStack -> desktopCache 'Arranca Valkey local'
dev.gh -> syncCustom 'Cron o ejecución manual'
syncCustom -> dev.gh 'Integra upstream/main en custom'
dev.ci.wfimages -> sandboxRegistry 'sandbox latest y sha'
dev.ci.wfrelease -> npmRegistry 'CLI con procedencia'
dev.ci.wfrelease -> githubReleases 'Borrador CalVer y desktop OSS'
dev.ci.wfnightly -> githubReleases 'Reemplaza desktop-oss-nightly'
dev.ci.wfrelease -> updatesR2 'Canal de la versión'
dev.ci.wfnightly -> updatesR2 'Canal nightly'
la.desktop -> updatesR2 'Comprueba actualizaciones si tiene feed'
```

**Sustituciones puntuales.** Cada fragmento conserva el ámbito de su declaración actual. En `docs/architecture/model.c4:10-11` sustituir la declaración de desktop.

```likec4
desktop = client 'Desktop' {
  technology 'Electron 43'
  description 'Abre una URL o ejecuta el stack local incluido en la edición OSS compatible.'
}
```

En `docs/architecture/model.c4:67-68` sustituir la declaración de MCP.

```likec4
mcp = service 'Servidores MCP de los bundles' {
  technology 'plugins/ y soporte en mcp_servers/'
  description 'Diez servidores stdio y Firecrawl HTTP. Otros bundles aportan solo skills.'
}
```

En `docs/architecture/model.c4:76` reemplazar únicamente la descripción.

```likec4
description 'Un usuario puede tener varias máquinas. Los espacios de una máquina comparten su entorno.'
```

En `docs/architecture/model.c4:97,99,101` sustituir individualmente las tres declaraciones indicadas, conservando `mkt` y `supa`.

```likec4
llmv = external 'Proveedores LLM' { description 'Catálogo de modelos, variantes, acceso local, OAuth y claves propias.' }
search = external 'Búsqueda y extracción' { description 'Tavily, Serper, Bocha, Exa, Parallel, DeepSeek y Firecrawl.' }
hosted = external 'Plataforma alojada LangAlpha' { description 'Cuenta, capacidad gestionada, datos de mercado y planes por créditos.' }
```

En `docs/architecture/model.c4:112` sustituir el elemento de revisión.

```likec4
wfreview = tool 'Claude Code Review' { description 'Revisión de PR elegibles fuera de borrador, con camino separado para forks.' }
```

[deducido] La vista de panorama enumera explícitamente sus elementos. Para mostrar servicios externos añadidos allí, reemplazar el `include` de `docs/architecture/views.c4:4` por el siguiente. Las vistas de detalle pueden mantener su alcance.

```likec4
include user, creator, la, llmv, mkt, search, supa, brokers, dev, hosted, docs, ollama, objectStore, channelGateway, desktopStack, updatesR2
```

### E22. Diez hallazgos prioritarios

1. **El ejemplo R2 y el lector de bucket difieren.** [deducido] Las claves R2 de la plantilla por sí solas pueden terminar en almacenamiento inactivo. Comprobar la familia `STORAGE_*` antes de migrar datos (`.env.example:197-201`, `src/utils/storage/__init__.py:55-71`, `src/utils/storage/s3_client.py:82-87`).
2. **La imagen web final solo exporta.** [código] Para servir HTTP en Kubernetes hay que seleccionar `serve` o una imagen equivalente (`deploy/Dockerfile.web:58-74`, `deploy/k8s/README.md:199-204`).
3. **La sincronización del fork tiene una condición frágil.** [deducido] Consultar el segundo padre no distingue por sí solo si se acaba de crear un merge. Revisar cambios de workflows al integrar upstream (`.github/workflows/sync-upstream.yml:22-26`).
4. **El escritorio OSS puede distribuir todo el stack.** [código] Un cliente local puede seguir mostrando la SPA empaquetada aunque cambie la web remota (`desktop/src/stack/plan.js:15-22`, `desktop/scripts/bundle-backend.mjs:553-570`).
5. **La selección de la release anterior mezcla familias.** [deducido] Una etiqueta CLI o desktop puede alterar el rango para notas CalVer (`.github/workflows/release.yml:45-62`).
6. **Dos entornos fijan Scrapling distinto.** [código] La verificación de scraping del backend no cubre automáticamente el sandbox (`pyproject.toml:52-57`, `Dockerfile.sandbox:170`).
7. **El número de modelos no equivale al de tarifas.** [código] Hay 47 entradas seleccionables en el manifiesto y 36 tarifas. Quince entradas no coinciden bajo su propio identificador de proveedor (`src/llms/manifest/models.json:2`, `src/llms/manifest/providers.json:2,822`, `src/llms/pricing_utils.py:231-259`).
8. **La documentación CLI está detrás de la fuente.** [web] [La guía](https://docs.langalpha.ai/cli/overview/) apunta a una RC. [código] `cli/package.json:3` y `cbe48e46d` ya señalan 0.1.0.
9. **La ausencia de cuotas comerciales no elimina límites técnicos.** [código] SSH impone 20 computadoras por usuario de forma predeterminada (`agent_config.yaml:105`, `src/server/services/ssh_computers.py:317-319`).
10. **La mayor subida en el harness incluye un traslado.** [deducido] La comparación por carpeta sobreestima desarrollo nuevo. El aumento de pruebas y la aceleración de desktop y helper se ven mejor en ventanas equivalentes (`af82486cd` y estadísticas de `409b90816` en C11).

## No verificado / no determinable

- [web] El origen, CDN, región AWS, generador, analítica, fuentes, scripts externos y flujo real de [login](https://platform.langalpha.ai/login) resultaron **no determinables** con las cargas permitidas de [inicio](https://langalpha.ai/), [precios](https://langalpha.ai/pricing), [descarga](https://langalpha.ai/download) y [docs](https://docs.langalpha.ai/). No se enviaron credenciales ni se probaron rutas alternativas.
- [web] Se inventarió la navegación publicada. Solo se pudo registrar el enlace del [comparador de roles](https://docs.langalpha.ai/compare/chief-of-staff-or-analyst/). La existencia de páginas fuera del menú, la paridad entre traducciones y el contenido íntegro de cada artículo no se verificaron. El estado de issues y PR se limita a las [listas](https://github.com/ginlix-ai/LangAlpha/issues) [abiertas](https://github.com/ginlix-ai/LangAlpha/pulls) observadas, sin comentarios privados, páginas adicionales ni histórico cerrado completo.
- [código] El análisis de `343894a9a` y `409b90816` es estático. No se leyó el archivo de secretos local, no se levantaron procesos de aplicación, no se ejecutaron tests, Kustomize, builds, migraciones, CI o LikeC4. Las propuestas C4 están contrastadas con la sintaxis local, sin compilación. No se inspeccionaron instaladores, registros privados, secretos configurados o el pipeline comercial.
- [deducido] No se atribuyeron autores sin identificador público inequívoco ni se vincularon cuentas a personas. Un commit de release no prueba la presencia de una función en un binario concreto. Tampoco se verificaron precios externos actuales, consumo facturado, capacidades de cuentas reales o herramientas que devolvería un servidor remoto. Las fuentes y sus límites figuran en A4, A5, C11 y C12.
- [código] El ámbito de dependencias es el de los manifiestos solicitados y el bloque Python del sandbox. Los locks proporcionan resoluciones directas, sin inventariar todo el árbol transitivo ni los paquetes de sistema. `env_vars` cubre los ficheros pedidos y ajustes complementarios identificados, no toda variable que una extensión externa pueda introducir. No hay un `data_routing.yaml` versionado en `343894a9a` que se pueda auditar.

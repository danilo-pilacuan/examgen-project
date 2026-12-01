---
id: handoff
tipo: Guide
type: Guide
title: Handoff entre sesiones
description: Punto de entrada de cada sesion; estado exacto donde se quedo el trabajo.
estado: vigente
dueno: rol:propietario
fecha: 2026-11-30
relaciona: [plan, ops-readme, RUN-016]
status: stable
sources: [{ id: copilot-instructions, resource: ../.github/copilot-instructions.md, title: copilot-instructions }]
---

> **Ultima actualizacion:** 2026-11-30 | **Rama:** fix/recipe-agent-boundaries | **Arbol:** fix figuras publicado (commit 7847920 en origin); fix sobre-muestreo pendiente de commit
>
> **Producto:** Generador de Exámenes en LaTeX propulsado por agentes de IA
> **Fase actual:** Escritura de tesis (etapa 15) - TRABAJO EN PROCESO
>
> **Trabajo reciente (2026-11-30, BUG-033 texto de figuras ilegible):**
> - Tras el fix de BUG-032 el propietario reporto "siguen sin verse las
>   letras". Causa raiz: sobre-muestreo - los PNG de cairosvg llegan a
>   19521 px y LaTeX los escala al ancho de columna, produciendo hasta
>   4681 DPI efectivos; los visores que re-muestrean pierden el texto fino.
> - Fix: reduccion LANCZOS en sitio de los 22 PNG de figures_svg con
>   scale = min(1.0, 600/dpi_efectivo, 6000/max(w,h)). DPI efectivo
>   post-fix: maximo 765, tipico 600. Sin cambios en thesis.tex.
> - Recompilado: 31 paginas, 2.1 MB, 0 smask, fuentes incrustadas; 23
>   recortes de figuras a 300 DPI verificados legibles con pymupdf.
> - Captura del visor de navegador imposible via tooling: el PDF se
>   renderiza en un embed nativo que Playwright no puede fotografiar
>   (capturas solidas oscuras). Verificacion visual pendiente del
>   propietario en su visor.
> - Defecto registrado en BUG-033 (estado corregido).
>
> **Trabajo reciente (2026-11-30, BUG-032 figuras en blanco):**
> - El propietario reporto figuras en blanco al abrir thesis.pdf en el
>   navegador. Causa raiz: PNG RGBA - pdflatex genera una entrada smask por
>   cada PNG RGBA y algunos visores de navegador la renderizan en blanco
>   (cairosvg produce alpha parcial, matplotlib alpha opaca).
> - Fix: aplanado RGBA->RGB sobre fondo blanco en sitio con PIL
>   (`bg.paste(im, mask=im.getchannel('A'))`) en 15 PNG de figures_svg y
>   31 de figures. Sin cambios en thesis.tex.
> - Recompilado: 31 paginas; pymupdf confirma 0 entradas smask en todo el
>   PDF. Render de paginas 16-19 y 29-30 verificado con figuras visibles.
> - Defecto registrado en BUG-032 (estado corregido; verificacion del
>   propietario pendiente). Commit `7847920` publicado en origin.
>
> **Trabajo reciente (2026-11-30, tesis):**
> - `thesis.tex` reescrito completo siguiendo estrictamente el template
>   `escrito/assets/Template_IEEE_MMIA_MSDS_USFQ/bare_jrnl.tex` (front matter
>   IEEE, `\title` despues de `\twocolumn` y antes de `\maketitle`, cuerpo en
>   dos columnas).
> - 18 diagramas mermaid renderizados a SVG con mmdc y convertidos a PNG
>   600 DPI (cairosvg) en `escrito/assets/Tesis_MVP_v1/figures_svg/`; los PNG
>   son los que LaTeX incluye (los SVG de mmdc llevan foreignObject y
>   pdflatex no puede cargarlos).
> - Compilacion verificada: pdflatex -> bibtex -> pdflatex x2; PDF final de
>   31 paginas, sin referencias sin resolver y sin overfull > 20pt (tablas
>   anchas reestructuradas a `@{}lX@{}` en tabularx y cabeceras acortadas).
> - Verificacion visual de paginas muestra con pymupdf (title page, TOC,
>   cuerpo dos columnas, tablas y figuras).
>
> **Estado del stack:**
> - 5 contenedores Up: exam_app, exam_frontend, exam_postgres_db, exam_latex_compiler, exam_embedding_service
> - Puertos: 39730 (frontend), 39731 (exam-app), 39732 (postgres), 39733 (latex), 39734 (embeddings)
> - BD: 8 materias, 318 chunks, 6 examenes
> - Login qa-r11 200, GET /subjects 200, embeddings dim 1024, compile 200
>
> **Instrucciones de uso:**
> La via canonica es `python levantar.py` o `python scripts/bring-up.py`
>
> **Documentos relevantes:**
> - Tesis: `escrito/assets/Tesis_MVP_v1/thesis.tex`
> - Template: `escrito/assets/Template_IEEE_MMIA_MSDS_USFQ/bare_jrnl.tex`
> - Evaluacion: `test/evaluation/README.md`
> - Informe implementacion: `docs/informe_implementacion.md`
> - ARCHITECTURE.md: arquitectura del sistema
>
> **Trabajo pendiente (prioridad alta):**
> - Ronda 1 de revision y correccion del documento
> - Verificacion de numeracion de paginas (max 22 antes de bibliografia)
> - Ronda 2 de revision
> - Ronda 3 de pulido final

**Gotchas de entorno para compilar la tesis (2026-11-30):**
- Regla de ingesta de PNG: DPI efectivo <= 600 y <= 6000 px por lado
  (scale = min(1.0, 600/dpi_efectivo, 6000/max(w,h)) con PIL/LANCZOS); un
  PNG incrustado a 4681 DPI efectivos pierde el texto en los visores.
- Rutas largas de Windows en figures_svg (g02 supera MAX_PATH): PIL exige
  el prefijo `\\?\` en Image.open/save; os.listdir funciona sin prefijo.
- El visor de PDF de VS Code / Electron renderiza en un embed nativo:
  Playwright devuelve capturas solidas oscuras y Snapshot <unchanged>; la
  verificacion del PDF se hace con pymupdf (rasterizado y recortes), no
  con capturas del navegador.
- MiKTeX no esta en PATH de shells nuevos: invocar con ruta completa
  `$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe` (y
  `bibtex.exe` de la misma carpeta). El aviso "you have not checked for
  MiKTeX updates" es inofensivo (exit code 1 pese a exito).
- mmdc (mermaid-cli) exige `-p puppeteer-config.json` con `--no-sandbox`;
  sin ese flag todos los renders fallan.
- cairosvg en Windows necesita el cairo nativo del runtime GTK4
  (wingtk.gvsbuild.GTK4): poner en PATH
  `%LOCALAPPDATA%\Microsoft\WinGet\Packages\wingtk.gvsbuild.GTK4_Microsoft.Winget.Source_8wekyb3d8bbwe\bin`
  para que encuentre `cairo-2.dll`.
- En IEEEtran USFQ, `\title{}` va DESPUES de `\twocolumn` y ANTES de
  `\maketitle`; si falta, error fatal "No \title given".
- Todo PNG que pdflatex incruste debe ser RGB (sin canal alpha): cualquier
  PNG RGBA produce una entrada smask en el PDF y varios visores de
  navegador la renderizan en blanco (BUG-032). Aplanar con PIL sobre
  fondo blanco antes de compilar; verificar con pymupdf que el PDF no
  tenga entradas smask.
- Tablas anchas en dos columnas: usar `@{}lX@{}` en tabularx (fusionar
  columnas angostas en una X) y `@{}` en los bordes de `tabular` para
  quitar `\tabcolsep`; acortar cabeceras en vez de reducir fuente.

## Que leer y en que orden

1. Este archivo (`project/handoff.md`).
2. `../../PROGRESS.md` (bitacora raiz).
3. `project/plan.md` (mapa de etapas) y el IMPL activo en `../implementations/`.
4. Para campanas de evaluacion: `../../test/evaluation/README.md` (doc viva del framework).

## Estado por donde se quedo

| Tema | Estado |
|---|---|
| Caso de uso central (materias, material, preguntas HITL, examenes, ZIP) | Verificado E2E (rondas 1-6; C2 PASS con PDF 5.4 MB real en ronda 6) |
| Framework de evaluacion (etapa 15) | Ejecutado: 102 runs reales (ronda base); set regenerado en ronda 11 (ingles, 82 runs); hiperparametros validados T gen=0.7, top_k=3, T eval=0.2 |
| BUG abiertos | Ronda 6: BUG-019 (HUMAN duplicado en checkpointer tras Retry), BUG-020 (indexacion sin limites/progreso/cancelacion, ~29 h para 8000 paginas), BUG-021 (persist=false persiste igualmente examen/PDFs/ZIP; re-confirmado en vivo 2 veces en ronda 12) con DEC-001/002/003 pendientes. Ronda 7: BUG-024 (sin cabeceras de seguridad nginx), BUG-025 (mensaje 401 enganoso en login). BUG-016 y BUG-018 RESUELTOS y verificados en ronda 6. Ronda 9: BUG-026 y BUG-027 -> `corregido` en ronda 12 (IMPL-029; pendiente verificado del propietario). Ronda 11: BUG-029 corregido y verificado en vivo (deps declaradas; 85 chunks) |
| Backlog P2/P3 | BL-008 verificado en browser (ronda 6); BL-010 Playwright suite EJECUTADO en ronda 10 (IMPL-027); demas P2/P3 pendientes |
| Etapa 01 (repos GitHub + CI) | Pendiente: repos locales listos, remotos no creados |
| Migracion a .ops | Hecha: `implementaciones/` eliminado; todo vive en `.ops/` (94 docs OKF). IMPL-020 queda `borrador` hasta la revision del propietario |
| Instruccionado del agente | Commit `166c71e` (sin publicar): copilot-instructions.md + skill ops-lifecycle + workflow validate.yml. Inconsistencia: el workflow referencia infra inexistente en este repo (tools/, mcp/, package.json raiz); fallaria al ejecutar en main |

## Trabajo pendiente (priorizado)

1. Verificado del propietario de RUN-016/QT-016/DEC-005 (exposicion publica: confirmar quick tunnel o pedir named tunnel/Tailscale) y de la recipe (RECIPE.md + scripts/bring-up.py); si se quiere URL estable, tunnel token propio (Modo B de RUN-016, nunca en el repo). Incluye el verificado de las 5 reglas duras 0A y del flag `--reuse-running` anadidos el 2026-11-09.
2. Verificado del propietario de QT-015/BUG-030/BUG-031 (ronda 15) y de los pendientes previos: QT-011/QT-012/QT-013/QT-014, IMPL-028/029/030, BUG-026/027/028/029 (corregidos) y hallazgo J1: revisar evidencia (QT/IMPL, test-plan, FINDINGS) y pasar a `verificado` donde corresponda.
3. Commit + push del meta-repo con el cambio de puerto del embedding-service (18081) hecho en la recuperacion de entorno del 2026-11-08.
4. Extension opcional de E03 a >= 4 repeticiones por clon (20 runs, ~35 min) si la tesis defiende H5 con sigma entre clones; con 2 repeticiones el sigma (1.311) no es concluyente.
5. Re-ejecutar una campana pequena (o la proxima ronda) para validar el juez in-run corregido (num_judged > 0) y, si se quiere juez post-hoc, anclar ventanas por run_id/thread_id en vez de ventanas de tiempo.
6. Decidir y fixear BUG-021 (persist=false persiste; re-confirmado en ronda 12) y BUG-019/020: requiere DEC-001/002/003 del propietario + codigo.
7. Fix menor BUG-025 (mensaje de login) y BUG-024 (cabeceras nginx + rebuild) (P2).
8. Purga del contenido huerfano del checkpointer al borrar hilo (P2; seguimiento separado, el listado ya no expone huerfanos).
9. Escrito de tesis, capitulo de experimentacion (usa `test/evaluation/` FINDINGS; sin codigo).
10. Comparativa cross-provider de modelos (P3; depende de acceso a otro modelo en el gateway).
11. Etapa 01: crear repos remotos + CI del meta-repo (P3; requiere codigo).
12. Resolver inconsistencia del instruccionado: validate.yml/copilot-instructions referencian infra DigitalMe ausente (tools/, mcp/, package.json raiz, AGENTS.md).

## Historial de sesiones

| Fecha | Alcance y resultado |
|---|---|
| 2026-10-26 (anterior) | Etapa 16 (QA ronda 4 scroll + nginx toggle) ejecutada y publicada; handoff estructurado |
| 2026-10-26 (actual) | Migracion de `implementaciones/` al arbol `.ops` (89 docs: 21 IMPL, 22 BL, 18 BUG, 3 REQ, plan, handoff, traceability, plantillas, READMEs); referencias externas actualizadas; carpeta original eliminada; sin codigo de producto |

Exam Generator: MVP de tesis USFQ para que un profesor genere examenes LaTeX por chat con agente LangGraph y HITL, con versiones con/sin respuestas. Monorepo con 6 submodulos. Estado actual: **RC2/develop** tras 5 rondas de QA (etapa 16 + ronda 5, 2026-10-26) y el framework de evaluacion del agente ejecutado (etapa 15, 102 runs reales, H1-H5 resueltas). Desarrollo congelado para pasar al escrito de la tesis.

## Que leer y en que orden

1. Este archivo (`project/handoff.md`).
2. `../../PROGRESS.md` (bitacora raiz).
3. `project/plan.md` (mapa de etapas) y el IMPL activo en `../implementations/`.
4. Para campanas de evaluacion: `../../test/evaluation/README.md` (doc viva del framework).

## Estado por donde se quedo

| Tema | Estado |
|---|---|
| Caso de uso central (materias, material, preguntas HITL, examenes, ZIP) | Verificado E2E (rondas 1-6; C2 PASS con PDF 5.4 MB real en ronda 6) |
| Framework de evaluacion (etapa 15) | Ejecutado: 102 runs reales (ronda base); set regenerado en ronda 11 (ingles, 82 runs); hiperparametros validados T gen=0.7, top_k=3, T eval=0.2 |
| BUG abiertos | Ronda 6: BUG-019 (HUMAN duplicado en checkpointer tras Retry), BUG-020 (indexacion sin limites/progreso/cancelacion, ~29 h para 8000 paginas), BUG-021 (persist=false persiste igualmente examen/PDFs/ZIP; re-confirmado en vivo 2 veces en ronda 12) con DEC-001/002/003 pendientes. Ronda 7: BUG-024 (sin cabeceras de seguridad nginx), BUG-025 (mensaje 401 enganoso en login). BUG-016 y BUG-018 RESUELTOS y verificados en ronda 6. Ronda 9: BUG-026 y BUG-027 -> `corregido` en ronda 12 (IMPL-029; pendiente verificado del propietario). Ronda 11: BUG-029 corregido y verificado en vivo (deps declaradas; 85 chunks) |
| Backlog P2/P3 | BL-008 verificado en browser (ronda 6); BL-010 Playwright suite EJECUTADO en ronda 10 (IMPL-027); demas P2/P3 pendientes |
| Etapa 01 (repos GitHub + CI) | Pendiente: repos locales listos, remotos no creados |
| Migracion a .ops | Hecha: `implementaciones/` eliminado; todo vive en `.ops/` (94 docs OKF). IMPL-020 queda `borrador` hasta la revision del propietario |
| Instruccionado del agente | Commit `166c71e` (sin publicar): copilot-instructions.md + skill ops-lifecycle + workflow validate.yml. Inconsistencia: el workflow referencia infra inexistente en este repo (tools/, mcp/, package.json raiz); fallaria al ejecutar en main |

## Trabajo pendiente (priorizado)

1. Verificado del propietario de RUN-016/QT-016/DEC-005 (exposicion
   publica: confirmar quick tunnel o pedir named tunnel/Tailscale) y de la
   recipe (RECIPE.md + scripts/bring-up.py); si se quiere URL estable,
   tunnel token propio (Modo B de RUN-016, nunca en el repo). Incluye el
   verificado de las 5 reglas duras 0A y del flag `--reuse-running`
   anadidos el 2026-11-09.
2. Verificado del propietario de QT-015/BUG-030/BUG-031 (ronda 15) y de los
   pendientes previos: QT-011/QT-012/QT-013/QT-014, IMPL-028/029/030,
   BUG-026/027/028/029 (corregidos) y hallazgo J1: revisar evidencia
   (QT/IMPL, test-plan, FINDINGS) y pasar a `verificado` donde corresponda.
3. Commit + push del meta-repo con el cambio de puerto del embedding-service
   (18081) hecho en la recuperacion de entorno del 2026-11-08.
4. Extension opcional de E03 a >= 4 repeticiones por clon (20 runs, ~35
   min) si la tesis defiende H5 con sigma entre clones; con 2 repeticiones
   el sigma (1.311) no es concluyente.
5. Re-ejecutar una campana pequena (o la proxima ronda) para validar el juez
   in-run corregido (num_judged > 0) y, si se quiere juez post-hoc, anclar
   ventanas por run_id/thread_id en vez de ventanas de tiempo.
6. Decidir y fixear BUG-021 (persist=false persiste; re-confirmado en ronda
   12) y BUG-019/020: requiere DEC-001/002/003 del propietario + codigo.
7. Fix menor BUG-025 (mensaje de login) y BUG-024 (cabeceras nginx + rebuild) (P2).
8. Purga del contenido huerfano del checkpointer al borrar hilo (P2; seguimiento separado,
   el listado ya no expone huerfanos).
9. Escrito de tesis, capitulo de experimentacion (usa `test/evaluation/` FINDINGS; sin codigo).
10. Comparativa cross-provider de modelos (P3; depende de acceso a otro modelo en el gateway).
11. Etapa 01: crear repos remotos + CI del meta-repo (P3; requiere codigo).
12. Resolver inconsistencia del instruccionado: validate.yml/copilot-instructions referencian infra DigitalMe ausente (tools/, mcp/, package.json raiz, AGENTS.md).

## Gotchas que NO hay que redescubrir

- PowerShell no soporta `&&` -> usar `;` o if-checks.
- Scripts creados en Windows llevan CRLF; `sh` de alpine los rechaza -> `dos2unix`.
- La consola Windows es cp1252: leer archivos UTF-8 con `view` o Python, no `Get-Content`.
- Los fixes de nginx y la config van horneados en la imagen -> rebuild Docker tras tocarlos.
- El routing nginx por `Accept` exige probar TODOS los metodos HTTP de cada prefijo (BUG-017b).
- Framework: dry-run contamina la BD real con stubs; nunca mezclar modos sin re-indexar (`test/evaluation/src/_reindex_real.py`). El judge usa `max_tokens=2000` (el gateway consume reasoning tokens). La latencia bimodal del gateway es efecto de carga, no causal. Si un dry-run toca la BD real: purgar en orden FK (generated_questions -> material_chunks -> subjects); varios `psql -c "A; B"` corren en UNA transaccion (usar flags `-c` separados). Extractores docx/pptx fallan POR ARCHIVO (warning en log de exam_app) y el endpoint responde 400 solo si TODOS fallan; la validacion va antes del borrado, asi que `clear=true` no pierde chunks. Leer JSON de la API desde PowerShell 5.1 muestra UTF-8 como mojibake (cp1252): verificar siempre con cliente Python o regex en BD antes de abrir un BUG.
- Juez de faithfulness: `judge_faithfulness` descarta en silencio registros con statement vacio; pasar SIEMPRE registros correlacionados (`_correlate_statements(retrieval_records, item_records)`), igual que hace rag_metrics (hallazgo J1, corregido en 3827e4d).
- Alineacion de filas de auditoria (llm_responses) a runs: NO usar ventanas por timestamp para aparear statement<->chunks; hay +-1 fila de deriva (llamadas que cruzan la frontera del run). Para juez post-hoc futuro, anclar por thread_id/run_id. El conteo fiable por run vive en `metrics.cost.latency_by_node_ms.generator.count` (fallback `state_digest.total_llm_calls`, que cuenta generador+evaluador).
- `total_llm_calls` (16) != llamadas de generador (8): cuenta generador+evaluador; no usarlo como ventana de generador.
- vue-i18n: todo placeholder de una clave exige su objeto de parametros en la
  llamada t(); faltantes renderizan cadena vacia sin error visible (BUG-030).
- Generacion de examenes: los logs de nginx/uvicorn NO muestran el POST hasta
  que responde (2-4 min con LLM); diagnosticar por el boton del form, no por logs.
- `docker compose up -d --build frontend` devuelve exit 1 cosmico por stderr de
  docker en PowerShell; verificar con `docker ps` + curl 200, no con exit code.
- git push desde PowerShell lanza NativeCommandError por stderr: es cosmético; verificar con `git ls-remote`.
- quick tunnel de cloudflared muere con su contenedor: la URL trycloudflare.com no es reutilizable ni sobrevive a un restart de Docker; para URL estable hace falta tunnel token propio (RUN-016 Modo B).

## Historial de sesiones

| Fecha | Alcance y resultado |
|---|---|
| 2026-10-26 (anterior) | Etapa 16 (QA ronda 4 scroll + nginx toggle) ejecutada y publicada; handoff estructurado |
| 2026-10-26 (actual) | Migracion de `implementaciones/` al arbol `.ops` (89 docs: 21 IMPL, 22 BL, 18 BUG, 3 REQ, plan, handoff, traceability, plantillas, READMEs); referencias externas actualizadas; carpeta original eliminada; sin codigo de producto |
| 2026-10-26 (ronda 5) | Commit `166c71e` instruccionado agente (sin publicar); QA ronda 5 API: routing nginx, auth, aislamiento, 422, generacion E2E banco vacio (16 llamadas LLM, zip OK), DELETE pregunta, BUG-017b re-verificado; BUG-018 abierto (blueprint acepta campos extra en silencio; num_versions OK anidado en metadata); IMPL-021 + C16-C20 en test-plan; sondas DB purgadas |
| 2026-10-26 (informe) | Commits `166c71e` y `2155694` publicados en origin; creado `docs/informe_implementacion.md` (informe de implementacion para tesis/defensa: arquitectura, 2 loops, 15 tools, RAG, seguridad, campana 102 runs con H1-H5, 5 rondas QA, metricas de escala, guion de defensa; 4 diagramas mermaid) |
| 2026-10-26 (RC3) | Tag `RC2` + rama `RC3/develop` creados y publicados en los 7 repos; IMPL-022: BUG-018 resuelto (ConfigDict extra=forbid en ExamBlueprint), BUG-016 resuelto (retry 401 con token de localStorage en apiFetch), BL-008 RFC-10 (mvp_active_subject en localStorage) y RFC-11 (loadThread append tras Retry); frontend build + vue-tsc OK; verificacion browser pendiente del propietario |
| 2026-10-27 (ronda 6) | Certificacion RC3 ejecutada (IMPL-023): BUG-018 verificado via nginx (raiz 422, metadata 200 num_versions=2), RFC-10 PASS (reload conserva materia), RFC-11 PASS (abort+Retry rehidrata sin duplicar contenido), BUG-016 PASS (3 restarts, 0 401), C2 PASS (PDF 5.4 MB, 211 chunks, RAG OK), R1/R2/R4/R5/R6 PASS; hallazgos BUG-019/020/021 documentados con DEC-001/002/003 abiertas; .ops actualizado (test-plan, traceability, READMEs, handoff) |
| 2026-10-27 (ronda 7) | Recertificacion funcional (Playwright) + integracion (API/nginx/BD) sin unitarias, a pedido del propietario (IMPL-024). Bug reportado "no veo conversaciones pasadas" = BUG-023: listado de hilos solo en `localStorage['mvp_chat_threads']` (`useThreadId.ts`), mismo navegador PASS, storage limpio/otro navegador -> sidebar vacia con hilos en BD; fix en BL-017. BUG-022 critico: B lee y escribe hilos de A (history/stream/invoke sin ownership; evidencia API + visual con tercer usuario). BUG-024 (cabeceras nginx) y BUG-025 (mensaje 401 login) nuevos. C25-C40: 11 PASS/3 FAIL/2 nota; QT-007, DEC-004, IMPL-024, test-plan, traceability, BL-017 re-elevado; limpieza: materia "QA R7 UI Temp" y usuario qa-r7-ui-temp borrados, hilos de control conservados como evidencia |
| 2026-10-27 (ronda 8) | Fix DEC-004 (a extendida por el propietario) implementado y verificado (IMPL-025/BL-017/QT-008): tabla `chat_threads` (migracion b8c9d0e1f2a3 aplicada en contenedor), threads_service.py con register_or_adopt (nunca reasigna id ajeno) + require_owned_thread, endpoints GET/PATCH/DELETE /api/chat/threads, ownership 403 en history/stream/invoke; frontend: useThreadId server-backed, ThreadSidebar con badges (ultima materia + contador), ChatPanel/ChatView/auth ajustados, i18n es/en. Verificacion: scripts/verify-threads-r8.ps1 12/12 PASS (B sobre hilo de A: history/write/rename/delete = 403; listado aislado; 401 sin token) + Playwright PASS (reload conserva conversacion, badges "QA R7 Recert"+"4", delete con chat_threads=0). Docker rebuild del frontend detecto y corrigio TS2349 (shadowing `t` de useI18n en v-for; el tsc local no lo atrapa - vue-tsc de Docker es la puerta). Usuarios qa-r8-a/b y sus hilos purgados. BUG-022/023 -> `corregido`; DEC-004 -> `tomada`; pendiente push de 4 repos y verificado del propietario |
| 2026-10-27 (ronda 8 anexo UX) | A pedido del propietario, el detalle del Banco de Preguntas se movio de un bloque al final de la lista a un acordeon inline (C54): columna chevron, filas con role=button/tabindex/aria-expanded, tr.detail-row bajo la fila pulsada, cierre por X o segundo clic, seleccion unica, auto-scroll suave (function ref setDetailRow: un ref de plantilla en v-for es array y rompia scrollIntoView), hover/focus-visible, i18n es/en; se elimino un bloque de detalle duplicado tras la tabla. Playwright (qa-r7, 200 preguntas): expandir/cerrar/switch/teclado/hover PASS, 0 errores de consola; docker compose build frontend + up (bundle BankView-B0_gczOs.js). Pendiente: commit + push frontend/meta |
| 2026-10-27 (ronda 9) | Recertificacion QA + certificacion de examenes ejecutadas (IMPL-026/QT-009, mandato del propietario, agente como verificador humano en Playwright): F1-F13 PASS, F9 PASS con BUG-026 (chips 0/0 hasta re-seleccionar asunto tras login/Activate), F14 registra BUG-025 vivo; I1/I2/I3/I5/I6/I8/I9 PASS (401, ownership 403, guardrail verificadas, auth, aislamiento, HEAD, CRUD hilos), I4 FAIL conocido (BUG-024); E1-E4 PASS con nota (QA_R9_Cert 3/4 items tras 1 rechazo difficulty_mismatch; ZIP 175KB; PDFs HEAD 200; propietario ok; `indexed_chunks_count:0` anomalo), E5 FAIL -> BUG-027 (materia 0 chunks/0 preguntas publica 2 genericas "Sahara Desert" y persiste examen+ZIP+PDFs; regression C6/BUG-004). Purga: materia QA R9 Recert, examen QA_R9_Empty (BD+4 archivos) y 2 preguntas eliminadas; conservados QA_R9_Cert y hilo 57a386a2. .ops actualizado (test-plan, QT-009, IMPL-026, traceability, README, BUG-026/027, handoff); pendiente commit+push |
| 2026-10-28 (ronda 10) | Framework e2e versionado + contrato de idioma ejecutados (IMPL-027/QT-010/BL-010): suite Playwright en `projects/frontend/e2e` (config + helpers + 3 specs = 15 tests) 15/15 PASS contra Docker (3 corridas); prompts de generacion/evaluacion/verificacion exigen ENGLISH (evaluator rechaza con language_not_english), exam-app reconstruido y verificado en contenedor; E1-EN PASS: QA_R10_English_Gen (materia Eva, material RAG en espanol) con 3 items 100% en ingles + PDFs/ZIP en /app/output; L2 informativo detecta banco heredado en espanol -> BUG-028 (933/1239; decision del propietario). Cuenta qa-r10@usfq.test creada en BD (hash pbkdf2 del backend). .ops actualizado (test-plan ronda 10, QT-010, IMPL-027, traceability, BL-010, qa README, BUG-028, handoff). Commits publicados: meta 0435f6c, agents-backend ea24a81, frontend 40ebdba |
| 2026-10-28 (ronda 11) | Recertificacion + BD desde cero + ingles e2e + set de metricas regenerado (IMPL-028/QT-011, mandato del propietario, agente con derecho HITL): BD drop + alembic head b8c9d0e1f2a3; 12 preguntas nuevas en ingles via pipeline real (2 materias x 6), revision humana 12/12 APROBADAS y verified_by_human=true via PUT /questions/{id}/verification; falso positivo mojibake (beta/por) descartado con cliente Python + regex BD (artefacto cp1252 de PS 5.1). Suite 15/15 PASS (10.8 s) con qa-r11 y L2 estricto. 2 examenes de control en ingles (qa11_control_db/econ) con PDFs + ZIP. subjects.yaml/experiments.yaml regenerados (ingles, 82 runs), raws r10 archivadas, smoke dry-run OK + purga de su polucion, campana REAL lanzada en background (E04->E03->E01->E02). BUG-028 -> corregido (opcion c: purga). BUG-029 nuevo (deps docx/pptx; chunks se conservan tras 400). .ops actualizado (test-plan ronda 11, QT-011, IMPL-028, traceability, READMEs, BUG-028/029, handoff, PROGRESS). Commits publicados: meta eeb6df3 (3 commits de la ronda), frontend 3b45000 |
| 2026-10-28 (ronda 11 - cierre) | Campana 82/82 COMPLETADA (0 fallidos, exit 0; E04 18, E03 10, E01 27, E02 27; resume SKIP de las corridas de verificacion en vivo). BUG-029 corregido: deps declaradas (core f0fc306, exam-app 2fd4491), imagen reconstruida, repro en vivo 200/200/200 (4 docx + 40 pptx + 85 chunks reindex) con scripts/qa_r11_docx_index.py; commits ae940e2/d89ec30/41d368c/dc698ca publicados. Hallazgo J1: juez in-run num_judged=0 en 82/82 (retrieval sin correlacionar); corregido en harness.py + windowing de judge_experiment.py reforzado (commit 3827e4d); juez post-hoc ABORTADO por deriva de +-1 fila en ventanas de tiempo (E04 79 vs 80; E01 213 vs 214). Agregados + reportes + FINDINGS regenerados con numeros r11 (commit 9e6bd6c): E01 T=0.3 domina eficiencia/alineacion (aprobacion 1.000) con T=0.7 mejor robustez entre clones; E02 k=8 dominado, k=3 y k=1 empatan alineacion 0.986; E03 sigma entre clones 1.311 con 2 repeticiones (H5 no concluyente; extension a >=4 recomendada); E04 aprobacion insensible a T evaluador, T=0.2 mas eficiente. Ingles de campana verificado: 621 items escaneados (scripts/qa_r11_english_check.py), 0 cuerpos en espanol, 13/621 nombres propios/glosas del material, 3/621 subtopic con eco del temario, 5 rechazos language_not_english por el evaluador (defensa activa). Pendiente: verificado del propietario (QT-011/IMPL-028/BUG-028/BUG-029/J1) |
| 2026-11-05 (tercera revision) | Analisis de Requisitos/tercera_revision_Felipe.md -> Requisitos/tercera_revision_items.md (A1-A4, B1-B2, C1-C5); el propietario aprobo A1 y A2 (extendido). Implementado en 4 submodulos: A1 verified_at (migracion c9d0e1f2a3b4, sellado en bank/service.py con _utcnow, DTOs exam-app, 2 columnas de fecha en BankView) y A2 extendido (allowed_question_types en ExamBlueprint con rechazo de lista vacia, planner con filtro por Bloom + fallback, checkboxes + panel avanzado de distribucion custom y retrieval en ExamsView, i18n EN/ES). Validacion estatica verde: tsc, vue-tsc (corrigio 2x TS1345 en ExamsView), vite build 4.74 s, py_compile 7 archivos, AST checks, caso de rechazo (lista vacia -> ValidationError), dedup, fallback del planner, head unico de Alembic. Docs .ops: BL-023, IMPL-030, QT-014 + indexes/traceability/READMEs. Commits publicados en origin RC3/develop: core e4f8ea5 + 5c53ca0, exam-app c38f871, agents-backend 57209b1, frontend fd6595a + ffaaada, meta e968a41. Pendiente: verificacion en navegador (rebuild Docker + alembic upgrade head) y suite e2e, del propietario |
| 2026-11-06 (ronda 15) | Feedback ronda 2 de la tercera revision (mandato del propietario: Bloom no select y blueprint por tema) implementado frontend-only (IMPL-031/BL-024): checkbox groups de Bloom (6 niveles) y dificultad (3) con distribucion uniforme (levelsToDist, resto a la primera clave) y selectores numericos por tema real del banco (0-50, topics por watch de activeSubjectId) convertidos a topics_weight (applyTopicCounts, fallback general 1.0); removidos presets y grids de peso custom; i18n EN/ES (7 claves nuevas, 3 removidas). BUG-030 detectado y corregido: interpolacion i18n sin {sum,total} -> hint "(of )"; fix en template + generate(), rebuild y hint "(of 10)" verificado. QA Playwright (materia Economia Aplicada - QA11): rechazo suma 60 > total 10 con 0 llamadas API; E2E real total 2 / Econometrics 2 / 3 niveles Bloom desmarcados -> POST 200 tras ~4 min, examen con ZIP. Docs .ops: BL-024, IMPL-031, QT-015, BUG-030 + indexes/traceability/handoff/PROGRESS. Pendiente: commit + push del submodulo frontend; verificado del propietario |
| 2026-11-08 (recuperacion entorno) | Las imagenes y contenedores Docker del stack desaparecieron del host; se reconstruyeron con `docker compose -f docker/docker-compose.yml up -d --build` (pgvector, latex-compiler, embedding-service, exam-app, frontend) + open-webui con perfil legacy. El volumen `docker_postgres_data` sobrevivio: BD completa conservada (8 materias, 318 chunks, 647 preguntas, 5 examenes, alembic head c9d0e1f2a3b4, cuenta qa-r11), no fue necesario re-seed; data/inputs y data/agent_outputs intactos (894 archivos). Un proceso ajeno (React Native dev server, node C:\dev\trigger-hub) ocupa el puerto host 8081 -> el embedding-service se remapeo a 18081:8081 en docker/docker-compose.yml (lado contenedor sin cambios; scripts en host: EMBEDDING_URL=http://localhost:18081/v1/embeddings). Verificacion: health 200 en los 6 contenedores, login qa-r11 200, GET /subjects 200, POST /v1/embeddings 200, flujo completo POST /exams/generate 200 en ~3 min (2 preguntas multiple_choice aprobadas, 0 rechazos, 4 llamadas LLM, persist saved=2, Rebuild_Check_1 PDFs + ZIP creados y servidos por nginx 200). Pendiente: commit + push del cambio de puerto en el meta-repo |
| 2026-11-25 (tunnel levantado) | El propietario noto que el tunel cloudflared no estaba: correcto, el servicio `tunnel` es opt-in (perfil `tunnel`) y `docker compose up -d` plano no lo levanta; solo `levantar.py`/`bring-up.py` (paso 5) lo incluyen. Levantado con `docker compose -f docker/docker-compose.yml -p exam_gen --profile tunnel up -d tunnel`: URL efimera obtenida de los logs y verificada desde fuera (SPA 200, /subjects con Accept JSON 401). 6 contenedores Up incluido exam_tunnel. Recordatorio para el propietario: usar `python levantar.py` para el ciclo completo; teardown completo con `... -p exam_gen --profile tunnel down` |
| 2026-11-25 (renombrar stack a exam_gen) | El propietario actualizo `.env` y pidio renombrar el proyecto compose (aparecia como `docker`, el nombre de la carpeta). Clave `name: exam_gen` anadida al compose y `-p exam_gen` explicito en bring-up.py (invocaciones up/tunnel y mensajes de teardown) y en RECIPE. Migracion de volumenes antes del rename para no perder la BD: docker_postgres_data -> exam_gen_postgres_data y docker_open_webui_data -> exam_gen_open_webui_data (copias 1:1 con cp -a en contenedor efimero; 76.6M). Stack levantado con el .env nuevo: 5 contenedores Up, exam_app healthy, proyecto confirmado `exam_gen`, red `exam_gen_default`, BD intacta (8 materias / 318 chunks / 6 examenes), smoke completo 200 (health, login, subjects, embeddings dim 1024, latex compile). Los volumenes docker_* antiguos se conservan como respaldo hasta que el propietario confirme su eliminacion. Commits: meta (rename+bring-up+RECIPE+docs) |
| 2026-11-25 (cierre migracion: puertos 3973X) | Segunda mitad de la sesion de migracion: todos los puertos host movidos al rango dedicado 3973X (frontend 39730, exam-app 39731, postgres 39732, latex-compiler 39733, embedding-service 39734, open-webui 39735 legacy, vite dev 39736) por ser maquina multiusuario con multiples stacks Docker. Lado contenedor y red compose sin cambios. Referencias actualizadas en compose, .env, scripts host, submodulos (core config embedding_url/openwebui, exam-app cors, frontend entrypoint/vite/e2e/env.development, agents-backend links /output), docs y .ops. Stack recreado y smoke verificado en puertos nuevos: health 200, login 200, subjects 200 (8), embeddings 200 dim 1024, compile 200. Commits: meta 10c8d9d (incluye untrack de 10 PDFs generados), core 749b1a4, exam-app 362d1c8, frontend 408bbde, agents-backend f5074d3. Todos los commits (meta + 4 submodulos) PENDIENTES de push: el entorno nuevo no tiene credenciales GitHub |
| 2026-11-25 (migracion Windows -> Linux) | Reinstalacion completa del entorno tras migrar de Windows a Linux: `.venv` de Windows (Scripts/, pyvenv.cfg apuntando a C:\USFQ) y `projects/frontend/node_modules` de Windows (esbuild.exe, rollup win32) eliminados y recreados: python 3.14.4 venv nueva + `pip install -r requirements.txt` (imports core OK), `npm ci` en frontend + `npm rebuild esbuild` (binario linux-x64 verificado). Imagenes del stack reconstruidas (`docker compose build`) y stack levantado: 5 contenedores Up (exam_app healthy, exam_frontend, exam_postgres_db, exam_latex_compiler, exam_embedding_service); tunnel/open_webui no levantados (opt-in). El volumen `docker_postgres_data` sobrevivio a la migracion: BD completa conservada (8 materias, 318 chunks, 6 examenes, cuenta qa-r11), no fue necesario re-seed. Puertos host 5432 y 8080 ocupados por otros proyectos locales (automation-core: postgres en 5432, caddy en 8080) -> postgres remapeado a 15436:5432 y latex-compiler a 15437:8080 en docker/docker-compose.yml (lado contenedor sin cambios); `.env` actualizado (LATEX_COMPILER_URL=http://localhost:15437/compile). Smoke verificado: /health 200, frontend 200, login qa-r11 200, GET /subjects 200 (8 materias), POST /v1/embeddings 200 (dim 1024), POST /compile 200 con PDF valido servido por el volumen compartido data/agent_outputs. Commit 3ab2f11 (remap puertos) en rama fix/recipe-agent-boundaries, PENDIENTE de push: el entorno nuevo no tiene credenciales GitHub (gh no autenticado, sin credential helper); el propietario debe autenticarse y hacer `git push origin fix/recipe-agent-boundaries` |
| 2026-11-09 (exposicion publica) | Pedido del propietario: exponer el stack al internet; comparados Tailscale Funnel y cloudflared; elegido cloudflared quick tunnel (0 credenciales, 1 comando docker, URL aleatoria efimera) - RUN-016 ejecutado en vivo: contenedor `exam_tunnel` (cloudflare/cloudflared:latest) -> http://host.docker.internal:3000; verificacion E2E real via URL publica: SPA 200, /subjects 401 sin token (la auth JWT se mantiene atravesando el tunel), login 200 con cuenta de prueba, GET /subjects 200 con 8 materias, WebSocket wss://.../ws OPEN (101). Ademas: RECIPE.md (entrada para cualquier agente: clone del repo principal, submodulos, secretos, stack, tunel) + scripts/bring-up.py (Python 3.7+, solo stdlib; una script para cualquier SO; bootstrap de interprete portable temporal si falta Python) probada E2E en vivo x2 (Python del host 3.14 y portable 3.12.8 desde %TEMP%) con URL nueva impresa y verificada desde fuera; .env solo pide OPENAI_API_KEY (AUTH_SECRET se genera). Documentacion: .ops/operations/ bootstrappeado (README, runbooks.md, RUN-016 estado probado, recipe-levantamiento.md agnostica a credenciales con $TUNNEL_TOKEN como placeholder), DEC-005 abierta (propietario confirma o pide named/tailscale), QT-016 aprobada con caso adversarial 401, handoff+PROGRESS actualizados. Gotchas nuevos: winget y curl.exe a GitHub releases devolvieron 504 en esta red -> docker pull cloudflare/cloudflared:latest funciona; quick tunnel muere con el contenedor (URL no reutilizable); `docker logs 2>&1` dispara NativeCommandError en PS 5.1 (usar `cmd /c`); `catch [HttpResponseException]` no existe en PS 5.1. Pendiente: verificado del propietario en DEC-005, alta de TUNNEL_TOKEN propio si se quiere URL estable |
| 2026-11-09 (endurecimiento recipe) | Experimento del propietario: agente externo (Hermes, clon WSL) con RECIPE.md no logro instalar y derivo a ~20 comandos exploratorios (docker ausente en distro WSL sin integracion, debatio reusar vs re-desplegar, copio .env de otro clon, declaro verde sin exit 0 de la script). Cambios: RECIPE.md con 5 reglas duras (0A: sin exploracion - primera accion = ejecutar la script; ejecutar donde `docker version` responda sin depurar interop WSL; deteccion obligatoria de stack en marcha con arbol mismo-checkout/otro-checkout/parcial; secretos jamas se copian ni leen entre checkouts; exit 0 + lineas OK como unico veredicto), troubleshooting nuevo (vsock, puertos ocupados, stack ajeno, submodulos desviados) y requirements sin parseo de `docker ps`. scripts/bring-up.py: deteccion de stack por labels compose (config_files), aborto si el stack sale de otro checkout salvo `--reuse-running`, paso 6 de verificacion de 6 submodulos en SHAs fijados (rechaza +, -, U). Validado en vivo: py_compile verde, ejecucion real contra stack de este checkout (deteccion + smoke + 6 submodulos OK), simulacion de checkout ajeno (abort exit 1 con mensaje accionario), --reuse-running adopta sin tocar. .ops actualizado (recipe-levantamiento, handoff, PROGRESS). Pendiente: commit + push, verificado del propietario de las reglas 0A |
| 2026-11-12 (launcher + tunel compose) | Dos mejoras del recipe en la rama `fix/recipe-agent-boundaries` (PR #4): (1) launcher raiz `levantar.py` (delega en `scripts/bring-up.py` via runpy, conserva `--no-tunnel`/`--reuse-running`), infra re-levantada en vivo con URL nueva verificada desde fuera (commit 80c7b05). (2) `exam_tunnel` migrado de `docker run` a servicio compose `tunnel` con perfil opt-in `tunnel` en docker-compose.yml: va por la red compose al alias `exam-frontend` (fuera `host.docker.internal` y el `--add-host` de Linux; puerto host deja de importar), `container_name: exam_tunnel` preservado, servicio sin prefijo `exam_` para no contaminar la deteccion de stack; `step5_tunnel` de bring-up.py usa `compose --profile tunnel up -d tunnel`. Docs sincronizados (RECIPE 5/6/0A/troubleshooting, exposicion-internet, RUN-016, recipe-levantamiento). Verificado en vivo x2: URL nueva impresa, `/` 200 y `/subjects` Accept JSON 401 desde fuera; teardown con perfil baja tunel + stack. Pendiente: merge del PR #4, verificado del propietario, DEC-005 (URL estable) |
| 2026-11-12 (graficos modo usuario) | A pedido del propietario: `docs/graphs.md` reescrito para describir el sistema solo en modo usuario - eliminados OpenWebUI/frontend legacy (nodo webui, aristas, interfaz /v1 compat, seccion batch) y reformulado el "batch" como lo que realmente es: el pipeline de examenes invocado desde el chat via `generate_exam_pdf` tras confirmacion HITL (fiel a exam_pipeline/graph.py); el harness de evaluacion se conserva como vista de tesis (Level 4). Nuevo `docs/graphs_tesis.md` (documento de tesis): 4 diagramas simples en espanol sin diacriticos (contexto, arquitectura simplificada, bucle del agente con HITL, de chat a PDF) con recomendacion de incluir solo 2 en la tesis. Validacion: 30 bloques mermaid de ambos docs renderizados con mermaid-cli, 0 fallos. Docs .ops sincronizados (architecture/graphs.md + README, handoff, PROGRESS). Pendiente: commit + push, verificado del propietario |
---
id: handoff
tipo: Guide
type: Guide
title: Handoff entre sesiones
description: Punto de entrada de cada sesion; estado exacto donde se quedo el trabajo.
estado: vigente
dueno: rol:propietario
fecha: 2026-11-12
relaciona: [plan, ops-readme, RUN-016]
status: stable
sources: [{ id: copilot-instructions, resource: ../.github/copilot-instructions.md, title: copilot-instructions }]
---

> **Ultima actualizacion:** 2026-11-25 (cuarta entrada del dia: tunel
> cloudflared levantado (era opt-in y un `compose up` plano no lo
> incluye - por eso no estaba); URL publica verificada desde fuera:
> `/` -> 200 y `/subjects` con Accept JSON -> 401 (auth OK). Recordar:
> la via canonica es `python levantar.py`, que ejecuta los 6 pasos de
> bring-up.py incluido el tunel; la URL del quick tunnel es efimera
> (cambia en cada levantamiento; estable solo con TUNNEL_TOKEN propio,
> RUN-016 Modo B / DEC-005 abierta). Tercera entrada del dia: stack
> renombrado de proyecto compose `docker` a **`exam_gen`** (clave `name:`
> en docker/docker-compose.yml + `-p exam_gen` en bring-up.py). Volumenes
> migrados 1:1 antes del rename para no perder la BD:
> `docker_postgres_data -> exam_gen_postgres_data` y
> `docker_open_webui_data -> exam_gen_open_webui_data` (copias verificadas,
> 76.6M, 8 materias / 318 chunks / 6 examenes intactos, login+subjects 200,
> embeddings 200 dim 1024, latex compile 200). Contenedores y puertos host
> sin cambios (39730-39734). Red ahora es `exam_gen_default`. Stack
> levantado con el .env actualizado por el propietario. Segunda entrada del TODOS los
> puertos host del stack movidos al rango dedicado 3973X - maquina
> multiusuario con multiples stacks Docker, los puertos comunes suelen estar
> ocupados. Mapa nuevo: frontend 39730, exam-app 39731, postgres 39732,
> latex-compiler 39733, embedding-service 39734, open-webui 39735 (legacy),
> vite dev 39736. Lado contenedor y red compose SIN cambios; nginx sigue
> llegando a exam-app por nombre de servicio. Referencias actualizadas en:
> docker/docker-compose.yml, .env (DATABASE_URL, LATEX_COMPILER_URL),
> scripts (bring-up, qa_r11_docx_index, test_exportar_preguntas,
> verify-threads-r8), submodulos core (config.py: embedding_url 39734,
> openwebui_public_url 39730), exam-app (cors 39730/39736), frontend
> (entrypoint.sh, vite.config, .env.development, e2e/helpers,
> playwright.config, bug026.spec) y agents-backend (links de descarga
> /output 39731), mas docs (RECIPE, ARCHITECTURE, readme, informe_avance,
> plan-frontendChatEmbebido) y .ops (QT-009, IMPL-008/024/026, BUG-024/030/031,
> strategy). Stack recreado y verificado en los puertos nuevos: /health 200,
> frontend 200, login qa-r11 200, GET /subjects 200 via nginx con Accept
> JSON (8 materias), POST /v1/embeddings 200 (dim 1024), POST /compile 200.
> Commits: meta 10c8d9d (+ untrack de 10 PDFs generados en data/agent_outputs,
> gitignored desde 58a1db7); core 749b1a4, exam-app 362d1c8, frontend 408bbde,
> agents-backend f5074d3. TODOS pendientes de push: sin credenciales GitHub en el entorno nuevo (gh sin autenticar).
> Primera entrada del dia (migracion Windows -> Linux): `.venv` y
> `projects/frontend/node_modules` de Windows eliminados y recreados
> para Linux (python 3.14.4 + requirements.txt; `npm ci` en frontend, esbuild
> rebuilt). Imagenes del stack reconstruidas. El volumen
> `docker_postgres_data` sobrevivio: BD completa conservada
> (8 materias, 318 chunks, 6 examenes, cuenta qa-r11). Remapeo intermedio
> 15436/15437 ya superado por el rango 3973X definitivo.
> Entrada anterior 2026-11-12 (tercera entrada del dia: reescritura
> de `docs/graphs.md` para describir el sistema solo en modo usuario - sin
> OpenWebUI legacy ni lenguaje de batch; el pipeline de examenes queda
> documentado como lo que es: la herramienta `generate_exam_pdf` invocada
> desde el chat tras confirmacion HITL de nombre y versiones. Nuevo
> `docs/graphs_tesis.md`: 4 diagramas simples y legibles en espanol para el
> documento de tesis, con recomendacion de usar solo 1 y 3. 30 bloques
> mermaid validados con mermaid-cli, 0 fallos. `.ops/architecture/graphs.md`
> y README sincronizados. Segunda entrada del dia: `exam_tunnel`
> es ahora un **servicio compose** `tunnel` con perfil opt-in `tunnel` en
> `docker/docker-compose.yml`: mismo ciclo de vida que el stack, va por la
> red compose al alias `exam-frontend` (sin `host.docker.internal` ni
> `--add-host` de Linux; el puerto host del frontend deja de importar),
> `container_name: exam_tunnel` preservado. `bring-up.py`/`levantar.py`
> lo levantan con `compose --profile tunnel up -d tunnel`; teardown:
> `compose --profile tunnel down` (probado: baja tunel + stack). Verificado
> en vivo: URL nueva `https://undergraduate-workstation-projects-toe
> .trycloudflare.com`, `/` -> 200 y `/subjects` con Accept JSON -> 401
> desde fuera. Primera entrada del dia: launcher raiz `levantar.py` que
> delega en `scripts/bring-up.py` via runpy conservando los flags
> `--no-tunnel` y `--reuse-running`; una sola fuente de verdad. La URL del
> quick tunnel es efimera: cambia en cada levantamiento; estable solo con
> `TUNNEL_TOKEN` propio - RUN-016 Modo B, DEC-005 abierta) | **Rama:**
> `fix/recipe-agent-boundaries` (PR #4 abierto hacia main) | **Arbol:**
> stack exam_* corriendo desde este checkout (5 contenedores Up tras la
> migracion a Linux, sin tunnel/open_webui: exam_app, exam_frontend,
> exam_postgres_db, exam_latex_compiler, exam_embedding_service;
> teardown con `docker compose -f docker/docker-compose.yml down`);
> `docs/graphs_extenso.md` sin trackear (ajeno a este trabajo, no
> commitear).
>
> **Sesion anterior:** 2026-11-09 (endurecimiento del recipe tras
> experimento con agente externo: `RECIPE.md` con 5 reglas duras en
> seccion 0A, `scripts/bring-up.py` detecta contenedores exam_* por
> labels de compose y aborta si salen de otro checkout salvo
> `--reuse-running`, verifica los 6 submodulos en SHAs fijados en paso 6;
> commit b5e9d71 y PR #4 abierto hacia main). Anterior: 2026-11-05 (tercera revision Felipe: A1 fechas de
> verificacion + A2 extendido tipos de pregunta). A1: migracion `c9d0e1f2a3b4`
> (verified_at), sellado en service, DTOs, 2 columnas de fecha en BankView. A2
> extendido: allowed_question_types en ExamBlueprint (default 6 tipos, lista
> vacia 422), planner con filtro + fallback, checkboxes + panel avanzado en
> ExamsView, i18n EN/ES. Docs: BL-023, IMPL-030, QT-014. Commits publicados en
> origin: core e4f8ea5 + 5c53ca0, exam-app c38f871, agents-backend 57209b1,
> frontend fd6595a + ffaaada, meta e968a41.

**Ronda 11 (contexto inmediato, 2026-10-28):** BD reconstruida desde cero
(alembic head b8c9d0e1f2a3, 13 tablas) y material re-indexado (Database
Systems 28 chunks; Economia Aplicada - QA11 51 chunks); 12 preguntas nuevas
100% en ingles via pipeline real con revision humana HITL del agente 12/12
(verified_by_human=true); suite 15/15 con L2 estricto; 2 examenes de control
en ingles; set de metricas regenerado y campana REAL completada 82/82
(agregados + reportes + FINDINGS, commit 9e6bd6c); BUG-028 corregido (purga
+ regeneracion), BUG-029 corregido (deps docx/pptx + rebuild, verificado
200/200/200 con 85 chunks); hallazgo J1 (juez in-run num_judged=0) corregido
en 3827e4d; ingles de campana verificado sobre 621 items (0 cuerpos en
espanol).

## Contexto en 30 segundos

Exam Generator: MVP de tesis USFQ para que un profesor genere examenes LaTeX por chat con agente LangGraph y HITL, con versiones con/sin respuestas. Monorepo con 6 submodulos. Estado actual: **RC2/develop** tras 5 rondas de QA (etapa 16 + ronda 5, 2026-10-26) y el framework de evaluacion del agente ejecutado (etapa 15, 102 runs reales, H1-H5 resueltas). Desarrollo congelado para pasar al escrito de la tesis.

## Que leer y en que orden

1. Este archivo (`project/handoff.md`).
2. `../../PROGRESS.md` (bitacora raiz).
3. `project/plan.md` (mapa de etapas) y el IMPL activo en `../implementations/`.
4. Para campanas de evaluacion: `../../test/evaluation/README.md` (doc viva del framework).

## Estado por donde se quedo

| Tema | Estado |
|---|---|
| Caso de uso central (materias, material, preguntas HITL, examenes, ZIP) | Verificado E2E (rondas 1-6; C2 PASS con PDF 5.4 MB real en ronda 6) |
| Framework de evaluacion (etapa 15) | Ejecutado: 102 runs reales (ronda base); set regenerado en ronda 11 (ingles, 82 runs); hiperparametros validados T gen=0.7, top_k=3, T eval=0.2 |
| BUG abiertos | Ronda 6: BUG-019 (HUMAN duplicado en checkpointer tras Retry), BUG-020 (indexacion sin limites/progreso/cancelacion, ~29 h para 8000 paginas), BUG-021 (persist=false persiste igualmente examen/PDFs/ZIP; re-confirmado en vivo 2 veces en ronda 12) con DEC-001/002/003 pendientes. Ronda 7: BUG-024 (sin cabeceras de seguridad nginx), BUG-025 (mensaje 401 enganoso en login). BUG-016 y BUG-018 RESUELTOS y verificados en ronda 6. Ronda 9: BUG-026 y BUG-027 -> `corregido` en ronda 12 (IMPL-029; pendiente verificado del propietario). Ronda 11: BUG-029 corregido y verificado en vivo (deps declaradas; 85 chunks) |
| Backlog P2/P3 | BL-008 verificado en browser (ronda 6); BL-010 Playwright suite EJECUTADO en ronda 10 (IMPL-027); demas P2/P3 pendientes |
| Etapa 01 (repos GitHub + CI) | Pendiente: repos locales listos, remotos no creados |
| Migracion a .ops | Hecha: `implementaciones/` eliminado; todo vive en `.ops/` (94 docs OKF). IMPL-020 queda `borrador` hasta la revision del propietario |
| Instruccionado del agente | Commit `166c71e` (sin publicar): copilot-instructions.md + skill ops-lifecycle + workflow validate.yml. Inconsistencia: el workflow referencia infra inexistente en este repo (tools/, mcp/, package.json raiz); fallaria al ejecutar en main |

## Trabajo pendiente (priorizado)

1. Verificado del propietario de RUN-016/QT-016/DEC-005 (exposicion
   publica: confirmar quick tunnel o pedir named tunnel/Tailscale) y de la
   recipe (RECIPE.md + scripts/bring-up.py); si se quiere URL estable,
   tunnel token propio (Modo B de RUN-016, nunca en el repo). Incluye el
   verificado de las 5 reglas duras 0A y del flag `--reuse-running`
   anadidos el 2026-11-09.
2. Verificado del propietario de QT-015/BUG-030/BUG-031 (ronda 15) y de los
   pendientes previos: QT-011/QT-012/QT-013/QT-014, IMPL-028/029/030,
   BUG-026/027/028/029 (corregidos) y hallazgo J1: revisar evidencia
   (QT/IMPL, test-plan, FINDINGS) y pasar a `verificado` donde corresponda.
3. Commit + push del meta-repo con el cambio de puerto del embedding-service
   (18081) hecho en la recuperacion de entorno del 2026-11-08.
4. Extension opcional de E03 a >= 4 repeticiones por clon (20 runs, ~35
   min) si la tesis defiende H5 con sigma entre clones; con 2 repeticiones
   el sigma (1.311) no es concluyente.
5. Re-ejecutar una campana pequena (o la proxima ronda) para validar el juez
   in-run corregido (num_judged > 0) y, si se quiere juez post-hoc, anclar
   ventanas por run_id/thread_id en vez de ventanas de tiempo.
6. Decidir y fixear BUG-021 (persist=false persiste; re-confirmado en ronda
   12) y BUG-019/020: requiere DEC-001/002/003 del propietario + codigo.
7. Fix menor BUG-025 (mensaje de login) y BUG-024 (cabeceras nginx + rebuild) (P2).
8. Purga del contenido huerfano del checkpointer al borrar hilo (P2; seguimiento separado,
   el listado ya no expone huerfanos).
9. Escrito de tesis, capitulo de experimentacion (usa `test/evaluation/` FINDINGS; sin codigo).
10. Comparativa cross-provider de modelos (P3; depende de acceso a otro modelo en el gateway).
11. Etapa 01: crear repos remotos + CI del meta-repo (P3; requiere codigo).
12. Resolver inconsistencia del instruccionado: validate.yml/copilot-instructions referencian infra DigitalMe ausente (tools/, mcp/, package.json raiz, AGENTS.md).

## Gotchas que NO hay que redescubrir

- PowerShell no soporta `&&` -> usar `;` o if-checks.
- Scripts creados en Windows llevan CRLF; `sh` de alpine los rechaza -> `dos2unix`.
- La consola Windows es cp1252: leer archivos UTF-8 con `view` o Python, no `Get-Content`.
- Los fixes de nginx y la config van horneados en la imagen -> rebuild Docker tras tocarlos.
- El routing nginx por `Accept` exige probar TODOS los metodos HTTP de cada prefijo (BUG-017b).
- Framework: dry-run contamina la BD real con stubs; nunca mezclar modos sin re-indexar (`test/evaluation/src/_reindex_real.py`). El judge usa `max_tokens=2000` (el gateway consume reasoning tokens). La latencia bimodal del gateway es efecto de carga, no causal. Si un dry-run toca la BD real: purgar en orden FK (generated_questions -> material_chunks -> subjects); varios `psql -c "A; B"` corren en UNA transaccion (usar flags `-c` separados). Extractores docx/pptx fallan POR ARCHIVO (warning en log de exam_app) y el endpoint responde 400 solo si TODOS fallan; la validacion va antes del borrado, asi que `clear=true` no pierde chunks. Leer JSON de la API desde PowerShell 5.1 muestra UTF-8 como mojibake (cp1252): verificar siempre con cliente Python o regex en BD antes de abrir un BUG.
- Juez de faithfulness: `judge_faithfulness` descarta en silencio registros con statement vacio; pasar SIEMPRE registros correlacionados (`_correlate_statements(retrieval_records, item_records)`), igual que hace rag_metrics (hallazgo J1, corregido en 3827e4d).
- Alineacion de filas de auditoria (llm_responses) a runs: NO usar ventanas por timestamp para aparear statement<->chunks; hay +-1 fila de deriva (llamadas que cruzan la frontera del run). Para juez post-hoc futuro, anclar por thread_id/run_id. El conteo fiable por run vive en `metrics.cost.latency_by_node_ms.generator.count` (fallback `state_digest.total_llm_calls`, que cuenta generador+evaluador).
- `total_llm_calls` (16) != llamadas de generador (8): cuenta generador+evaluador; no usarlo como ventana de generador.
- vue-i18n: todo placeholder de una clave exige su objeto de parametros en la
  llamada t(); faltantes renderizan cadena vacia sin error visible (BUG-030).
- Generacion de examenes: los logs de nginx/uvicorn NO muestran el POST hasta
  que responde (2-4 min con LLM); diagnosticar por el boton del form, no por logs.
- `docker compose up -d --build frontend` devuelve exit 1 cosmico por stderr de
  docker en PowerShell; verificar con `docker ps` + curl 200, no con exit code.
- git push desde PowerShell lanza NativeCommandError por stderr: es cosmético; verificar con `git ls-remote`.
- quick tunnel de cloudflared muere con su contenedor: la URL trycloudflare.com no es reutilizable ni sobrevive a un restart de Docker; para URL estable hace falta tunnel token propio (RUN-016 Modo B).

## Historial de sesiones

| Fecha | Alcance y resultado |
|---|---|
| 2026-10-26 (anterior) | Etapa 16 (QA ronda 4 scroll + nginx toggle) ejecutada y publicada; handoff estructurado |
| 2026-10-26 (actual) | Migracion de `implementaciones/` al arbol `.ops` (89 docs: 21 IMPL, 22 BL, 18 BUG, 3 REQ, plan, handoff, traceability, plantillas, READMEs); referencias externas actualizadas; carpeta original eliminada; sin codigo de producto |
| 2026-10-26 (ronda 5) | Commit `166c71e` instruccionado agente (sin publicar); QA ronda 5 API: routing nginx, auth, aislamiento, 422, generacion E2E banco vacio (16 llamadas LLM, zip OK), DELETE pregunta, BUG-017b re-verificado; BUG-018 abierto (blueprint acepta campos extra en silencio; num_versions OK anidado en metadata); IMPL-021 + C16-C20 en test-plan; sondas DB purgadas |
| 2026-10-26 (informe) | Commits `166c71e` y `2155694` publicados en origin; creado `docs/informe_implementacion.md` (informe de implementacion para tesis/defensa: arquitectura, 2 loops, 15 tools, RAG, seguridad, campana 102 runs con H1-H5, 5 rondas QA, metricas de escala, guion de defensa; 4 diagramas mermaid) |
| 2026-10-26 (RC3) | Tag `RC2` + rama `RC3/develop` creados y publicados en los 7 repos; IMPL-022: BUG-018 resuelto (ConfigDict extra=forbid en ExamBlueprint), BUG-016 resuelto (retry 401 con token de localStorage en apiFetch), BL-008 RFC-10 (mvp_active_subject en localStorage) y RFC-11 (loadThread append tras Retry); frontend build + vue-tsc OK; verificacion browser pendiente del propietario |
| 2026-10-27 (ronda 6) | Certificacion RC3 ejecutada (IMPL-023): BUG-018 verificado via nginx (raiz 422, metadata 200 num_versions=2), RFC-10 PASS (reload conserva materia), RFC-11 PASS (abort+Retry rehidrata sin duplicar contenido), BUG-016 PASS (3 restarts, 0 401), C2 PASS (PDF 5.4 MB, 211 chunks, RAG OK), R1/R2/R4/R5/R6 PASS; hallazgos BUG-019/020/021 documentados con DEC-001/002/003 abiertas; .ops actualizado (test-plan, traceability, READMEs, handoff) |
| 2026-10-27 (ronda 7) | Recertificacion funcional (Playwright) + integracion (API/nginx/BD) sin unitarias, a pedido del propietario (IMPL-024). Bug reportado "no veo conversaciones pasadas" = BUG-023: listado de hilos solo en `localStorage['mvp_chat_threads']` (`useThreadId.ts`), mismo navegador PASS, storage limpio/otro navegador -> sidebar vacia con hilos en BD; fix en BL-017. BUG-022 critico: B lee y escribe hilos de A (history/stream/invoke sin ownership; evidencia API + visual con tercer usuario). BUG-024 (cabeceras nginx) y BUG-025 (mensaje 401 login) nuevos. C25-C40: 11 PASS/3 FAIL/2 nota; QT-007, DEC-004, IMPL-024, test-plan, traceability, BL-017 re-elevado; limpieza: materia "QA R7 UI Temp" y usuario qa-r7-ui-temp borrados, hilos de control conservados como evidencia |
| 2026-10-27 (ronda 8) | Fix DEC-004 (a extendida por el propietario) implementado y verificado (IMPL-025/BL-017/QT-008): tabla `chat_threads` (migracion b8c9d0e1f2a3 aplicada en contenedor), threads_service.py con register_or_adopt (nunca reasigna id ajeno) + require_owned_thread, endpoints GET/PATCH/DELETE /api/chat/threads, ownership 403 en history/stream/invoke; frontend: useThreadId server-backed, ThreadSidebar con badges (ultima materia + contador), ChatPanel/ChatView/auth ajustados, i18n es/en. Verificacion: scripts/verify-threads-r8.ps1 12/12 PASS (B sobre hilo de A: history/write/rename/delete = 403; listado aislado; 401 sin token) + Playwright PASS (reload conserva conversacion, badges "QA R7 Recert"+"4", delete con chat_threads=0). Docker rebuild del frontend detecto y corrigio TS2349 (shadowing `t` de useI18n en v-for; el tsc local no lo atrapa - vue-tsc de Docker es la puerta). Usuarios qa-r8-a/b y sus hilos purgados. BUG-022/023 -> `corregido`; DEC-004 -> `tomada`; pendiente push de 4 repos y verificado del propietario |
| 2026-10-27 (ronda 8 anexo UX) | A pedido del propietario, el detalle del Banco de Preguntas se movio de un bloque al final de la lista a un acordeon inline (C54): columna chevron, filas con role=button/tabindex/aria-expanded, tr.detail-row bajo la fila pulsada, cierre por X o segundo clic, seleccion unica, auto-scroll suave (function ref setDetailRow: un ref de plantilla en v-for es array y rompia scrollIntoView), hover/focus-visible, i18n es/en; se elimino un bloque de detalle duplicado tras la tabla. Playwright (qa-r7, 200 preguntas): expandir/cerrar/switch/teclado/hover PASS, 0 errores de consola; docker compose build frontend + up (bundle BankView-B0_gczOs.js). Pendiente: commit + push frontend/meta |
| 2026-10-27 (ronda 9) | Recertificacion QA + certificacion de examenes ejecutadas (IMPL-026/QT-009, mandato del propietario, agente como verificador humano en Playwright): F1-F13 PASS, F9 PASS con BUG-026 (chips 0/0 hasta re-seleccionar asunto tras login/Activate), F14 registra BUG-025 vivo; I1/I2/I3/I5/I6/I8/I9 PASS (401, ownership 403, guardrail verificadas, auth, aislamiento, HEAD, CRUD hilos), I4 FAIL conocido (BUG-024); E1-E4 PASS con nota (QA_R9_Cert 3/4 items tras 1 rechazo difficulty_mismatch; ZIP 175KB; PDFs HEAD 200; propietario ok; `indexed_chunks_count:0` anomalo), E5 FAIL -> BUG-027 (materia 0 chunks/0 preguntas publica 2 genericas "Sahara Desert" y persiste examen+ZIP+PDFs; regression C6/BUG-004). Purga: materia QA R9 Recert, examen QA_R9_Empty (BD+4 archivos) y 2 preguntas eliminadas; conservados QA_R9_Cert y hilo 57a386a2. .ops actualizado (test-plan, QT-009, IMPL-026, traceability, README, BUG-026/027, handoff); pendiente commit+push |
| 2026-10-28 (ronda 10) | Framework e2e versionado + contrato de idioma ejecutados (IMPL-027/QT-010/BL-010): suite Playwright en `projects/frontend/e2e` (config + helpers + 3 specs = 15 tests) 15/15 PASS contra Docker (3 corridas); prompts de generacion/evaluacion/verificacion exigen ENGLISH (evaluator rechaza con language_not_english), exam-app reconstruido y verificado en contenedor; E1-EN PASS: QA_R10_English_Gen (materia Eva, material RAG en espanol) con 3 items 100% en ingles + PDFs/ZIP en /app/output; L2 informativo detecta banco heredado en espanol -> BUG-028 (933/1239; decision del propietario). Cuenta qa-r10@usfq.test creada en BD (hash pbkdf2 del backend). .ops actualizado (test-plan ronda 10, QT-010, IMPL-027, traceability, BL-010, qa README, BUG-028, handoff). Commits publicados: meta 0435f6c, agents-backend ea24a81, frontend 40ebdba |
| 2026-10-28 (ronda 11) | Recertificacion + BD desde cero + ingles e2e + set de metricas regenerado (IMPL-028/QT-011, mandato del propietario, agente con derecho HITL): BD drop + alembic head b8c9d0e1f2a3; 12 preguntas nuevas en ingles via pipeline real (2 materias x 6), revision humana 12/12 APROBADAS y verified_by_human=true via PUT /questions/{id}/verification; falso positivo mojibake (beta/por) descartado con cliente Python + regex BD (artefacto cp1252 de PS 5.1). Suite 15/15 PASS (10.8 s) con qa-r11 y L2 estricto. 2 examenes de control en ingles (qa11_control_db/econ) con PDFs + ZIP. subjects.yaml/experiments.yaml regenerados (ingles, 82 runs), raws r10 archivadas, smoke dry-run OK + purga de su polucion, campana REAL lanzada en background (E04->E03->E01->E02). BUG-028 -> corregido (opcion c: purga). BUG-029 nuevo (deps docx/pptx; chunks se conservan tras 400). .ops actualizado (test-plan ronda 11, QT-011, IMPL-028, traceability, READMEs, BUG-028/029, handoff, PROGRESS). Commits publicados: meta eeb6df3 (3 commits de la ronda), frontend 3b45000 |
| 2026-10-28 (ronda 11 - cierre) | Campana 82/82 COMPLETADA (0 fallidos, exit 0; E04 18, E03 10, E01 27, E02 27; resume SKIP de las corridas de verificacion en vivo). BUG-029 corregido: deps declaradas (core f0fc306, exam-app 2fd4491), imagen reconstruida, repro en vivo 200/200/200 (4 docx + 40 pptx + 85 chunks reindex) con scripts/qa_r11_docx_index.py; commits ae940e2/d89ec30/41d368c/dc698ca publicados. Hallazgo J1: juez in-run num_judged=0 en 82/82 (retrieval sin correlacionar); corregido en harness.py + windowing de judge_experiment.py reforzado (commit 3827e4d); juez post-hoc ABORTADO por deriva de +-1 fila en ventanas de tiempo (E04 79 vs 80; E01 213 vs 214). Agregados + reportes + FINDINGS regenerados con numeros r11 (commit 9e6bd6c): E01 T=0.3 domina eficiencia/alineacion (aprobacion 1.000) con T=0.7 mejor robustez entre clones; E02 k=8 dominado, k=3 y k=1 empatan alineacion 0.986; E03 sigma entre clones 1.311 con 2 repeticiones (H5 no concluyente; extension a >=4 recomendada); E04 aprobacion insensible a T evaluador, T=0.2 mas eficiente. Ingles de campana verificado: 621 items escaneados (scripts/qa_r11_english_check.py), 0 cuerpos en espanol, 13/621 nombres propios/glosas del material, 3/621 subtopic con eco del temario, 5 rechazos language_not_english por el evaluador (defensa activa). Pendiente: verificado del propietario (QT-011/IMPL-028/BUG-028/BUG-029/J1) |
| 2026-11-05 (tercera revision) | Analisis de Requisitos/tercera_revision_Felipe.md -> Requisitos/tercera_revision_items.md (A1-A4, B1-B2, C1-C5); el propietario aprobo A1 y A2 (extendido). Implementado en 4 submodulos: A1 verified_at (migracion c9d0e1f2a3b4, sellado en bank/service.py con _utcnow, DTOs exam-app, 2 columnas de fecha en BankView) y A2 extendido (allowed_question_types en ExamBlueprint con rechazo de lista vacia, planner con filtro por Bloom + fallback, checkboxes + panel avanzado de distribucion custom y retrieval en ExamsView, i18n EN/ES). Validacion estatica verde: tsc, vue-tsc (corrigio 2x TS1345 en ExamsView), vite build 4.74 s, py_compile 7 archivos, AST checks, caso de rechazo (lista vacia -> ValidationError), dedup, fallback del planner, head unico de Alembic. Docs .ops: BL-023, IMPL-030, QT-014 + indexes/traceability/READMEs. Commits publicados en origin RC3/develop: core e4f8ea5 + 5c53ca0, exam-app c38f871, agents-backend 57209b1, frontend fd6595a + ffaaada, meta e968a41. Pendiente: verificacion en navegador (rebuild Docker + alembic upgrade head) y suite e2e, del propietario |
| 2026-11-06 (ronda 15) | Feedback ronda 2 de la tercera revision (mandato del propietario: Bloom no select y blueprint por tema) implementado frontend-only (IMPL-031/BL-024): checkbox groups de Bloom (6 niveles) y dificultad (3) con distribucion uniforme (levelsToDist, resto a la primera clave) y selectores numericos por tema real del banco (0-50, topics por watch de activeSubjectId) convertidos a topics_weight (applyTopicCounts, fallback general 1.0); removidos presets y grids de peso custom; i18n EN/ES (7 claves nuevas, 3 removidas). BUG-030 detectado y corregido: interpolacion i18n sin {sum,total} -> hint "(of )"; fix en template + generate(), rebuild y hint "(of 10)" verificado. QA Playwright (materia Economia Aplicada - QA11): rechazo suma 60 > total 10 con 0 llamadas API; E2E real total 2 / Econometrics 2 / 3 niveles Bloom desmarcados -> POST 200 tras ~4 min, examen con ZIP. Docs .ops: BL-024, IMPL-031, QT-015, BUG-030 + indexes/traceability/handoff/PROGRESS. Pendiente: commit + push del submodulo frontend; verificado del propietario |
| 2026-11-08 (recuperacion entorno) | Las imagenes y contenedores Docker del stack desaparecieron del host; se reconstruyeron con `docker compose -f docker/docker-compose.yml up -d --build` (pgvector, latex-compiler, embedding-service, exam-app, frontend) + open-webui con perfil legacy. El volumen `docker_postgres_data` sobrevivio: BD completa conservada (8 materias, 318 chunks, 647 preguntas, 5 examenes, alembic head c9d0e1f2a3b4, cuenta qa-r11), no fue necesario re-seed; data/inputs y data/agent_outputs intactos (894 archivos). Un proceso ajeno (React Native dev server, node C:\dev\trigger-hub) ocupa el puerto host 8081 -> el embedding-service se remapeo a 18081:8081 en docker/docker-compose.yml (lado contenedor sin cambios; scripts en host: EMBEDDING_URL=http://localhost:18081/v1/embeddings). Verificacion: health 200 en los 6 contenedores, login qa-r11 200, GET /subjects 200, POST /v1/embeddings 200, flujo completo POST /exams/generate 200 en ~3 min (2 preguntas multiple_choice aprobadas, 0 rechazos, 4 llamadas LLM, persist saved=2, Rebuild_Check_1 PDFs + ZIP creados y servidos por nginx 200). Pendiente: commit + push del cambio de puerto en el meta-repo |
| 2026-11-25 (tunnel levantado) | El propietario noto que el tunel cloudflared no estaba: correcto, el servicio `tunnel` es opt-in (perfil `tunnel`) y `docker compose up -d` plano no lo levanta; solo `levantar.py`/`bring-up.py` (paso 5) lo incluyen. Levantado con `docker compose -f docker/docker-compose.yml -p exam_gen --profile tunnel up -d tunnel`: URL efimera obtenida de los logs y verificada desde fuera (SPA 200, /subjects con Accept JSON 401). 6 contenedores Up incluido exam_tunnel. Recordatorio para el propietario: usar `python levantar.py` para el ciclo completo; teardown completo con `... -p exam_gen --profile tunnel down` |
| 2026-11-25 (renombrar stack a exam_gen) | El propietario actualizo `.env` y pidio renombrar el proyecto compose (aparecia como `docker`, el nombre de la carpeta). Clave `name: exam_gen` anadida al compose y `-p exam_gen` explicito en bring-up.py (invocaciones up/tunnel y mensajes de teardown) y en RECIPE. Migracion de volumenes antes del rename para no perder la BD: docker_postgres_data -> exam_gen_postgres_data y docker_open_webui_data -> exam_gen_open_webui_data (copias 1:1 con cp -a en contenedor efimero; 76.6M). Stack levantado con el .env nuevo: 5 contenedores Up, exam_app healthy, proyecto confirmado `exam_gen`, red `exam_gen_default`, BD intacta (8 materias / 318 chunks / 6 examenes), smoke completo 200 (health, login, subjects, embeddings dim 1024, latex compile). Los volumenes docker_* antiguos se conservan como respaldo hasta que el propietario confirme su eliminacion. Commits: meta (rename+bring-up+RECIPE+docs) |
| 2026-11-25 (cierre migracion: puertos 3973X) | Segunda mitad de la sesion de migracion: todos los puertos host movidos al rango dedicado 3973X (frontend 39730, exam-app 39731, postgres 39732, latex-compiler 39733, embedding-service 39734, open-webui 39735 legacy, vite dev 39736) por ser maquina multiusuario con multiples stacks Docker. Lado contenedor y red compose sin cambios. Referencias actualizadas en compose, .env, scripts host, submodulos (core config embedding_url/openwebui, exam-app cors, frontend entrypoint/vite/e2e/env.development, agents-backend links /output), docs y .ops. Stack recreado y smoke verificado en puertos nuevos: health 200, login 200, subjects 200 (8), embeddings 200 dim 1024, compile 200. Commits: meta 10c8d9d (incluye untrack de 10 PDFs generados), core 749b1a4, exam-app 362d1c8, frontend 408bbde, agents-backend f5074d3. Todos los commits (meta + 4 submodulos) PENDIENTES de push: el entorno nuevo no tiene credenciales GitHub |
| 2026-11-25 (migracion Windows -> Linux) | Reinstalacion completa del entorno tras migrar de Windows a Linux: `.venv` de Windows (Scripts/, pyvenv.cfg apuntando a C:\USFQ) y `projects/frontend/node_modules` de Windows (esbuild.exe, rollup win32) eliminados y recreados: python 3.14.4 venv nueva + `pip install -r requirements.txt` (imports core OK), `npm ci` en frontend + `npm rebuild esbuild` (binario linux-x64 verificado). Imagenes del stack reconstruidas (`docker compose build`) y stack levantado: 5 contenedores Up (exam_app healthy, exam_frontend, exam_postgres_db, exam_latex_compiler, exam_embedding_service); tunnel/open_webui no levantados (opt-in). El volumen `docker_postgres_data` sobrevivio a la migracion: BD completa conservada (8 materias, 318 chunks, 6 examenes, cuenta qa-r11), no fue necesario re-seed. Puertos host 5432 y 8080 ocupados por otros proyectos locales (automation-core: postgres en 5432, caddy en 8080) -> postgres remapeado a 15436:5432 y latex-compiler a 15437:8080 en docker/docker-compose.yml (lado contenedor sin cambios); `.env` actualizado (LATEX_COMPILER_URL=http://localhost:15437/compile). Smoke verificado: /health 200, frontend 200, login qa-r11 200, GET /subjects 200 (8 materias), POST /v1/embeddings 200 (dim 1024), POST /compile 200 con PDF valido servido por el volumen compartido data/agent_outputs. Commit 3ab2f11 (remap puertos) en rama fix/recipe-agent-boundaries, PENDIENTE de push: el entorno nuevo no tiene credenciales GitHub (gh no autenticado, sin credential helper); el propietario debe autenticarse y hacer `git push origin fix/recipe-agent-boundaries` |
| 2026-11-09 (exposicion publica) | Pedido del propietario: exponer el stack al internet; comparados Tailscale Funnel y cloudflared; elegido cloudflared quick tunnel (0 credenciales, 1 comando docker, URL aleatoria efimera) - RUN-016 ejecutado en vivo: contenedor `exam_tunnel` (cloudflare/cloudflared:latest) -> http://host.docker.internal:3000; verificacion E2E real via URL publica: SPA 200, /subjects 401 sin token (la auth JWT se mantiene atravesando el tunel), login 200 con cuenta de prueba, GET /subjects 200 con 8 materias, WebSocket wss://.../ws OPEN (101). Ademas: RECIPE.md (entrada para cualquier agente: clone del repo principal, submodulos, secretos, stack, tunel) + scripts/bring-up.py (Python 3.7+, solo stdlib; una script para cualquier SO; bootstrap de interprete portable temporal si falta Python) probada E2E en vivo x2 (Python del host 3.14 y portable 3.12.8 desde %TEMP%) con URL nueva impresa y verificada desde fuera; .env solo pide OPENAI_API_KEY (AUTH_SECRET se genera). Documentacion: .ops/operations/ bootstrappeado (README, runbooks.md, RUN-016 estado probado, recipe-levantamiento.md agnostica a credenciales con $TUNNEL_TOKEN como placeholder), DEC-005 abierta (propietario confirma o pide named/tailscale), QT-016 aprobada con caso adversarial 401, handoff+PROGRESS actualizados. Gotchas nuevos: winget y curl.exe a GitHub releases devolvieron 504 en esta red -> docker pull cloudflare/cloudflared:latest funciona; quick tunnel muere con el contenedor (URL no reutilizable); `docker logs 2>&1` dispara NativeCommandError en PS 5.1 (usar `cmd /c`); `catch [HttpResponseException]` no existe en PS 5.1. Pendiente: verificado del propietario en DEC-005, alta de TUNNEL_TOKEN propio si se quiere URL estable |
| 2026-11-09 (endurecimiento recipe) | Experimento del propietario: agente externo (Hermes, clon WSL) con RECIPE.md no logro instalar y derivo a ~20 comandos exploratorios (docker ausente en distro WSL sin integracion, debatio reusar vs re-desplegar, copio .env de otro clon, declaro verde sin exit 0 de la script). Cambios: RECIPE.md con 5 reglas duras (0A: sin exploracion - primera accion = ejecutar la script; ejecutar donde `docker version` responda sin depurar interop WSL; deteccion obligatoria de stack en marcha con arbol mismo-checkout/otro-checkout/parcial; secretos jamas se copian ni leen entre checkouts; exit 0 + lineas OK como unico veredicto), troubleshooting nuevo (vsock, puertos ocupados, stack ajeno, submodulos desviados) y requirements sin parseo de `docker ps`. scripts/bring-up.py: deteccion de stack por labels compose (config_files), aborto si el stack sale de otro checkout salvo `--reuse-running`, paso 6 de verificacion de 6 submodulos en SHAs fijados (rechaza +, -, U). Validado en vivo: py_compile verde, ejecucion real contra stack de este checkout (deteccion + smoke + 6 submodulos OK), simulacion de checkout ajeno (abort exit 1 con mensaje accionario), --reuse-running adopta sin tocar. .ops actualizado (recipe-levantamiento, handoff, PROGRESS). Pendiente: commit + push, verificado del propietario de las reglas 0A |
| 2026-11-12 (launcher + tunel compose) | Dos mejoras del recipe en la rama `fix/recipe-agent-boundaries` (PR #4): (1) launcher raiz `levantar.py` (delega en `scripts/bring-up.py` via runpy, conserva `--no-tunnel`/`--reuse-running`), infra re-levantada en vivo con URL nueva verificada desde fuera (commit 80c7b05). (2) `exam_tunnel` migrado de `docker run` a servicio compose `tunnel` con perfil opt-in `tunnel` en docker-compose.yml: va por la red compose al alias `exam-frontend` (fuera `host.docker.internal` y el `--add-host` de Linux; puerto host deja de importar), `container_name: exam_tunnel` preservado, servicio sin prefijo `exam_` para no contaminar la deteccion de stack; `step5_tunnel` de bring-up.py usa `compose --profile tunnel up -d tunnel`. Docs sincronizados (RECIPE 5/6/0A/troubleshooting, exposicion-internet, RUN-016, recipe-levantamiento). Verificado en vivo x2: URL nueva impresa, `/` 200 y `/subjects` Accept JSON 401 desde fuera; teardown con perfil baja tunel + stack. Pendiente: merge del PR #4, verificado del propietario, DEC-005 (URL estable) |
| 2026-11-12 (graficos modo usuario) | A pedido del propietario: `docs/graphs.md` reescrito para describir el sistema solo en modo usuario - eliminados OpenWebUI/frontend legacy (nodo webui, aristas, interfaz /v1 compat, seccion batch) y reformulado el "batch" como lo que realmente es: el pipeline de examenes invocado desde el chat via `generate_exam_pdf` tras confirmacion HITL (fiel a exam_pipeline/graph.py); el harness de evaluacion se conserva como vista de tesis (Level 4). Nuevo `docs/graphs_tesis.md` (documento de tesis): 4 diagramas simples en espanol sin diacriticos (contexto, arquitectura simplificada, bucle del agente con HITL, de chat a PDF) con recomendacion de incluir solo 2 en la tesis. Validacion: 30 bloques mermaid de ambos docs renderizados con mermaid-cli, 0 fallos. Docs .ops sincronizados (architecture/graphs.md + README, handoff, PROGRESS). Pendiente: commit + push, verificado del propietario |

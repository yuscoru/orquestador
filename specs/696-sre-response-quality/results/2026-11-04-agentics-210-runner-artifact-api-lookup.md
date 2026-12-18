# Agentics — búsqueda runner compatible con artifact_tools/artifact_registry

Received response preserved below. Read-only local lookup only, no upstream fetch/install/code/runtime operation. Current lab import blocked; no compatible local artifact identified. Source/install versions do not prove deployed image behavior. Local note uncommitted.

[ANSWER id=696-agentics-210]
mode: ANALYZE

## Resultado

**No localicé ninguna revisión/fuente/wheel LOCAL que provea `soarplus_runner.artifact_tools.read_artifact_tool` y `artifact_registry.attachments_mode`. No hay un commit compatible que pueda recomendar instalar con la evidencia disponible.** El pin096ac69 está verificado, pero NO sirve para esas APIs del CallAgent actual. No hacer upgrade/reinstall ciego ni modificar ese venv compartido/activo.

Leí ISS-011 y runbook §4. Esto es propuesta de triage, no actualización del issue. Solo git/filesystem/stdlib -B: sin producto importado, tests, red, CLI, servicios, DB, modelos, escrituras/instalaciones o delivery.

## 1. Bases y procedencia exacta del entorno

• Agentics HEAD `f42d5f15a40bd0dbe1dc9e9b911bb71d29901d1e`, misma rama feature/696-sre-response-quality. Dirty preexistente README raíz/targets.json y untracked, sin tocar.
• Runner checkout `/root/soarplus-runner`: HEAD `dbd0a4bcb1c5a412c297bcf1c925957c74d09615`, misma rama; tiene `?? build/` preexistente, no cambios tracked. `build/lib/soarplus_runner` tampoco tiene los módulos requeridos.
• Worktree adicional `/tmp/soarplus-runner-096`: detached HEAD `096ac69f2a9d20621f608c610d5f7b192cc15285`.
• Extraje SOLO vcs/commit/editable de direct_url.json, nunca URL: `/tmp/sre-system-dev-venv/.../soarplus_runner-0.1.2.dist-info` declara commit096ac69f2a9d20621f608c610d5f7b192cc15285. Es coherente con RUNBOOK-local-systemdev-api-frontend.md §4, no una inferencia por nombre.
• Hash de runner.py instalado en ese venv y del blob Git096ac69 son iguales: `3358262d970c097e4d1bbd251d6de2741a67a068f0ceaa996c12b543cf6a07e0`.
• C/.venv también declara version0.1.2 pero direct_url no da commit VCS y no es editable; runner.py es de otra fuente (hash1e40b891… auditado206). **Misma versión no implica misma API/revisión.** Ambas instalaciones carecen de artifact_tools.py y artifact_registry.py.

El traceback del usuario confirma ahora la ausencia en el entorno realmente elegido para Web8100; no he inspeccionado/cambiado ese proceso.

## 2. Búsqueda en Git local: refs, historia y objetos

Repo runner no es shallow. Inspeccioné refs locales y remote-tracking existentes (sin fetch/URLs):
• heads: feature/696=dbd0a4b…, main=7daff540…, PRODUCCION=15b10999…;
• remote-tracking: origin/main=2edaffcc…, pre=4ed7261f…, dev=e0faf100…, PRODUCCION=21a1263a…, guardrails/fixes/gonzalo branches y feature696.

`git log --all` por ambos paths y `-S read_artifact_tool` / `-S attachments_mode` no encontró introducción de esas APIs. Amplié la búsqueda a la historia del pin096ac69 (worktree HEAD fuera de las refs ordinarias) y al commit no alcanzable encontrado por fsck.

`git fsck --full --unreachable --no-reflogs` solo notificó commit `57aaa796156f76fd50ac2aae4381189e2bcb37c6`, antiguo esqueleto AgentEvalResult v4; inspeccioné su árbol y tampoco tiene los módulos. No se usó --lost-found ni se crearon refs/índices/worktrees.

Hay historia LOCAL de artefactos, pero es OTRA API: commits52e945a/6c08dd9/90a2c61/c63672d/4a0ceea introducen `artifacts.py`/publish helpers. El pin096 también trae `attachment_tools.py`, `attachments.py`, `inline_policy.py`, `redaction.py`. En ellos no están `read_artifact_tool` ni `attachments_mode`. No son un rename mecánico que autorice reemplazar imports.

Conclusión acotada: esas APIs no se encontraron en las refs/historia/objetos locales enumerados. Remote-tracking es una foto local; no consulté el upstream y no afirmo que allí no existan.

## 3. Caches, wheels y artefactos no versionados

Busqué archivos por nombre en las instalaciones de agentes, repo/build, worktree096, uv archives y checkouts Git cacheados. No encontré ninguno de los dos módulos.

Abrí los wheels con zipfile, SIN importar/instalar, verificando nombres de módulos y símbolos en fuentes:

| Artefacto local | Resultado |
|---|---|
| `/root/.cache/uv/sdists-v9/git/9c06ae007462f4fb/096ac69f2a9d2062/soarplus_runner-0.1.2-py3-none-any.whl` | Ambos módulos/símbolos ausentes; SHA25666273dd82ec70e6140221416ed1ce6f5fb682e3e3d4fdfaa59bd86e1a2641565 |
| `.../git/ca2046ff6f75cc87/096ac69f2a9d2062/soarplus_runner-0.1.2-py3-none-any.whl` | Ambos ausentes; SHA256ef2b48aa8d29b64ed5902b7409a4a18dcb8deb0b435799adb7d9bf236abb4ba5 |
| `.../editable/40df1767628f35ce/S8xmI9dLvOXOlBxEF--AV/soarplus_runner-0.1.2-0.editable-py3-none-any.whl` | Wheel editable, no módulos incorporados; fuente checkout inspeccionada tampoco los tiene |

Diferencias de hash entre los dos wheels096 no prueban cambios de código: pueden ser metadatos/packaging. Ninguno satisface el contrato de import. No apareció otro wheel soarplus en los caches/dist examinados. No copié ni desempaqueté archivos a disco.

## 4. Qué exige exactamente CallAgent HEADf42 y desde cuándo

Requisitos estructurales comprobados, **no una versión semver/commit declarada**:
• `agents/callagent-orchestrator/agent.py:35` importa read_artifact_tool desde artifact_tools; `:911` lo incluye en tools de la factory.
• Introducción de ese import en Agentics: `2f5d3b95615b58da41d0ebb949c3ac9876db996b`, feature de artifacts/publisher #839.
• `__main__.py:4,25-33` requiere artifact_registry.attachments_mode; incorporación `e8ef2723e6d70f227698eba66efba351d6c720ec`, modo reference por defecto #853.
• Tests comprometidos de artifact_rules/playbook_skills/sub_playbooks esperan el objeto read_artifact_tool real en el factory. attachments_mode tests esperan reference/inline reales. No es un import opcional decorativo.
• El nuevo artifact-publisher-agent y otros agentes también consumen `load_registry`, `parse_artifact_key`, `resolve_reference`; el gap de paquetes no se limita a este main.

`C/pyproject.toml:20-22` solo declara httpx0.28.1; no fija paquete/revisión runner compatible. Por tanto **no se puede derivar “instalar runner>=X” ni el commit correcto a partir de ese manifiesto**. Es una brecha verificable de trazabilidad/declaración de dependencias, aunque el sistema construya imágenes con runner externamente. Resolver quién proporciona el runner/API y su pin es necesario; no autoriza cambiar el pyproject ahora ni concluir que el import nuevo es un typo.

## 5. Cadena de imports y riesgo Web

Como NO hay source compatible de artifact_tools/artifact_registry, **no puedo confirmar si su import arrastra runner.py/patches globales**. Sería inventado certificar su aislamiento.

Lo conocido de lo instalado: soarplus_runner.__init__ exporta resilience/concurrency, no importa runner.py; monitor.py importa OTEL y solo instrumenta al llamar instrument, condicionado en CallAgent por DEBUG_PHOENIX. __main__ sí importa runner, pero Web está fallando antes, al importar agent.py.

Cuando aparezca la revisión candidata hay que revisar en archivos: artifact_tools→artifact_registry/helpers→cualquier import de runner/context globals, efectos de módulo/cliente/red y dependencias ADK. No eludirlo con stub o quitar read_artifact porque “el lab no usa ficheros”.

## 6. Triage propuesto y siguiente paso mínimo

**Incidente actual:** clasificar como `ENVIRONMENT_OR_DATA` / desalineación de entorno-contract API **confirmada para el pin096 y CallAgent HEADf42**, bloqueada por falta de artefacto compatible local. No es fallo de Web8100 ni evidencia de que haya fallado una ejecución del agente: se rompe al importar.

**Deuda/producto separable:** la declaración de dependencias no expresa el proveedor/pin de esas APIs (constatable); la clasificación definitiva como defecto de build/deployment necesita ver su contrato de imagen/runner compatible. No resolver el incidente con bump genérico0.1.2, ya que las instalaciones demuestran que esa etiqueta no identifica API suficiente.

Se necesita del responsable de runner/imagen de CallAgent una de estas evidencias EXTERNAS hoy no disponibles:
1) commit exacto y fuente que introducen `artifact_tools.read_artifact_tool` y `artifact_registry.attachments_mode`, relacionado con #839/#853; o
2) wheel legítimo + SHA256 + procedencia/lock/commit con esas APIs; o
3) acceso autorizado al build/source manifiesto de la imagen que publica el CallAgent operativo.

No pedir “la última versión” ni extraer credenciales/URLs de remotes. Una autorización futura de fetch/obtención debe ser explícita y ejecutada por el owner apropiado; este worker no escribe runnerrepo.

Tras recibir candidato, solo plan: inspección estática de módulos/APIs/import chain/deps y hash; luego, con go-ahead específico, preparar **venv de laboratorio NUEVO y aislado**, con versiones/pin verificables, sin modificar `/tmp/sre-system-dev-venv` que usa SystemDev/Web actual ni C/.venv compartido. Preflight offline/red bloqueada antes de un nuevo arranque. Instalar/cambiar entornos/reiniciar requieren otra aprobación; ninguno se hizo.

No hace falta implementar harness/factory ni reabrir CR-013 para cerrar esta triage de compatibilidad. Ahora mismo el resultado honesto es **BLOCKED: fuente/artefacto runner compatible no localizado localmente**, con las APIs exactas que hay que solicitar.

# ASSIGN 696-agentics-365 — Crear la PR feature/696-sre-response-quality → main en Azure DevOps (sin completar ni aprobar)

mode: IMPLEMENT (entrega autorizada por el usuario: crear la PR; no merge, no aprobación, no deploy)
feature: 696-sre-response-quality
repo: /root/soarplus-agentics (rama origen feature/696-sre-response-quality, remoto 9b67033 publicado)
delivery: {update_ado: true (solo PR), commit: false, push: false, create_pr: true, deploy: false, merge: false, approve: false}
ado_task: null (la PR no está ligada a una Task en esta asignación salvo que el usuario lo indique)

## Autorización

El usuario pidió crear la PR a main ("Si puedes créame tú la PR... solo es crearla, la tiene que validar devops").
Sin merge, sin aprobación, sin autocompletar, sin deploy.

## Pasos

1. Preflight: `git ls-remote origin refs/heads/feature/696-sre-response-quality` = 9b67033; `git ls-remote origin refs/heads/main` = 5a6ef1a (o el que
   tenga main ahora; anótalo).
2. Organización y proyecto de ADO del repo (de la URL del remoto, sin mostrar credenciales). Usa la CLI `az` con la sesión que
   ya existe en ~/.azure. Si no hay sesión válida: BLOCKED, no lo arregles con credenciales de otros sitios.
3. Política de validación de main: lista las políticas de la rama main (`az repos policy list` o equivalente) y anota:
   - validaciones de build requeridas (qué pipeline y si es obligatoria),
   - revisores obligatorios (grupos o personas) y número mínimo de aprobaciones,
   - comprobaciones de comentarios, work items o enlace a Task si existen.
   Repórtalo tal cual: es lo que el usuario necesita saber antes de que devops valide.
4. Crear la PR: origen feature/696-sre-response-quality, destino main, título
   "feat(sre): evaluación offline de calidad de respuestas (US 696): refactor en paquete system-agent/sre_quality", descripción
   = contenido de specs/696-sre-response-quality/results/PR-DRAFT-696.md (está en este repo, gitignored; léelo tal cual).
   NO marcar como autocompletar, NO aprobar, NO añadir revisores que no vengan de la política (si la política no los define,
   déjalo sin revisores y repórtalo).
5. Verificación: `az repos pr show` con el ID nuevo: estado active, source/target correctos, commits = 9b67033 y la lista de
   evaluaciones de política que se ejecutan (builds, revisores pendientes).
6. Entregable: ID de la PR, URL, política de main (validaciones y revisores requeridos y quién tiene que aprobar cada
   uno), estado actual de las validaciones tras crearla, y el nombre del pipeline de build si lo hay.

## Fuera de alcance

- Aprobar, completar (merge), abandonar la PR, o cambiar políticas. Deploy. Tags. Push. Reinicios.
- Tocar el pod de DEV o soarplus-kubernetes.

## Entregable (DONE o BLOCKED)

- Lo indicado arriba. Si BLOCKED: el motivo exacto (sesión az, permisos, política).

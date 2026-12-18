# ASSIGN 696-api-370 — Nueva rama desde origin/main para la ejecución de sre_quality_eval (sin PR, sin push)

mode: IMPLEMENT (fase 1: crear la rama y preparar; sin cambios de código todavía)
repo: /root/soarplus-api
delivery: {update_ado: false, commit: false, push: false, create_pr: false, deploy: false}

## Decisiones del usuario

- Nueva rama desde main para trabajar paso a paso. Sin PR por ahora. Solo se lleva la ejecución de `sre_quality_eval`.
- La rama actual (feature/696-sre-response-quality, 97d806a) NO se toca: queda como referencia.

## Paso A — crear la rama sin tocar el árbol actual

1. `git fetch origin` (solo refs). Usa origin/main (1545df5 o el que confirme el fetch).
2. Crea la rama en un worktree separado, SIN cambiar el árbol actual:
   `git worktree add -b feature/696-sre-eval-command /root/soarplus-api-sre-eval origin/main`
   Confirma que el árbol actual (feature/696-sre-response-quality) sigue igual: mismos cambios sin commit.
   Si el worktree no es posible: BLOCKED y avisa, no hagas checkout del árbol actual.
3. Nada de push, ni commit, ni PR.

## Paso B — inventario (solo lectura, en el worktree nuevo)

Antes de implementar, reporta:
1. Dónde se registra la capacidad de comandos de system-agent (catálogo y mapeo) y el gate de invoke en main (archivos y líneas).
2. Permisos existentes SOBRE AGENTES: helper de acceso por grupos y propiedad (is_agent_permitted_for_user u otro), dónde se usa y si se aplica a invoke.
3. Permisos existentes SOBRE PLAYBOOKS: qué comprobación hay (propiedad, visibilidad, grupos, capacidad). Cita archivo:línea.
4. Qué pasaría hoy con un usuario que tiene la capacidad pero no tiene permiso sobre el target: cómo se resuelve eval_targets / eval_task_ids y si hay un punto donde se pueda comprobar antes de reenviar a system-agent.
5. Propuesta de regla de autorización: capacidad system_agent.sre_quality_eval + permiso sobre CADA target (agente o playbook), reutilizando los helpers existentes. Admin: sin cambio. Indica qué hace falta crear y qué ya existe.

Entrega: ruta del worktree, SHA base, inventario y la propuesta. NO implementes aún: espera la aprobación del usuario.

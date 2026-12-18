# ASSIGN 696-agentics-345 — Alta de whois-agent e image-analyzer-agent en targets.json (fuente única) y commit local

mode: IMPLEMENT (datos de configuración; un commit local; sin push)
repo: /root/soarplus-agentics, rama feature/696-sre-response-quality (HEAD fd33adc, local)
delivery: {update_ado: false, commit: true (un commit), push: false, create_pr: false, deploy: false}
start_service: NOT_AUTHORIZED (el reinicio va en otra asignación, con su permiso)

## Decisión del usuario

Dar de alta dos targets de tipo agente con perfil `generic`, que es el que usan los demás agentes:
- `whois-agent` (directorio agents/whois-agent; nombre registrado = nombre del directorio, como jira-agent).
- `image-analyzer-agent` (directorio agents/image-analyzer-agent; mismo criterio).

NO se da de alta `iag-falsepositive-review` en esta asignación: no existe en el repo y el usuario debe confirmar nombre
exacto, tipo y perfil.

## Estado verificado (admiral)

- `agents/system-agent/sre_quality/data/targets.json`: versión 2.7.0, 23 entradas, sha256 ec61df9b9c12a6fa8d71… (única fuente).
- `jira-agent` ya está (agent, generic, enabled). `whois-agent` e `image-analyzer-agent` NO están.

## Pasos

1. Preflight: HEAD fd33adc; el sha256 del fichero es ec61df9b9c12a6fa8d71…; sin staged.
2. Añade las dos entradas con el mismo formato que las existentes (campos: target, target_type, profile, enabled; y
   note si el resto de entradas lo tiene). target = nombre del directorio; target_type = "agent"; profile = "generic";
   enabled = true. Orden: al final del listado, sin tocar las demás entradas.
3. Versión: sube la versión del fichero de 2.7.0 a 2.8.0 (cambio de catálogo, como en las altas anteriores). Comprueba
   en el histórico del fichero cómo se hizo la última alta y sigue el mismo criterio; repórtalo.
4. Verificación:
   - JSON válido; sin duplicados; 25 entradas (23 + 2).
   - Los dos nuevos targets se resuelven en EvalModel.targets() y tienen perfil generic cargable (EvalModel.profile).
   - Ninguna entrada existente cambia (diff: solo líneas añadidas y la versión).
   - pytest agents/system-agent/tests -q: 350 passed / 3 fallos previos. Si cambia algo por el número de targets: lista y
     para (BLOCKED), no corrijas los tests.
   - Los demás datos de data/ no se tocan.
5. Commit local: "chore(sre): add whois-agent and image-analyzer-agent targets (2.8.0)" + "Refs: #696". Solo targets.json.
   Sin push.

## Fuera de alcance

- iag-falsepositive-review (pendiente de datos del usuario).
- Reinicio de SystemDevAgent (asignación aparte, con permiso).
- Push, PR, ADO, deploy. Modelos, jueces, DB, .env, secretos.

## Entregable (DONE o BLOCKED)

- sha256 antes y después. Diff (líneas añadidas y versión). Número de entradas.
- Resultado de la carga de los dos targets y de pytest. SHA del commit.
- Criterio de versión usado y referencia al commit de la última alta.

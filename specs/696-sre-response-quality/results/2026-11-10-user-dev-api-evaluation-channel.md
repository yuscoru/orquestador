# User selects existing DEV API for actual evaluation execution

Recorded UTC2026-11-10T12:00:20Z.
Exact user:
> la evaluaciones las lanzaremos contra la api del entorno de dev, ahí está accesible nuestro SystemDevAgent publicado en nuestro pod.

Chosen future execution flow (USER-confirmed route, not independently network-verified): caller -> existing DEV environment API -> published SystemDevAgent in this pod/8080. Local monitoringAPI8000 remains read-only and frontend3000 remains the monitoring UI. No need to enable invoke on8000, remove guards, replace its launcher or introduce historical8001/granted profile. No API/CLI/frontend/DEV deployment change authorized.

This resolves the execution-channel choice raised after reading local monitor launcher. Actual DEV endpoint/auth/agent selector and bounded test inputs/cost/persistence/usage scope still must be agreed/validated before real calls. Do not guess DEV URL or retrieve/display keys. User future-tense channel selection is NOT permission to execute evaluations now, connect DB/providers/API, incur judge charges, replay source or persist new eval rows. All original no-replay/privacy/contract limitations remain; legacy recovery/source proof and coordinated8080restart first.

No service stop/start/stash/evaluator import/model/API/network/DB operation performed. Native source still unchanged,236 preserved,237 closed before stash. Existing direct own-Agentics selective111stash permission does not itself grant8080stop/start/bootstrap; service operations gate and fresh scope still pending. Target final state remains all three services up, only8080 restart as needed for changed evaluator imports.

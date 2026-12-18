<!--
  Fuente única: /root/soarplus-dev-orchestration/pi/repo-agents/soarplus-frontend-app1/AGENTS.md
  Se copia al repositorio al arrancar el worker. No se edita en el repositorio.
  [V: fuente] = verificado en el código o en la configuración citada. [PC] = por confirmar.
-->

# AGENTS.md — `soarplus-frontend-app1`

Versión: `1` · Fecha: `2026-12-18` · Commit de referencia de los datos: `457152a` (`feature/696-sre-response-quality`) · Datos recogidos por: `frontend`

## 1. Propósito y alcance

- Panel web de SOAR+ (Next.js App Router): chat, agentes, playbooks, monitorización, administración y calidad de agentes. [V: `package.json`, `src/app/layout.tsx`]
- Es solo interfaz. No ejecuta evaluaciones ni agentes. Consume la API externa. [V: `src/lib/api.ts`]
- Lo usan personas en un navegador. No hay evidencia de consumo programático desde otros repositorios. [V: código] [PC: inventario de usuarios]
- Rama base: `origin/main`. Ramas de trabajo: `feature/<US>-<slug>` según la asignación. [V: `git symbolic-ref`]

## 2. Autoridad

Cuando dos fuentes se contradicen, gana la de arriba:

1. Reglas de seguridad y de coordinación del equipo (`pi/team.md` en la orquestación).
2. Este `AGENTS.md`.
3. Documentación del repositorio: `docs/DESIGN.md` para diseño, `README.md` para arranque.
4. Especificaciones de la feature en `specs/` de la orquestación. Mandan sobre el trabajo concreto, nunca sobre estas reglas.

## 3. Arquitectura

### Rutas

Páginas en `src/app/` (App Router): `/`, `/login`, `/auth/callback`, `/chat`, `/monitoring`, `/analytics`, `/admin`, `/settings`, `/datasources`, `/domains`, `/subsystem-agents`, `/agents-quality`, `/library`, `/playbooks`, `/playbooks/runs` y `/playbooks/runs/[contextId]`. [V: `find src/app -name page.tsx`]

No documentar `/quality` ni `/quality/individual` como rutas actuales: el commit `457152a` las retiró. [V]

### Capas

- `src/app/`: páginas y rutas API de Next (`/api/metrics`, `/api/auth/callback`).
- `src/components/`: `layout/` (shell, cabecera, barra lateral), `providers/` (sesión, consultas, tema), `ui/` (primitivas shadcn/Radix mezcladas con componentes de la app).
- `src/hooks/`: `useHydration`, `useCan`.
- `src/lib/`: `api.ts` (cliente HTTP central), `types.ts` (tipos compartidos), `store/` (estado con Zustand), `idle.ts` (inactividad).
- `public/`, `tests/`, `docs/`. [V: `components.json`]

### Flujo de una página

Página cliente → hidratación y sesión (`useHydration`, `session-provider`) → permisos (`useCan`) → React Query → funciones de `api.ts` → API externa → tipos compartidos → estado local, gráfico o error. Las consultas solo se habilitan si la sesión está hidratada y la capacidad es válida. La paginación es por cursor, con `retry: false`. [V: `src/app/agents-quality/page.tsx`]

### Sesión y autenticación

- Los tokens (`accessToken`, `refreshToken`), el usuario y `isAuthenticated` se guardan en `localStorage` bajo la clave `session-storage`. [V: `src/lib/store/session.ts`]
- `app-storage` guarda `liteLLMToken` e `iaLanguage`. [V: `src/lib/store/app.ts`]
- Sin token, se redirige a `/login`, excepto desde `/login` y `/auth/callback`. [V: `session-provider.tsx`]
- Login con contraseña en `/auth/login`. SSO con Cognito y `/auth/saml/exchange`. El callback intercambia el código y consulta `/user/me`. [V: `src/lib/api.ts`, `src/app/auth/callback/page.tsx`]
- El refresco es proactivo, 5 minutos antes de expirar, con una sola petición en vuelo. Un fallo temporal no cierra sesión; un rechazo real sí. [V: `api.ts`]

### Cliente HTTP

- `apiFetch` usa JSON y `Authorization: Bearer` con el token de acceso. [V: `api.ts`]
- **Excepciones**: `apiFetchLiteLLM` usa `X-Api-Key` para `/agents` y las invocaciones. `streamChatCompletion` hace `POST /chat/completions` con el token de LiteLLM y parsea SSE. El login y el refresco tienen su propio `fetch`. No generalizar la autenticación de Cognito a inferencia. [V: `api.ts` 324–365, 646–670]
- Base de la API: `NEXT_PUBLIC_ENDPOINT`, con `http://127.0.0.1:8000` como respaldo. [V: `api.ts:9`]

### Contratos

- **Consume**: la API externa. Familias principales: autenticación y usuario, ficheros y artefactos, dominios y módulos, chat y agentes, administración y RBAC, playbooks, monitorización y consumo, configuración de LLM y límites, guardrails y calidad (`/agents-quality/*`). [V: `api.ts` completo]
- **Provee** (rutas internas de Next): `/api/metrics` (adapta consultas a Prometheus, errores 400 y 502), `/api/auth/callback` (placeholder, no hay OAuth real), y redirecciones de `/skills` y `/artifacts` a `/library`. [V: `src/app/api/`, `next.config.ts`]
- Tipos compartidos en `src/lib/types.ts`. Algunos tipos viven también en `api.ts` (por ejemplo `DirectoryUser`, `PlaybookSchedule`, `MtaExecution`, `Usage*`). Los tipos `Quality*` antiguos siguen en `types.ts` pero no corresponden a endpoints activos. [V]
- Contrato del servidor: lo define `soarplus-api`. No se ha validado contra el servidor. [PC]

## 4. Stack

- Next.js 16.2.3 resuelto (el `package.json` declara `^16.1.1`). React y react-dom 19.2.0. TypeScript 5.9.3. Zustand 5.0.8. React Query 5.90.11. Tailwind 4.1.17. ESLint 9.39.1 y `eslint-config-next` 16.0.5. [V: `package-lock.json`]
- Librerías de UI: Radix, shadcn (estilo new-york), lucide-react, sonner 2.0.7, Recharts 3.8.1, `@xyflow/react` 12.10.0, next-themes, markdown y mermaid. [V: `package.json`, `components.json`]
- Gestor: npm con `package-lock.json`. [V]
- TypeScript estricto, ES2017, `moduleResolution: bundler`, alias `@/*` → `src/*`. [V: `tsconfig.json`]
- Imagen Docker: `node:20-alpine`, `npm ci`, build standalone. [V: `Dockerfile`]
- Node local de referencia: v22.23.3. Es la receta del entorno del equipo, no el requisito del proyecto. [V: envoltorio de arranque]
- Compatibilidad exacta de Node declarada en el proyecto: [PC]

## 5. Comandos verificados

Verificados en `package.json` y `Dockerfile`. No ejecutados en la lectura.

| Acción | Comando | Fuente |
|---|---|---|
| Instalar | `npm ci` | `Dockerfile` |
| Desarrollo | `npm run dev` (`next dev`) | `package.json` |
| Producción local | `npm run start` (`next start`) | `package.json` |
| Build | `npm run build` (`next build`) | `package.json` |
| Lint | `npm run lint` (`eslint`) | `package.json` |
| Test puro | `node --experimental-strip-types --test tests/agents-quality.test.mjs` | derivado del propio test. No hay script en `package.json`. [PC: que funcione en la versión de Node usada] |

Notas:

- `npm ci` escribe `node_modules` y puede ejecutar scripts de instalación y acceder a la red. Requiere autorización.
- `next dev`, `next build` y `next start` escriben caché y procesos. El build no equivale a despliegue. El build no debe alterar la caché compartida con el modo de desarrollo.
- `tsc --noEmit` es coherente con `tsconfig.json`, pero la opción `incremental` puede escribir `tsbuildinfo`. No presentarlo como lectura pura.
- No hay script de formato configurado.

No ejecutar sin autorización: instalaciones, arranque o parada de servicios, limpieza de `.next`, pruebas con servicios reales, login, evaluaciones, invocaciones, cancelaciones, escrituras en la API, commits, push, PR o despliegue.

## 6. Convenciones de código

- Las páginas son componentes cliente con React Query. Antes de consultar, se hidrata la sesión.
- Toda llamada HTTP pasa por `api.ts`. Los errores se normalizan ahí, con un toast global deduplicado para 429 y `X-Quota-Warning`. [V]
- No usar Server Actions, RSC data fetching, `use cache` ni límites de ruta nuevos por defecto. [V: `AGENTS.md` antiguo, sección de convenciones]
- Metadatos estáticos en la raíz. [V]
- Componer primitivas de `components/ui` en lugar de editarlas. `cn` (clsx y tailwind-merge). Variantes con `cva`. Iconos con lucide. Notificaciones con sonner. [V: `components.json`, `src/lib/utils.ts`]
- Hooks y tipos compartidos. No añadir stores globales nuevos sin motivo. [V]
- Diseño: seguir `docs/DESIGN.md`. Sin cajas decorativas ni anidadas. Controles de altura 9. Radios concéntricos. Detalle en panel lateral derecho. Mono solo para códigos. Loaders reales. Excepciones documentadas: login, logo y anuncios. [V: `docs/DESIGN.md`]
- No todas las páginas cumplen la norma de diseño (por ejemplo `AgentsQuality` usa Card y modal). Cumplir la norma no equivale a certificar conformidad. [V]

## 7. Buenas prácticas

- Leer la documentación de Next.js de la versión instalada antes de programar. Está en `node_modules/next/dist/docs/`. [V: `AGENTS.md` antiguo; contenido: [PC]]
- El control de acceso en la interfaz es solo UX (`useCan`). La API es la autoridad. No usar la ocultación de menús como autorización. [V: `useCan.ts`]
- Centralizar errores y refresco en `api.ts`. No cerrar sesión por fallos transitorios (red, 5xx, 429). [V: `api.ts`, commit `7f884b1`]
- No reintroducir sondeos con reintentos concurrentes. El commit `15d898a` los corrigió. [V]
- Tests puros con `node:test` y `assert`: distinguir `null` de `0`, orden cronológico con desempate por ID, no mutar la entrada, estados de fallo y no evaluado. [V: `tests/agents-quality.test.mjs`]

## 8. Trampas conocidas

- **`.next` es un enlace a `/tmp/soarplus-frontend-next`.** Tras reiniciar el pod, el destino desaparece: recrearlo con `mkdir -p`. No borrar ni reemplazar el enlace. [V: runbook de calidad]
- **PostCSS (CJS) no encuentra `@tailwindcss/postcss`** desde `/tmp`. Solución: `NODE_PATH` apuntando a `node_modules` del repositorio en el proceso padre de Next, no en variables `NEXT_PUBLIC_` ni en `.env.local`. [V: runbook de calidad]
- **Exclusión de `.next`**: el patrón `/.next/` no ignora el enlace. Añadir `/.next` a `.git/info/exclude` en local. [V: runbook de calidad]
- **`NEXT_PUBLIC_ENDPOINT` heredado**: un valor de otro entorno envía el login a una API equivocada. Hay que fijarlo explícitamente en cada arranque. [V: runbook de calidad]
- **Hidratación**: consultar antes de rehidratar el token provoca 401 prematuros. Por eso existe la puerta de hidratación. [V: `useHydration.ts`]
- **Cognito no rota el refresh token**: se conserva el anterior si la respuesta no trae uno nuevo. [V: `api.ts`]
- **`NODE_OPTIONS` con `-r`**: `next.config.ts` normaliza el formato a `--require=`. La causa detallada: [PC]. [V: `next.config.ts`]
- **Rutas de calidad antiguas**: eliminadas en `457152a`. No seguir los checkpoints históricos como mapa actual. [V]

## 9. Seguridad y secretos

- No se encontraron ficheros `.env` en la raíz. No se han leído `.env`, `/proc/<pid>/environ`, URLs de remotos ni credenciales. [V]
- Variables públicas: `NEXT_PUBLIC_ENDPOINT`, `NEXT_PUBLIC_COGNITO_APPCLIENT_ID`, `NEXT_PUBLIC_COGNITO_DOMAIN`, `NEXT_PUBLIC_COGNITO_REDIRECT_URI`, `NEXT_PUBLIC_COGNITO_IDP_NAME`. Variable de servidor: `PROMETHEUS_URL`. [V: `api.ts`, `login/page.tsx`, `api/metrics/route.ts`]
- Secretos del cliente en tiempo de ejecución: `accessToken`, `refreshToken`, `liteLLMToken` y `llm_api_key`. Se guardan en `localStorage`. [V: stores]
- No volcar nunca: stores o storage completos, cabeceras de autenticación, respuestas de login, de ajustes o de creación de claves de API, capturas con credenciales, ni cuerpos de streams sin revisar.
- `api.ts:711` escribe un fragmento de la respuesta SSE al fallar el parseo. Revisar antes de usarlo como fuente de logs. [V]
- Los secretos del servidor nunca llevan prefijo `NEXT_PUBLIC_`.
- No asumir que la evidencia operativa de `.ops/` o `specs/` es pública ni apta para commit. [V: ficheros sin rastrear]

## 10. Forma de trabajar en una tarea

1. La asignación indica la rama, la tarea, la versión de spec y los criterios de aceptación.
2. Antes de implementar, comprobar que la tarea está aprobada y que la versión de spec es la vigente (`protocols/flujo-equipo.md`, sección 4.4). Si no, `BLOCKED`.
3. Implementar solo lo que la tarea pide. Seguir las convenciones de la sección 6 y la norma de `docs/DESIGN.md`.
4. Si la tarea cambia llamadas a la API, actualizar los tipos y las funciones de `api.ts` en el mismo commit.
5. Ejecutar la verificación indicada y registrar el resultado tal cual.
6. Commit con el id de la tarea y la versión de spec en el mensaje.
7. Reportar con `DONE`: qué se hizo, qué se verificó, qué no, y el hash del commit.

Push, PR, merge y despliegue no se hacen sin autorización explícita.

## 11. Criterio de terminado

Una tarea de este repositorio está terminada cuando cumple `protocols/flujo-equipo.md`, sección 4.6. Puntos específicos:

- Lint pertinente sin errores, y tests puros en verde.
- Build, si la tarea lo pide y el entorno lo permite.
- Verificación funcional en navegador, autorizada, con estados de carga, error y acceso denegado.
- Los contratos de cliente están al día si cambia la API.
- La comprobación de disponibilidad HTTP se separa de la validación funcional. Un 200 no certifica funcionalidad.

## 12. Documentación de referencia

- `docs/DESIGN.md`: norma de diseño vigente. Leer antes de tocar la interfaz.
- `README.md`: plantilla de `create-next-app`. No es el manual del proyecto. [V]
- `next.config.ts`, `Dockerfile`, `package.json`, `tsconfig.json` y el código: fuentes preferidas frente a descripciones antiguas.
- `.github/instructions/nextjs-app-router.instructions.md`, `data-fetching.instructions.md`, `api-and-state.instructions.md`, `components-and-styling.instructions.md`: contenido técnico útil. Están sin versionar y dependen de la carga automática de Copilot. [V]
- `.github/copilot-instructions.md`, `.github/skills/feature-delivery`, `.github/prompts/`, `.github/agents/` y `.specify/`: proceso de Copilot y de Spec Kit. No son requisitos de ejecución.

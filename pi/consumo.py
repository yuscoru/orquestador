#!/usr/bin/env python3
"""Consumo de los roles del equipo, leído de las sesiones de Pi (solo lectura).

Pi guarda en cada mensaje del asistente el modelo, el nivel de razonamiento, los tokens y el coste
calculado con el catálogo de modelos. Este script suma esos datos por rol, modelo y ventana de tiempo,
y permite comparar la misma tarea hecha con modelos distintos (coste frente a calidad).

Subcomandos:
  resumen    consumo por rol, modelo y razonamiento (toda la sesión o una ventana)
  trabajo    consumo de una asignación concreta (ASK o ASSIGN) o de una ventana manual
  registrar  guarda el consumo de un trabajo en specs/_equipo/consumo/registro.csv
  calificar  añade la calidad (1 a 5), los errores detectados y notas a un registro
  comparar   compara los registros de un mismo objetivo: coste, tokens, duración y calidad

Limitaciones (importantes al leer los números):
  - El coste es el del catálogo de Pi (unidad: la del catálogo, normalmente dólares). No es la factura.
  - Una asignación mide al worker desde que recibe el ASK/ASSIGN hasta que admiral recibe la respuesta.
    No incluye el coste de admiral en ese tiempo. Si hubo un reenvío, la ventana lo incluye.
  - La calidad no se mide aquí: la pone una persona con la rúbrica de specs/_equipo/consumo/RUBRICA.md.
"""
import argparse
import csv
import glob
import json
import os
import re
import sys
from datetime import datetime, timezone

HOME = os.environ.get("SOARPLUS_PI_HOME", os.path.expanduser("~/.pi-team"))
ORCH = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REGISTRO = os.path.join(ORCH, "specs", "_equipo", "consumo", "registro.csv")
ROLES = ["admiral", "agentics", "api", "frontend"]
COLUMNAS = [
    "fecha_registro", "id", "fase", "objetivo", "commit", "rol", "modelos", "razonamiento",
    "mensajes", "tokens_entrada", "tokens_salida", "cache_lectura", "cache_escritura",
    "tokens_razonamiento", "coste", "duracion_min", "calidad", "errores", "notas",
    "desde", "hasta",
]


def etiqueta_actual():
    try:
        return open(os.path.join(HOME, "team-session")).read().strip()
    except OSError:
        return "soarplus"


def ruta_sesion(rol, etiqueta):
    patron = os.path.join(HOME, rol, "sessions", "*", f"*_{etiqueta}-{rol}.jsonl")
    return sorted(glob.glob(patron))


def leer(rol, etiqueta):
    """Genera los eventos JSON de la sesión del rol, en orden."""
    for ruta in ruta_sesion(rol, etiqueta):
        with open(ruta, encoding="utf-8") as f:
            for linea in f:
                try:
                    yield json.loads(linea)
                except ValueError:
                    continue


def ts(texto):
    if not texto:
        return None
    t = texto.replace("Z", "+00:00")
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", t):
        t += "T00:00:00+00:00"
    d = datetime.fromisoformat(t)
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def mensajes_asistente(rol, etiqueta, desde=None, hasta=None):
    for e in leer(rol, etiqueta):
        m = e.get("message")
        if not isinstance(m, dict) or m.get("role") != "assistant" or not m.get("usage"):
            continue
        t = ts(e.get("timestamp"))
        if t is None:
            continue
        if desde and t < desde:
            continue
        if hasta and t > hasta:
            continue
        yield t, m


def sumar(mensajes):
    """Agrupa por (modelo, razonamiento)."""
    grupos = {}
    for t, m in mensajes:
        u = m["usage"]
        clave = (f"{m.get('provider')}/{m.get('model')}", m.get("thinkingLevel") or "-")
        g = grupos.setdefault(clave, dict(n=0, i=0, o=0, cr=0, cw=0, r=0, c=0.0, ini=t, fin=t))
        g["n"] += 1
        g["i"] += u.get("input", 0)
        g["o"] += u.get("output", 0)
        g["cr"] += u.get("cacheRead", 0)
        g["cw"] += u.get("cacheWrite", 0)
        g["r"] += u.get("reasoning", 0)
        g["c"] += (u.get("cost") or {}).get("total", 0.0)
        g["ini"] = min(g["ini"], t)
        g["fin"] = max(g["fin"], t)
    return grupos


def totales(grupos):
    tot = dict(n=0, i=0, o=0, cr=0, cw=0, r=0, c=0.0)
    for g in grupos.values():
        for k in tot:
            tot[k] += g[k]
    return tot


def fmt_tabla(filas, cabecera):
    filas = [[str(x) for x in f] for f in filas]
    anchos = [max([len(c)] + [len(f[i]) for f in filas]) for i, c in enumerate(cabecera)]
    linea = lambda f: "  ".join(x.rjust(anchos[i]) if i >= 3 else x.ljust(anchos[i]) for i, x in enumerate(f))
    print(linea(cabecera))
    print("  ".join("-" * a for a in anchos))
    for f in filas:
        print(linea(f))


def n(x):
    return f"{x:,}".replace(",", ".")


CAB = ["rol", "modelo", "razon.", "mensajes", "entrada", "salida", "cache_lect.", "coste"]


def cmd_resumen(a):
    etiqueta = a.etiqueta or etiqueta_actual()
    desde, hasta = ts(a.desde), ts(a.hasta)
    roles = [a.rol] if a.rol else ROLES
    filas, global_ = [], dict(n=0, i=0, o=0, cr=0, cw=0, r=0, c=0.0)
    for rol in roles:
        grupos = sumar(mensajes_asistente(rol, etiqueta, desde, hasta))
        for (modelo, razon), g in sorted(grupos.items(), key=lambda kv: -kv[1]["c"]):
            filas.append([rol, modelo, razon, n(g["n"]), n(g["i"]), n(g["o"]), n(g["cr"]), f"{g['c']:.3f}"])
        for k, v in totales(grupos).items():
            global_[k] += v
    print(f"Sesión de equipo: {etiqueta}" + (f"  desde {a.desde}" if a.desde else "") + (f"  hasta {a.hasta}" if a.hasta else ""))
    fmt_tabla(filas, CAB)
    print(f"\nTotal: {n(global_['n'])} mensajes, {n(global_['i'])} tokens de entrada, {n(global_['o'])} de salida, "
          f"{n(global_['cr'])} de caché leída, coste {global_['c']:.3f} (unidad del catálogo de Pi)")


def worker_de(id_):
    m = re.search(r"-(agentics|api|frontend)-\d+$", id_)
    return m.group(1) if m else None


def ventana_de_asignacion(id_, etiqueta):
    """Inicio: el worker recibe ASK/ASSIGN. Fin: admiral recibe ANSWER/DONE/BLOCKED con ese id."""
    rol = worker_de(id_)
    if not rol:
        sys.exit(f"No puedo deducir el worker del id '{id_}'. Usa --rol, --desde y --hasta.")
    inicio = None
    for e in leer(rol, etiqueta):
        if e.get("type") == "custom_message" and re.search(rf"\[(ASK|ASSIGN) id={re.escape(id_)}\]", str(e.get("content", ""))):
            inicio = ts(e.get("timestamp"))
            break
    if inicio is None:
        sys.exit(f"No encuentro en la sesión de {rol} ({etiqueta}) la recepción de [ASK|ASSIGN id={id_}].")
    fin = None
    for e in leer("admiral", etiqueta):
        if e.get("type") == "custom_message" and re.search(rf"\[(ANSWER|DONE|BLOCKED) id={re.escape(id_)}\]", str(e.get("content", ""))):
            t = ts(e.get("timestamp"))
            if t and t >= inicio:
                fin = t
                break
    return rol, inicio, fin


def medir(a):
    etiqueta = a.etiqueta or etiqueta_actual()
    if a.desde or a.hasta or a.rol:
        rol = a.rol
        if not rol:
            sys.exit("Con una ventana manual hay que indicar --rol.")
        desde, hasta = ts(a.desde), ts(a.hasta)
    else:
        rol, desde, hasta = ventana_de_asignacion(a.id, etiqueta)
    grupos = sumar(mensajes_asistente(rol, etiqueta, desde, hasta))
    if not grupos:
        sys.exit("No hay mensajes del asistente en esa ventana.")
    tot = totales(grupos)
    ini = min(g["ini"] for g in grupos.values())
    fin = max(g["fin"] for g in grupos.values())
    return dict(
        id=a.id, rol=rol, etiqueta=etiqueta, desde=desde.isoformat() if desde else "", hasta=hasta.isoformat() if hasta else "",
        abierta=hasta is None, grupos=grupos, tot=tot,
        modelos="; ".join(sorted({k[0] for k in grupos})), razon="; ".join(sorted({k[1] for k in grupos})),
        duracion=(fin - ini).total_seconds() / 60,
    )


def mostrar(r):
    print(f"Trabajo: {r['id']}   rol: {r['rol']}   sesión: {r['etiqueta']}")
    print(f"Ventana: {r['desde'] or 'inicio'}  ->  {r['hasta'] or 'sin cerrar (hasta el último mensaje)'}")
    filas = [[r["rol"], k[0], k[1], n(g["n"]), n(g["i"]), n(g["o"]), n(g["cr"]), f"{g['c']:.3f}"] for k, g in r["grupos"].items()]
    fmt_tabla(filas, CAB)
    t = r["tot"]
    print(f"\nTotal: {n(t['n'])} mensajes, coste {t['c']:.3f}, duración {r['duracion']:.1f} min")
    if r["abierta"]:
        print("Aviso: no se encontró la respuesta de cierre; la ventana llega hasta el último mensaje del worker.")


def cmd_trabajo(a):
    mostrar(medir(a))


def leer_registro():
    if not os.path.exists(REGISTRO):
        return []
    with open(REGISTRO, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def escribir_registro(filas):
    os.makedirs(os.path.dirname(REGISTRO), exist_ok=True)
    with open(REGISTRO, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNAS)
        w.writeheader()
        w.writerows(filas)


def cmd_registrar(a):
    r = medir(a)
    t = r["tot"]
    fila = {
        "fecha_registro": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "id": a.id, "fase": a.fase,
        "objetivo": a.objetivo, "commit": a.commit or "", "rol": r["rol"], "modelos": r["modelos"], "razonamiento": r["razon"],
        "mensajes": t["n"], "tokens_entrada": t["i"], "tokens_salida": t["o"], "cache_lectura": t["cr"],
        "cache_escritura": t["cw"], "tokens_razonamiento": t["r"], "coste": f"{t['c']:.4f}",
        "duracion_min": f"{r['duracion']:.1f}", "calidad": "", "errores": "", "notas": a.notas or "",
        "desde": r["desde"], "hasta": r["hasta"],
    }
    filas = leer_registro()
    filas.append(fila)
    escribir_registro(filas)
    mostrar(r)
    print(f"\nRegistrado en {REGISTRO}. Falta la calidad: calificar {a.id} --calidad 1-5 --errores N")


def cmd_calificar(a):
    filas = leer_registro()
    coincide = [f for f in filas if f["id"] == a.id]
    if not coincide:
        sys.exit(f"No hay registro con id '{a.id}'.")
    f = coincide[-1]
    if a.calidad is not None:
        f["calidad"] = str(a.calidad)
    if a.errores is not None:
        f["errores"] = str(a.errores)
    if a.notas:
        f["notas"] = (f["notas"] + " | " if f["notas"] else "") + a.notas
    escribir_registro(filas)
    print(f"Actualizado {a.id}: calidad={f['calidad']} errores={f['errores']}")


def cmd_comparar(a):
    filas = [f for f in leer_registro() if a.objetivo.lower() in f["objetivo"].lower()]
    if not filas:
        sys.exit("No hay registros con ese objetivo.")
    filas.sort(key=lambda f: float(f["coste"] or 0))
    salida = []
    for f in filas:
        coste = float(f["coste"] or 0)
        cal = float(f["calidad"]) if f["calidad"] else None
        por_punto = f"{coste / cal:.3f}" if cal else "-"
        salida.append([f["id"], f["modelos"], f["razonamiento"], n(int(f["tokens_entrada"] or 0)), n(int(f["tokens_salida"] or 0)),
                       f"{coste:.3f}", f["duracion_min"], f["calidad"] or "-", f["errores"] or "-", por_punto])
    print(f"Objetivo: {a.objetivo}")
    fmt_tabla(salida, ["id", "modelo", "razon.", "entrada", "salida", "coste", "min", "calidad", "errores", "coste/punto"])
    print("\nLa calidad (1-5) y los errores los pone una persona con la rúbrica. 'coste/punto' = coste / calidad.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def comunes(s):
        s.add_argument("--etiqueta", help="sesión de equipo (por defecto, la actual)")
        s.add_argument("--rol", choices=ROLES, help="rol (ventana manual)")
        s.add_argument("--desde", help="inicio ISO, p. ej. 2026-12-18T08:00")
        s.add_argument("--hasta", help="fin ISO")

    s = sub.add_parser("resumen"); comunes(s); s.set_defaults(f=cmd_resumen)
    s = sub.add_parser("trabajo"); s.add_argument("id", help="id de la asignación, p. ej. 696-agentics-415"); comunes(s); s.set_defaults(f=cmd_trabajo)
    s = sub.add_parser("registrar"); s.add_argument("id"); comunes(s)
    s.add_argument("--fase", required=True, choices=["analisis", "clarificacion", "planificacion", "implementacion", "operacion"])
    s.add_argument("--objetivo", required=True, help="texto que identifica la tarea comparable")
    s.add_argument("--commit", help="commit del repo analizado, para poder repetir la prueba")
    s.add_argument("--notas"); s.set_defaults(f=cmd_registrar)
    s = sub.add_parser("calificar"); s.add_argument("id")
    s.add_argument("--calidad", type=float); s.add_argument("--errores", type=int); s.add_argument("--notas")
    s.set_defaults(f=cmd_calificar)
    s = sub.add_parser("comparar"); s.add_argument("--objetivo", required=True); s.set_defaults(f=cmd_comparar)

    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()

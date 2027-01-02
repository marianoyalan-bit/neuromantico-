#!/usr/bin/env python3
"""Reloj: ahora, entre dos momentos y marcas guardadas."""
import argparse, json, os, sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
ARCH = os.environ.get("TIEMPO_MARCAS", os.path.expanduser("~/.tiempo_marcas.json"))

def leer(s, zona):
    d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=zona)

def texto(seg):
    signo, seg = ("-" if seg < 0 else ""), abs(int(round(seg)))
    partes = []
    for n, u, us in ((86400, "día", "días"), (3600, "hora", "horas"), (60, "minuto", "minutos"), (1, "segundo", "segundos")):
        c, seg = divmod(seg, n)
        if c: partes.append(f"{c} {u if c == 1 else us}")
    return signo + (", ".join(partes[:2]) or "0 segundos")

def marcas():
    try:
        with open(ARCH) as f: return json.load(f)
    except FileNotFoundError: return {}

def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    for n, args in (("ahora", []), ("entre", ["inicio", "fin"]), ("marca", ["nombre"]), ("desde", ["nombre"])):
        q = s.add_parser(n); q.add_argument("--zona", default="UTC")
        for a in args: q.add_argument(a)
    a = p.parse_args()
    try: z = ZoneInfo(a.zona)
    except Exception: sys.exit(f"Zona desconocida: {a.zona}")
    hoy = datetime.now(timezone.utc)
    if a.c == "ahora": print(hoy.astimezone(z).isoformat(timespec="seconds"), a.zona)
    elif a.c == "entre":
        try: print(texto((leer(a.fin, z) - leer(a.inicio, z)).total_seconds()))
        except ValueError: sys.exit("Fecha mal escrita. Ejemplo: 2027-01-01T20:30")
    elif a.c == "marca":
        m = marcas(); m[a.nombre] = hoy.isoformat()
        with open(ARCH, "w") as f: json.dump(m, f)
        print("marcado:", a.nombre, hoy.astimezone(z).isoformat(timespec="seconds"))
    else:
        m = marcas()
        if a.nombre not in m: sys.exit(f"No hay marca: {a.nombre}")
        print(texto((hoy - datetime.fromisoformat(m[a.nombre])).total_seconds()))
if __name__ == "__main__": main()

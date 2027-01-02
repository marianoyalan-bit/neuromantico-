#!/usr/bin/env python3
"""Bitácora en un archivo de texto: sólo agrega, nunca borra."""
import argparse, os, sys, unicodedata
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
ARCH = os.environ.get("BITACORA", os.path.expanduser("~/bitacora.md"))
ESTADOS = ["confirmado", "contado", "decidido", "hipotesis"]
plano = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")
linea = lambda s: " ".join(s.split())

def entradas():
    try:
        with open(ARCH, encoding="utf-8") as f: t = f.read()
    except FileNotFoundError: return []
    return ["## " + e.strip() for e in ("\n" + t).split("\n## ")[1:]]

def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    q = s.add_parser("anotar"); q.add_argument("tema"); q.add_argument("texto"); q.add_argument("--estado", choices=ESTADOS, default="contado"); q.add_argument("--sigue"); q.add_argument("--zona", default="UTC")
    q = s.add_parser("buscar"); q.add_argument("palabras"); q.add_argument("--max", type=int, default=8)
    q = s.add_parser("ultimas"); q.add_argument("n", type=int, nargs="?", default=5)
    a = p.parse_args()
    if a.c == "anotar":
        try: h = datetime.now(timezone.utc).astimezone(ZoneInfo(a.zona)).isoformat(timespec="seconds")
        except Exception: sys.exit(f"Zona desconocida: {a.zona}")
        if not linea(a.tema) or not linea(a.texto): sys.exit("Falta el tema o el texto")
        e = f"\n## {h} · {linea(a.tema)}\n- {a.estado.upper()}: {linea(a.texto)}\n" + (f"- SIGUE: {linea(a.sigue)}\n" if a.sigue else "")
        with open(ARCH, "a", encoding="utf-8") as f: f.write(e)
        print("anotado en", ARCH)
        return
    es = entradas()
    if a.c == "buscar":
        ps = plano(a.palabras).split(); es = [e for e in es if ps and all(w in plano(e) for w in ps)][-a.max:] if a.max > 0 else []
    else: es = es[-a.n:] if a.n > 0 else []
    print("\n\n".join(reversed(es)) or "Sin resultados")
if __name__ == "__main__": main()

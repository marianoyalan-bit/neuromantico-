#!/usr/bin/env python3
"""Autonomía, ritmo de descarga y energía de movimiento."""
import argparse, sys
from datetime import datetime

def bateria(v, ah, w, uso=.8):
    if min(v, ah, w) <= 0 or not 0 < uso <= 1: raise ValueError("los valores tienen que ser mayores que cero y el uso, hasta 1")
    return v * ah, v * ah * uso / w

def ritmo(p1, h1, p2, h2):
    f = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00"))
    h = (f(h2) - f(h1)).total_seconds() / 3600
    if h <= 0: raise ValueError("la segunda lectura tiene que ser posterior")
    if not all(0 <= p <= 100 for p in (p1, p2)): raise ValueError("el porcentaje va de 0 a 100")
    return (p2 - p1) / h, h

def mover(kg, v):
    if kg < 0: raise ValueError("el peso no puede ser negativo")
    return .5 * kg * v * v

def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    q = s.add_parser("bateria"); [q.add_argument(n, type=float) for n in ("v", "ah", "w")]; q.add_argument("--uso", type=float, default=.8)
    q = s.add_parser("ritmo"); q.add_argument("p1", type=float); q.add_argument("h1"); q.add_argument("p2", type=float); q.add_argument("h2")
    q = s.add_parser("mover"); q.add_argument("kg", type=float); q.add_argument("v", type=float)
    a = p.parse_args()
    try:
        if a.c == "bateria": e, h = bateria(a.v, a.ah, a.w, a.uso); print(f"{e:.0f} Wh; a {a.w:g} W dura {h:.1f} h usando el {a.uso:.0%}")
        elif a.c == "ritmo":
            r, h = ritmo(a.p1, a.h1, a.p2, a.h2)
            print(f"{r:+.1f} % por hora" + (f"; quedan {a.p2 / -r:.1f} h" if r < 0 else "") + ("; ojo: pasaron menos de 15 minutos" if h < .25 else ""))
        else: print(f"{mover(a.kg, a.v):.1f} J")
    except (ValueError, TypeError) as e: sys.exit(f"Error: {e}")
if __name__ == "__main__": main()

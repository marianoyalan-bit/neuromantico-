#!/usr/bin/env python3
"""Distancia, rumbo, eco y ubicación en un plano."""
import argparse, math, sys

def tierra(a, b, c, d):
    if not all(-90 <= v <= 90 for v in (a, c)) or not all(-180 <= v <= 180 for v in (b, d)): raise ValueError("coordenadas fuera de rango")
    p, q, l = math.radians(a), math.radians(c), math.radians(d - b)
    h = math.sin((q - p) / 2) ** 2 + math.cos(p) * math.cos(q) * math.sin(l / 2) ** 2
    r = math.degrees(math.atan2(math.sin(l) * math.cos(q), math.cos(p) * math.sin(q) - math.sin(p) * math.cos(q) * math.cos(l)))
    return 2 * 6371008.8 * math.asin(math.sqrt(min(1, h))), r % 360

def eco(t, temp=20):
    if t < 0: raise ValueError("el tiempo no puede ser negativo")
    return (331.3 + 0.606 * temp) * t / 2

def ubicar(ps):
    if len(ps) < 3: raise ValueError("hacen falta tres puntos o más")
    x0, y0, d0 = ps[0]; A = B = C = D = E = 0
    for x, y, d in ps[1:]:
        u, v = 2 * (x - x0), 2 * (y - y0); w = d0**2 - d**2 + x*x - x0*x0 + y*y - y0*y0
        A += u*u; B += u*v; C += v*v; D += u*w; E += v*w
    det = A*C - B*B
    if det <= 1e-9 * max(A, C) ** 2: raise ValueError("los puntos están en línea: mové uno")
    x, y = (D*C - B*E) / det, (A*E - B*D) / det
    return x, y, max(abs(math.hypot(x - a, y - b) - d) for a, b, d in ps)

def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    q = s.add_parser("tierra"); q.add_argument("n", type=float, nargs=4)
    q = s.add_parser("eco"); q.add_argument("t", type=float); q.add_argument("--temp", type=float, default=20)
    q = s.add_parser("ubicar"); q.add_argument("p", nargs="+")
    # las coordenadas negativas no son opciones
    for q in s.choices.values(): q._negative_number_matcher = __import__("re").compile(r"^-[\d.]+(,.*)?$")
    a = p.parse_args()
    try:
        if a.c == "tierra":
            m, r = tierra(*a.n); print(f"{m:.1f} m, rumbo {r:.0f}° ({'N NE E SE S SO O NO'.split()[round(r/45) % 8]})")
        elif a.c == "eco": print(f"{eco(a.t, a.temp):.3f} m")
        else:
            x, y, e = ubicar([tuple(map(float, i.split(","))) for i in a.p]); print(f"x={x:.2f} y={y:.2f}, desacuerdo máximo {e:.2f}")
    except (ValueError, TypeError) as e: sys.exit(f"Error: {e}")
if __name__ == "__main__": main()

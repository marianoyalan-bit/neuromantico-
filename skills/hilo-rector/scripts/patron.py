#!/usr/bin/env python3
"""Ocho pasos -> un próximo paso y una combinación. Misma entrada, misma salida, siempre."""
import argparse, hashlib, json, math, os, sys, unicodedata
from html import escape
# (clave, pregunta, qué hacer si falta). El orden de la lista es el de lectura.
PASOS = [
    ("origen", "¿De dónde sale?", "Buscar la prueba"),
    ("influye", "¿Qué más influye?", "Buscar qué más influye"),
    ("medida", "¿Contra qué lo comparo?", "Medir y comparar"),
    ("recursos", "¿Con qué cuento?", "Ver qué hay a mano"),
    ("alternativa", "Si no resuelve, ¿qué otro camino hay?", "Pensar otro camino"),
    ("otros", "¿Lo puede usar otro?", "Simplificarlo"),
    ("registro", "¿Cómo llegué?", "Anotar cómo llegué"),
    ("cambio", "¿Qué me haría cambiar de idea?", "Pensar qué lo desmentiría"),
]
ORDEN = ["origen", "medida", "cambio", "influye", "recursos", "alternativa", "otros", "registro"]
ESTADOS = ("confirmado", "contado", "hipotesis")

def igualar(s):
    """Mayúsculas, espacios y forma de los acentos no cambian la combinación."""
    return " ".join(unicodedata.normalize("NFC", str(s)).casefold().split())

def leer(ruta):
    with open(ruta, encoding="utf-8") as f: d = json.load(f)
    if not isinstance(d, dict): raise ValueError("el archivo tiene que ser un objeto JSON")
    sobran = set(d) - {c for c, *_ in PASOS} - {"tema", "estado"}
    if sobran: raise ValueError("no conozco: " + ", ".join(sorted(sobran)))
    estado = igualar(d.get("estado", "hipotesis"))
    if estado not in ESTADOS: raise ValueError("estado: " + ", ".join(ESTADOS))
    return {"tema": igualar(d.get("tema", "")), "estado": estado, **{c: igualar(d.get(c, "")) for c, *_ in PASOS}}

def combinacion(d):
    sello = hashlib.sha256(json.dumps(d, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
    pares = [hashlib.sha256(f"{c}:{d[c]}".encode()).hexdigest()[:2].upper() if d[c] else "--" for c, *_ in PASOS]
    return pares, sello

def resolver(d):
    hacer = {c: h for c, _, h in PASOS}
    if d["origen"] and d["estado"] == "hipotesis": return "Buscar la prueba: todavía es una hipótesis"
    return next((hacer[c] for c in ORDEN if not d[c]), "Probar en chico y contrastar con el resultado")

def dibujo(d):
    pares, sello = combinacion(d); o = []
    for i, ((c, preg, _), p) in enumerate(zip(PASOS, pares)):
        y, a = 150 + i * 105, i * math.pi / 4 + .5; x = math.cos(a) * 130; z = math.sin(a)
        col = f"hsl({int(p, 16) * 360 // 256} 90% 62%)" if p != "--" else "#33406b"
        o.append(f'<line x1="{200-x:.1f}" y1="{y}" x2="{200+x:.1f}" y2="{y}" stroke="{col}" stroke-width="7" opacity=".55"/>'
                 f'<circle cx="{200-x:.1f}" cy="{y}" r="{19-5*z:.1f}" fill="{col}"/><circle cx="{200+x:.1f}" cy="{y}" r="{19+5*z:.1f}" fill="{col}"/>'
                 f'<text x="385" y="{y-6}" class="h" fill="{col}">{p}</text><text x="470" y="{y-8}">{escape(preg)}</text>')
    curva = lambda s: "M" + " L".join(f"{200+s*130*math.cos((t/10)*math.pi/4+.5):.1f} {150+t*10.5:.1f}" for t in range(71))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1120" role="img" aria-label="Combinación ' + " ".join(pares) + '"><style>text{font:26px system-ui,sans-serif;fill:#eaf2ff}.h{font:700 40px monospace}.t{font:700 38px system-ui,sans-serif}.s{font:18px monospace;fill:#8ea3d6}</style>'
            '<rect width="1000" height="1120" fill="#060a18"/><text x="40" y="70" class="t">' + escape(d["tema"][:48] or "sin tema") + '</text>'
            + "".join(f'<path d="{curva(s)}" fill="none" stroke="#7fa8ff" stroke-width="3" opacity=".45"/>' for s in (-1, 1)) + "".join(o)
            + f'<text x="40" y="1020">Sigue: {escape(resolver(d))}</text><text x="40" y="1070" class="s">{sello}</text></svg>')

def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    s.add_parser("nuevo"); q = s.add_parser("leer"); q.add_argument("archivo"); q.add_argument("--svg")
    q = s.add_parser("comparar"); q.add_argument("a"); q.add_argument("b"); a = p.parse_args()
    try:
        if a.c == "nuevo": print(json.dumps({"tema": "", "estado": "hipotesis", **{c: "" for c, *_ in PASOS}}, ensure_ascii=False, indent=1))
        elif a.c == "leer":
            d = leer(a.archivo); pares, sello = combinacion(d); print("combinación:", " ".join(pares)); print("sello:", sello); print("sigue:", resolver(d))
            if a.svg:
                with open(a.svg, "w", encoding="utf-8") as f: f.write(dibujo(d))
        else:
            x, y = leer(a.a), leer(a.b); dif = [k for k in x if x[k] != y[k]]
            print("Es el mismo razonamiento" if not dif else "Cambió: " + ", ".join(dif))
    except (OSError, ValueError) as e: sys.exit(f"Error: {e}")
if __name__ == "__main__": main()

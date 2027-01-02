#!/usr/bin/env python3
"""Una sola puerta: hilo.py tiempo|espacio|energia|bitacora|patron ..."""
import importlib, os, sys
PARTES = ("tiempo", "espacio", "energia", "bitacora", "patron")
if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in PARTES: sys.exit("Uso: hilo.py " + "|".join(PARTES) + " ...")
    sys.dont_write_bytecode = True
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    parte = sys.argv.pop(1); sys.argv[0] = f"hilo.py {parte}"
    importlib.import_module(parte).main()

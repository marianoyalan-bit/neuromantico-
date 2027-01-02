# Energía

## Qué hacer

1. **Calculá con el script:**
   - `python3 scripts/hilo.py energia bateria VOLTS AMPERHORAS WATTS --uso 0.8`: cuánto dura.
   - `python3 scripts/hilo.py energia ritmo PORC1 HORA1 PORC2 HORA2`: a qué ritmo baja y cuánto queda.
   - `python3 scripts/hilo.py energia mover KILOS METROS_POR_SEGUNDO`: energía de algo que se mueve.
2. **Distinguí energía de potencia.** Wh es cuánto hay; W es qué tan rápido se gasta.
3. **Para el ritmo de la batería, usá dos lecturas separadas** por 15 minutos o más, sin cargador. Con menos, el porcentaje es demasiado grueso.
4. **Decí de dónde salió cada número:** medido, leído en la etiqueta o supuesto.

## Límites

- Un teléfono no mide la energía del ambiente, de un enchufe ni de una persona. Mide su batería, su propio movimiento y el sonido que le llega.
- El nivel de sonido sale en dBFS, relativo a ese micrófono. No son los decibeles de un sonómetro.
- **Baterías de litio:** no abrir el pack, no usarlo hinchado o golpeado, cargar con alguien presente y usar fusible.
- **Nunca indiques medir el enchufe con sensores de placas de robótica.**

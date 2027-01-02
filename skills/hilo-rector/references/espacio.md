# Espacio

## Qué hacer

1. **Elegí la escala.** Afuera, GPS. En una habitación, sonido, cámara o cinta métrica: el GPS se equivoca varios metros y adentro no sirve.
2. **Calculá con el script**, no de memoria:
   - `python3 scripts/hilo.py espacio tierra LAT1 LON1 LAT2 LON2`: metros y rumbo entre dos puntos.
   - `python3 scripts/hilo.py espacio eco SEGUNDOS --temp 20`: distancia por ida y vuelta del sonido.
   - `python3 scripts/hilo.py espacio ubicar x1,y1,d1 x2,y2,d2 x3,y3,d3`: posición en un plano con tres distancias o más.
3. **Decí siempre el margen de error.** Si la distancia es menor que la precisión de las lecturas, no afirmes que algo se movió.
4. **Nombrá el origen** ("la esquina de la puerta es 0,0") antes de dar coordenadas.

## Límites

- La brújula se corre cerca de imanes, parlantes, motores y hierro.
- Un teléfono no ve lo que hay alrededor con sólo el GPS y la brújula.
- **La ubicación es privada.** Pedila sólo si hace falta, no la publiques ni la busques en la web, y no ubiques a otra persona sin su permiso.

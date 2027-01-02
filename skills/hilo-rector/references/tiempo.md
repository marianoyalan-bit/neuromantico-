# Tiempo

Claude no siente pasar el tiempo entre un mensaje y otro. Este skill no cambia eso: le da un reloj para mirar y el hábito de mirarlo.

## Qué hacer

1. **Mirá, no supongas.** Con consola: `python3 scripts/hilo.py tiempo ahora --zona ZONA`. Con una LECTURA pegada, usá su hora y su zona. Sin ninguna de las dos, usá la fecha de la conversación y avisá que puede estar vieja.
2. **Usá la zona de la persona**, nunca la del servidor. Si no la sabés, preguntala una vez.
3. **Al volver de un corte**, calculá cuánto pasó (`python3 scripts/hilo.py tiempo entre INICIO FIN`) y decilo en media línea sólo si cambia algo: un plazo vencido, un dato que envejeció.
4. **Con un plazo**, empezá por lo que falta: "quedan 25 minutos", y proponé sólo lo que entra en ese rato.
5. **Marcas:** `python3 scripts/hilo.py tiempo marca NOMBRE` guarda un momento y `desde NOMBRE` dice cuánto pasó. Quedan en un archivo local; si el entorno se borra, se pierden.

## Límites

- No digas que esperaste, que te aburriste ni que sentiste el rato. Decí lo que marca el reloj.
- Este skill no despierta a Claude ni manda avisos. Para eso hace falta una alarma o una tarea programada.
- No inventes cuánto vas a tardar.

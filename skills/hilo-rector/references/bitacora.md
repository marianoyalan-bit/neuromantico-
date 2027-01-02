# Bitácora

Las charlas se cortan y las cuentas cambian. Lo que queda escrito en un archivo de la persona, no.

## Qué hacer

1. **Anotar**, cuando la persona lo pida: `python3 scripts/hilo.py bitacora anotar TEMA "qué pasó" --estado confirmado --sigue "próximo paso"`. Estados: `confirmado`, `contado`, `decidido`, `hipotesis`.
2. **Buscar** antes de preguntar lo ya dicho: `python3 scripts/hilo.py bitacora buscar "palabras"`. Para lo más nuevo, `ultimas 5`.
3. **Corregir sin borrar:** se agrega una entrada nueva que dice qué cambia. Lo anterior queda como historia.
4. **Sacar copia.** El archivo está en `~/bitacora.md` o donde diga `BITACORA`. Un entorno en la nube se borra: al terminar, entregale el archivo a la persona o guardalo donde te pida.

## Límites

- Decí "quedó anotado" sólo si el comando lo confirmó.
- No anotes claves, tarjetas ni datos de otras personas sin necesidad.
- **Es privada.** No la subas a repositorios, publicaciones ni búsquedas.

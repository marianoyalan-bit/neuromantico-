# Hilo rector

> **Empezar por el principio.**

Parte de **Neuromántico**. Un solo skill libre para Claude, **hilo-rector**, y un lector que usa los sensores del teléfono.

| Parte | Qué le da |
|---|---|
| **tiempo** | Un reloj: qué hora es, cuánto pasó, cuánto falta |
| **espacio** | Distancia, rumbo y posición, con su margen de error |
| **energia** | Batería, consumo, autonomía y movimiento |
| **bitacora** | Anota con fecha, busca y nunca borra |
| **hilo** | Retoma dónde quedó cada proyecto y cómo se relacionan |
| **patron** | Ocho preguntas: las mismas respuestas dan siempre la misma combinación y el mismo próximo paso |

![Patrón del ejemplo](ejemplos/robot.svg)

## El lector

`docs/index.html` se abre en el navegador del teléfono. Lee el reloj, la brújula, el movimiento, la batería, el nivel de sonido y, si querés, la ubicación. Tocás **Tomar lectura**, **Copiar** y la pegás en el chat.

Los sensores piden una dirección `https`. Con GitHub Pages: *Settings → Pages → Deploy from a branch → hilo-rector → /docs*.

**Privacidad:** no manda nada a ningún lado, no graba audio, y cada sensor sensible se enciende con un botón. La ubicación sale redondeada a unos 100 m salvo que pidas la exacta.

**Tu bitácora es tuya:** acá va el método, no el contenido. El archivo queda en tu equipo y `.gitignore` lo deja afuera del repositorio.

## Instalar en Claude Code

```
/plugin marketplace add https://github.com/marianoyalan-bit/neuromantico-.git#hilo-rector
/plugin install hilo-rector@hilo-rector
```

Después alcanza con decir **«hilo rector»**.

## Qué no hace

Claude no lee el teléfono solo ni siente pasar el tiempo: recibe la lectura que vos pegás. No todos los teléfonos y navegadores entregan todos los datos; lo que falta sale como `null`.

## Probar

`python3 pruebas/test.py` (Python 3.9 o más nuevo, sin instalar nada).

Licencia MIT: usalo, cambialo y compartilo.

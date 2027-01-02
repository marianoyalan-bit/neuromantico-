# Patrón de razonamiento

Ocho preguntas, siempre las mismas. Con las mismas respuestas, el resultado es el mismo en cualquier momento y en cualquier lugar.

1. **¿De dónde sale?** Una prueba, no lo que te quieren vender.
2. **¿Qué más influye?**
3. **¿Contra qué lo comparo?** Una medida real al lado.
4. **¿Con qué cuento?** Partir de lo que hay a mano.
5. **Si no resuelve, ¿qué otro camino hay?**
6. **¿Lo puede usar otro?** Simplificarlo.
7. **¿Cómo llegué?** Guardar el camino, no sólo el resultado.
8. **¿Qué me haría cambiar de idea?**

## Qué hacer

1. `python3 scripts/hilo.py patron nuevo > tema.json` y completá con lo que **dijo la persona**. Lo que no dijo queda vacío: no lo rellenes.
2. `python3 scripts/hilo.py patron leer tema.json --svg tema.svg` da la combinación (un par hexadecimal por paso), el sello completo y qué sigue.
3. `python3 scripts/hilo.py patron comparar a.json b.json` dice qué paso cambió.
4. Ante otro problema, usá las mismas ocho preguntas con respuestas nuevas.

Para decir qué sigue, primero mira la prueba, la medida y qué lo desmentiría. Una hipótesis nunca pasa a "probar" sin prueba.

## Límites

- Repite el **método** y reconoce si algo cambió. No copia una mente ni demuestra que una idea sea cierta.
- La combinación sale de las respuestas escritas: otra redacción da otra combinación, y de ella no se pueden recuperar las respuestas.
- Los pares son para mirar de un vistazo; dos respuestas distintas pueden coincidir. Para estar seguro, compará el sello.
- Lo que Claude redacta alrededor puede variar. Lo que no varía es el resultado del comando.

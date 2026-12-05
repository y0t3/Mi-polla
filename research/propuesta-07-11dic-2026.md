# Mi Polla — Selección congelada para 7 al 11 de diciembre de 2026

**Generada el sábado 5/12/2026 (hora argentina), antes de los sorteos de la semana.**
**Estado: propuesta del laboratorio; no implica inscripción en el juego ni carga automática en la APK.**

## Los diez iniciales, mantener fijos

```text
25 52 38 83 18 81 23 32 59 95
```

- Diez números exactos y distintos de dos cifras; 25 y 52, por ejemplo, son **dos números diferentes**.
- Método PRE del motor Integral, con respaldo entre dos hojas y prioridad preestablecida para `DOS_HOJAS`; aquí los diez proceden de Integral.
- **Prioridad del usuario: conservar los diez durante toda la semana.** No hay cambios automáticos; un cambio de pendiente sería una opción excepcional y debe registrarse antes del sorteo, sin aciertos retroactivos.
- Selección calculada **exclusivamente con datos hasta el viernes 4/12**. Ni el sorteo del sábado 5 ni los resultados del lunes 7 forman parte del cálculo.
- El preprocesamiento oculta completamente las cabezas de todos los turnos del lunes antes de elegir.
- Auxiliares Santiago/Neuquén: base viernes 4/12; memoria previa con fuente del jueves 3/12.
- Motor experimental de base congelado en `5bc0c45be1726c80a9b07ab3b404b3bf48fa6a4c`.
- Fuente pública: `nfgalindez-aiko/sorteos-ar`; revisión usada por el laboratorio `f6c081fb9730c708365780b36d33fbf16ea077e8`.
- Fuente auditada: [GitHub Actions 47564669997](https://github.com/y0t3/Mi-polla/actions/runs/47564669997). El informe JSON anexo incluye las veinte posiciones por Nocturna, historial y hashes de fuentes.
- **Nota especial:** el martes 8/12 es feriado nacional inamovible en Argentina. La Polla debe confirmar la programación efectiva del juego y la Nocturna Ciudad; no presumir cinco noches si LOTBA no realiza uno de los sorteos.

## Alternativa AUX fija (solo estudio, no sustituye los diez)

```text
38 23 59 28 36 34 58 18 48 69
```

Coincidencias con la principal: **38, 18, 23, 59**. Estas coincidencias no equivalen a probabilidades mayores de acierto ni justifican modificar la estrategia registrada.

## Control de la selección anterior (30/11 al 4/12)

Selección registrada el sábado 28/11:
`88 38 83 08 80 68 86 02 20 01`

| Noche | Coincidencias nuevas | Aciertos acumulados |
|:--|:--|--:|
| Lun 30/11 | 38, 02 | 2 |
| Mar 01/12 | 08 | 3 |
| Mié 02/12 | 83, 20 | 5 |
| Jue 03/12 | 80 | 6 |
| Vie 04/12 | Ninguna | **6** |

Faltaron: **88, 68, 86, 01**. Todos los cinco extractos de Ciudad Nocturna tenían **exactamente 20 posiciones y `validado:true`** en el dataset.

La semana del 30/11 al 4/12 cubrió **64 terminaciones distintas de 00–99**. Una selección aleatoria fija de diez números tendría una esperanza de **6,4/10 aciertos**, una referencia descriptiva calculada *después* de conocer los sorteos. El 6/10 no indica ventaja predictiva.

**Advertencia importante:** si se vuelve a calcular retroactivamente el inicio de la semana pasada con una base de datos que ya incluye el sábado 28/11, el laboratorio produce una selección distinta que cuenta 5/10. No es la tarjeta registrada el 28/11, que sí terminó en 6/10. En la auditoría oficial del sistema debe prevalecer siempre **la tarjeta registrada antes de jugar**, nunca una propuesta reconstruida después.

## Seguimiento de la próxima semana

Los diez se guardan tal como figuran arriba. Después de cada Nocturna realmente realizada se identifican las coincidencias entre sus veinte premios. No se asignan coincidencias a días sin sorteo y no se arrastran aciertos de la semana anterior. La app Mi Polla sigue siendo independiente del Modelo Lalo.

**Estadística:** el historial retroactivo que seleccionó la estrategia es pequeño, contiene comparaciones entre varios métodos y no constituye una demostración de ventaja frente al azar.

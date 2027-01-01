# Mi Polla · Semana compensada 7–12/12 y propuesta fija 14–18/12/2026

**Tarjeta propuesta el domingo 13/12/2026, 21:18 aprox., hora argentina, antes de comenzar el lunes 14/12.**
**No está registrada automáticamente ante el organizador ni en la APK.**

## Jugada fija propuesta para el 14–18 de diciembre

```text
03 30 02 20 04 40 34 43 23 32
```

- Diez terminaciones exactas distintas; 03 y 30 cuentan separadamente.
- Construcción: Integral con prioridad entre dos hojas; 10 candidatos Integral, 0 completados desde AUX. Cinco parejas inversas: 03/30, 02/20, 04/40, 34/43, 23/32.
- **Mantener los diez de lunes a viernes sin cambios automáticos.** Cambiar un pendiente solo bajo decisión expresa del usuario y con fecha de vigencia previa al sorteo.
- Corte de datos estricto **sábado 12/12/2026, luego de la Nocturna**. La cabeza del sábado se incorporó como último antecedente. Ninguna cifra del domingo 13 ni de la semana 14–18 fue utilizada.
- En la ejecución, el modelo declaró `cut:INICIO_SEMANA`, `previousDraw:2026-12-12` y `beforeNightCitySource` vacío para todos los turnos del lunes.
- Fuente `nfgalindez-aiko/sorteos-ar` con commit **`5d15df9302de8ff64bcfa0929b081d8cadcff3e1`**; motor experimental versionado **`5bc0c45be1726c80a9b07ab3b404b3bf48fa6a4c`**.
- [Ejecución GitHub Actions 49184140819](https://github.com/y0t3/Mi-polla/actions/runs/49184140819), artefacto `Motor-Semanal-Polla-14dic` con el informe JSON, números del sorteo, hashes de las fuentes y retrospectiva.

### AUX fijo independiente (para comparar, no mezclar)

```text
17 03 23 15 36 78 26 46 77 05
```

Coincidencias con principal: **03, 23**. Son coincidencias descriptivas, **no significan más probabilidad**.

## Cierre de la semana anterior · Nocturna Ciudad

La regla especial del organizador transformó el período nominal **7–11/12** en cinco sorteos efectivos: **lunes 7, miércoles 9, jueves 10, viernes 11 y sábado 12**. El martes 8 fue feriado y **no tuvo sorteo de Ciudad Nocturna**. El sábado sustituyó al martes y pertenece a la misma Polla.

Tarjeta principal congelada el 5/12:
`25 52 38 83 18 81 23 32 59 95`.

| Jornada válida | Nuevos aciertos | Acumulados |
|---|---|---:|
| Lun 07/12 | 25, 38, 23 | 3/10 |
| Mar 08/12 | **Feriado, sin sorteo** | 3/10 |
| Mié 09/12 | 52, 81, 95 | 6/10 |
| Jue 10/12 | Ninguno | 6/10 |
| Vie 11/12 | 83, 18, 59 | **9/10** |
| Sáb 12/12 (compensatorio) | Ninguno | **9/10** |

**Resultado auténtico: 9/10, faltó solo el 32.** El auxiliar fijo registrado en paralelo terminó **8/10**, sin hacer modificaciones.

La fuente JSON tenía las veinte posiciones pero `validado:false` en las Nocturnas del **9, 10 y 11/12**; se corroboraron puesto por puesto contra pizarras externas: [09/12](https://www.alacabeza.com/quiniela/ciudad/2026-12-09/nocturna), [10/12](https://www.alacabeza.com/quiniela/ciudad/2026-12-10/nocturna), [11/12](https://www.alacabeza.com/quiniela/ciudad/2026-12-11/nocturna). Los extractos del **lunes 7 y sábado 12** figuran `validado:true`. El [12/12](https://www.alacabeza.com/quiniela/ciudad/2026-12-12/nocturna) consta en la fuente externa y coincide con el JSON. **Las tres noches corroboradas no se deben etiquetar como validadas internamente por la fuente.**

La comparación retrospectiva reconstruida el 13/12 con el historial ampliado da una tarjeta principal distinta para el 7/12 que hubiera conseguido 8/10, pero **no modifica el 9/10 de la tarjeta realmente registrada ANTES de la semana**. El laboratorio conserva ambas mediciones sin mezclarlas.

## Advertencias para la app

La APK Mi Polla actual codifica cinco días de lunes a viernes y, si se consulta la semana 7–12, **omitirá el sábado compensatorio** y mostrará el martes feriado. El motor de investigación incorporó la excepción correctamente, pero **esa corrección todavía no se integró ni compiló en la APK**. Conviene incorporarla en el próximo ajuste de calendario, preservando datos y registros de jugadas.

## Límite estadístico

El resultado 9/10 es alentador para estudiar la estrategia, pero no valida capacidad predictiva. En la semana cerrada salieron 60 terminaciones distintas; cualquier selección fija aleatoria de diez tendría una media de 6/10 sobre estos resultados. El motor no garantiza ninguna cifra y puede rendir peor en semanas futuras.

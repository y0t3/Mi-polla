# Mi Polla · Jugada congelada 30/11 al 04/12/2026

**Estado: propuesta de diez números — generada y registrada el sábado 28/11/2026, antes de la semana objetivo.** La persona debe confirmarla e ingresarla en la app y en la Polla; registrarla aquí no equivale a inscribirse.

## Nuestros diez · estrategia fija principal

```text
88 38 83 08 80 68 86 02 20 01
```

- Diez números de 2 cifras, sin repeticiones; todos cuentan **exactamente** (38 y 83 no son iguales).
- El motor Integral con prioridad a dos hojas produjo los diez; el auxiliar independiente no tuvo que completar ninguno.
- **No cambiarlos automáticamente** de lunes a viernes. Reemplazos pendientes, solo si el jugador lo decide y antes del sorteo, sin retroactividad.
- Datos disponibles hasta la Nocturna Ciudad del **viernes 27/11/2026**. No se utilizó ninguna cabeza del lunes 30/11 ni de los días 1–4 de diciembre.
- El sábado 28 también puede haber sorteos de otras jurisdicciones, pero **no se incluyeron**; el corte fue fijado en viernes 27, deliberadamente.
- Fuente de los 20 premios Ciudad del viernes 27: `validado:true` en el dataset consultado.
- Informe completo y trazabilidad: [ejecución GitHub Actions 46198702824](https://github.com/y0t3/Mi-polla/actions/runs/46198702824), fuente de datos revisión `555f67bcec210c6304eb90266a51f46826e032ba`; motor integral congelado `5bc0c45be1726c80a9b07ab3b404b3bf48fa6a4c`; hash SHA-256 de fuentes registrado en artefacto.
- La hoja del lunes 30 no aportó ninguna cabeza al cálculo de esta selección. El antecedente usado es viernes 27.

## Auxiliar independiente, solo comparación

```text
78 37 48 58 47 56 79 68 05 08
```

Coincidencias con el principal: **68, 08**. Esta segunda lista es referencia de estudio, **no** incorpora cambios a los diez registrados.

## Semana anterior 23/11–27/11 (jugada fijada previamente)

Selección congelada el 21/11:
`48 84 19 91 18 81 47 74 79 97`.

- 23/11: 0 nuevos; acumulado 0.
- 24/11: 84, 74; acumulado 2.
- 25/11: 47, 97; acumulado 4.
- 26/11: 91; acumulado 5.
- 27/11: 48, 19, 18; acumulado **8/10**.
- Faltaron **81 y 79**. Datos de Ciudad Nocturna, veinte premios por día con `validado:true` en el dataset.

### Advertencia de reproducibilidad

La evaluación retrospectiva ejecutada el 28/11 **recalculó otra lista** para la semana del 23/11 (`01 10 19 91 14 41 49 94 24 42`) y le contabilizó 7/10. **Esto no cambia el 8/10 de la selección que sí se había registrado de antemano.** La diferencia puede provenir de que el dataset se amplió con la jornada del sábado 21 o de revisiones de las fuentes auxiliares; la causa exacta no está aislada. Los backtests reconstruidos con datos disponibles después no deben confundirse con propuestas históricamente congeladas.

### Límite estadístico

Los veinte premios de las cinco Nocturnas cubrieron **64 terminaciones distintas** en la semana anterior. Bajo una selección al azar de diez números distintos, la probabilidad de obtener al menos 8/10 para ese conjunto fijo de sorteos es aproximadamente **22,7 %**. El 8/10 fue un resultado positivo, pero no prueba superioridad predictiva. Esta nueva jugada también es experimental y podría tener un resultado peor.

## Seguimiento

Registrar el resultado diario, la cantidad de aciertos nuevos, los acumulados, los pendientes y cualquier modificación *siempre con fecha y hora previa al sorteo*. La app sigue siendo independiente del Modelo Lalo.

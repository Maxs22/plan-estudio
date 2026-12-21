# Semana 5: graders y juez LLM

Meta: tener métricas automáticas en las que confiás, y saber cuánto coincide tu juez LLM con vos. Unas 8 horas.

## Lecturas

- [ ] Tutorial de [Inspect](https://inspect.aisi.org.uk), el framework de evals open source del UK AI Security Institute
- [ ] Capítulo 4 de AI Engineering (diseñar un pipeline de evaluación)
- [ ] Las entregas del curso por mail sobre LLM-as-judge

## Ejercicios en el repo

- [ ] Migrar `run_evals.py` a una tarea de Inspect: dataset desde el JSONL, el clasificador como solver, scorers aparte
- [ ] Graders por código: categoría exacta, urgencia exacta y un chequeo de que `suggested_reply` no prometa plazos ni montos (regex simple)
- [ ] Juez LLM solo para lo subjetivo: ¿la respuesta sugerida es útil y tiene el tono correcto? Salida pasa/no pasa con una razón corta
- [ ] Etiquetar a mano 30 respuestas con el mismo criterio que le diste al juez
- [ ] Medir el acuerdo entre el juez y vos (porcentaje de coincidencia y en qué casos discrepan). Ajustar el prompt del juez hasta superar 85% o explicar por qué no llegás
- [ ] Primera iteración medida: un cambio de prompt apuntado al tipo de falla más frecuente de la semana 4, con números antes y después

## Inglés

- [ ] Explicar en voz alta, en inglés y grabándote, cómo validaste el juez LLM. Máximo 2 minutos

## Cierre

- [ ] Commit con la tabla antes y después en el README y la fila de la semana 5

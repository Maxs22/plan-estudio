# Semana 4: análisis de errores

Meta: saber en qué falla tu clasificador y cuánto, antes de escribir una sola métrica automática. Unas 8 horas.

## Lecturas

- [ ] Suscribirte al [curso gratis por mail de evals](https://ai.hamel.dev/eval-course) de Hamel Husain y Shreya Shankar y leer las entregas que vayan llegando
- [ ] [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), de Anthropic
- [ ] Capítulo 3 de AI Engineering, de Chip Huyen (si compraste el libro)

## Ejercicios en el repo

- [ ] Guardar cada corrida: que `run_evals.py` escriba en `evals/results/` un JSONL con entrada, salida, esperado, modelo, costo y latencia por caso
- [ ] Leer las salidas una por una, sin métricas, y anotar en `evals/error-analysis.md` qué está mal en cada falla con tus palabras
- [ ] Agrupar esas notas en 4 a 8 tipos de falla (por ejemplo: confunde comisiones con liquidación, sobreestima urgencia, respuesta que promete plazos) y contar cuántas veces aparece cada uno
- [ ] Revisar las etiquetas esperadas: si el error era tuyo y no del modelo, corregir el dataset y anotarlo
- [ ] Elegir los 2 tipos de falla más frecuentes: van a ser los objetivos de las semanas 5 y 6

## Inglés

- [ ] Escribir `evals/error-analysis.md` en inglés

## Cierre

- [ ] Commit con la tabla de tipos de falla y la fila de la semana 4 en el README

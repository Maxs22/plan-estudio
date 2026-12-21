# Semana 3: la API de Claude a fondo

Meta: saber qué pasa en cada llamada al modelo (tokens, costo, latencia, formato de salida) y poder cambiar de modelo o de prompt sin miedo. Unas 8 horas.

## Lecturas

- [ ] [Building with the Claude API](https://anthropic.skilljar.com/), de Anthropic Academy. Unas 8 horas en total: priorizá los módulos de structured output, tool use, streaming y prompt caching
- [ ] [Definir criterios de éxito](https://platform.claude.com/docs/en/test-and-evaluate/define-success), de la documentación de Claude

## Ejercicios en el repo

- [ ] Costo por request: con los precios de la página de precios de Anthropic, calcular el costo en dólares de cada llamada a partir de `usage` y sumarlo al log
- [ ] Prompt caching: marcar el system prompt como cacheable y verificar en `usage.cache_read_input_tokens` que la segunda llamada lo lee del cache
- [ ] Streaming: agregar `POST /classify/stream` que devuelva la respuesta sugerida a medida que llega (`StreamingResponse` de FastAPI)
- [ ] Modelo por variable de entorno: correr `run_evals.py` con dos modelos distintos y anotar porcentaje, costo total y latencia promedio de cada uno
- [ ] Llegar a 60 consultas en `data/consultas.jsonl`: variedad de redacción, errores de tipeo, mensajes largos, mezcla de dos problemas en una consulta
- [ ] Dockerfile multi-stage con uv que levante la API, y probarlo con `docker run`

## Inglés

- [ ] Escribir en inglés la sección "How it works" del README: qué hace cada archivo de `src/`

## Cierre

- [ ] Commit con la fila de la semana 3. Entregable de la etapa 1: servicio con salida validada, costo y latencia por request, 60 casos y Docker

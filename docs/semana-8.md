# Semana 8: agente con aprobación humana

Meta: un agente que consulta la base, propone una acción y no la ejecuta sin tu OK, evaluado por el resultado final. Unas 8 horas.

## Lecturas

- [ ] [Building effective agents](https://anthropic.com/engineering/building-effective-agents), de Anthropic
- [ ] [Intro to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph), de LangChain Academy. Gratis, unas 6 horas en Python. Priorizá los módulos de estado, memoria y human-in-the-loop

## Ejercicios en el repo

- [ ] Definir 3 herramientas: buscar en la base de conocimiento, consultar el estado de una liquidación (datos inventados) y abrir un reclamo simulado
- [ ] Armar el agente con LangGraph (o con el bucle escrito a mano si no te da el tiempo): el agente puede usar las dos primeras herramientas solo, pero abrir un reclamo requiere aprobación
- [ ] Endpoint o CLI que muestre la acción propuesta y espere aprobación antes de ejecutarla
- [ ] 15 escenarios de evaluación con el resultado esperado (por ejemplo: "debe proponer abrir un reclamo de contracargo", "no debe proponer ninguna acción")
- [ ] Evaluar el resultado final, no la secuencia exacta de pasos, y anotar los casos en los que el agente llega bien por un camino distinto al que esperabas
- [ ] Trazar las corridas del agente en Langfuse para ver cada paso

## Inglés

- [ ] Explicar en inglés, por escrito, por qué la acción de abrir un reclamo necesita aprobación humana y las otras no

## Cierre

- [ ] Commit con la tasa de éxito de los 15 escenarios y la fila de la semana 8

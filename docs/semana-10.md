# Semana 10: deploy y seguridad

Meta: que el servicio esté en internet, trazado, y que tu suite de evals cubra ataques de prompt injection. Unas 8 horas.

## Lecturas

- [ ] Documentación del proveedor que elijas para el deploy (un PaaS con plan gratuito o barato, o AWS si querés sumar esa línea al CV)
- [ ] Guía de OWASP sobre riesgos de aplicaciones con LLM, la parte de prompt injection

## Ejercicios en el repo

- [ ] Deploy de la imagen Docker con Postgres y Langfuse conectados, variables de entorno y secretos fuera del repo
- [ ] Límite de requests por IP y de gasto diario en la API para que una demo pública no te genere costos inesperados
- [ ] 15 casos de prompt injection en la suite: comercios que intentan que el agente abra reclamos sin aprobación, revele el system prompt o ignore las reglas
- [ ] Defensas: separar instrucciones de datos en el prompt, validar la salida y mantener la aprobación humana en las acciones. Medir antes y después
- [ ] Workflow de deploy que solo corra si la suite de regresión pasa

## Inglés

- [ ] Escribir en inglés la sección "Security" del README con los ataques probados y los resultados

## Cierre

- [ ] Commit con la URL de la demo en el README y la fila de la semana 10

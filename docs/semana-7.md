# Semana 7: RAG

Meta: que el asistente responda con información de una base de conocimiento, y medir por separado si encuentra el documento correcto y si la respuesta es fiel a él. Unas 8 horas.

## Lecturas

- [ ] [Contextual Retrieval](https://anthropic.com/research/contextual-retrieval), de Anthropic
- [ ] Capítulo de RAG de AI Engineering (si tenés el libro)
- [ ] README de pgvector: tipos de índice y distancia coseno

## Ejercicios en el repo

- [ ] Escribir una base de conocimiento inventada en `data/kb/`: 15 a 25 documentos cortos sobre contracargos, plazos de liquidación, aranceles, fallas de POS y gestión de cuenta
- [ ] Postgres con pgvector en Docker Compose, y un script de ingesta que parta los documentos en fragmentos, genere embeddings y los guarde
- [ ] Búsqueda híbrida: combinar similitud de embeddings con búsqueda por palabras clave (full text de Postgres) y comparar contra solo embeddings
- [ ] Probar contextual retrieval: agregar a cada fragmento una línea de contexto generada por el modelo y medir si mejora
- [ ] Eval de recuperación: para 30 consultas, anotar qué documento debería aparecer y medir si está entre los primeros 5 (recall@5)
- [ ] Eval de fidelidad: juez LLM que verifica que la respuesta solo afirma cosas que están en los fragmentos recuperados
- [ ] Endpoint `POST /answer` que use la base para responder

## Inglés

- [ ] Escribir los documentos de la base de conocimiento en español, pero el diseño del pipeline (`docs/rag.md`) en inglés

## Cierre

- [ ] Commit con recall@5 y fidelidad en el README y la fila de la semana 7

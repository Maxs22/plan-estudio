# Semana 2: FastAPI y Pydantic

Meta: que `/classify` sea un endpoint que defenderías en un code review, con entrada y salida validadas y tests que cubren el caso feliz y los errores. Unas 8 horas.

## Lecturas

- [ ] [Tutorial de FastAPI](https://fastapi.tiangolo.com/es/tutorial/), en español, hasta "Dependencias", "Manejo de errores" y "Testing". Salteá lo de seguridad y bases de datos por ahora.
- [ ] Repasar en `docs/python-para-devs-ts.md` las secciones de clases, errores y async.

## Ejercicios en el repo

- [ ] Validación de entrada: rechazar textos que sean solo espacios (un `field_validator` de Pydantic en `Query`) y testearlo
- [ ] Validación de salida: limitar `suggested_reply` a 500 caracteres en `Classification` y ver qué pasa si el modelo se pasa
- [ ] Config por `Depends`: inyectar `Settings` en el endpoint con una dependencia, igual que el clasificador, y sobreescribirla en los tests
- [ ] Error de la API: hacer que `ClaudeClassifier` capture `anthropic.APIStatusError` y `anthropic.APIConnectionError` y que el endpoint devuelva 503 con un mensaje claro
- [ ] Tests: caso feliz, 422 por texto vacío, 422 por texto solo espacios, 503 cuando el fake levanta un error de la API
- [ ] Pasar el endpoint a `async def` con `anthropic.AsyncAnthropic` y explicar en un comentario por qué no conviene mezclar llamadas bloqueantes en una función async
- [ ] `uv run mypy src` sin errores en modo strict después de todos los cambios

## Inglés

- [ ] Hacer el test gratis de 4 habilidades de [EF SET](https://efset.org/) y anotar el nivel CEFR: es la línea de base para la semana 12
- [ ] Escribir en inglés los mensajes de commit de la semana y la fila del README

## Cierre

- [ ] Commit con la fila de la semana 2 en el README: qué agregaste y los dos porcentajes de `run_evals.py`

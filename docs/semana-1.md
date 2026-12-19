# Semana 1: Python desde JS

Meta: entender cada línea de este repo y poder modificarlo sin ayuda. Unas 8 horas.

- [ ] Instalar uv y correr `uv sync`, `uv run pytest`, `uv run ruff check .` y `uv run mypy src` sin errores
- [ ] Leer `docs/python-para-devs-ts.md` completo
- [ ] Leer del tutorial oficial los capítulos 3, 4, 5, 6, 8 y 9 (salteando lo obvio)
- [ ] Leer `src/cobros_assistant/` archivo por archivo y anotar cada cosa que no entiendas
- [ ] Crear tu API key personal de Claude, ponerle un límite de gasto mensual y copiar `.env.example` a `.env`
- [ ] Levantar la API con `uv run uvicorn cobros_assistant.main:app --reload` y probar `/classify` desde `http://localhost:8000/docs`
- [ ] Correr `uv run python evals/run_evals.py` y anotar los dos porcentajes en el README
- [ ] Revisar las 20 consultas de `data/consultas.jsonl`: las etiquetas de urgencia son discutibles a propósito. Corregí las que no te cierren
- [ ] Ejercicio: agregar un test que verifique que un texto de más de 2000 caracteres devuelve 422
- [ ] Ejercicio: agregar 10 consultas nuevas, incluidas 3 ambiguas o mal escritas como las reales
- [ ] Commit al final de la semana con la fila de la semana 1 completa en el README

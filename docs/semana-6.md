# Semana 6: evals en CI y observabilidad

Meta: que ningún cambio de prompt o de modelo llegue a `main` sin un número, y ver cada llamada en producción con costo y latencia. Unas 8 horas.

## Lecturas

- [ ] Documentación de [Langfuse](https://langfuse.com/pricing-self-host): self-hosting con Docker y la integración para Python
- [ ] En el artículo de Anthropic sobre evals, la parte de evals de capacidad y de regresión, y la de pass@k y pass^k

## Ejercicios en el repo

- [ ] Separar dos suites: regresión (casos que ya pasan, tienen que quedar cerca del 100%) y capacidad (casos difíciles que querés subir)
- [ ] Workflow de GitHub Actions que corra la suite de regresión en cada PR, usando un secret con la API key y un límite de casos para controlar el costo
- [ ] Que el PR falle si la regresión baja de un umbral que definas
- [ ] Levantar Langfuse con Docker Compose y trazar cada llamada del clasificador con modelo, tokens, costo y latencia
- [ ] Segunda iteración medida: cambio de modelo (por ejemplo, uno más chico) con la tabla de precisión, costo y latencia comparada
- [ ] Correr cada caso 3 veces y reportar pass^3 en la suite de regresión

## Inglés

- [ ] Escribir en inglés la sección "Evals" del README: qué se mide, cómo, y cómo leer los resultados

## Cierre

- [ ] Commit con la fila de la semana 6. Entregable de la etapa 2: suite en CI, baseline y dos iteraciones medidas, trazas en Langfuse. Es la pieza más importante para entrevistas

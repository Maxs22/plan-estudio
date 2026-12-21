# Semana 9: MCP en Python

Meta: publicar spigcow_doctor como servidor MCP escrito en Python, con evals de si el modelo elige la herramienta correcta. Unas 8 horas.

## Lecturas

- [ ] Introduction to Model Context Protocol y Model Context Protocol: Advanced Topics, en [Anthropic Academy](https://anthropic.skilljar.com/)
- [ ] Documentación del [SDK de MCP para Python](https://py.sdk.modelcontextprotocol.io/)

## Ejercicios

- [ ] Crear un repo aparte para el servidor (o una carpeta `mcp/` en este) que exponga las verificaciones de spigcow_doctor como herramientas MCP, llamando a la herramienta existente desde Python
- [ ] Descripciones de herramientas claras: qué hace cada una, cuándo usarla y qué devuelve
- [ ] Probarlo conectado a Claude Code o a Claude Desktop sobre un proyecto Flutter real
- [ ] Eval de selección de herramienta: 20 pedidos en lenguaje natural con la herramienta que debería usarse, y medir cuántas veces el modelo elige la correcta
- [ ] Mejorar las descripciones según las fallas y medir de nuevo
- [ ] README en inglés con instalación, ejemplo de uso y resultados de la eval

## Inglés

- [ ] Todo el README del servidor MCP en inglés

## Cierre

- [ ] Commit con la fila de la semana 9. Entregable de la etapa 3: agente con RAG y aprobación humana, con evals, y spigcow_doctor como servidor MCP publicado

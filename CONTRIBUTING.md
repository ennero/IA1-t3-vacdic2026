# Guía de contribución

Este repositorio implementa una práctica académica pequeña y reproducible. Conserva los nombres y fórmulas del contrato de la consigna, incluyendo `celcius_a_fa`.

## Preparar y validar

Requisitos: Python 3.11 o superior y `uv`.

```bash
uv sync --locked
uv run python -m unittest discover -s tests -v
```

Para revisar la integración visual con MCP Inspector, ejecuta `uv run mcp dev server.py`.

## Criterios para cambios

- Mantén separadas las funciones puras de `conversions.py` y las declaraciones MCP de `server.py`.
- Añade pruebas para conversiones, validaciones y cambios en los recursos.
- Actualiza el README y las capturas si cambia una tool, resource, prompt o ejemplo.
- Conserva el transporte local `stdio`; no agregues servicios remotos o dependencias sin necesidad para la consigna.
- No envíes la grabación de la clase, transcripciones ni datos privados a servicios externos.
- Usa commits cortos y descriptivos; `docs:`, `fix:` y `test:` son prefijos sugeridos.

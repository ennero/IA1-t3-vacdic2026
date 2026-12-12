# Conversor de unidades MCP

Servidor MCP local en Python que implementa las tres conversiones de la consigna, dos recursos de lectura y el prompt `explicar(valor)`. Usa el SDK oficial de MCP para Python 2.x y el transporte local `stdio`.

## Requisitos

- Python 3.11 o superior.
- [uv](https://docs.astral.sh/uv/) para crear el entorno e instalar las dependencias.
- Node.js con `npx` para abrir MCP Inspector desde `mcp dev` (usa una versión compatible con el Inspector actual).

## Instalación y pruebas

Desde esta carpeta:

```bash
uv sync
uv run python -m unittest discover -s tests -v
```

Las pruebas cubren las fórmulas, entradas inválidas y el contenido de los recursos.

## Ejecutar y revisar en MCP Inspector

```bash
uv run mcp dev server.py
```

El comando inicia el servidor y el Inspector; abre la URL local que imprime la terminal. En Inspector:

1. **Tools:** verifica `m_a_yardas`, `celcius_a_fa` y `seg_a_horas`.
2. Prueba, por ejemplo, `m=1`, `c=0` y `s=3600`. Los resultados esperados son `1.09361329834 yd`, `32 °F` y `1 h`.
3. **Resources:** lee `conversor://unidades` y `conversor://unidadesi`.
4. **Prompts:** abre `explicar` y escribe en `valor` algo inequívoco, por ejemplo `10 m a yardas`. El argumento del prompt es texto, conforme al modelo de argumentos de prompts MCP.
5. Toma una o varias capturas donde se vean las herramientas y al menos una llamada exitosa; incluye las secciones de Resources y Prompts en capturas adicionales si no caben legiblemente en una sola.

Si el navegador no abre automáticamente, usa la URL local que se muestra en la terminal. Para detener el servidor, vuelve a la terminal y presiona `Ctrl+C`.

## Evidencia de MCP Inspector

La conexión y las llamadas se validaron con MCP Inspector. Las capturas están en `evidencia-mcp/`:

- [Conversión de metros a yardas](evidencia-mcp/m_a_yardas.png)
- [Conversión de Celsius a Fahrenheit](evidencia-mcp/celcius_a_fa.png)
- [Conversión de segundos a horas](evidencia-mcp/seg_a_horas.png)
- [Recurso de conversiones](evidencia-mcp/recurso-conversiones.png)
- [Catálogo de unidades SI](evidencia-mcp/recurso-unidades-si.png)
- [Prompt `explicar`](evidencia-mcp/prompt-explicar.png)

## Transcripción del audio

La transcripción automática de la grabación está en [`audio-transcript.json`](audio-transcript.json). Se generó localmente con HyperFrames CLI 0.10.35 y Parakeet `parakeet-tdt-0.6b-v3` (int8); no se subió el MP4 a un servicio de transcripción remoto. Cada entrada contiene una palabra y sus tiempos, en segundos:

```json
{"id":"w0","text":"Ya","start":13.84,"end":14}
```

Este formato permite localizar frases por tiempo y reutilizar los datos para subtítulos. Es reconocimiento automático y puede confundir nombres o términos técnicos; se contrastaron los requisitos con la diapositiva y la prueba en Inspector. El MP4 original no forma parte del repositorio.

## Qué entregar

Entrega la carpeta del proyecto (o un ZIP) para que no se pierda la dependencia entre `server.py` y `conversions.py`, junto con la(s) captura(s) de MCP Inspector. Como mínimo, deben ir `server.py`, `conversions.py` y `pyproject.toml`; `README.md` y `RESEARCH.md` documentan cómo ejecutarlo y las decisiones técnicas. `audio-transcript.json` es material de referencia y no es necesario para ejecutar el servidor.

El nombre de la herramienta `celcius_a_fa` conserva exactamente la grafía de la consigna para que coincida con la rúbrica, aunque en español la palabra correcta es *Celsius*.

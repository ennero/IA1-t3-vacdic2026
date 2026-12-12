# Investigación y planteamiento MCP

**Consulta realizada:** 10 de diciembre de 2026. Se priorizaron la especificación y documentación oficial del Model Context Protocol (MCP), el SDK oficial Python y MCP Inspector.

## Lectura de la consigna y la grabación

La diapositiva define tres herramientas (`m_a_yardas(m)`, `celcius_a_fa(c)` y `seg_a_horas(s)`), dos recursos para describir las conversiones y listar unidades SI, y un prompt `explicar(valor)`. La grabación dura unos 82 minutos; se revisaron visualmente muestras del primer tramo y se transcribió todo el audio localmente con HyperFrames CLI 0.10.35 y el motor Parakeet `parakeet-tdt-0.6b-v3` (int8). El resultado `audio-transcript.json` contiene 4,881 palabras con `id`, `text`, `start` y `end` por palabra, con tiempos en segundos. El modelo se ejecutó localmente; no se envió el MP4 a un servicio remoto. La explicación oral confirma que la actividad es individual: crear un servidor MCP, conectarlo y probarlo con MCP Inspector, y entregar una captura o PDF que muestre la conexión. También describe la práctica como un conversor de unidades con tools, resources y prompt. Para los nombres y fórmulas exactos se tomó como referencia la diapositiva, porque la transcripción automática confunde algunos términos técnicos. El audio menciona entrega el viernes por la noche, sin una hora límite inequívoca. La conexión del proyecto se validó en Inspector; las capturas de las tres llamadas, ambos recursos y el prompt están en `evidencia-mcp/`.

## Estándares y decisiones

- **SDK oficial Python 2.x:** la documentación oficial identifica v2 como la línea estable y requiere Python 3.11+. Usa `MCPServer` (`from mcp.server import MCPServer`) con decoradores `@mcp.tool()`, `@mcp.resource()` y `@mcp.prompt()`. Se eligió esa API actual en vez de ejemplos antiguos de `FastMCP` v1.
- **Transporte `stdio`:** es el transporte apropiado para el servidor local iniciado por una aplicación cliente o por MCP Inspector. El servidor no necesita abrir un puerto ni exponerse en red. `mcp.run()` usa `stdio` por defecto.
- **Separación de primitivas:** las herramientas realizan acciones sin efectos externos; los recursos son datos JSON de solo lectura; el prompt es una plantilla iniciada por el usuario. Esto sigue el modelo de control documentado por MCP: tools controladas por el modelo, resources controlados por la aplicación y prompts controlados por la persona.
- **Contrato explícito:** type hints y docstrings describen parámetros, nombres y unidades para que el SDK publique esquemas y el Inspector pueda construir formularios. Los resultados son legibles y las fórmulas y unidades de origen/destino aparecen en los recursos.
- **Validación:** se aceptan números finitos, pero se rechazan booleanos, cadenas, `NaN` e infinitos. No se prohíben entradas negativas: las fórmulas de conversión funcionan con valores con signo.
- **Recursos correctos:** `conversor://unidades` documenta únicamente las tres conversiones implementadas; `conversor://unidadesi` enumera las siete unidades base y las 22 unidades derivadas del SI con nombre especial. El recurso aclara que esa lista es informativa y no promete conversiones que el servidor no implementa.
- **STDIO limpio:** no hay `print()` ni salida de diagnóstico a stdout; en STDIO, stdout transporta mensajes del protocolo. La instrumentación adicional, si se necesita, debe usar `logging` hacia stderr.
- **Compatibilidad con la consigna:** se conserva `celcius_a_fa` tal como aparece en la diapositiva, aunque la ortografía correcta es Celsius.

## Referencias oficiales

1. [MCP Specification — Server overview](https://modelcontextprotocol.io/specification/2026-07-28/server): roles de tools, resources y prompts.
2. [MCP Specification — Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), [Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources) y [Prompts](https://modelcontextprotocol.io/specification/2026-07-28/server/prompts): contratos y modelo de interacción.
3. [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/), [v2: What's new](https://py.sdk.modelcontextprotocol.io/whats-new/), [Tools](https://py.sdk.modelcontextprotocol.io/servers/tools/), [Resources](https://py.sdk.modelcontextprotocol.io/servers/resources/) y [Prompts](https://py.sdk.modelcontextprotocol.io/servers/prompts/): API actual y construcción de esquemas.
4. [Running your server](https://py.sdk.modelcontextprotocol.io/run/): `mcp.run()`, transporte STDIO y ejecución con Inspector.
5. [MCP Inspector](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector): herramienta oficial para explorar y probar servidores MCP.
6. [BIPM — The International System of Units (SI)](https://www.bipm.org/en/publications/si-brochure): referencia metrológica para las unidades SI.

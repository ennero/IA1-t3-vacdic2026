<div align="center">

# Conversor de unidades · MCP

**Servidor MCP local en Python para convertir valores y consultar catálogos de unidades.**

[![Tests](https://github.com/ennero/IA1-t3-vacdic2026/actions/workflows/tests.yml/badge.svg)](https://github.com/ennero/IA1-t3-vacdic2026/actions/workflows/tests.yml)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![MCP SDK 2.x](https://img.shields.io/badge/MCP%20Python%20SDK-2.x-5B5FC7)
![Transporte stdio](https://img.shields.io/badge/Transporte-stdio-4B5563)

[Inicio rápido](#inicio-rápido) · [Interfaz MCP](#interfaz-mcp) · [Arquitectura](#arquitectura) · [Pruebas](#pruebas) · [Evidencias](#evidencia-de-mcp-inspector)

</div>

> **Entrega académica:** IA1 · USAC · VACDIC 2026. Servidor local para la práctica MCP; no abre un puerto ni ofrece un servicio remoto.

![MCP Inspector conectado y mostrando la herramienta de conversión de metros a yardas](evidencia-mcp/m_a_yardas.png)

## Resumen

Implementa las tres conversiones de la consigna como tools, expone dos resources de solo lectura y define el prompt `explicar`. Usa el SDK oficial de MCP para Python 2.x y el transporte `stdio`, por lo que el proceso se inicia como subproceso del host MCP o de MCP Inspector.

## Interfaz MCP

### Herramientas

| Herramienta | Entrada | Conversión |
| --- | --- | --- |
| `m_a_yardas(m)` | Metros (`m`) | Yardas (`yd`), usando `1 yd = 0.9144 m`. |
| `celcius_a_fa(c)` | Grados Celsius (`°C`) | Grados Fahrenheit (`°F`), usando `°F = °C × 9/5 + 32`. |
| `seg_a_horas(s)` | Segundos (`s`) | Horas (`h`), usando `1 h = 3600 s`. |

`celcius_a_fa` conserva la escritura exacta de la consigna para no cambiar su contrato MCP.

### Resources y prompt

| Tipo | Identificador | Contenido |
| --- | --- | --- |
| Resource | `conversor://unidades` | Fórmulas y descripción de las tres conversiones implementadas. |
| Resource | `conversor://unidadesi` | Las 7 unidades base y 22 unidades derivadas del SI con nombre especial. Es un catálogo informativo, no promete conversiones adicionales. |
| Prompt | `explicar(valor)` | Orienta al cliente para seleccionar una conversión o pedir aclaración cuando falte la unidad. |

Se aceptan valores numéricos finitos. Se rechazan booleanos, texto, `NaN` e infinitos; se permiten números negativos, porque las fórmulas también están definidas para valores con signo.

## Arquitectura

```mermaid
flowchart LR
  host["Host MCP o MCP Inspector"] -->|"MCP por stdio"| server["server.py · MCPServer"]
  server --> tools["Tools · tres conversiones"]
  server --> resources["Resources · catálogos JSON"]
  server --> prompt["Prompt · explicar"]
  tools --> logic["conversions.py · validación y fórmulas"]
  resources --> catalogs["Catálogo de conversiones y catálogo SI"]
  logic --> result["Resultado con unidades explícitas"]
  catalogs --> server
  prompt --> host
  result --> server
  server --> host
```

El servidor no realiza llamadas de red ni mantiene estado entre solicitudes. Las funciones de conversión y serialización se separan de la declaración MCP, lo que permite probarlas con `unittest` sin iniciar Inspector.

## Inicio rápido

### Requisitos

- Python 3.11 o superior.
- [`uv`](https://docs.astral.sh/uv/) para instalar las dependencias fijadas en `uv.lock`.
- Node.js con `npx` para abrir MCP Inspector desde `mcp dev`.

### Instalar, probar y ejecutar

```bash
git clone https://github.com/ennero/IA1-t3-vacdic2026.git
cd IA1-t3-vacdic2026
uv sync --locked
uv run python -m unittest discover -s tests -v
uv run mcp dev server.py
```

`mcp dev` inicia el servidor y MCP Inspector; abre la URL local que muestra la terminal. Para detener la sesión, vuelve a esa terminal y presiona `Ctrl+C`.

### Resultados de referencia

| Tool | Entrada de prueba | Resultado esperado |
| --- | --- | --- |
| `m_a_yardas` | `m = 1` | `1 m = 1.09361329834 yd` |
| `celcius_a_fa` | `c = 0` | `0 °C = 32 °F` |
| `seg_a_horas` | `s = 3600` | `3600 s = 1 h` |

## Pruebas

```bash
uv sync --locked
uv run python -m unittest discover -s tests -v
```

La suite cubre las fórmulas, entradas inválidas, serialización de los catálogos y coherencia entre el catálogo MCP y los nombres de tools. El workflow [`Tests`](.github/workflows/tests.yml) repite la instalación bloqueada y las pruebas en cada push a `main`, pull request o ejecución manual.

## Evidencia de MCP Inspector

La conexión, las llamadas a las tres tools y la lectura de resources y prompt están verificadas. Las capturas completas se conservan en [`evidencia-mcp/`](evidencia-mcp/):

| Comprobación | Captura |
| --- | --- |
| Metros a yardas | [Tool `m_a_yardas`](evidencia-mcp/m_a_yardas.png) |
| Celsius a Fahrenheit | [Tool `celcius_a_fa`](evidencia-mcp/celcius_a_fa.png) |
| Segundos a horas | [Tool `seg_a_horas`](evidencia-mcp/seg_a_horas.png) |
| Catálogo de conversiones | [Resource `conversor://unidades`](evidencia-mcp/recurso-conversiones.png) |
| Unidades base y derivadas | [Resource `conversor://unidadesi`](evidencia-mcp/recurso-unidades-si.png) |
| Solicitud guiada | [Prompt `explicar`](evidencia-mcp/prompt-explicar.png) |

## Estructura del proyecto

```text
server.py                Registro de tools, resources, prompt y servidor MCP
conversions.py           Fórmulas, validación numérica y catálogos JSON
tests/test_conversions.py Pruebas unitarias de conversión y recursos
evidencia-mcp/           Capturas de llamadas realizadas en MCP Inspector
RESEARCH.md               Decisiones técnicas y referencias oficiales
audio-transcript.json     Transcripción de apoyo citada por la investigación
```

La investigación explica la elección del SDK, `stdio`, las validaciones y las fuentes oficiales: [`RESEARCH.md`](RESEARCH.md).

## Contribuir

Las pautas para reproducir el entorno y mantener el contrato de la consigna están en [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Licencia

Este repositorio no declara una licencia de distribución. Consulta al titular antes de reutilizar o redistribuir el código fuera de los permisos que concede GitHub.

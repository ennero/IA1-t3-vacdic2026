"""Conversiones y catálogos de unidades para el servidor MCP."""
import json
import math


CONVERSIONES_DISPONIBLES = [
    {
        "herramienta": "m_a_yardas",
        "origen": {"unidad": "metro", "simbolo": "m", "sistema": "SI"},
        "destino": {"unidad": "yarda", "simbolo": "yd", "sistema": "no SI"},
        "relacion_exacta": "1 yd = 0.9144 m",
        "formula": "yd = m / 0.9144",
    },
    {
        "herramienta": "celcius_a_fa",
        "origen": {
            "unidad": "grado Celsius",
            "simbolo": "°C",
            "sistema": "SI",
        },
        "destino": {
            "unidad": "grado Fahrenheit",
            "simbolo": "°F",
            "sistema": "no SI",
        },
        "formula": "°F = °C × 9/5 + 32",
    },
    {
        "herramienta": "seg_a_horas",
        "origen": {"unidad": "segundo", "simbolo": "s", "sistema": "SI"},
        "destino": {"unidad": "hora", "simbolo": "h", "sistema": "no SI"},
        "relacion": "1 h = 3600 s",
        "formula": "h = s / 3600",
    },
]

UNIDADES_SI_BASE = [
    {"magnitud": "tiempo", "unidad": "segundo", "simbolo": "s"},
    {"magnitud": "longitud", "unidad": "metro", "simbolo": "m"},
    {"magnitud": "masa", "unidad": "kilogramo", "simbolo": "kg"},
    {
        "magnitud": "corriente eléctrica",
        "unidad": "amperio",
        "simbolo": "A",
    },
    {
        "magnitud": "temperatura termodinámica",
        "unidad": "kelvin",
        "simbolo": "K",
    },
    {
        "magnitud": "cantidad de sustancia",
        "unidad": "mol",
        "simbolo": "mol",
    },
    {
        "magnitud": "intensidad luminosa",
        "unidad": "candela",
        "simbolo": "cd",
    },
]

UNIDADES_SI_DERIVADAS = [
    {"magnitud": "ángulo plano", "unidad": "radián", "simbolo": "rad"},
    {"magnitud": "ángulo sólido", "unidad": "estereorradián", "simbolo": "sr"},
    {"magnitud": "frecuencia", "unidad": "hercio", "simbolo": "Hz"},
    {"magnitud": "fuerza", "unidad": "newton", "simbolo": "N"},
    {"magnitud": "presión", "unidad": "pascal", "simbolo": "Pa"},
    {"magnitud": "energía", "unidad": "julio", "simbolo": "J"},
    {"magnitud": "potencia", "unidad": "vatio", "simbolo": "W"},
    {"magnitud": "carga eléctrica", "unidad": "culombio", "simbolo": "C"},
    {
        "magnitud": "tensión eléctrica",
        "unidad": "voltio",
        "simbolo": "V",
    },
    {"magnitud": "capacitancia", "unidad": "faradio", "simbolo": "F"},
    {"magnitud": "resistencia eléctrica", "unidad": "ohmio", "simbolo": "Ω"},
    {"magnitud": "conductancia eléctrica", "unidad": "siemens", "simbolo": "S"},
    {"magnitud": "flujo magnético", "unidad": "weber", "simbolo": "Wb"},
    {
        "magnitud": "densidad de flujo magnético",
        "unidad": "tesla",
        "simbolo": "T",
    },
    {"magnitud": "inductancia", "unidad": "henrio", "simbolo": "H"},
    {
        "magnitud": "temperatura Celsius",
        "unidad": "grado Celsius",
        "simbolo": "°C",
    },
    {"magnitud": "flujo luminoso", "unidad": "lumen", "simbolo": "lm"},
    {"magnitud": "iluminancia", "unidad": "lux", "simbolo": "lx"},
    {"magnitud": "actividad radiactiva", "unidad": "becquerel", "simbolo": "Bq"},
    {"magnitud": "dosis absorbida", "unidad": "gray", "simbolo": "Gy"},
    {"magnitud": "dosis equivalente", "unidad": "sievert", "simbolo": "Sv"},
    {
        "magnitud": "actividad catalítica",
        "unidad": "katal",
        "simbolo": "kat",
    },
]


def _numero_finito(valor: object, nombre: str) -> float:
    """Valida que el dato sea un número real finito y lo normaliza a float."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise TypeError(f"{nombre} debe ser un número.")

    try:
        numero = float(valor)
    except OverflowError as error:
        raise ValueError(f"{nombre} está fuera del rango numérico admitido.") from error

    if not math.isfinite(numero):
        raise ValueError(f"{nombre} debe ser un número finito.")

    return numero


def _formato(numero: float) -> str:
    """Evita ruido de decimales sin fijar una precisión arbitraria."""
    return format(numero, ".12g")


def convertir_m_a_yardas(m: float) -> str:
    """Convierte metros a yardas usando la relación internacional exacta."""
    metros = _numero_finito(m, "m")
    yardas = metros / 0.9144
    return f"{_formato(metros)} m = {_formato(yardas)} yd"


def convertir_celsius_a_fahrenheit(c: float) -> str:
    """Convierte grados Celsius a grados Fahrenheit."""
    celsius = _numero_finito(c, "c")
    fahrenheit = celsius * 9 / 5 + 32
    return f"{_formato(celsius)} °C = {_formato(fahrenheit)} °F"


def convertir_segundos_a_horas(s: float) -> str:
    """Convierte segundos a horas."""
    segundos = _numero_finito(s, "s")
    horas = segundos / 3600
    return f"{_formato(segundos)} s = {_formato(horas)} h"


def catalogo_conversiones_json() -> str:
    """Serializa las conversiones realmente implementadas por este servidor."""
    return json.dumps(
        {
            "nombre": "Conversor de unidades",
            "conversiones_disponibles": CONVERSIONES_DISPONIBLES,
            "nota": (
                "Este servidor implementa únicamente las tres conversiones "
                "enumeradas; la lista SI del otro recurso es informativa."
            ),
        },
        ensure_ascii=False,
        indent=2,
    )


def catalogo_unidades_si_json() -> str:
    """Serializa las siete unidades base y las unidades derivadas con nombre SI."""
    return json.dumps(
        {
            "sistema": "Sistema Internacional de Unidades (SI)",
            "unidades_base": UNIDADES_SI_BASE,
            "unidades_derivadas_con_nombre_especial": UNIDADES_SI_DERIVADAS,
            "nota": (
                "El catálogo SI es informativo: las conversiones implementadas "
                "por este servidor se enumeran en conversor://unidades."
            ),
        },
        ensure_ascii=False,
        indent=2,
    )

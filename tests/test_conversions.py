import json
import math
import unittest
from typing import cast

from conversions import (
    catalogo_conversiones_json,
    catalogo_unidades_si_json,
    convertir_celsius_a_fahrenheit,
    convertir_m_a_yardas,
    convertir_segundos_a_horas,
)


class ConversionesTest(unittest.TestCase):
    def test_metros_a_yardas(self):
        self.assertEqual(convertir_m_a_yardas(0), "0 m = 0 yd")
        self.assertEqual(convertir_m_a_yardas(1), "1 m = 1.09361329834 yd")

    def test_celsius_a_fahrenheit(self):
        self.assertEqual(convertir_celsius_a_fahrenheit(0), "0 °C = 32 °F")
        self.assertEqual(convertir_celsius_a_fahrenheit(-40), "-40 °C = -40 °F")

    def test_segundos_a_horas(self):
        self.assertEqual(convertir_segundos_a_horas(3600), "3600 s = 1 h")
        self.assertEqual(convertir_segundos_a_horas(1800), "1800 s = 0.5 h")

    def test_rechaza_booleanos_y_tipos_no_numericos(self):
        for funcion in (
            convertir_m_a_yardas,
            convertir_celsius_a_fahrenheit,
            convertir_segundos_a_horas,
        ):
            for valor in (True, "12"):
                with self.subTest(funcion=funcion.__name__, valor=valor), self.assertRaises(
                    TypeError
                ):
                    funcion(cast(float, valor))

    def test_rechaza_numeros_no_finitos(self):
        for funcion in (
            convertir_m_a_yardas,
            convertir_celsius_a_fahrenheit,
            convertir_segundos_a_horas,
        ):
            for valor in (math.nan, math.inf, -math.inf):
                with self.subTest(funcion=funcion.__name__, valor=valor), self.assertRaises(
                    ValueError
                ):
                    funcion(valor)

    def test_catalogo_de_conversiones_refleja_las_tres_herramientas(self):
        catalogo = json.loads(catalogo_conversiones_json())
        herramientas = [
            conversion["herramienta"]
            for conversion in catalogo["conversiones_disponibles"]
        ]
        self.assertEqual(
            herramientas,
            ["m_a_yardas", "celcius_a_fa", "seg_a_horas"],
        )

    def test_catalogo_si_incluye_unidades_base_y_derivadas(self):
        catalogo = json.loads(catalogo_unidades_si_json())
        self.assertEqual(len(catalogo["unidades_base"]), 7)
        self.assertEqual(
            len(catalogo["unidades_derivadas_con_nombre_especial"]), 22
        )
        self.assertEqual(catalogo["unidades_base"][0]["simbolo"], "s")


if __name__ == "__main__":
    unittest.main()

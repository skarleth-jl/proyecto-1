import unittest
from temperaturas import calcular_promedio_temperaturas

class TestTemperaturas(unittest.TestCase):

    def test_promedios_correctos(self):
        datos = {
            "Quito": [20, 22, 19, 21],
            "Guayaquil": [28, 30, 29, 31],
            "Cuenca": [15, 16, 14, 15]
        }
        esperado = {
            "Quito": 20.5,
            "Guayaquil": 29.5,
            "Cuenca": 15.0
        }
        self.assertEqual(calcular_promedio_temperaturas(datos), esperado)

    def test_ciudad_sin_datos(self):
        datos = {"Loja": []}
        esperado = {"Loja": None}
        self.assertEqual(calcular_promedio_temperaturas(datos), esperado)

if __name__ == "__main__":
    unittest.main()
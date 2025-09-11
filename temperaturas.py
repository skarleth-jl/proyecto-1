def calcular_promedio_temperaturas(datos_ciudades):
    """
    Calcula la temperatura promedio de varias ciudades.

    Parámetros:
    datos_ciudades (dict): Diccionario con la ciudad como clave
                           y una lista de temperaturas como valor.

    Retorna:
    dict: Diccionario con la ciudad y su temperatura promedio.
    """
    promedios = {}

    for ciudad, temperaturas in datos_ciudades.items():
        if len(temperaturas) > 0:
            promedio = sum(temperaturas) / len(temperaturas)
            promedios[ciudad] = round(promedio, 2)
        else:
            promedios[ciudad] = None

    return promedios


# ------------------- EJEMPLO -------------------
if __name__ == "__main__":
    datos = {
        "Quito": [20, 22, 19, 21],
        "Guayaquil": [28, 30, 29, 31],
        "Cuenca": [15, 16, 14, 15]
    }

    resultados = calcular_promedio_temperaturas(datos)
    print("Promedios calculados:", resultados)
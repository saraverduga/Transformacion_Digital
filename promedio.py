def calcular_promedio(lista_numeros):
    """
    Calcula el promedio de una lista de números.

    Parámetros:
        lista_numeros (list): Lista de números.

    Retorna:
        float: Promedio de los números.
    """

    return sum(lista_numeros) / len(lista_numeros)


# Ejemplo de uso
numeros = [10, 8, 9, 7, 6]
promedio = calcular_promedio(numeros)

print(f"El promedio es: {promedio}")
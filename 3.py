import math

def calcular_promedio(numeros):
    if len(numeros) == 0:
        return None
    return sum(numeros) / len(numeros)

def calcular_desviacion_estandar(numeros):
    n = len(numeros)
    if n < 2:
        return None
    promedio = calcular_promedio(numeros)
    suma_cuadrados = sum((x - promedio) ** 2 for x in numeros)
    varianza_muestral = suma_cuadrados / (n - 1)
    return math.sqrt(varianza_muestral)

def calcular_varianza(numeros):
    n = len(numeros)
    if n < 2:
        return None
    promedio = calcular_promedio(numeros)
    suma_cuadrados = sum((x - promedio) ** 2 for x in numeros)
    return suma_cuadrados / (n - 1)


entrada = input("Introduce los números separados por espacio: ")
datos = [float(x) for x in entrada.split()]

print("Promedio:", calcular_promedio(datos))
print("Desviación estándar (muestral):", calcular_desviacion_estandar(datos))
print("Varianza (muestral):", calcular_varianza(datos))

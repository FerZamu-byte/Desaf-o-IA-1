# 1. Encontrar el valor máximo y mínimo SIN usar max() o min()

def encontrar_max_min(lista):
    if len(lista) == 0:
        return None, None

    maximo = lista[0]
    minimo = lista[0]

    for numero in lista:
        if numero > maximo:
            maximo = numero
        if numero < minimo:
            minimo = numero

    return maximo, minimo


# 2. Calcular longitud de una cadena SIN usar len()

def longitud_cadena(cadena):
    contador = 0
    for _ in cadena:
        contador += 1
    return contador


# -----------------------
# PROGRAMA PRINCIPAL
# -----------------------

# Lista de prueba
numeros = [5, 2, 9, 1, 7, 3]

maximo, minimo = encontrar_max_min(numeros)

print("Lista:", numeros)
print("Máximo:", maximo)
print("Mínimo:", minimo)

# Cadena de prueba
texto = "Hola mundo"

longitud = longitud_cadena(texto)

print("\nCadena:", texto)
print("Longitud:", longitud)
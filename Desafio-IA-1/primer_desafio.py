def eliminar_duplicados(lista):
    resultado = []
    for elemento in lista:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado

# Prueba
array = [1, 2, 2, 3, 4, 4, 5]
resultado = eliminar_duplicados(array)
print(resultado)

# Pruebas
print(eliminar_duplicados([]))  # []
print(eliminar_duplicados([1,1,1,1]))  # [1]
print(eliminar_duplicados([3,2,1,2,3]))  # [3,2,1]
print(eliminar_duplicados(["a","b","a","c"]))  # ['a','b','c']
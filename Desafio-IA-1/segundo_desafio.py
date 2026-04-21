def es_palindromo(valor):
    texto = str(valor)  # Convertimos todo a texto
    texto = texto.lower().replace(" ", "")  # Opcional: ignorar mayúsculas y espacios
    
    return texto == texto[::-1]  # Comparamos con su reverso


# Pruebas
print(es_palindromo("radar"))   # True
print(es_palindromo("Hola"))    # False
print(es_palindromo(12321))     # True
print(es_palindromo("Anita lava la tina"))  # True
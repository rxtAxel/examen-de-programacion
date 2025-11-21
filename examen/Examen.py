# dame una lista de 10 numeros,  ingresada por el teclado, crea una nueva lista que contenga 
# solo los numeros mayores a 15. imprime la lista original y la nueva lista. usa una funcion 
# para capturar los valores de la lista

def capturar_lista():
    lista = []
    for i in range(10):
        numero = int(input(f"Ingrese el número {i+1}: "))
        lista.append(numero)
    return lista


lista_original = capturar_lista()


lista_mayores_15 = [num for num in lista_original if num > 15]

print("Lista original:", lista_original)
print("Lista de números mayores a 15:", lista_mayores_15)

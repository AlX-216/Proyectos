#Created on Wed Aug 13 2025
#@author: Alan

#Introduccion a las listas
#listas vacia
listota = []

#Lista con datos
frutas = ["manzana", "platano", "uva", "sandia"]
#numeros = [1, 2, 3, 4, 5]
mezcla = [1, 3.14, "hola", True, "sol", 2, "2"]

#Caraceristicas
Datos = ["Carlos", 25, [8,9,10]]
print(Datos[0]) #Carlos
print(Datos[2][1]) #9

#Accceso por indice
colores = ["rojo", "verde", "azul", "naranja"]
print(colores[-1]) #naranja

numeros = [1, 2, 3, 4, 5]
print(numeros[1:4]) # 2, 3, 4
print(numeros[:3]) # 1, 2, 3
print(numeros[2:]) # 3, 4, 5
print(numeros[-3:]) # 3, 4, 5
print(numeros[::2]) # 1, 3, 5
print(numeros[::-1]) # 5, 4, 3, 2, 1

#Operaciones basicas
# tamaño de una lista
frutas = ["manzana", "platano", "uva", "sandia"]
print(len(frutas)) # 4
# Concatenacion de listas
a = [1,2]
b = [3,4]
print(a + b) # [1, 2, 3, 4]

# metodos
#Agregar elementos a una lista
numeritos = [1,2]
numeritos.append(3) #agrega el 3 al final
print(numeritos)

numeritos.insert(1, "jiji")
print(numeritos)

#Eliminar datos
# remove --> para borrar datos
numeritos.remove(2) #elimina el primer 2 o el dato
print(numeritos)

eliminado = numeritos.pop() #elimina el ultimo elemento
print(numeritos)
print(eliminado)

del numeritos[0] #elimina el primer elemento
print(numeritos)

#Buscar elementos
letras = ["a", "b", "c", "a"]
print(letras.index("b")) # --> 1
# print(letras.index("d")) #¿Error? --> si
print(letras.count("a")) # 2
print(letras.count("d")) #d not in lista --> 0

# Recorrer listas
animales = ["perro", "tu_ex", "gato", "caballo"]
print("Los animales son: \n")
for animal in animales:
    print(animal)
    
for i, animal in enumerate(animales):
    print(i, animal)
    
#listas por compresion
# listas de los cuadrados = [1, 4, 9, 16, 25]

# de forma manual
cuadrados = []

for i in range(1,6):
    cuadrado = i * i #i**2
    cuadrados.append(cuadrado)
    
print(cuadrados)

cuadrados_2 = [x**2 for x in range(1,6)]
print(cuadrados_2)

# Listas anidada (matrices)

matrix = [
    [1, 0, 1],
    [0, 6, 1],
    [-1, 0, 1]
]

print(matrix[1][1])  # --> 6
print(matrix[2][0])  # --> -1

#Ejercicio basico: crear una lista con los números del 1 al 10 y mostrar solo los números pares

numeros = [1,2,3,4,5,6,7,8,9,10]

pares = []
for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
print(pares)

#Ejercicio: crear una lista con los números del 1 al 10 y mostrar solo los números impares

impares = []
for numero in numeros:
    if numero % 2 != 0:
        impares.append(numero)
print(impares)

#usando comprension de listas
pares_2 = [n for n in numeros if n % 2 == 0]
print(pares_2)

impares_2 = [n for n in numeros if n % 2 != 0]
print(impares_2)

#Ejercicio intermedio: pedir al usuario 5 palabras, guardarlas en una lista y mostrar la lista
# saber la palabra mas grande
"""
palabras = []
for i in range(5):
    palabra = input("Ingresa la palabra: ")
    palabras.append(palabra)

print(palabras, "\nLa palabra más larga es:",)
"""
palabritas = ['pollo', 'caldo', 'historia', 'carroooooo', 'a']
# como saber cual es la palabra mas larga

cont = 0
palabra_mas_larga = ""
for palabra in palabritas:
    if len(palabra) > cont:
        cont = len(palabra)
        palabra_mas_larga = palabra
print("La palabra más larga es:", palabra_mas_larga)

palabrotota = ""
for palabra in palabritas:
    if len(palabra) > len(palabrotota):
        palabrotota = palabra
print("La palabra más larga es:", palabrotota)

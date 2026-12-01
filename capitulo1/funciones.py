'''
Funciones:
    1. No retornan
    2. Si retornan
'''

#Metodo no retorna valor
#Metodo que convierte una lista de nombres a mayuscula

print("Nombres a mayuscula:")

def convert(nombres:list[str])->None:
    for t in nombres:
        print(t.upper())

convert(["daniel", "alan"])

#Metodo retorna valor
#Metodo que da el resultado de un factorial

print("Factorial de un número:")

def factorial(numero:int)->int:
    resultado=1
    for t in range(numero,0,-1):
        resultado=resultado*t
        
    return resultado
print (factorial(5))
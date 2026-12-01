'''
Abstracción:
    Representación de un objeto del mundo real en código
'''

print("------Abstracción------")
class Arma:
    #Constructor de clase
    def __init__(self, nombre:str, calibre:str):
        self.nombre=nombre
        self.calibre=calibre
        print("Objeto creado en: ", self)
        
#Crear armas
arma1=Arma("Glock", "9mm")
arma2=Arma("FX", "5.56mm")
arma3=arma1

print(arma1)
print(arma2)
print(arma3)

print(arma1.nombre)
print(arma2.nombre)
print(arma3.nombre)


'''
Encapsulación: Es la protección de atributos de una clase
    Permite controlar la lectura y escritura
'''
print("-.-.-.-.-.-.-.-.-.-.-.-.-.-")
print("------Encapsulación------")

class Cuenta:
    def __init__(self, numero:int, cliente:str, saldo:float):
        self.numero=numero
        self.cliente=cliente
        self.__saldo=saldo              #privado (protegemos a saldo para que no lo puedan modificar)
    
    @property                           #metodo de lectura: indicar que es una propiedad
    def saldo(self):
        return self.__saldo
    
    @saldo.setter                       #metodo de escritura de saldo
    def saldo(self, nuevo):
        self.__saldo=nuevo
        
cuenta1=Cuenta(1234, "Jorge", 2000)
cuenta1.saldo=1000
print(cuenta1.saldo, cuenta1.cliente)


'''
Herencia: Es la capacidad de clases de heredar de otras clases y
crear categorias de objetos
'''
print("-.-.-.-.-.-.-.-.-.-.-.-.-.-")
print("------Herencia------")

class Vehiculo:                                                 #clase padre (superclass)
    def __init__(self, nombre:str, marca:str, velocidad:str):
        self.nombre=nombre
        self.marca=marca
        self.velocidad=velocidad
        
class Auto(Vehiculo):                                           #clase hija (subclass)
    def __init__(self, nombre, marca, velocidad):
        super().__init__(nombre, marca, velocidad)
        
class Barco(Vehiculo):                                          #clase hija (subclass)
    def __init__(self, nombre, marca, velocidad):
        super().__init__(nombre, marca, velocidad)
                
print("-.-.-.-.-.-.-.-.-.-.-.-.-.-")

auto1=Auto("Bocho", "VW", "100 Km/h")
barco=Barco("Titanic", "NA", "40 Km/h")

print("¿El auto es un vehiculo? ", isinstance(auto1, Vehiculo))
print("¿El barco es un vehiculo? ", isinstance(barco, Vehiculo))
print("¿El auto es un auto?", isinstance(auto1, Auto))
print("¿El barco es un barco?", isinstance(barco, Barco))
print("¿El barco es un auto?", isinstance(barco, Auto))
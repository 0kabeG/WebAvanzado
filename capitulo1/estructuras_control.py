# if - else
'''
Crear una aplicación que me ayude a validar si una 
edad es par o impar
'''

print("if - else: VALIDADOR DE EDAD PAR O IMPAR")

edad = int(input("Ingresa tu edad: "))

if edad % 2 == 0:
    print(edad, "es PAR")
else:
    print(edad, "es IMPAR")
    
    
# if pequeño
'''
Validar si una persona es mayor de edad
'''

print("if pequeño: VALIDACIÓN DE MAYORÍA DE EDAD")

edad_persona = int(input("Edad persona: "))
mensaje= "Mayor de edad" if edad_persona>17 else "Menor de edad"
print(edad_persona, "", mensaje)


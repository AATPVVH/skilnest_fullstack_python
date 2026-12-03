#codicionales

##If - Else
#Incluir varibles num en la inpresion con interpolocion
num = int(input("Ingrese un valor: "))   #Tipo int --> numerico
if num > 20:
   print(f"{num} es mayor a 20")
else:
   print(f"{num} es menor a 20")
'''
La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
Es decir que vamos a imprimir "Número menor a 20"
'''
#Condiciones If - Elif - Else
#Calificaciones
#Ingresear una calificaciones 
cali = float(input("Ingrese su nota."))
if cali <= 7 and cali >= 6.0:
   print(f"Con un sobre saliente de {cali}")
elif cali <= 6.0 and cali >= 4.0:
   print(f"Aprobado con {cali} de calificacion")
elif cali <= 4 and cali >= 1:
   print(f"Reprobado con un {cali} de calificacion")
else:
   print(F"Ingrese un valor valido pls")
#EJEMPLO
num1 = 101
if num1 > 50:
   print("Número mayor a 50")
elif num1 > 100:
   print("Número mayor a 100")
else:
   print("Número menor a 10")
'''
#A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
#Es por eso que solo imprimirá: "Número mayor a 50"
'''
if num1 < 60:
   print("Número menor a 50")

#No se cumple con la condicional, por lo que no se ejecuta el bloque de código

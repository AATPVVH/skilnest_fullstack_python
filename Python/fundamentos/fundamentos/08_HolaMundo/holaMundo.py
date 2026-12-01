# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
# (tu código aquí)
saludo = "Hola, mundo"
print(saludo)


# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
# (tu código aquí)
print("Hola, ", nombre )

# b) Usando +
# (tu código aquí)
print("Hola, " + nombre )



# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
# (tu código aquí)
print("Hola ", numero, "!")

# b) Usando +
# (tu código aquí)
# BONUS: Corrige el error con conversión de tipos si aparece.
print("Hola " + numero + "!")


# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
# (tu código aquí)
print("Me encanta comer {} y {}".format(comida1, comida2))

# b) Con f-string
# (tu código aquí)
print(f"Me encanta comer {comida1} y {comida2}")



# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# (tu código aquí)
print(f"""¡ME ENCANTA COMER {comida1.upper()} y {comida2.upper()} """)

#Desafio extra
#Crear una lista cona las letras separadas de la palabra
#"Parangaricutiramicuatro"
#Crear cuatro variables com palabras utilizando letras de esta lista

letras = -["P", "A", "R", "A", "N", "G", "A", "R", "I", "C", "U", "T", "I", "R", "A", "M", "I", "C", "U",
            "A", "T", "R", "O"]

#Parar
palabra1 = letras[0] + letras[1] + letras[2] + letras[3] + letras[2]

#Raro
palabra2 = letras[2] + letras[1] + letras[2] + letras[22]

#aura
palabra3 = letras[1] + letras[10] + letras[2] + letras[3]

#true 
palabra4 = letras[20] + letras[21] + letras[10] 

print(f"Deberias dejar de ser tan {palabra1} y {palabra2} en volverte un {palabra3}boy, {palabra4}")

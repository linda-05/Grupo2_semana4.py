# Guia de ejercicios - bucles y operadores logicos en python

# Menu principal 
def main():
    print("===MENU PRINCIPAL===")
    print("Seleccione el ejercicio que desea realizar:")
    print("Ejercicio 1: Conteo de caracteres en una cadena")
    print("Ejercicio 2: Acceso al sistema")
    print("Ejercicio 3: Comprobacion de rango de temperatura")
    print("Ejercicio 4: Ingreso a una pelicula")
    print("Ejercicio 5: Concesion de prestamo")
    print("Ejercicio 6: Verificacion de edad")
    print("Ejercicio 7: Verficacion de usuario")
    print("0: Salir")

    while True:
        opcion = input("Ingrese el numero del ejercicio (1-7) o '0' para salir:")

        if opcion == "0":
            print("¡HASTA LUEGO!")
            break
        elif opcion == "1":
            ejercicio1()
        elif opcion == "2":
            ejercicio2()
        elif opcion == "3":
            ejercicio3()
        elif opcion == "4":
            ejercicio4()
        elif opcion == "5":
            ejercicio5()
        elif opcion == "6":
            ejercicio6()
        elif opcion == "7":
            ejercicio7()
        else:
            print("Opcion no valida: por favor, intente de nuevo.")


# EJERCICIO 1: Conteo de caracteres en una cadena
def ejercicio1():
    print("===EJERCICIO 1===")

    # Solicitar al usuario una cadena y u caracter
    cadena = input("Ingrese una cadena de texto:")
    caracter = input("Ingrese un caracter a buscar en la cadena:")

    # contador de las veces que aparece el caracter
    contador = 0
    for c in cadena:
        if c == caracter:
            contador += 1

            # Resultado
            print(f"El caracter '{caracter}' aparece '{contador}' veces en la cadena.")


# EJERCICIO 2: Acceso al sistema
def ejercicio2():
    print("===EJERCICIO 2===")

    # Solicitar al usuario un nombre y una contraseña
    nombre = input("Ingrese su nombre de usuario:")
    contraseña = input("Ingrese su contraseña:")

    #Verificar si el usuario y contraseña son correctos
    if nombre == "admin" and contraseña == "1234":
        print("Acceso concedido. Bienvenido al sistema.")
    else:
        print("Acceso denegado. Intentelo de nuevo.")


# EJERCICIO 3: Comprobacion de rango de temperatura
def ejercicio3():
    print("===EJERCICIO 3===")

    # Solicitar al usuario una temperatura y la unidad (celsius o fahreheit)
    temperatura = float(input("Ingrese la temperatura:"))
    unidad = input("Ingrese la unidad (celsius o fahreheit):")

    # Verificar si la temperatura esta dentro del rango
    if (temperatura >= 25 and temperatura <= 35) and (unidad == "celsius"):
        print("La temperatura esta en el rango deseado (25-35 °C)")
    else:
        print("La temperaura no esta en el rango deseado o en celsius")


# EJERCICIO 4: Ingreso a una pelicula
def ejercicio4():
    print("===EJERCICIO 4===")

    # Solicitar al usuario su edad y si esta acompañado de un adulto
    edad = int(input("Ingrese su edad:"))
    acompañado = input("¿Esta acompañado de un adulto? (si/no):").lower()=="si"

    # Verificar si el usuario puede ingresar a la pelicula
    if edad >= 18 or acompañado:
        print("Puede ingresar a la pelicula.")
    else: 
        print("No puede ingresar a la pelicula.")


# EJERCICIO 5: Concesion de prestamo
def ejercicio5():
    print("===EJERCICIO 5===")

    # Solicitar al usuario su salario anual y los años trabajados
    salario = float(input("Ingrese su salario anual:"))
    años_trabajando = int(input("Ingrses sus años trabajando:"))
    
    # Verificar si el usuario puede acceder al prestamo
    if salario >= 30000 or años_trabajando >= 2:
        print("Puede acceder al prestamo.")
    else:
        print("No puede acceder al prestamo.")


# EJERCICIO 6: Verificacion de edad
def ejercicio6():
    print("===EJERCICIO 6 ===")

    # Solicitar al usuario su edad
    edad = int(input("Ingrese su edad:"))
    #Verficar si el usuario es mayor de edad
    if not edad >= 18:
        print("No puede acceder al sistema, debe ser mayor de edad.")
    else:
        print("Bienvenido al sistema")


 # EJERCICIO 7: Verificacion de usuario
def ejercicio7():
    print("===EJERCICIO 7 ===")

    # Solicitar al usuario su nombre de usuario
    nombre_usuario = input("Ingrese su nombre de usuario:")
    # Verificar si el nombre de usuario no este vacio
    if not nombre_usuario:
        print("Error: El campo de usuario no puede estar vacio.")
    else:
        print(f"Bienvenido {nombre_usuario}.")

#Ejecutar el menu principal
if __name__ == "__main__":
    main()

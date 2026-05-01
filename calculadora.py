# Funcion de suma
def suma():
#    while True:
    num1 = int(input("Primer número: "))
#        if((num1 != int()) and (num1 != float())):
#            print("ERROR: El primer número no puede ser un caracter que no sea un número")
#        else:
#            break
    num2 = int(input("Segundo número: "))
    res=num1+num2
    print(f"El resultado de {num1} + {num2} es: {res}")

# Función de resta
def resta():
    num1 = int(input("Primer número: "))
    num2 = int(input("Segundo número: "))
    res = num1 - num2
    print(f"El resultado de {num1} - {num2} es: {res}")

# Función de multiplicación
def multi():
    num1 = int(input("Primer número: "))
    num2 = int(input("Segundo número: "))
    res = num1 * num2
    print(f"El resultado de {num1}x{num2} es: {res}")

# Función de división
def div():
    num1 = int(input("Numerador o dividendo: "))
    
    while True:  
        num2 = int(input("Denominador o divisor: "))
        if(num2==0):
            print("ERROR: El divisor o denominador no puede ser cero.")
        else:
            break

    res = num1 / num2
    print(f"El resultado de {num1}/{num2} es: {res}")

# Saludo de bienvenida y menú de opciones
print("\n\nBienvenido a la calculadora. ¿Qué operación desea realizar?: \n\n1. Sumar(+).\n2. Restar(-).\n3. Multiplicar(*).\n4. Dividir(/)\n")

while True:
    opcion=input("\nSeleccione una opción: ")
    if(opcion=="1"):
        suma()
        opcion3=input("\nOperación realizada. ¿Quiere volver a operar? (y/n): ")
        if((opcion3.upper()=="N")or(opcion3.upper()=="NO")or(opcion3.upper()=="NOT")):
            print("\nHasta luego, vuelva pronto...\n")
            break
    elif(opcion=="2"):
        resta()
        opcion3=input("\nOperación realizada. ¿Quiere volver a operar? (y/n): ")
        if((opcion3.upper()=="N")or(opcion3.upper()=="NO")or(opcion3.upper()=="NOT")):
            print("\nHasta luego, vuelva pronto...\n")
            break
    elif(opcion=="3"):
        multi()
        opcion3=input("\nOperación realizada. ¿Quiere volver a operar? (y/n): ")
        if((opcion3.upper()=="N")or(opcion3.upper()=="NO")or(opcion3.upper()=="NOT")):
            print("\nHasta luego, vuelva pronto...\n")
            break
    elif(opcion=="4"):
        div()
        opcion3=input("\nOperación realizada. ¿Quiere volver a operar? (y/n): ")
        if((opcion3.upper()=="N")or(opcion3.upper()=="NO")or(opcion3.upper()=="NOT")):
            print("\nHasta luego, vuelva pronto...\n")
            break
    else:
        opcion2=input("\nNo ingresó ninguna opción valida, quiere volvera intentar (y/n): ")
        if((opcion2.upper()=="N")or(opcion2.upper()=="NO")or(opcion2.upper()=="NOT")):
            print("\nHasta luego, vuelva pronto...\n")
            break
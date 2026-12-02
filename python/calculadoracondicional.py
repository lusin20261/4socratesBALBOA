print("==============================================")
print("                MI CALCULADORA                ")
print("==============================================")

while True:
    print("")
    print("¿Qué alternativa deeas escojer?")
    print("1.MULTIPLICACIÓN")
    print("2.DIVISIÓN")
    print("3.SALIR")
    print("------------------------------------------")

    opcion = input("Elige una opcion: ")
    if opcion =="1":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num1)
        print("El resultado de la suma es", num1*num2)

    elif opcion =="2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la resta es", num1/num2)

    elif opcion =="3":
        print("¡Gracias por usar la calculadora!")
        break
    else:
        print("Opción incorrecta. Intenta nuevamenta")

print("==============================================")
print("               HASTA PRONTO                   ")
print("==============================================")
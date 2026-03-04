
num1 = float(input("Ingrese un numero: "))
num2 = float(input("Ingrese un numero: "))

operacion=input("Ingresa la operación (+,-,*,/): ")
#Validacion = True
def imprimir_resultado(resultado):
    print("El resultado es:", resultado)

if operacion == "+":
    resultado = num1 + num2
    imprimir_resultado(resultado)


elif operacion == "-":
    resultado = num1 - num2
    imprimir_resultado(resultado)

elif operacion == "*":
    resultado = num1 * num2
    imprimir_resultado(resultado)
elif operacion == "/":
    if num2 != 0:
        resultado = num1 / num2
        imprimir_resultado(resultado)
    else:
        print("Error: No se puede dividir por cero.")

else:
    print("operación inválida")

"""
if Validacion == True:
    print(resultado)
elif Validacion == False:
    print("No se puede mostrar el resultado porque es inválido o no se ha calculado correctamente.")
"""
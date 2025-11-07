#5. Librería “El Saber” — Descuento estudiante + cupón
#Libro cuesta $25.000.

#Si es estudiante → 15% descuento
#Si además tiene cupón "LIBRO10" → 10% adicional sobre el valor ya descontado
#Validar:

#Si no es estudiante, el cupón no aplica.
#Si ingresa cupón incorrecto, ignorarlo.
#Mostrar total.
print("Libreria El Saber te da la bienvenida!!")
libro = 25000
estudiante = 15
cupon = 10
print("VALOR LIBRO 25.000$")
cantidad = int(input("Cuantos libros desea llevar : "))
estu = input("Usted es estudiante :(si/no)").lower()

if estu =="si":
    descuentoCupon = input("tiene usted un cupón : (si/no)").lower()
    if descuentoCupon =="si":
        nombreCupon = input("Nombre del cupón : ")
        if nombreCupon =="libro10":

            subTotal = cantidad * libro
            valor = subTotal - (cupon+ estudiante) /100
        
            print(f"El valor total a pagar es : {valor}")
    elif descuentoCupon =="no":
        subTotal = cantidad * libro
        valor = subTotal - (subTotal * estudiante / 100)
        print(f"El valor total a pagar es : {valor}")
elif estu =="no":
    print(f"Valor a pagar es : {libro}")

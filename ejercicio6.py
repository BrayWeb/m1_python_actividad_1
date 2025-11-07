#6. Parqueadero “RapidCar” — Tarifa escalonada
#Tarifa:

#0 a 5 horas: $2.000 x hora
#5 horas: $2.000 x hora + multa fija de $5.000

#Validar horas:

#No permitir números negativos.
#Mostrar valor total.
print("Bienvenido a RapidCar")
print("Tarifas---------------")
print("0 a 5 horas: $2.000 x hora")
print("5 horas: $2.000 x hora + multa fija de $5.000")
print("-----------------------------------------------")
hora = int(input("Ingrese el número de horas : "))

if hora <=0:
    print("ERROR, no se permiten número negativos")
elif hora <=5:
    total = (hora * 2000)
    print(f"El valor total a pagar es: ${total}")

else:
    total = (hora * 2000) + 5000
    print(f"El valor total a pagar es: ${total}")
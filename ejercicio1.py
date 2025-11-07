#La panadería de Don Pancho vende pan a $300 cada uno.

#Reglas:

#Si compra más de 20 panes → 10% descuento
#Si compra más de 50 panes → 20% descuento
#Si ingresa una cantidad negativa, mostrar "Cantidad inválida"
#Calcular y mostrar el total.

pan = 300
descuento1 = 10
descuento2 = 20

compra = int(input("Cuantos panes vas a llevar ? "))
if compra >20 and compra <50:
    compraTotal = (compra*pan)
    print(f"valor : {compraTotal} ")
    descuento = compraTotal -(compraTotal*descuento1 /100)
    print(f"Usted lleva {compra}  panes ")
    print(f"El valor unitario de los panes es: {pan}")
    print(f"VALOR A PAGAR :{descuento}")
elif compra >50:
    compraTotal = (compra*pan)
    print(f"valor : {compraTotal} ")
    descuento = compraTotal -(compraTotal*descuento2 /100)
    print(f"Usted lleva {compra}  panes ")
    print(f"El valor unitario de los panes es: {pan}")
    print(f"VALOR A PAGAR :{descuento}")
elif compra <=0:
    print("Cantidad invalida")
else:
    compraTotal = (compra*pan)
    print(f"VALOR A PAGAR : {compraTotal}")
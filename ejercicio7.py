#7. Restaurante “El Sabor Colombiano” — Menú + bebida opcional + IVA
#Menú: $12.000

#Opciones bebida:

#sí → $3.000
#no → $0
#Luego aplicar IVA del 8% al total final.
#Mostrar valor con IVA incluido.
print("Bienvenidos al restaurante El Sabor Colombiano")
print("MENÚ -----12.000$")
print("BEBIDA ----3.000$")
print("IVA 8%")

menu = 12000
bebida = 3000
iva = 8
opcion = input("Desea bebida (si/no)").lower()

if opcion == "si":
    subTotal = (menu + bebida)
    valorIva = (subTotal * iva) / 100
    total = subTotal + valorIva
    print(f"Total es : {total}")

elif opcion == "no":
    subTotal = menu
    valorIva = (subTotal * iva) / 100
    total = subTotal + valorIva
    print(f"Total es : {total}")
else:
    print("ERROR")
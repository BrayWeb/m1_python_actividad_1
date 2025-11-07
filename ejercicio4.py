#4. Heladería “Frosty” — Sabor y topping
#Sabores y precios:

#chocolate → $4.000
#vainilla → $3.500
#Opcional: topping cuesta $1.000.

#Si el usuario ingresa un sabor que no existe, mostrar "Sabor no disponible".
#Si el sabor es válido, preguntar si quiere topping y calcular total.
chocolate = 4000
vainilla = 3500
opcional = 1000
print("Bienvenidos a heladería Frosty")
print("MENÚ---------")
print("Chocolate ------ 4.000$")
print("VAINILLA---------3.500$")
print("TOPPING----------1.000$")

helado = input("Ingrese el sabor : (chocolate/vainilla)").lower()

if helado =="chocolate":
    adicion = input("Desea agregar un topping : (si/no)").lower()
    if adicion == "si":
        pagoTotal = (chocolate+opcional)
        print("HELADO DE CHOCOLATE + TOPPING")
        print(f"TOTAL PAGAR {pagoTotal}")
    elif adicion == "no":
        print("HELADO DE CHOCOLATE")
        print(f"TOTAL PAGAR : {chocolate}")
elif helado =="vainilla":
    adicion = input("Desea agregar un topping : (si/no)").lower()
    if adicion == "si":
        pagoTotal = (vainilla+opcional)
        print("HELADO DE VAINILLA + TOPPING")
        print(f"TOTAL PAGAR {pagoTotal}")
    elif adicion == "no":
        print("HELADO DE VAINILLA")
        print(f"TOTAL PAGAR : {vainilla}")
elif helado != "chocolate" and helado != "vainilla":
    print("ERROR, verifique el sabor del helado")
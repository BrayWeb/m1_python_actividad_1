#9. Supermercado “AhorroMax” — Descuentos y envío
#Cada producto cuesta $2.000.

#Reglas:

#30 unidades → 15% descuento

#10 unidades → 5% descuento

#Si el total después del descuento es < $50.000 → agregar $5.000 de envío
#Calcular total final.
print("Bienvenido a Supermercado AhorroMax !!")
producto = 2000
descuento1 = 15
descuento2 = 10

unidad = int(input("Cuantas unidades va llevar : "))
if unidad >=30:
    subTotal = (unidad * producto)
    descuentoTotal = (subTotal * descuento1)/100
    total = subTotal- descuentoTotal
    print(f"Descuento es : {descuentoTotal}")
   
    if total < 50000:
        envio = total + 5000
        print(f"Usted debe pagar el envio: {envio}")
    else:
        print(f"Total a pagar es : {total}")
elif unidad >=10:
    subTotal = (unidad * producto)
    descuentoTotal = (subTotal * descuento2)/100
    total = subTotal- descuentoTotal
    print(f"Descuento es : {descuentoTotal}")
    print(f"Total a pagar es : {total}")
    if total < 50000:
        envio = total + 5000
        print(f"Usted debe pagar el envio: {envio}")
    else:
        print(f"Total a pagar es : {total}")
elif unidad <10 and unidad >0:
    subTotal = (unidad * producto)
    print(f"EL total a pagar es : {subTotal}")
    
else:
    print("ERROR, no hay productos que llevar")

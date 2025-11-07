#10. Club “Noche Estelar” — Acceso + validación documento
#Pedir edad y documento.

#Reglas:

#Edad ≥ 18 → puede entrar solo si tiene documento.
#Si la edad < 18 → "Entrada denegada"
#Si tiene 18 o más pero no tiene documento → "Debe presentar documento"
print("Bienvenidos al Club Noche Estelar !!")
edad = int(input("Ingrese su edad "))
if edad >=18:
    documento = input("Tienes documento si/no").lower()
    if documento == "si":
        print("Bienvenido")
    else:
        print("No puedes entrar sin el documento")
else:
    print("Entrada Denegada")
    
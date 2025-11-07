#2. Cine “La Estrella” — Tarifas por edad
#Pedir la edad del cliente:

#Edad	Precio
#< 5 años	Entrada gratis
#5 a 11	    $5.000
#12 a 59	$8.000
#≥ 60	    $4.000 (descuento adulto mayor)
#Mostrar el precio.
#Si la edad es negativa, mostrar error.

print("Bienvenidos a cine La Estrella")
nombre = input("Cual es tu nombre :")
edad = int(input("Por favor ingrese su edad : "))

if edad <5 and edad >1:
    print(f"{nombre} entrada gratis")
elif edad >=5 and edad <=11:
    print(f"{nombre} Debes pagar : 5.000$")
elif edad >=12 and edad  <=59:
    print(f"{nombre} Debes pagar : 8.000$")
elif edad >=60:
    print(f"{nombre} Usted debe pagar : 4.000$")
elif edad <=0:
    print("ERROR, Digite los datos de nuevo")
else:
    print("Error")
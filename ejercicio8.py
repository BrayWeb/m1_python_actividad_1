#8. Empresa “TecnoPlus” — Evaluación compuesta
#El usuario ingresa dos notas (0.0 - 5.0):

#Prueba técnica (70%)
#Prueba lógica (30%)
#Cálculo: nota_final = (tecnica * 0.7) + (logica * 0.3)

#Condiciones:

#nota_final ≥ 3 → “Aprobado”
#2 ≤ nota_final < 3 → “Revisión”
#< 2 → “Reprobado”
#Validar que las notas estén en rango.
print("Bienvenidos a Tecnoplus!!")
nota1 = float(input("Ingrese la nota Técnica "))
nota2 = float(input("Ingrese la nota lógica "))

notaFinal = (nota1 * 0.7) + (nota2 * 0.3)
if notaFinal >=3:
    print(f"Aprobado  {notaFinal}")
elif notaFinal >= 2 and notaFinal <3:
    print(f"Revisión  {notaFinal}")
elif notaFinal <2:
    print("Reprobado")
else:
    print("ERROR")
#3. Gimnasio “Solo Leveling Fit” — Motivación + Bono
#Pedir cuántos días entrenó esta semana.

#≥ 4 días → "¡Excelente disciplina!" + gana 1 punto de energía
#2 o 3 → "Bien, pero puedes dar más"
#0 o 1 → "No aflojes, tú puedes mejorar"
#Mostrar mensaje y si aplica, los puntos ganados.
print("Bienvenido a Solo Leveling Fit")
dia = int(input("Dejanos saber cuántos días entrenaste esta semana. "))

if dia >=4 and dia <=7:
    print("EXCELENTE DISCIPLINA ")
    print("GANASTE UN PUNTO DE ENERGIA!!")
elif dia >=2 and dia <=3:
    print("BIEN, PERO PUEDES DAR MÁS")
elif dia >=0 and dia <=1:
    print("NO AFLOJES TÚ PUEDES MEJORAR !!")
else:
    print("ERROR, digite bien los días")
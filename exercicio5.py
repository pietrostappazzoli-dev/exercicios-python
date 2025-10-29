#EXERCÍCIO 5: IDENTIFICAÇÃO DE TURNOS

hora = int(input("digite a hora atual (o a 23): "))

if 6 <= hora < 12:
    print("turno: manha")
elif 12 <= hora < 18:
    print("turno: tarde")
else:
    print("turno: noite")
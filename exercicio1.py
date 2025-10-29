#EXERCÍCIO 1: MONITORAMENTO DE TEMPERATURA

temperatura =float(input(" digite a temperatura atual (°c): "))
if temperatura > 80:
    print("alerta! temperatura critica! ")
elif 60<= temperatura <=80:
    print("alerta! temperatura elevada! ")
else:
    print("temperatura normal estabilizada ")
#EXERCÍCIO 3: CLASSIFICAÇÃO DE PEÇAS

peso = float(input("digite o peso das pecas (em Kg): "))

if peso <= 0.5:
    print("peca leve")
elif peso <= 2:
    print("peca media")
elif peso <= 5:
    print("peca pesada")
else:
    print("peca muito pesada")
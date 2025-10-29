#EXERCÍCIO 6: CONTADOR DE PRODUÇÃO POR TURNO

total = 0

for hora in range(1, 9):
    producao = int(input(f"digite a producao da {hora}ª hora: "))
    total += producao
print("producao total do turno:", total)
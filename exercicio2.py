#EXERCÍCIO 2: CONTROLE DE PRODUÇÃO DIÁRIA

meta = 1000
producao = int(input("digite a quantidade produzida: "))

if producao >= meta:
   print("meta atingida! ")
else:
   faltam = meta - producao
   print("meta nao atingida. faltam algumas unidades! ")
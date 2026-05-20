quant=int(input("Qual a quantidade de pedidos? "))

cliente=[]
valor=[]

for i in range(quant):
    cliente.append(input("Nome: "))
    valor.append(float(input(f"Valor do pedido de {cliente[i]}: ")))

valor_min=min(valor)
cliente_menor=valor.index(valor_min)

print(f"Cliente com menor valor: {cliente[cliente_menor]}")

valor_max=max(valor)
cliente_maior=valor.index(valor_max)

print(f"Cliente com maior valor: {cliente[cliente_maior]}")

print(f"Total faturado no dia: {sum(valor)}")
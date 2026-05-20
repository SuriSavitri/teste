soma_dos_valores=0

while True:
    valor=float(input("Digite o valor das compras: "))
    if valor == 0:
        break

    if valor < 0:
        print("Valor inválido!")
    else:
        valor += 1
    
    soma_dos_valores += valor

    if soma_dos_valores > 1000:
        desconto = soma_dos_valores * 0.9

print(f"O valor total a pagar é {soma_dos_valores}")
print(f"Caso as vendas ultrapassem o total de R$ 1.000,00, aplicado o desconto de 10%, ficará {desconto}")

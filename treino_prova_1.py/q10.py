
soma=0
cont=0

while True:
    produtos=float(input("Valor do produto: "))
    
    if produtos <= 0:
        break

    if produtos<50:
        print("Barato")
    elif 50>= produtos <= 100:
        print("Normal")
    else:
        print("Caro")
        
    cont += 1
    soma += produtos
    
if cont>0:
    media=soma/cont
    print(f"Total gasto: {soma}")
    print(f"Quantidade de produtos: {cont}")
    print(f"Média de preço: {media}")
else:
    print("erro")

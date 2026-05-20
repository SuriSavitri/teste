cardapio = {
"coxinha": 5.00,
"pastel": 4.00,
"suco": 3.50,
"bolo": 4.50
}

nome= input("Digite o nome de um produto: ") #peça ao usuário o nome de um produto para remover.
produto= cardapio.get(nome) #verificar se o nome do produto está no cardapio

if produto: #se ele estiver, remover o produto usando pop()
    cardapio.pop(nome)
    print("Preço do produto:", produto)
else: #se não tiver... produto não existe
    print("Produto não existe")

print(cardapio) #saida do cardapio


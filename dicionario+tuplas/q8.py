cardapio = {
"coxinha": 5.00,
"pastel": 4.00,
"suco": 3.50,
"bolo": 4.50
}

while True:

    print("[A] Adicionar produto")
    print("[R] Remover produto")
    print("[M] Modificar preço")
    print("[C] Consultar produto")
    print("[S] Sair")
    op = input("Digite a operação: ").lower() 

    if op == "s":
        print("Programa encerrado.")
        break

    if op not in ["a" , 'r' , 'm' , 'c' , 's']:
        print("Opção inválida!")
        continue

    #ADICIONAR PRODUTO
    if op == 'a':
        nome = input("Digite o nome do produto: ").lower() # .lowe() - transforma o texto em letras minúsculas
        preco= float(input("Digite o preço: "))

        cardapio[nome] = preco

    #REMOVER PRODUTO
    elif op == 'r':
        nome = input("Digite o nome do produto: ").lower() 

        produto= cardapio.get(nome) #verificar se o nome do produto está no cardapio

        #REMOVER PRODUTO
        if produto: #se ele existir, remover o produto usando pop()
            cardapio.pop(nome)
            print("Preço do produto:", produto)
        else:
            print("ERRO")

    #MODIFICAR PREÇO
    elif op == 'm':
        nome = input("Digite o nome do produto: ").lower() 
        preco= float(input("Digite o preço: "))

        if preco <= 0:
            print("Não permitido!")
        else:
            cardapio[nome] = preco
            print("Preço alterado!")
    
    #CONSULTAR PRODUTO      
    elif op == 'c':
        nome = input("Digite o nome do produto: ").lower() 
        preco= float(input("Digite o preço: "))

        produto= cardapio.get(nome) #verificar se o nome do produto está no cardapio

        if produto: 
            print('Produto encontrado:', produto)
        else:
            print("Produto não encontrado")


print(cardapio) #saida do cardapio
        



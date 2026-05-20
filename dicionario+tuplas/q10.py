dicionario={}
menores_que_5=0 

quant= int(input("Digite a quantidade de produtos: "))

for i in range(quant):
    nome = input("Informe o produto: ").upper() #nome fica maiúsculo
    quantidade = int(input(f"Informe a quantidade do produto {nome}: "))
    preco_unitario = float(input(f"Informe o preço unitário do produto {nome}: "))

    tupla = (preco_unitario, quantidade)

    dicionario[nome] = tupla

print ("\n\t\t\t\t\tRELATÓRIO DO ESTOQUE")


# percorrendo o dicionário com .items()
# O .items() pega cada elemento do dicionário em pares - (chave , valor) = (nome, tupla)

for nome, tupla in dicionario.items():
    #para pegar os dados da tupla - (tupla[0], tupla[1]) = (preco_unitario, quantidade)
    # estoque_do_produto= preco_unitario*quantidade - ERRADO, se não especificar o valor na tupla!!!
    
    valot_total=0
    preco_unitario = tupla[0]
    quantidade = tupla [1]

    estoque_do_produto= preco_unitario*quantidade
    valot_total += estoque_do_produto

    produto_de_max_vt= max(dicionario,
    key=lambda nome: dicionario[nome][0] * dicionario[nome][1])
    #key= lambda nome:   pega o preço    *   pega a quantidade - o max() escolhe o maior resultado dentro do dicionário

    produto_de_min_quant= min(
    dicionario,
    key=lambda produto: dicionario[produto][1])
    #                 compara apenas a quantidade

    print(f"o valor total em estoque do produto {nome} é: {estoque_do_produto}")
    print(f"o valor geral em estoque da loja: {valot_total}")
    print(f"o produto com maior valor total em estoque: {produto_de_max_vt}")
    print(f"o produto com menor quantidade disponível: {produto_de_min_quant}")
    
    if quantidade < 5:
        print(f"todos os produtos com quantidade abaixo de 5: {nome}")



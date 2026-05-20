nomes=[]

#PARA REPETIR O MENU
while True:
    print("\n1 - Adicionar nome")
    print("2 - Listar nomes")
    print("3 - Atualizar nome")
    print("4 - Deletar nome")
    print("5 - Sair")
    
    opcao=int(input("Escolha uma opção: "))
    
    if opcao==1:
        nomes.append(input("Digite seu nome:"))
    elif opcao == 2:
        if len(nomes) == 0:
            print("Lista vazia.")
        else:
            for i, nome in enumerate(nomes): #Usamos enumerate() pra mostrar índice + valor
                print(f"{i} - {nome}")
    elif opcao==3:
        indice=int(input("Digite o índice do nome: "))
        novo_nome=input("Digite seu novo nome")
        nomes[indice]= novo_nome

    elif opcao==4:
        indice = int(input("Digite o índice que deseja deletar: "))
        nomes.pop(indice)
    elif opcao==5:
        print("Encerrando programa...")
        break
    else:
        print("Opção inválida.")

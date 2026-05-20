

def soma(n1, n2):
    return n1+n2

def subtracao(n1, n2):
    return n1 - n2

def multiplicacao(n1, n2):
    return n1*n2

def divisao(n1, n2):
    if n1 < n2: 
        return n2/n1
    else:
        return n1/n2


while True:

    opcao= input("\nEscolha uma operação: ")
    print("soma")
    print("subtração")
    print("multiplicação")
    print("divisão")
    print("sair")

    opcao = input("Digite a operação: ").lower()

    if opcao == "sair":
        print("Programa encerrado.")
        break

    if opcao not in ["soma", "subtração", "multiplicação", "divisão"]:
        print("Opção inválida!")
        continue

    n1= int(input("Digite um número: "))
    n2= int(input("Digite um número: "))

    if opcao == 'soma':
        print(soma(n1, n2))
    elif opcao == 'subtração':
        print(subtracao(n1, n2))
    elif opcao == 'multiplicação':
        print(multiplicacao(n1, n2))
    elif opcao == 'divisão':
        print(divisao(n1, n2))

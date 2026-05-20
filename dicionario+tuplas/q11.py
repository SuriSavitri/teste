dicionario={}

nome=input('Digite seu nome: ')
nome_exercicio= input("Digite o nome do exercício: ")
nota= float(input("Digite sua nota: "))
tempo_em_minutos= float(input("Digite o tempo (em minutos): "))

tupla= (nome_exercicio, nota, tempo_em_minutos)
dicionario[nome]=tupla

while True: 
    
    print=(input("Selecione uma opção: "))
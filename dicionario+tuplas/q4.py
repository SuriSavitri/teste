dicionario={} #crie o dicionario

for i in range(5): #leia o nome e a idade de 5 pessoas
    nome= input("Digite o nome: ")
    idade= int(input("Digite a idade: "))
    
    dicionario[nome] = idade #As informações devem ser armazenadas em um dicionário

print(dicionario) #saída
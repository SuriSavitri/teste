agenda = {
"Maria": [99887766, 99887755],
"Pedro": [92345678],
"Joaquim": [99887711, 99665533]
}

nome= input("Digite o nome do contato: ") 

telefones = agenda.get(nome) #get(): método específico para busca de valores - procura o nome dentro do dicionário(agenda)

if telefones: #if verifica se encontrou algo
    print("Telefones: ", telefones) #Se encontrar, devolve a lista de telefones
else:
    print("Contato não encontrado")
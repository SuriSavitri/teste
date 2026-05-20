
def idade(ano_atual, ano_de_nascimento):
    return ano_atual - ano_de_nascimento

def maioridade(nome, ano_de_nascimento):
    if idade(ano_atual, ano_de_nascimento):
        return f"{nome} é maior de idade"
    else:
        return f"{nome} é menor de idade"

nome = input("Digite seu nome: ")
ano_atual = int(input('Digite o ano atual: ')) #ou ano_atual = datetime.datetime.now().year
ano_de_nascimento = int(input('Digite o seu ano de nascimento: '))

print(maioridade(nome, ano_de_nascimento))
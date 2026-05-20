lista=[]
#variável da "caixa"

#pede 5 palavras (pal)
for i in range (5):
    pal= input("Digite uma palavras: ")
    #apped= coloca a palavra dentro da "caixa"
    lista.append(pal)

#sort()= organiza em ordem alfabética
lista.sort()

print("Em ordem alfabetica:")

#mostra uma por uma
for i in range (5):
    print(lista[i])
#criar variaveis para as 3 listas diferentes:
lista=[]
pares= []
impares=[]

#ler 10 numéros inteiros e armazenar em uma lista:
for i in range (10): 
    lista.append(int(input("Digite um número: ")))

#separar os elementos da lista em listas de números pares ou ímparares:
#obs: nao colocar "for lista in lista:", se não, não irá ler todos os elemtos da lista
for elem in lista:
    if elem % 2 == 0:
        pares.append(elem)
    else: 
        impares.append(elem)


#imprima as 3 listas na tela:
print("Lista completa: ", lista)
print("Pares: ", pares)
print("Ímpares: ", impares)


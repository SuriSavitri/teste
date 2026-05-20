dicionario={} #criar dicionario

valor=int(input("Digite o valor: ")) #mostre na tela os números de 0 a n (valor escolhido)

for i in range(valor+1):  #mostre na tela os seus respectivos quadrados do valor escolhido
    dicionario[i]=i**2    

print(dicionario)
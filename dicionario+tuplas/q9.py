dicionario= {}

quant= int(input("Digite a quantidade de locais a serem cadastrados: "))

for i in range(quant):
    local= input("Digite o nome do local: ")

    if local in dicionario:
        print("Esse local já foi cadastrado")
        continue # O continue significa: “volta para o começo do for”


    latitude = float(input("Digite a latitude: "))
    longitude = float(input("Digite a longitude: "))

    coordendas=(latitude, longitude)

    dicionario[local] = coordendas


print(dicionario)


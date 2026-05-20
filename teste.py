distancia = float(input("Digite a distancia total da viagem (km): "))
velocidade_media = float(input("Digite a velocidade média do veículo (km/h): "))
consumo_medio = float(input("Digite o consumo do veículo (km por litro): "))
preço_litro = float(input("Digite consumo do litro: "))

tempo = distancia / velocidade_media
litros = distancia / consumo_medio
custo_total = litros * preço_litro

print("Tempo estimado da viagem: ", tempo, "horas")
print("Quantidade total de combustível necessária: ", litros, "litros")
print("O custo total da viagem: ", custo_total)

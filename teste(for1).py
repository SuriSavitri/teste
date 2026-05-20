total_de_menor=0
total_de_maior=0

for i in range(5):
    ano=int(input("Qual o seu ano de nascimento? "))

    idade= 2026-ano
    if idade >= 18:
        print("Maior de idade!")
        total_de_maior += 1 
    else:
        print("De menor!")
        total_de_menor += 1

print(f"O total de pessoas de maior é {total_de_maior}, já os de menor é {total_de_menor}")
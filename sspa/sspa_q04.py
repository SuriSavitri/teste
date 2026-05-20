velocidade=1


while velocidade>0:
    velocidade=int(input(f"Digite a sua velocidade em (km/h): "))
    if velocidade <= 0:
        break
    if velocidade <= 40:
        print("Velocidade segura.")
    elif 41 >= velocidade <= 60:
        print("Atenção: velocidade moderada.")
    else:
        print("Excesso de velocidade.")

    #if + break = controle do loop
    #if/elif/else = classificação
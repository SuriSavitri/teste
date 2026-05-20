velocidade=1 # 1-> garante o loop começar

while velocidade>0:
    velocidade=int(input("Digite a sua velocidade em (km/h): "))
    if velocidade <= 0:
        break
    if velocidade <= 40:
        print("Velocidade segura.")
    elif 41 >= velocidade <= 60:
        print("Atenção: velocidade moderada.")
    else:
        print("Excesso de velocidade.")

    
    
    # if + break = controle do loop        outra forma:
    # if/elif/else = classificação                 while True:
    #                                                 velocidade=int(input("Digite a velocidade: ")) 
    #                                                 if velocidade<=0:
    #                                                     break                                                 
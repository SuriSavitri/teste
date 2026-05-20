matriz= [[], [], []]


for i in range(3):
    for j in range(3):
        valor= int(input(f"Digite o valor para a lista: "))
        matriz.append(valor)

        soma_impares=0
        
        impares=[]
        for i in range(3):
            for j in range(3):
                if matriz[i][j] %2 != 0:
                    impares.append(matriz[i][j])

        primeira_coluna=0
        for i in range(3):
            for j in range(3): 
                if j == 0:  
                    primeira_coluna.append(matriz[i][0])

        primeiro_elem=matriz[2][0]
        for i in range(3):
            for j in range(3):
                if primeiro_elem < matriz[i][j]:
                    soma_terc_linha = matriz[i][j]
                    
                    
                    
                    soma_impares = sum(impares)
                    soma_primeira_coluna=sum(primeira_coluna)
                    print(f"A soma dos números ímpares da matriz foi {soma_impares}")
                    print(f"A soma total dos números da matriz foi {soma_primeira_coluna}")
                    print(f"O menor elemento da terceira linha é {soma_terc_linha}")



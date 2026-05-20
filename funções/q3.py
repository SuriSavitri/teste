def diferenca_de_peso(peso_inicial, peso_final):
    return peso_inicial - peso_final

def percentual_de_perda(peso_inicial, peso_final):
    dif_de_peso = diferenca_de_peso(peso_inicial, peso_final)
    return (dif_de_peso/peso_inicial)*100

peso_inicial = float(input("Digite seu peso inicial (kg) : "))
peso_final = float(input("Digite seu peso atual (kg) : "))

print(percentual_de_perda(peso_inicial, peso_final))
print(diferenca_de_peso(peso_inicial, peso_final))

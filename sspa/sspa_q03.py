idades=[] 
maiores=0
menores=0
soma=0

#for: repita isso x vezes
for i in range(6):
    idade= int(input(f"Digite a sua idade {i+1}: "))
    idades.append(idade)
    
    if idade > 18:
        maiores += 1
    else:
        menores += 1

print(f"\nIdades maiores de 18: {maiores}")
print(f"Idades menores de 18: {menores}")

soma+=idade #precisa calcular a média -> então soma+=idade
media=soma/6
print(f"A média das idades é {media:.2f}")

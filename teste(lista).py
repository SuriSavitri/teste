quant=int(input("Digite a quantidade de produtos vendidos no dia: "))

peso=[]

for i in range(quant):
    peso.append(float(input("Peso de cada produto vendido (kg): ")))

soma=sum(peso)
media= soma/quant

print(f"O peso médio das vendas é: {media:.2f}")
print(f"O maior e menor peso vendido foram, respectivamente, {max(peso)} e {min(peso)}")
print(f"O valor arrecadado no dia foi R${soma*4.35:.2f}")


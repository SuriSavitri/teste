quant=int(input("Qual a quantidade de produtos? "))

preco=[]

for i in range (quant):
    preco.append(float(input("Preço do produto: ")))

menor_preco=min(preco) 
maior_preco=max(preco)
media=sum(preco)/quant

print(f"\nMENOR PREÇO: {menor_preco}")
print(f"MAIOR PREÇO: {maior_preco}")
print(f"MÉDIA DOS PREÇOS: {media:.1f}")




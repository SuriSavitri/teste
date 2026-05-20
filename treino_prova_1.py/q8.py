quant=int(input("Quantos produtos existem: "))

nome=[]
estoques=[]

for i in range(quant):
    nome.append(input("Nome: "))
    
    estoque=int(input("Quantidade no estoque: "))
    estoques.append(estoque)
    

print("\n\tProdutos")
for i in range(len(nome)) and range(len(estoques)):
    print(f"Nome: {nome[i]}\t\t\tQuantidade:{estoques[i]}")

maior_quantidade=max(estoques)
print(f"Produto com maior quantidade: {maior_quantidade}")

media=sum(estoques)/quant
print(f"A média de produtos é: {media}")


for i in range(10):
    num=int(input("Informe um número: "))

tupla=tuple(num)

print("Maior número:", max(num))
print("Menor número:", min(num))
print("Soma dos números:", sum(num))
print("Quantidade de vezes que o número 5 apareceu:", tupla.count(5))
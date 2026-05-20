
lista=[]
pares=[]
impares=[]

for i in range(10):
   lista.append(int(input("Digite um número:")))

   for n in lista:
      if n %2 != 0:
         impares.append(n)
      else:
         pares.append(n)

print("Lista completa: ", lista)
print("Pares: ", pares)
print("Ímpares: ", impares)





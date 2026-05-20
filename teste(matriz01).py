linhas = int(input("Linhas: "))
colunas = int(input("Colunas: "))

matriz = [
    [int(input(f"[{i}][{j}]: ")) for j in range(colunas)]
    for i in range(linhas)
]

print(matriz)
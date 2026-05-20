seguro=0
suspeito=0
maliciosos=0

arquivo= int(input("Digite quantos arquivos você deseja registrar: "))

for i in range(arquivo):
    tipo=int(input("Digite o tipo de arquivo: "))
    if tipo == 1:
        print("Arquivo seguro")
        seguro += 1
    elif tipo ==2:
        print("Arquivo Suspeito")
        suspeito += 1
    elif tipo == 3:
        print("Arquivo malicioso")
        maliciosos += 1
    else:
        print("INVÁLIDO")

print("\n----RESULTADO----")
print(f"\nArquivos Seguros: {seguro}")
print(f"Arquivos Suspeitos: {suspeito}")
print(f"Arquivos Maliciosos: {maliciosos}")

if maliciosos > 3:
    print("ALERTA: Rede em risco, ação imediata necessária!")
elif maliciosos and suspeito == 0:
    print("Tudo seguro: Nenhuma ameaça detectada!")
elif suspeito > arquivo/2:
    print("Atenção: Monitorar usuários de perto!")
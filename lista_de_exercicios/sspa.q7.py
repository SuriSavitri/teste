
saldos=[]
sit=[]
sit1=[]
sit2=[]
sit3=[]

for i in range(7):
    saldos.append(float(input("Digite seu saldo: ")))

situacao=[ "Cliente inadimplente", "Cliente padrão", "Cliente preferencial","Cliente premium" ]


for saldo in saldos:
    if saldo < 0:
        sit.append(saldos)
        print(f"{situacao[0]}")
    elif saldo >= 0 and saldo <= 1000:
        sit1.append(saldos)
        print(f"{situacao[1]}")
    elif saldo >= 1000.01 and saldo <= 10000:
        sit2.append(saldos)
        print(f"{situacao[2]}")
    else:
        sit3.append(saldos)
        print(f"{situacao[3]}")

cont=[0, 0, 0, 0]

for item in saldos:
    cont[item-1] += 1

for i in range(4):
    print(f"{situacao[i]}\t\t{cont[i]}")
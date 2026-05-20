BANHO=0
TOSA=0
BANHO_E_TOSA=0
OUTROS=0

for i in range(5):
    num=int(input("Digite o código do serviço: "))
    if num==1:
        BANHO += 1
    elif num==2:
        TOSA += 1
    elif num==3:
        BANHO_E_TOSA += 1
    elif num==4:
        OUTROS += 1
    else:
        print("INVÁLIDO")

print("Quantidade de solicitações: ", i+1)   
print("BANHO: ", BANHO)
print("TOSA: ", TOSA)
print("BANHO E TOSA: ", BANHO_E_TOSA)
print("OUTROS: ", OUTROS)




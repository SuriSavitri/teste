quant=int(input("Qual a quantidade de pacientes? "))

paciente=[]
nivel_do_paciente=[]

for i in range(quant):
    paciente.append(input("Nome: "))
    nivel_do_paciente.append(int(input(f"Selecione o nível do paciente {paciente[i]}: ")))

cont=[0, 0, 0, 0]

for num in nivel_do_paciente:
    cont[num-1] += 1

print("RELATÓRIO")

nivel = ["emergência" , "urgente" , "pouco urgente" , "não urgente"]   

print("NÍVEL\t\t\t\tQUANTIDADE\t\t\tPERCENTUAL")

for i in range(4):
    print(f"{nivel[i]}\t\t\t\t{cont[i]}\t\t{cont[i]/quant*100:.1f}%")

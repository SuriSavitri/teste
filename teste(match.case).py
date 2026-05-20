servico=int(input("Digite o código do serviço: "))

match servico:
    case 1:
        print("BANHO")
    case 2:
        print("TOSA")
    case 3:
        print("BANHO_E_TOSA")
    case 4:
        print("OUTROS")
    case _:
        print("INVÁLIDO!")
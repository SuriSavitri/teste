
soma_das_notas=0
contador_de_notas=0

while True:
   notas=float(input("Digite a as notas dos alunos (-1 para finalizar): ")) 
   if notas == -1:
     break      
   
   soma_das_notas += notas
   contador_de_notas += 1

media=soma_das_notas/contador_de_notas

print(f"Foram informadas {contador_de_notas} notas")
print(f"A média das notas é {media:.2f}")

#para evitar que ocorra divisão por 0, caso o contador digite 0 na notas. deve-se fazer isso:
#if contador_de_notas > 0:  # Verificação para evitar divisão por zero
#    media = soma_das_notas / contador_de_notas
#    print(f"Foram informadas {contador_de_notas} notas.")
#    print(f"A média das notas é {media:.2f}")
#else:
#    print("Nenhuma nota foi informada.")
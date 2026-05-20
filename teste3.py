level = int(input("Digite o level do voltorb: "))

if level >= 1 and level <=20:
    pot= 20+(level)**3

elif level>=21 and level <= 41:
    pot= 8000+(level-10)**2
    
elif level>=41 and level <= 60:
    pot= 9000+5*level

elif level>=61 and level <= 80:
    pot= 9300+2*level


elif level>=81 and level <= 100 :
    pot= 9500+level

else:
    print("INVÁLIDO")

print("A potência em choque foi: ", pot)

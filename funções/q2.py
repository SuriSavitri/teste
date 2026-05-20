def len_words(frase):
    return len(frase.split())  # len(frase.split()) - contar a quantidade de palavras
                                    # split() serve para quebrar um texto em pedaços.

    #words = frase.split()
    #return len(words)

frase=input("Digite a frase: ")

print(len_words(frase))
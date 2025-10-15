import random
word_list = ["aadvark", "baboon", "camel"]

# TODO-1 - Escolha aleatoriamente uma palavra da lista de palavras, aqui em cima, e atribua a uma variável chamada palavra_escolhida e em seguida imprima a palavra escolhida.
palavra_escolhida = random.choice(word_list)
placeholder = ""
word_length = len(palavra_escolhida)

for position in range(word_length):
    placeholder += "_"

    
print("A palavra escolhida é:", palavra_escolhida)
print(placeholder)


# TODO-2 - Pergunta ao usuário para que adivinhe uma letra e em seguida, fazemos a suposição em letras minuscula. 

game_over = False

letras_corretas = []

while not game_over:
    letra_adivinhada = input("Adivinhe uma letra: ").lower()

    display = ""

    for letra in palavra_escolhida:
        if letra == letra_adivinhada:
            display += letra
            letras_corretas.append(letra_adivinhada)
        elif letra in letras_corretas:
            display += letra

        else:
            display += "_"

    print(display)

    if "_" not in display:
        print("Parabéns! Você adivinhou a palavra:", palavra_escolhida)
        game_over = True
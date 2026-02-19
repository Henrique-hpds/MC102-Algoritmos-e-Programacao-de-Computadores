# teste Buzzfeed

print('*Que página de meme do Instagram você é?*')

idade = int(input("Qual a sua idade?\n"))
print(idade)

if idade < 25 and idade >= 0:
    segundos = int(
        input("Quantos segundos são necessários para saber se um vídeo é bom?\n"))
    print(segundos)
    if segundos <= 5 and segundos >= 0:
        print("RESULTADO")
        print("Você deveria estar no TikTok")
    elif segundos < 0:
        print("Erro: entrada inválida")
    else:
        print("RESULTADO")
        print("Sua página de memes é: @meltmemes")

elif (idade >= 25 and idade <= 40):
    banda = input("Qual banda você gosta mais?\n")
    if banda == 'A' or banda == 'B':
        if banda == 'A':
            print("A) Matanza")
        elif banda == 'B':
            print("B) Iron Maiden")
        print("RESULTADO")
        print("Sua página de memes é: @badrockistamemes")
    elif banda == 'C' or banda == 'D':
        if banda == 'C':
            print("C) Imagine Dragons")
        elif banda == 'D':
            print("D) BlackPink")
        capivaras = input("São as capivaras os melhores animais da Terra?\n")
        print(capivaras)
        if capivaras == 'Sim':
            print("RESULTADO")
            print("Sua página de memes é: @genteboamemes")
        elif capivaras == 'Não':
            print("RESULTADO")
            print("Sua página de memes é: @wrongchoicememes")
        else:
            print("Erro: entrada inválida")
    else:
        print("Erro: entrada inválida")

elif idade > 40 and idade <= 125:
    imagem_tiozao = input("Que imagem de bom dia você manda no grupo da família?\n")
    
    if imagem_tiozao == 'A': 
        print('A) Bebê em roupa de flor')
        print("RESULTADO")
        print("Sua página de memes é: @bomdiabebe")
    elif imagem_tiozao == 'B': 
        print('B) Gato')
        print("RESULTADO")
        print("Sua página de memes é: @kittykatmsgs")
    elif imagem_tiozao == 'C': 
        print('C) Coração e rosas')
        print("RESULTADO")
        print("Sua página de memes é: @bomdiaflordodia")
        
    else: 
        print(imagem_tiozao)
        print("Erro: entrada inválida")

else:
    print("Erro: entrada inválida")

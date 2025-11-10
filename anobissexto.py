ano = int(input("Digite o ano"))
bissexto: int

if ano < 1:
    print("Ano inválido")
else:
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        print(f"O ano {ano}, é um ano bissexto.")
    else:
        print(f"O ano {ano}, não é um ano bissexto.")
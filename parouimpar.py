n = int(input("Digite um número: "))
ultimo_digito = str(n)[-1]
#str transforma a variável n em string, em seguida pega o último caractere dessa string.
if ultimo_digito in '02468':
    print("Par")
else:
    print("Ímpar")
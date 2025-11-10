num = int(input("Digite o número: "))
fat = num
acum = 1
if num < 1:
    print("Inválido")
else:
    while fat >= 2:
#A variável acum deve ser iniciada com o valor 1 e o produto com fat será seu novo valor a cada iteração.
        acum = acum * fat
        fat = fat - 1
print(f"O fatorial de {num} é {acum}")
menor = 1001
num = int(input("Digite a variável"))

#Enquanto (while), condições (num != 0), for verdadeiro (True), faça o que estiver em nível de indentação:
#O que pode confundir, é que não é possível iniciar o laço sem declarar a variável, mas
#Uma vez que ela tenha sido declarada na linha 2, não é problema declarar novamente na linha 13

while num != 0: 
    if num < 1 or num > 1000:
        print("Número inválido")
    elif num < menor:
        menor = num
    um = int(input("Digite um número entre 1 e 1000: "))
if menor == 1001:
    print("Sem dados")  
else:
    print(num, menor)
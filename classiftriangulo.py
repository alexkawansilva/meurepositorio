a = int(input("Digite lado 1: "))
b = int(input("Digite lado 2: "))
c = int(input("Digite lado 3: "))

def eh_triangulo(a, b, c):
    # Verifica se a soma de dois lados é sempre maior que o terceiro
    if a + b > c and a + c > b and b + c > a:
        return True
    else:
        return False
    
#poderia ser também:
# def eh_triangulo(a, b, c):
#   return a + b > c and a + c > b and b + c > a

if not eh_triangulo(a, b, c):
    print("Não é triângulo")
# if not possibilita deixar o código mais conciso 
# a = b = c é atribuição
elif (a == b == c):
    print("Triângulo equilátero")
#O elif abaixo parece desconsiderar a possibilidade do terceiro lado ser igual, mas isso já é
#Mas o primeiro elif já abrange essa situação
elif (a == b or b == c or a == c):
    print("Triângulo isósceles")
else:
    print("Triângulo escaleno")
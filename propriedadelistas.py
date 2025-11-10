lista = [10, 20, 30, 40, 50]
for i in range(2, 4): 
#Irá imprimir 30, 40, porque o start [2 (ou 30)] é inclusivo, já o stop [4 (ou 50)] é exclusivo
#Ou seja, ele usa o elemento quatro como parada, mas não inclui este elemento na iteração.
    print(lista[i])
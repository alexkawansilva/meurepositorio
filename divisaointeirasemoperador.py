#!/usr/bin/python3
#-*- coding: utf-8 -*-


n1 = int(input("Primeira variável"))
n2 = int(input("Segunda variável"))
quo = 0
resto = n1

if n2 == 0:
    print("Divisão por zero")
else:
    while resto >= n2:
        resto = resto - n2
        quo = quo + 1
    print("A divisão inteira de ",n1," por ",n2," é igual a ",quo," com resto ",resto)
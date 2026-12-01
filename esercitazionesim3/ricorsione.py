
def somma(a):
    if a == 0:
        return 0
    cifra = a % 10
    if a % 2 == 0:
        aggiunta = cifra
    else:
        aggiunta = 0
    return aggiunta + somma(a//10)
print(somma(4222))
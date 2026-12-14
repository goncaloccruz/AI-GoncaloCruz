import random

numero_secreto = random.randint(0, 100)
palpite = -1

while palpite != numero_secreto:
    palpite = int(input("Adivinha o número (0 a 100): "))

    if palpite < numero_secreto:
        print("É maior")
    elif palpite > numero_secreto:
        print("É menor")

print("Acertaste")

from math import pi

def perimetro(num1):
    perimetro = 2 * pi * num1
    return perimetro

def area(num1):
    area = pi * num1 ** 2
    return area

def volume(num1):
    volume = (4 * pi * num1 ** 3) / 3
    return volume

raio = float(input("Digite o valor do raio: "))

print(f"Perímetro: {perimetro(raio):.2f}")
print(f"Área: {area(raio):.2f}")
print(f"Volume: {volume(raio):.2f}")
def calcular_retangulo(largura, altura):
    area = largura * altura
    perimetro = 2 * (largura + altura)
    # Retorna múltiplos valores (área e perímetro) de uma só vez
    return area, perimetro


largura = float(input("Digite a largura do retângulo: "))
altura = float(input("Digite a altura do retângulo: "))

# Recebe e desempacota os dois valores devolvidos pela função
area, perimetro = calcular_retangulo(largura, altura)

print(f"Área: {area}")
print(f"Perímetro: {perimetro}")

a = float(input("Introduza o lado A: "))
b = float(input("Introduza o lado B: "))
c = float(input("Introduza o lado C: "))
if (a + b > c) and (a + c > b) and (b + c > a):
    if a == b == c:
        print("Valores formam um triângulo Equilátero")
    elif a == b or b == c or a == c:
        print("Valores formam um triângulo Isósceles")
    else:
        print("Valores formam um triângulo Escaleno")
else:
    print("Não formam triângulo")

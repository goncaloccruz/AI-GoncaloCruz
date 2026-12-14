def calcular_imc(peso, altura_cm):
    # Converte a altura de cm para metros (ex: 175 cm -> 1.75 m)
    altura_m = altura_cm / 100
    imc_arr = round(peso / (altura_m ** 2), 2)

    # Classifica o IMC com condições
    if imc_arr < 18.5:
        categoria = "Baixo peso"
    elif imc_arr < 25.0:
        categoria = "Peso normal"
    elif imc_arr < 30.0:
        categoria = "Excesso de Peso"
    else:
        categoria = "Obesidade"

    return f"IMC: {imc_arr}\n{categoria}"


peso = float(input("Digite o seu peso em kg: "))
altura = float(input("Digite a sua altura em cm: "))

resultado = calcular_imc(peso, altura)
print(resultado)

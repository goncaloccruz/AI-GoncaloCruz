valor = int(input("Qual o valor que pretende levantar? "))
if 10 <= valor <= 400 and valor % 5 == 0:
    notas = [200, 100, 50, 20, 10, 5]
    for nota in notas:
        quantidade = valor // nota
        if quantidade > 0:
            print(f"{quantidade} nota de {nota}€" if quantidade == 1 else f"{quantidade} notas de {nota}€")
            valor = valor % nota
else:
    print("Valor inválido para levantamento.")

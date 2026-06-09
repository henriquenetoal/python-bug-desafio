def calcular_desconto(preco, quantidade):
    if quantidade >= 10:
        desconto = preco * 0.10
    elif quantidade >= 5:
        desconto = preco * 0.05
    else:
        desconto = 0

    total_com_desconto = preco - desconto
    return total_com_desconto

preco_total = calcular_desconto(100, 12)
print("Preço total com desconto:", preco_total)
# Inverti a ordem das condições para verificar primeiro se a quantidade é maior ou igual a 10.
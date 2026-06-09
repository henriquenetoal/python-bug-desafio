def calcular_preco_total(qtd_itens, preco_unitario):
    if qtd_itens >= 10:
        desconto = 0.20
    else:
        desconto = 0.10

    preco_total = qtd_itens * preco_unitario * (1 - desconto)
    return preco_total

quantidade = 8
preco_por_item = 10.0

total = calcular_preco_total(quantidade, preco_por_item)
print(f"Total a pagar: R${total:.2f}")
# Multipliquei o preço pelo percentual restante (1 - desconto) para calcular corretamente o valor com desconto.
def verificar_paridade(numero):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"

numero = 257
resultado = verificar_paridade(numero

)
print(f"O número {numero} é {resultado}")
# Ajustei a condição para retornar "Par" quando o resto da divisão por 2 for igual a zero.
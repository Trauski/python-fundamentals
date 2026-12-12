# Dia 04 | ex04 (versão de referência)
# Lê o preço de fechamento do BTC em 5 dias e mostra
# quantidade de preços válidos, média, maior e menor.

DIAS = 5  # Constante tudo maiúsculo

qtd_validos = 0
soma = 0

for dia in range(1, DIAS + 1):
    preco = float(input(f"Preço de fechamento do BTC no dia {dia}: $"))

    # Recusa primeiro: inválido não conta como preço
    if preco <= 0:
        print("  Valor inválido: o preço deve ser maior que zero.")
        continue

    qtd_validos += 1
    soma += preco

    # Primeiro válido: não há com o que comparar ainda
    if qtd_validos == 1:
        maior = preco
        menor = preco
    elif preco > maior:
        maior = preco
    elif preco < menor:
        menor = preco

# Resultado só existe se houve pelo menos um preço válido
if qtd_validos == 0:
    print("\nNenhum preço válido informado.")
else:
    media = soma / qtd_validos
    print(f"\nPreços válidos: {qtd_validos} de {DIAS}")
    print(f"Média:  ${media:,.2f}")
    print(f"Maior:  ${maior:,.2f}")
    print(f"Menor:  ${menor:,.2f}")
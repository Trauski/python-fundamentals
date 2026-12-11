valor_inicial = float(input("Insira o valor inicial: "))
taxa_mensal = float(input("Insira a taxa mensal (%): "))/100

meses = 0
valor_atual = valor_inicial

if taxa_mensal <= 0:
    print("Insira uma taxa mensal positiva.")
else:

    while valor_atual < 2*valor_inicial:  # Calcular tempo até dobrar o valor inicial.
        valor_atual *= (1 + taxa_mensal)  # Juros compostos.
        meses += 1
        # print(meses, valor_atual)       # Uso temporário para conferir.

    print(f"O valor inicial dobrou e atingiu ${valor_atual:,.2f} em {meses} meses.")
 
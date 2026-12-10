print("Calculadora de operação cripto.\n")

preco_compra = float(input("Insira o preço de compra: "))
preco_venda = float(input("Insira o preço de venda: "))
qtd_moeda = float(input("Insira a quantidade: "))
taxa_corretora = float(input("Insira a taxa da corretora (%): "))

valor_venda = qtd_moeda * preco_venda
valor_compra = qtd_moeda * preco_compra


custo_total = (1 + taxa_corretora/100) * valor_compra      # Somente o que "sai do saldo", ainda não inclui taxa venda.
receita = valor_venda - (valor_venda*taxa_corretora/100) # Descontando taxa na venda
resultado = receita - custo_total
resultado_pct = (resultado/custo_total) * 100

print("\n=== Relatório ===\n")

print(f"Custo total (com taxa de compra):........${custo_total:,.2f}\n"
      f"Receita líquida (com taxa de venda):.....${receita:,.2f}\n")

if resultado < 0:
    print(f"Operação no prejuízo:...................-${abs(resultado):,.2f}\n"
          f"Resultado (%):...........................{resultado_pct:,.2f}%")
elif resultado_pct <= 10:
    print(f"Operação positiva:......................+${resultado:,.2f}\n"
          f"Resultado (%):...........................{resultado_pct:+,.2f}%")
else:
    print(f"Ótima operação:.........................+${resultado:,.2f}\n"
          f"Resultado (%):...........................{resultado_pct:+,.2f}%")








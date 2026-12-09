print("Calculadora de operação cripto.\n")

preco_compra = float(input("Insira o preço de compra: "))
preco_venda = float(input("Insira o preço de venda: "))
qtd_moeda = float(input("Insira a quantidade: "))
taxa_corretora = float(input("Insira a taxa da corretora (%): "))

valor_venda = qtd_moeda * preco_venda
valor_compra = qtd_moeda * preco_compra


custo_total = (1 + taxa_corretora/100)*valor_compra # Somente o que "sai do saldo", ainda não incluir taxa venda.
receita = (valor_venda) - (valor_venda*taxa_corretora/100) # Descontando taxa na venda
resultado = receita - custo_total
resultado_pct = (resultado/preco_compra) * 100

print("\n=== Relatório ===\n")

print(f"Custo total (com taxa de compra):........R${custo_total:,.2f}\n"
      f"Receita líquida (com taxa de venda):.....R${receita:,.2f}\n"
      f"Resultado:...............................R${resultado:,.2f}\n"
      f"Resultado (%):.............................{resultado_pct:,.2f}%")






btc_qtd_compra = float(input("Insira a quantidade de BTC comprada: "))
btc_preco_compra = float(input("Insira o preço de compra do BTC: "))
btc_total_inv = btc_qtd_compra * btc_preco_compra

print(f"Quantidade: {btc_qtd_compra:.8f}\n"             # Para múltiplas linhas no print
      f"Preço: R$ {btc_preco_compra:,.2f}\n"            # Usar "" e o f em linhas com {}.
      f"Total investido: R$ {btc_total_inv:,.2f}")      # A quebra \n fica dentro das aspas ""
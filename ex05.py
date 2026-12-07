eth_preco_compra = 12000.00
eth_preco_venda = 13500.00
eth_qtd = 2.0

custo = eth_qtd * eth_preco_compra
valor_venda = eth_qtd * eth_preco_venda
lucro = valor_venda - custo

teve_lucro = (lucro > 0)
# teve_lucro = (valor_venda > custo) // Outra opção, mesmo resultado.

print("Preço de compra ETH: R$", eth_preco_compra)
print("Quantidade comprada ETH:", eth_qtd)
print("Custo total: R$", custo)

print("\nPreço de venda ETH: R$", eth_preco_venda)
print("Valor de venda ETH: R$", valor_venda)
print("Lucro: R$", lucro)

print("Teve lucro:", teve_lucro)

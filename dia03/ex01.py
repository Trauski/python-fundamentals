preco_compra = float(input("Insira o preço de compra: $"))
preco_atual = float(input("Insira o preço atual: $"))
diff = preco_atual - preco_compra

if preco_atual > preco_compra:
    print(f"Lucro atual: ${diff:,.2f}")
elif preco_atual < preco_compra:
    print(f"Prejuízo atual: -${abs(diff):,.2f}")
else:
    print("Sem variação.")
sol_preco = float(input("Insira o preço de 1 SOL: $"))

print("\n== De 1 a 10 SOL ==")

for sol_qtd in range(1, 11): # 1 a 10. Número final não entra.
    sol_valor = sol_qtd * sol_preco
    print(f"{sol_qtd} SOL = ${sol_valor:,.2f}")

print("\n== De 10 a 100 SOL, com incrementos de 10 ==")

for sol_qtd in range(10, 101, 10): # 10 a 100, incrementos de 10.
    sol_valor = sol_qtd * sol_preco
    print(f"{sol_qtd} SOL = ${sol_valor:,.2f}")

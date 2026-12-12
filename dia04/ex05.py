while True:
    compra = (input("Insira o preço de compra do ETH: $")).strip()

    if not compra.replace(".", "", 1).isdigit():
        print("Valor inválido: digite um número (ex.: 2000 ou 2100.50).")
        continue

    preco_compra = float(compra)
    if preco_compra <= 0:
        print("Valor inválido: o preço de compra deve ser maior que zero.")
        continue

    break

dia = 0

while True:
    preco_dia = input("\nInsira o preço do dia do ETH ou 'fim' para sair. $").strip().upper()

    if preco_dia == 'FIM':
        print("\nEncerrando.")
        break
    # Replace() tira 1 ponto decimal para aceitar valores como "2100.50" como dígito.
    elif not preco_dia.replace(".", "", 1).isdigit():
        print("\nInsira um número ou digite 'fim' para sair.")
        continue

    preco = float(preco_dia)
    if preco <= 0:
        print("\nValor inválido: o preço do dia deve ser maior que zero.")
        continue

    dia += 1
    print(f"\n[ETH] Preço do dia {dia}: ${preco:,.2f}")

    variacao = 100*(preco - preco_compra)/preco_compra
    print(f"[ETH] Variação do dia {dia}: {variacao:+,.2f}%")

    if variacao >= 10:
        print(f"Take Profit atingido no dia {dia}!")
        print("\nPosição encerrada.")
        break

    if variacao <= -5:
        print(f"Stop Loss atingido no dia {dia}!")
        print("\nPosição encerrada.")
        break



volume_mensal = float(input("Insira o volume mensal em USD: $"))

if volume_mensal > 0:
    if volume_mensal <= 10000:
        taxa = 0.10  # 0.10%
    elif volume_mensal <= 100000:
        taxa = 0.08
    else: 
        taxa = 0.05

    valor_taxa = volume_mensal * taxa/100
    print(f"Taxa aplicada (%): {taxa:.2f}%")
    print(f"Valor da taxa:     ${valor_taxa:,.2f}")

else:
    print("Insira um volume mensal (USD) maior que zero.")
      

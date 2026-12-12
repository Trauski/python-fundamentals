total = 0
valido_cont = 0

for dia_cont in range (1,6):
    btc_fechamento = float(input(f"Insira o preço de fechamento do BTC no dia {dia_cont}: $"))
        
    if btc_fechamento <= 0:
        print("Valor inválido. Insira um preço de fechamento maior que zero.")
        continue
    
    total += btc_fechamento
    valido_cont += 1
    if valido_cont == 1:
        maior = btc_fechamento
        menor = btc_fechamento
    elif btc_fechamento > maior:
        maior = btc_fechamento
    elif btc_fechamento < menor:
        menor = btc_fechamento
    
    print(f"Preço de fechamento do dia {dia_cont}: ${btc_fechamento:,.2f}")

if valido_cont == 0:
    print("Nenhum preço válido inserido.")
else:
    media = total/valido_cont
    print(f"\nPreços válidos inseridos: {valido_cont}"
      f"\nMédia em {valido_cont} dias: ${media:,.2f}"
      f"\nMaior valor em {valido_cont} dias: ${maior:,.2f}"
      f"\nMenor valor em {valido_cont} dias: ${menor:,.2f}")
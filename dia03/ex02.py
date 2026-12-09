aporte = float(input("Insira o valor do aporte em USD: $"))

if aporte < 10:
    print("Valor mínimo: US$ 10.00")
else:
    print(f"Aporte de US$ {aporte:,.2f} confirmado.")
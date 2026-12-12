aporte_cont = 0
investido = 0

while True:
    aporte = float(input("Insira os aportes em USD. Digite 0 para encerrar. "))

    if aporte < 0:
        print("\nInsira um valor positivo.")
        continue

    if aporte == 0:
        print("\nEncerrado.")
        break

    aporte_cont += 1
    investido += aporte
          

if aporte_cont == 0:
    print("Nenhum aporte registrado.")
else:
    print(f"\nNúmero de aportes: {aporte_cont}."
      f"\nTotal investido:   ${investido:,.2f}")
    

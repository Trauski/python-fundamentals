valor_inicial = float(input("Insira o valor inicial: "))
taxa_anual = float(input("Insira a taxa anual (%): "))
anos = float(input("Insira o período em anos: "))

valor_final = valor_inicial * (1 + taxa_anual/100) ** anos
rendimento = valor_final - valor_inicial

print(f"Valor final: R$ {valor_final:,.2f}\n"
      f"Rendimento: R$ {rendimento:,.2f}\n") 
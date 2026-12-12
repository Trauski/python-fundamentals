saldo = float(input("Insira o saldo: $"))
saque = float(input("Insira o valor do saque: $"))
kyc = input("O KYC está verificado? (S/N) ").strip().upper()

if (0 < saque <= saldo):
    if kyc == "S":
        print(f"\nKYC verificado. \n"
            f"Saque de ${saque:,.2f} aprovado.\n"
            f"Saldo inicial: ${saldo:,.2f}\n"
            f"Saldo final:   ${(saldo-saque):,.2f}")
    else:
        print("Saque recusado.\n"
              "KYC não verificado ou dígito incorreto (S/N).")
elif (saque <= 0) or (saldo <=0):
    print("Saque recusado.\n"
          "O saldo e o valor de saque devem ser maior que 0.")
else:
    print("Saldo insuficiente.\n"
          "Tente sacar uma quantia menor.")
          

# Versão inicial. Lógica correta, mas buscar começar pelas recusas primeiro. Aprovação por último.

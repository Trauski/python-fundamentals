saldo = float(input("Insira o saldo: $"))
saque = float(input("Insira o valor do saque: $"))
kyc = input("O KYC está verificado? (S/N) ").strip().upper()
print("\n")

if kyc not in ("S", "N"):
    print("Resposta inválida. Digite 'S' ou 'N' para o KYC.")
elif kyc == "N":
    print("Saque recusado: KYC não verificado.")
elif saque <= 0:
    print("Saque recusado: o valor de saque deve ser maior que zero.")
elif saque > saldo:
    print(f"Saque recusado: saldo insuficiente (disponível: ${saldo:,.2f}).")
else:
    saldo_final = saldo - saque
    print(
        f"Saque de ${saque:,.2f} aprovado.\n"
        f"Saldo inicial: ${saldo:,.2f}\n"
        f"Saldo final: ${saldo_final:,.2f}"
    )

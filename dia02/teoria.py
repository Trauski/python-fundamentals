print("Preço:", 10, "reais.") # Preço: 10 reais.
print("a", "b", "c", sep="-") # a-b-c (sep = separador)
print("sem quebra.", end=" ") # end = o que ve no fim (padrão é "\n", quebra de linha)
print("na mesma linha")

nome = input("Seu nome: ") # input sempre retorna tipo str
idade = int(input("Sua idade: ")) # converte no momento do input

moeda = "  bitcoin  "
print(len(moeda))          # len() retorna o núm. de itens. No caso, 11 → conta os espaços também
print(moeda.strip())       # "bitcoin" → strip() remove espaços das pontas
print(moeda.upper())       # "  BITCOIN  " → upper() ou lower() para mudar case. Não altera a variável
print("BTC".lower())       # "btc" → Strings são imutáveis. moeda = moeda.lower() se precisar guardar lowercase.
print("eth" * 3)           # "ethetheth"
print("bit" in "bitcoin")  # True

preco = 352000.5
print(f"Olá, {nome}! O preço atual do BTC é de R$ {preco:.2f}") # :.2f → formatar em float com 2 casas decimais
print(f"Com milhar: {preco:,.2f}") # 352,000.50
print(f"Dobro: {preco * 2:,.2f}")

print(17 // 5, 17 % 5) # Valor da divisão inteiro, 3 / Resto da divisão, 2
print (-17 // 5) # Negativo arredonda para baixo, -4.
print(int(-3.4)) # O int() arredonda em direção ao zero, -3.

print(-2 ** 2) # -4 (potência é calculada antes do sinal de menos)
print((-2) ** 2) # 4
print(2 ** 3 ** 2) #Python: resolve da direita pra esquerda (2 ** 8 = 512)
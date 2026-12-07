numero_texto = "42"
print(numero_texto + numero_texto) # Concatena textos (strings).
print(int(numero_texto) + int(numero_texto)) # Converte em INT e soma os valores inteiros.

print(int(3.99)) # Não arredonda. Corta casas decimais, mostra 3.
print(int(-3.99)) # Não arredonda. Corta casas decimais, mostra -3.
print(round(3.99)) # Arredonda, 4.
print(round(-3.99)) # Arredonda, -4.
print(round(2.5)) # Arredonda .5 para o PAR mais próximo, 2.
print(round(3.5)) # Arredonda .5 para o PAR mais próximo, 4.
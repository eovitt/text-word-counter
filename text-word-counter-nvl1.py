print("=== Text Word Counter ===")

# Usuário digita uma frase
texto = input("Digite uma frase: ")

# Remove espaços extras no começo e no final
texto = texto.strip()

# Divide a frase em palavras
palavras = texto.split()

# Conta palavras
quantidade_palavras = len(palavras)

# Conta caracteres (incluindo espaços)
quantidade_caracteres = len(texto)

print("\nResultado:")
print(f"Quantidade de palavras: {quantidade_palavras}")
print(f"Quantidade de caracteres: {quantidade_caracteres}")

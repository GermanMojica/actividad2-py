letra = input("Digite una letra: ")
frase = input("Digite una frase: ")
letra = letra.lower()
frase = frase.lower()
letra_contada= frase.count(letra)

print(f"La letra {letra}, sale {letra_contada} veces.")
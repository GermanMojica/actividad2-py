frase = input("Digite una frase: ")
palabras = frase.split()
palabra_larga = ""

for palabra in palabras:
    if len(palabra) > len(palabra_larga):
        palabra_larga = palabra

print(f"La palabra más larga es: {palabra_larga}")
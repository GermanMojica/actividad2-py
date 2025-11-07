frase = input("Introduce una frase: ")

#• split(): Divide un string en una lista.

palabras = frase.split()
numero_palabras = len(palabras)

letras_contada = sum(len(palabra) for palabra in palabras)


print(f"Palabras: {numero_palabras}")
print(f"Letras: {letras_contada}")
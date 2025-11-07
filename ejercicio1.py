frase = input("Digite la frase: ")
vocal = "aeiouAEIOU"
cambiada = ""
for letra in frase:
    if letra in vocal:
        cambiada += "*"
    else:
        cambiada += letra
print(cambiada)
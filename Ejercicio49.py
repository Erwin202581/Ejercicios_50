# Run-Length Encoding (compresión simple)

def comprimir_rle(texto):
    if not texto:
        return ""
    resultado = []
    actual = texto[0]
    conteo = 1
    for char in texto[1:]:
        if char == actual:
            conteo += 1
        else:
            resultado.append(f"{conteo}{actual}")
            actual = char
            conteo = 1
    resultado.append(f"{conteo}{actual}")
    return ''.join(resultado)


def descomprimir_rle(texto_comprimido):
    resultado = []
    numero = ""
    for char in texto_comprimido:
        if char.isdigit():
            numero += char
        else:
            resultado.append(char * int(numero))
            numero = ""
    return ''.join(resultado)


texto = "aaabbccccaaa"
comprimido = comprimir_rle(texto)
print("Comprimido:", comprimido)
print("Descomprimido:", descomprimir_rle(comprimido))

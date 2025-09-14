# Validador de contraseñas

contraseña_correcta = "sistemas"
longitud_requerida = 8

ingreso = input("Ingresa una contraseña de 8 caracteres: ")

if len(ingreso) == longitud_requerida and ingreso == contraseña_correcta:
    print(" La contraseña es correcta")
else:
    print(" La contraseña es incorrecta. Debe tener exactamente 8 caracteres")

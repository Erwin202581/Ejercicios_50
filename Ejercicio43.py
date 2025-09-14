# Encontrar emails y teléfonos en un texto

import re


def encontrar_emails(texto):
    patron = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    return re.findall(patron, texto)


def encontrar_telefonos(texto):
    patrones = [
        r'\b\d{3}-\d{3}-\d{4}\b',
        r'\b\(\d{3}\) \d{3}-\d{4}\b',
        r'\b\d{10}\b'
    ]
    telefonos = []
    for p in patrones:
        telefonos.extend(re.findall(p, texto))
    return telefonos


texto = "Contacto: juan@example.com, Tel: 123-456-7890 o (123) 456-7890"
print("Emails:", encontrar_emails(texto))
print("Teléfonos:", encontrar_telefonos(texto))

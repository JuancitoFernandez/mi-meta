def pedir_cadena(mensaje):
    """Pide un texto y valida que no esté vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Error: El campo no puede estar vacío. Intente nuevamente.")

def pedir_flotante_positivo(mensaje):
    """Pide un número (puede tener decimales) y valida que sea mayor a cero."""
    while True:
        valor = input(mensaje).strip()
        try:
            numero = float(valor)
            if numero > 0:
                return numero
            else:
                print("Error: El monto debe ser mayor a cero.")
        except ValueError:
            print("Error: Ingrese un valor numérico válido (ej: 1500 o 1500.50).")

def pedir_entero(mensaje):
    """Pide un número entero (ideal para menús o IDs)."""
    while True:
        valor = input(mensaje).strip()
        try:
            return int(valor)
        except ValueError:
            print("Error: Ingrese un número entero válido.")
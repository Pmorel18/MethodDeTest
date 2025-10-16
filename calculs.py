def addition(a, b):
    return a + b

def soustraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ValueError("Division par zéro n'est pas autorisée.")
    return a / b

def moyenne(note):
    if not note:
        raise 0
    return sum(note) / len(note)



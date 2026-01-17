import math

def es_primo(n):
    """
    Verifica si un número es primo.
    
    Parámetros:
        n (int): número a verificar.
        
    Retorna:
        bool: True si n es primo, False si no.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    limite = int(math.sqrt(n)) + 1
    for i in range(3, limite, 2):
        if n % i == 0:
            return False
    return True

# Pedir al usuario los números a verificar
entrada = input("Ingresa los números a verificar, separados por espacios: ")
numeros = [int(x) for x in entrada.split()]

# Verificación
for num in numeros:
    if es_primo(num):
        print(f"{num} es primo.")
    else:
        print(f"{num} no es primo.")

def first_n_perfect_numbers(n: int):
    if n <= 0:
        return []

    perfectos = []
    numero = 2

    while len(perfectos) < n:
        if es_perfecto(numero):
            perfectos.append(numero)
        numero += 1

    return perfectos

def es_perfecto(num: int):
    if num < 2:
        return False

    suma_divisores = 1
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            suma_divisores += i
            otro = num // i
            if otro != i:
                suma_divisores += otro

    return suma_divisores == num

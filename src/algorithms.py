def hitung_iteratif(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def hitung_rekursif(n):
    if n <= 0:
        return 0
    return n + hitung_rekursif(n - 1)

def hitung_iteratif(n):
    """
    Studi kasus (Iteratif): menghitung total akumulasi biaya dari 1 sampai n,
    dengan biaya tiap langkah ke-i sebesar (i * 2).
    Kompleksitas waktu: O(n) | Kompleksitas ruang: O(1)
    """
    total = 0
    for i in range(1, n + 1):
        total += i * 2
    return total


def hitung_rekursif(n):
    """
    Studi kasus (Rekursif): menghitung total akumulasi biaya dari 1 sampai n,
    dengan biaya tiap langkah ke-i sebesar (i * 2).
    Kompleksitas waktu: O(n) | Kompleksitas ruang: O(n)
    """
    if n <= 0:
        return 0
    return (n * 2) + hitung_rekursif(n - 1)

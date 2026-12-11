"""
algorithms.py
Tugas Besar AKA - Perbandingan FPB Euclidean: Iteratif vs Rekursif
PIC: Mario Delvino Edward Siba

Isi file ini:
1. hitung_iteratif  : FPB Euclidean versi perulangan (while)
2. hitung_rekursif  : FPB Euclidean versi rekursi
3. Generator variasi ukuran & skenario input (best, average, worst case)
4. Catatan analisis kompleksitas (Big O)
"""

import random
import sys

# Rekursi Euclid kedalamannya cuma O(log n), tapi kita naikkan limit
# sebagai pengaman untuk input yang sangat besar.
sys.setrecursionlimit(10000)


# ---------------------------------------------------------------------------
# 1. FPB ITERATIF
# ---------------------------------------------------------------------------
def hitung_iteratif(a, b):
    """FPB Euclidean iteratif.

    Kasus tepi:
      - FPB(a, 0) = |a|, FPB(0, b) = |b|, FPB(0, 0) = 0
      - a == b  -> hasilnya a
      - a < b   -> iterasi pertama otomatis menukar (a, b) jadi (b, a)
    """
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


# ---------------------------------------------------------------------------
# 2. FPB REKURSIF
# ---------------------------------------------------------------------------
def hitung_rekursif(a, b):
    """FPB Euclidean rekursif.

    Base case : b == 0 -> return abs(a)
    Recursive : FPB(a, b) = FPB(b, a % b)
    """
    if b == 0:
        return abs(a)
    return hitung_rekursif(b, a % b)


# ---------------------------------------------------------------------------
# 3. VARIASI UKURAN & SKENARIO INPUT
# ---------------------------------------------------------------------------
def fibonacci_pair(k):
    """Dua bilangan Fibonacci berurutan (F(k+1), F(k)).

    Pasangan ini adalah WORST CASE algoritma Euclid (teorema Lame):
    setiap langkah modulo cuma mengurangi ukuran sebesar mungkin paling kecil,
    jadi jumlah langkahnya maksimum, yaitu sekitar k langkah.
    """
    a, b = 1, 1
    for _ in range(k):
        a, b = a + b, a
    return a, b


def best_case(n):
    """BEST CASE: b habis membagi a, jadi selesai di 1 langkah modulo.
    Contoh: (n * 7, 7) -> 7 membagi habis, a % b = 0.
    """
    return n * 7, 7


def average_case(n, seed=None):
    """AVERAGE CASE: dua bilangan acak dengan ukuran sekitar n digit biner."""
    rng = random.Random(seed)
    batas_bawah = 2 ** (n - 1) if n > 1 else 1
    batas_atas = 2 ** n
    return rng.randint(batas_bawah, batas_atas), rng.randint(batas_bawah, batas_atas)


def worst_case(k):
    """WORST CASE: pasangan Fibonacci berurutan ke-k."""
    return fibonacci_pair(k)


def buat_daftar_input(ukuran=None):
    """Mengembalikan daftar kasus uji (minimal 10 variasi).

    Setiap elemen: (label, skenario, a, b)

    Parameter `ukuran` = list ukuran input (dalam satuan 'k' / jumlah bit / urutan Fibonacci).
    Kalau None, dipakai ukuran default.
    """
    if ukuran is None:
        ukuran = [10, 50, 100, 200, 400, 600, 800, 1000, 1500, 2000]

    daftar = []
    for n in ukuran:
        a, b = best_case(n)
        daftar.append((f"n={n}", "best", a, b))
        a, b = average_case(n, seed=n)  # seed = n supaya hasil reproducible
        daftar.append((f"n={n}", "average", a, b))
        a, b = worst_case(n)
        daftar.append((f"n={n}", "worst", a, b))
    return daftar


def buat_input_dengan_ukuran(n, skenario="worst"):
    """Ambil satu pasang input untuk ukuran n dan skenario tertentu.
    Berguna untuk fitur 'user menentukan input size' di main.py.
    """
    if skenario == "best":
        return best_case(n)
    if skenario == "average":
        return average_case(n, seed=n)
    return worst_case(n)


# ---------------------------------------------------------------------------
# 4. ANALISIS KOMPLEKSITAS (Big O)
# ---------------------------------------------------------------------------
ANALISIS_BIG_O = """
ANALISIS KOMPLEKSITAS WAKTU FPB EUCLIDEAN

Misal input (a, b) dengan a >= b.

Kunci analisis: tiap 2 langkah modulo, nilai b minimal separuhnya
  (a % b < a / 2). Jadi banyak langkah paling banyak 2 * log2(min(a, b)).
Worst case (teorema Lame): pasangan Fibonacci berurutan,
  jumlah langkah ~ log_phi(min(a, b)), phi = (1 + sqrt(5)) / 2.

1) ITERATIF
   - Tiap iterasi: 1 operasi modulo + 2 assignment = O(1).
   - Banyak iterasi: O(log(min(a, b))).
   - Best case    : Omega(1)           (a % b == 0 di langkah pertama)
   - Average case : Theta(log(min(a,b)))
   - Worst case   : O(log(min(a,b)))   (Fibonacci)
   - Kompleksitas ruang: O(1).

2) REKURSIF
   - Recurrence: T(a, b) = T(b, a % b) + O(1)
   - Kedalaman rekursi sama dengan banyak iterasi = O(log(min(a, b))).
   - Best case    : Omega(1)
   - Average case : Theta(log(min(a,b)))
   - Worst case   : O(log(min(a,b)))
   - Kompleksitas ruang: O(log(min(a,b))) karena call stack.

PERBANDINGAN
   Kelas kompleksitas waktu kedua versi sama: O(log(min(a, b))).
   Bedanya di konstanta: versi rekursif punya overhead pemanggilan fungsi
   (membuat stack frame di tiap call), jadi di praktik cenderung sedikit
   lebih lambat dan memakai memori stack O(log n), sedangkan iteratif O(1).
   Catatan: kalau ukuran input diukur dalam jumlah bit/digit (n), maka
   langkahnya O(n); kalau diukur dari nilai bilangannya, O(log nilai).
"""


def tampilkan_analisis():
    print(ANALISIS_BIG_O)


# ---------------------------------------------------------------------------
# Uji cepat: python src/algorithms.py
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    kasus_tepi = [
        (0, 0), (0, 5), (5, 0), (7, 7), (12, 18), (18, 12),
        (1, 1), (100, 75), (17, 13), (-12, 18), (1071, 462),
    ]
    print("Verifikasi kasus tepi & hasil harus identik:")
    for a, b in kasus_tepi:
        hi, hr = hitung_iteratif(a, b), hitung_rekursif(a, b)
        status = "OK" if hi == hr else "BEDA!"
        print(f"  FPB({a}, {b}) -> iteratif={hi}, rekursif={hr} [{status}]")

    print("\nVerifikasi daftar input (best/average/worst):")
    semua_sama = True
    daftar = buat_daftar_input()
    for label, skenario, a, b in daftar:
        if hitung_iteratif(a, b) != hitung_rekursif(a, b):
            semua_sama = False
            print(f"  BEDA pada {label} {skenario}")
    print(f"  {len(daftar)} variasi input diuji -> "
          f"{'semua hasil identik' if semua_sama else 'ADA YANG BEDA'}")

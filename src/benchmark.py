"""
benchmark.py
Tugas Besar AKA - Perbandingan FPB Euclidean: Iteratif vs Rekursif
PIC: Muhammad Farrel Herwinsyah

Isi file ini:
1. ukur_waktu        : timer running time satu algoritma
2. jalankan_benchmark: running time iteratif vs rekursif untuk banyak ukuran n
3. tampilkan_tabel   : tabel perbandingan di terminal (CLI)
4. buat_grafik       : visualisasi grafik running time (PNG)
"""
from pathlib import Path
import sys
import time

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from algorithms import hitung_iteratif, hitung_rekursif, buat_input_dengan_ukuran
import matplotlib.pyplot as plt

NAMA_SKENARIO = {"best": "Best Case", "average": "Average Case", "worst": "Worst Case"}


def ukur_waktu(fungsi, n, skenario="worst", ulang=200):
    """
    Mengukur rata-rata waktu eksekusi (detik) untuk ukuran masukan n.
    Pasangan (a, b) dibuat SEKALI di luar pengukuran,
    jadi yang diukur hanya algoritma FPB-nya saja.
    """
    a, b = buat_input_dengan_ukuran(n, skenario)
    mulai = time.perf_counter()
    for _ in range(ulang):
        fungsi(a, b)
    selesai = time.perf_counter()
    return (selesai - mulai) / ulang


def jalankan_benchmark(ukuran_list, skenario="worst", ulang=200):
    """Menjalankan pengujian running time iteratif vs rekursif untuk tiap ukuran n."""
    hasil = []
    for n in ukuran_list:
        w_iter = ukur_waktu(hitung_iteratif, n, skenario, ulang)
        try:
            w_rek = ukur_waktu(hitung_rekursif, n, skenario, ulang)
        except RecursionError:
            w_rek = None
        hasil.append({"n": n, "iteratif": w_iter, "rekursif": w_rek})
    return hasil


def tampilkan_tabel(hasil, skenario="worst"):
    """Mencetak tabel perbandingan running time ke terminal (satuan mikrodetik)."""
    print(f"\n=== TABEL PERBANDINGAN RUNNING TIME - {NAMA_SKENARIO[skenario].upper()} (mikrodetik) ===")
    print(f"{'Ukuran (n)':<12} | {'Iteratif (us)':<15} | {'Rekursif (us)':<15} | {'Rek/Iter':<8}")
    print("-" * 60)
    for row in hasil:
        it = row["iteratif"] * 1e6
        if row["rekursif"] is not None:
            rk = row["rekursif"] * 1e6
            rk_str = f"{rk:.3f}"
            rasio = f"{rk / it:.2f}x" if it > 0 else "-"
        else:
            rk_str, rasio = "RecursionError", "-"
        print(f"{row['n']:<12} | {it:<15.3f} | {rk_str:<15} | {rasio:<8}")
    print("-" * 60)


def buat_grafik(hasil, path_simpan, skenario="worst", tampilkan=True):
    """Menyimpan (dan menampilkan) grafik perbandingan running time."""
    Path(path_simpan).parent.mkdir(parents=True, exist_ok=True)

    ukuran = [row["n"] for row in hasil]
    w_iter = [row["iteratif"] * 1e6 for row in hasil]
    # Jika rekursif error, pakai NaN supaya titiknya TIDAK digambar (bukan 0)
    w_rek = [row["rekursif"] * 1e6 if row["rekursif"] is not None else float("nan")
             for row in hasil]

    plt.figure(figsize=(8, 5))
    plt.plot(ukuran, w_iter, marker="o", label="Iteratif")
    plt.plot(ukuran, w_rek, marker="s", label="Rekursif")
    plt.title(f"Running Time FPB Euclidean: Iteratif vs Rekursif ({NAMA_SKENARIO[skenario]})")
    plt.xlabel("Ukuran Masukan (n)")
    plt.ylabel("Running Time (mikrodetik)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(path_simpan, dpi=150)
    print(f"Grafik berhasil disimpan ke: {path_simpan}")
    if tampilkan:
        plt.show()
    plt.close()

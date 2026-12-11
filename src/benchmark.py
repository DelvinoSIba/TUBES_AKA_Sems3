from pathlib import Path
import sys
import time

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from algorithms import hitung_iteratif, hitung_rekursif
import matplotlib.pyplot as plt


def ukur_waktu(fungsi, n, ulang=5):
    """Mengukur rata-rata waktu eksekusi (detik) untuk ukuran masukan n."""
    total = 0.0
    for _ in range(ulang):
        mulai = time.perf_counter()
        fungsi(n)
        selesai = time.perf_counter()
        total += selesai - mulai
    return total / ulang


def jalankan_benchmark(ukuran_list, ulang=5):
    """Menjalankan pengujian running time iteratif vs rekursif untuk tiap ukuran n."""
    hasil = []
    for n in ukuran_list:
        w_iter = ukur_waktu(hitung_iteratif, n, ulang=ulang)
        try:
            w_rek = ukur_waktu(hitung_rekursif, n, ulang=ulang)
        except RecursionError:
            w_rek = None
        hasil.append({
            "n": n,
            "iteratif": w_iter,
            "rekursif": w_rek,
        })
    return hasil


def tampilkan_tabel(hasil):
    """Mencetak tabel perbandingan running time ke terminal."""
    print("\n=== TABEL PERBANDINGAN RUNNING TIME ===")
    print(f"{'Ukuran (n)':<12} | {'Iteratif (detik)':<18} | {'Rekursif (detik)':<18}")
    print("-" * 54)
    for row in hasil:
        n = row["n"]
        w_iter = f"{row['iteratif']:.8f}"
        w_rek = (
            f"{row['rekursif']:.8f}"
            if row["rekursif"] is not None
            else "RecursionError"
        )
        print(f"{n:<12} | {w_iter:<18} | {w_rek:<18}")
    print("-" * 54)


def buat_grafik(hasil, path_simpan):
    """Menyimpan grafik perbandingan running time ke folder results."""
    Path(path_simpan).parent.mkdir(parents=True, exist_ok=True)

    ukuran = [row["n"] for row in hasil]
    w_iter = [row["iteratif"] for row in hasil]
    w_rek = [row["rekursif"] if row["rekursif"] is not None else 0.0 for row in hasil]

    plt.figure(figsize=(8, 5))
    plt.plot(ukuran, w_iter, marker="o", label="Iteratif")
    plt.plot(ukuran, w_rek, marker="s", label="Rekursif")
    plt.title("Perbandingan Running Time: Iteratif vs Rekursif")
    plt.xlabel("Ukuran Masukan (n)")
    plt.ylabel("Running Time (detik)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(path_simpan, dpi=150)
    plt.close()
    print(f"Grafik berhasil disimpan ke: {path_simpan}")

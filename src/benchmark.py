from pathlib import Path
import time

import matplotlib.pyplot as plt


def ukur_waktu(fungsi, n, ulang=3):
    total_waktu = 0
    for _ in range(ulang):
        mulai = time.perf_counter()
        fungsi(n)
        selesai = time.perf_counter()
        total_waktu += selesai - mulai
    return total_waktu / ulang


def jalankan_benchmark(ukuran_list):
    data = []
    for n in ukuran_list:
        waktu_iter = ukur_waktu(
            __import__("src.algorithms", fromlist=["hitung_iteratif"]).hitung_iteratif,
            n,
        )
        try:
            waktu_rek = ukur_waktu(
                __import__("src.algorithms", fromlist=["hitung_rekursif"]).hitung_rekursif,
                n,
            )
        except RecursionError:
            waktu_rek = None
        data.append((n, waktu_iter, waktu_rek))
    return data


def tampilkan_tabel(data):
    print("\n--- TABEL PERBANDINGAN RUNNING TIME ---")
    print("Ukuran (n) | Iteratif (detik) | Rekursif (detik)")
    print("-" * 50)
    for n, w_iter, w_rek in data:
        rek_teks = f"{w_rek:.8f}" if w_rek is not None else "RecursionError"
        print(f"{n:<10} | {w_iter:<16.8f} | {rek_teks}")


def buat_grafik(data, path_simpan):
    Path(path_simpan).parent.mkdir(parents=True, exist_ok=True)
    ukuran = [row[0] for row in data]
    w_iter = [row[1] for row in data]
    w_rek = [row[2] if row[2] is not None else 0 for row in data]

    plt.plot(ukuran, w_iter, marker="o", label="Iteratif")
    plt.plot(ukuran, w_rek, marker="s", label="Rekursif")
    plt.title("Perbandingan Running Time")
    plt.xlabel("Ukuran Masukan (n)")
    plt.ylabel("Waktu (detik)")
    plt.legend()
    plt.grid(True)
    plt.savefig(path_simpan)
    plt.close()
    print(f"Grafik disimpan ke: {path_simpan}")

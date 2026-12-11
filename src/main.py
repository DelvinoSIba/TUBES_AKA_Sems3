from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from algorithms import hitung_iteratif, hitung_rekursif
from benchmark import buat_grafik, jalankan_benchmark, tampilkan_tabel


def ambil_ukuran_input():
    teks = input("Masukkan ukuran input pisah koma (contoh: 1, 10, 50, 100): ")
    angka = [int(x.strip()) for x in teks.split(",") if x.strip()]
    if not angka or any(n < 0 for n in angka):
        raise ValueError("Ukuran input harus berupa angka bulat >= 0.")
    return angka


def main():
    lokasi_grafik = Path(__file__).resolve().parent.parent / "results" / "grafik.png"

    while True:
        print("\n=== MENU TUBES AKA ===")
        print("1. Mode Iteratif")
        print("2. Mode Rekursif")
        print("3. Mode Perbandingan (Tabel + Grafik)")
        print("0. Keluar")

        pilih = input("Pilih menu: ").strip()
        if pilih == "0":
            print("Program selesai.")
            break

        if pilih not in {"1", "2", "3"}:
            print("Pilihan tidak valid, coba lagi.")
            continue

        try:
            ukuran_list = ambil_ukuran_input()
            if pilih == "1":
                for n in ukuran_list:
                    print(f"n={n} -> hasil iteratif: {hitung_iteratif(n)}")
            elif pilih == "2":
                for n in ukuran_list:
                    print(f"n={n} -> hasil rekursif: {hitung_rekursif(n)}")
            elif pilih == "3":
                data = jalankan_benchmark(ukuran_list)
                tampilkan_tabel(data)
                buat_grafik(data, lokasi_grafik)
        except RecursionError:
            print("Terjadi RecursionError karena ukuran n terlalu besar untuk fungsi rekursif.")
        except ValueError as err:
            print(f"Input error: {err}")


if __name__ == "__main__":
    main()

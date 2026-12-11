from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from algorithms import hitung_iteratif, hitung_rekursif
from benchmark import buat_grafik, jalankan_benchmark, tampilkan_tabel


def parse_ukuran_input(teks):
    """
    Mendukung dua cara input ukuran uji coba:
    1. Pisah koma: 1, 10, 20, 50, 100
    2. Rentang start:stop:step (inklusif): 10:100:10
    """
    teks = teks.strip()
    if not teks:
        raise ValueError("Input ukuran tidak boleh kosong.")

    if ":" in teks:
        bagian = [int(x.strip()) for x in teks.split(":")]
        if len(bagian) == 2:
            start, stop = bagian
            step = 1
        elif len(bagian) == 3:
            start, stop, step = bagian
        else:
            raise ValueError("Format rentang gunakan start:stop atau start:stop:step.")

        if step <= 0 or stop < start:
            raise ValueError("Rentang start, stop, dan step tidak valid.")
        ukuran = list(range(start, stop + 1, step))
    else:
        ukuran = [int(x.strip()) for x in teks.split(",") if x.strip()]

    if not ukuran or any(n < 0 for n in ukuran):
        raise ValueError("Ukuran masukan harus bilangan bulat >= 0.")

    return ukuran


def jalankan_aplikasi():
    lokasi_grafik = Path(__file__).resolve().parent.parent / "results" / "perbandingan_running_time.png"

    while True:
        print("\n==========================================")
        print("   APLIKASI ANALISIS KOMPLEKSITAS ALGORITMA")
        print("==========================================")
        print("1. Mode Iteratif")
        print("2. Mode Rekursif")
        print("3. Mode Perbandingan (Tabel + Grafik)")
        print("0. Keluar")

        pilihan = input("Pilih mode (0-3): ").strip()

        if pilihan == "0":
            print("Keluar dari program.")
            break

        if pilihan not in {"1", "2", "3"}:
            print("Pilihan tidak tersedia, silakan pilih 0 sampai 3.")
            continue

        try:
            raw_ukuran = input(
                "Masukkan ukuran uji coba (contoh: 1, 10, 50, 100 atau 10:100:10): "
            )
            ukuran_list = parse_ukuran_input(raw_ukuran)

            if pilihan == "1":
                print("\n--- HASIL MODE ITERATIF ---")
                for n in ukuran_list:
                    print(f"n = {n} -> output = {hitung_iteratif(n)}")

            elif pilihan == "2":
                print("\n--- HASIL MODE REKURSIF ---")
                for n in ukuran_list:
                    print(f"n = {n} -> output = {hitung_rekursif(n)}")

            elif pilihan == "3":
                hasil = jalankan_benchmark(ukuran_list, ulang=5)
                tampilkan_tabel(hasil)
                buat_grafik(hasil, lokasi_grafik)

        except RecursionError:
            print("Error: Kedalaman rekursi melebihi batas Python untuk ukuran n tersebut.")
        except ValueError as err:
            print(f"Input tidak valid: {err}")


if __name__ == "__main__":
    jalankan_aplikasi()

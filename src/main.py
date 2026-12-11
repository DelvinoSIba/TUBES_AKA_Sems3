"""
main.py
Tugas Besar AKA - Perbandingan FPB Euclidean: Iteratif vs Rekursif
PIC: Muhammad Farrel Herwinsyah

Entry point aplikasi terminal. Jalankan dari folder utama proyek:
    python src/main.py
"""
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from algorithms import (
    hitung_iteratif,
    hitung_rekursif,
    buat_input_dengan_ukuran,
    tampilkan_analisis,
)
from benchmark import (
    NAMA_SKENARIO,
    buat_grafik,
    jalankan_benchmark,
    tampilkan_tabel,
    ukur_waktu,
)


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


def pilih_skenario():
    """User memilih skenario input. Enter kosong = worst case."""
    print("\nSkenario input:")
    print("  1. Best case    (b membagi habis a, selesai 1 langkah)")
    print("  2. Average case (dua bilangan acak berukuran n bit)")
    print("  3. Worst case   (pasangan Fibonacci berurutan) [default]")
    p = input("Pilih skenario (1-3, Enter = 3): ").strip()
    return {"1": "best", "2": "average", "3": "worst", "": "worst"}.get(p, "worst")


def potong(angka, maks=20):
    """Memendekkan bilangan yang sangat panjang supaya tabel tetap rapi."""
    s = str(angka)
    return s if len(s) <= maks else f"{s[:7]}...({len(s)} digit)"


def jalankan_satu_mode(nama, fungsi, ukuran_list, skenario):
    """Mode 1/2: tampilkan input, hasil FPB, dan running time algoritma yang dipilih."""
    print(f"\n--- HASIL MODE {nama.upper()} - {NAMA_SKENARIO[skenario].upper()} ---")
    print(f"{'n':<7} | {'a':<22} | {'b':<22} | {'FPB':<10} | {'Waktu (us)':<12}")
    print("-" * 85)
    for n in ukuran_list:
        a, b = buat_input_dengan_ukuran(n, skenario)
        hasil = fungsi(a, b)
        waktu = ukur_waktu(fungsi, n, skenario) * 1e6
        print(f"{n:<7} | {potong(a):<22} | {potong(b):<22} | {potong(hasil, 10):<10} | {waktu:<12.3f}")
    print("-" * 85)


def jalankan_aplikasi():
    lokasi_grafik = Path(__file__).resolve().parent.parent / "results" / "grafik.png"

    while True:
        print("\n==========================================")
        print("   APLIKASI ANALISIS KOMPLEKSITAS ALGORITMA")
        print("        Studi Kasus: FPB Euclidean")
        print("==========================================")
        print("1. Mode Iteratif")
        print("2. Mode Rekursif")
        print("3. Mode Perbandingan (Tabel + Grafik)")
        print("4. Tampilkan Analisis Big O")
        print("0. Keluar")

        pilihan = input("Pilih mode (0-4): ").strip()

        if pilihan == "0":
            print("Keluar dari program.")
            break

        if pilihan == "4":
            tampilkan_analisis()
            continue

        if pilihan not in {"1", "2", "3"}:
            print("Pilihan tidak tersedia, silakan pilih 0 sampai 4.")
            continue

        try:
            skenario = pilih_skenario()
            raw_ukuran = input(
                "Masukkan ukuran uji coba (contoh: 1, 10, 50, 100 atau 10:100:10): "
            )
            ukuran_list = parse_ukuran_input(raw_ukuran)

            if pilihan == "1":
                jalankan_satu_mode("Iteratif", hitung_iteratif, ukuran_list, skenario)
            elif pilihan == "2":
                jalankan_satu_mode("Rekursif", hitung_rekursif, ukuran_list, skenario)
            elif pilihan == "3":
                hasil = jalankan_benchmark(ukuran_list, skenario)
                tampilkan_tabel(hasil, skenario)
                buat_grafik(hasil, lokasi_grafik, skenario)

        except RecursionError:
            print("Error: Kedalaman rekursi melebihi batas Python untuk ukuran n tersebut.")
        except ValueError as err:
            print(f"Input tidak valid: {err}")


if __name__ == "__main__":
    jalankan_aplikasi()

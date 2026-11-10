import modul_sensor

# Struktur data utama: list berisi tuple (suhu, kelembaban)
log_kebun = []


def baca_angka(pesan, minimum, maksimum):
    """Membaca angka float dengan validasi tipe dan rentang."""
    while True:
        try:
            nilai = float(input(pesan))
            if minimum <= nilai <= maksimum:
                return nilai
            print(f"  [!] Nilai harus antara {minimum} dan {maksimum}.")
        except ValueError:
            print("  [!] Input harus berupa angka, bukan huruf.")


def input_sensor():
    """Mengembalikan tuple (suhu, kelembaban) yang sudah tervalidasi."""
    suhu = baca_angka("Masukkan Suhu Udara (0-100 C)      : ", 0, 100)
    lembab = baca_angka("Masukkan Kelembaban Tanah (0-100 %) : ", 0, 100)
    return (suhu, lembab)


def rekam_data():
    data = input_sensor()
    log_kebun.append(data)
    print(f"Data tercatat: Suhu {data[0]} C, Kelembaban {data[1]} %")


def analisis_tren():
    if len(log_kebun) == 0:
        print("Belum ada data. Rekam data terlebih dahulu (menu 1).")
        return

    # Slicing: maksimal 3 data terakhir
    tiga_terakhir = log_kebun[-3:]

    print(f"\nLokasi: {modul_sensor.LOKASI[0]} "
          f"({modul_sensor.LOKASI[1]}, {modul_sensor.LOKASI[2]})")
    print(f"--- {len(tiga_terakhir)} Data Terakhir ---")
    nomor = 1
    for suhu, lembab in tiga_terakhir:
        print(f"{nomor}. Suhu: {suhu} C | Kelembaban: {lembab} %")
        nomor += 1

    rata_suhu, rata_lembab = modul_sensor.hitung_tren(tiga_terakhir)
    status = modul_sensor.evaluasi_irigasi(
        rata_suhu, rata_lembab, modul_sensor.AMBANG_KRITIS
    )

    print(f"Rata-rata Suhu       : {rata_suhu:.2f} C")
    print(f"Rata-rata Kelembaban : {rata_lembab:.2f} %")
    print(f"Status               : {status}")


def main():
    while True:
        print("\n=== MONITORING IoT KAMPUNG ANGGUR PLUMBUNGAN ===")
        print("[1] Rekam Data")
        print("[2] Analisis Tren (3 Terakhir)")
        print("[3] Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            rekam_data()
        elif pilihan == "2":
            analisis_tren()
        elif pilihan == "3":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid, masukkan 1, 2, atau 3.")


if __name__ == "__main__":
    main()
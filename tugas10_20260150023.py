# ===================== STRUKTUR DATA =====================
# Tuple: data statis kategori barang
KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

# List of Dictionaries: database barang
daftar_barang = [
    {"id_barang": "ELK-01", "nama": "Asus ROG", "harga": 15000000, "stok": 5, "kategori": "Laptop"},
    {"id_barang": "ELK-02", "nama": "Samsung S24", "harga": 12000000, "stok": 2, "kategori": "Smartphone"},
]

# Set: menyimpan semua id_barang yang unik
set_id_terdaftar = set(barang["id_barang"] for barang in daftar_barang)

STOK_MENIPIS = 3


# ===================== FUNGSI BANTU =====================
def input_angka(pesan):
    """Meminta input angka bulat >= 0, diulang sampai valid (try-except ValueError)."""
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < 0:
                print("  [!] Angka tidak boleh negatif. Coba lagi.")
                continue
            return nilai
        except ValueError:
            print("  [!] Input harus berupa angka. Silakan masukkan ulang.")


def pilih_kategori():
    """Meminta pengguna memilih kategori dari tuple KATEGORI_BARANG."""
    print("Pilih kategori:")
    for i, kat in enumerate(KATEGORI_BARANG, start=1):
        print(f"  {i}. {kat}")
    while True:
        try:
            pilihan = int(input("Nomor kategori: "))
            if 1 <= pilihan <= len(KATEGORI_BARANG):
                return KATEGORI_BARANG[pilihan - 1]
            print(f"  [!] Pilih angka 1 sampai {len(KATEGORI_BARANG)}.")
        except ValueError:
            print("  [!] Input harus berupa angka.")


def format_rupiah(angka):
    return "Rp {:,}".format(angka).replace(",", ".")


# ===================== FITUR 1: TAMBAH BARANG =====================
def tambah_barang():
    print("\n=== TAMBAH BARANG ===")
    id_barang = input("ID Barang   : ").strip().upper()

    if not id_barang:
        print("[ERROR] ID Barang tidak boleh kosong.")
        return

    # Validasi menggunakan Set
    if id_barang in set_id_terdaftar:
        print(f"[ERROR] ID Barang '{id_barang}' sudah terdaftar. Input ditolak.")
        return

    nama = input("Nama Barang : ").strip()
    if not nama:
        print("[ERROR] Nama barang tidak boleh kosong.")
        return

    harga = input_angka("Harga       : ")
    stok = input_angka("Stok        : ")
    kategori = pilih_kategori()

    daftar_barang.append({
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori,
    })
    set_id_terdaftar.add(id_barang)
    print(f"[SUKSES] Barang '{nama}' berhasil ditambahkan.")


# ===================== FITUR 2: LIHAT SEMUA BARANG =====================
def lihat_barang():
    print("\n=== DAFTAR BARANG ===")
    if not daftar_barang:
        print("Belum ada barang di inventaris.")
        return

    garis = "-" * 82
    print(garis)
    print(f"{'No':<4}{'ID':<10}{'Nama':<20}{'Harga':<18}{'Stok':<6}{'Kategori':<12}{'Keterangan'}")
    print(garis)
    for no, barang in enumerate(daftar_barang, start=1):
        keterangan = "Stok Menipis" if barang["stok"] < STOK_MENIPIS else ""
        print(
            f"{no:<4}{barang['id_barang']:<10}{barang['nama']:<20}"
            f"{format_rupiah(barang['harga']):<18}{barang['stok']:<6}"
            f"{barang['kategori']:<12}{keterangan}"
        )
    print(garis)
    print(f"Total jenis barang: {len(daftar_barang)}")


# ===================== FITUR 3: HAPUS BARANG =====================
def cari_barang(id_barang):
    """Mengembalikan dictionary barang jika ditemukan, None jika tidak."""
    for barang in daftar_barang:
        if barang["id_barang"] == id_barang:
            return barang
    return None


def hapus_barang():
    print("\n=== HAPUS BARANG ===")
    id_barang = input("Masukkan ID Barang yang ingin dihapus: ").strip().upper()

    barang = cari_barang(id_barang)
    if barang is None:
        print("Barang tidak ditemukan.")
        return

    daftar_barang.remove(barang)
    set_id_terdaftar.discard(id_barang)
    print(f"[SUKSES] Barang '{barang['nama']}' (ID: {id_barang}) berhasil dihapus.")


# ===================== MENU UTAMA =====================
def tampilkan_menu():
    print("\n" + "=" * 36)
    print("   INVENTARIS TOKO ELEKTRONIK")
    print("          MAJU JAYA")
    print("=" * 36)
    print("1. Tambah Barang")
    print("2. Lihat Semua Barang")
    print("3. Hapus Barang")
    print("4. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            print("\nTerima kasih telah menggunakan sistem inventaris Maju Jaya. Sampai jumpa!")
            break
        else:
            print("[!] Pilihan tidak valid. Masukkan angka 1-4.")


if __name__ == "__main__":
    main()
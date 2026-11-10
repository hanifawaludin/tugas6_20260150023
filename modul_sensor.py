"""Pustaka logika Sistem Monitoring Presisi IoT - Kampung Anggur Plumbungan."""

# Konstanta bertipe Tuple
LOKASI = ("Kampung Anggur Plumbungan", -7.828, 110.378)
AMBANG_KRITIS = (35.0, 40.0)  # (Suhu Max C, Kelembaban Min %)


def hitung_tren(data_slice):
    """Menerima list tuple (suhu, kelembaban) hasil slicing.
    Mengembalikan (rata_suhu, rata_lembab)."""
    if len(data_slice) == 0:
        return 0.0, 0.0

    total_suhu = 0.0
    total_lembab = 0.0
    for suhu, lembab in data_slice:
        total_suhu += suhu
        total_lembab += lembab

    jumlah = len(data_slice)
    return total_suhu / jumlah, total_lembab / jumlah


def evaluasi_irigasi(rata_suhu, rata_lembab, tuple_kritis):
    """Menentukan status pompa berdasarkan rata-rata dan ambang kritis."""
    suhu_max, lembab_min = tuple_kritis

    if rata_suhu > suhu_max or rata_lembab < lembab_min:
        return "KRITIS: Nyalakan Pompa Irigasi!"
    return "NORMAL: Pompa Mati."
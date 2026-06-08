"""
Sistem Pendukung Keputusan Pemilihan Supplier UMKM
Metode: Simple Additive Weighting (SAW)
Kriteria: Harga (Cost), Kualitas (Benefit), Ketepatan Waktu (Benefit)


"""

# ═══════════════════════════════════════════════════════════════
# DATA AWAL SUPPLIER
# Tambah supplier baru, format:
#   "Nama Supplier": {"harga": <int>, "kualitas": <0-100>, "waktu": <0-100>}
# ═══════════════════════════════════════════════════════════════
data = {
    "Supplier A": {"harga": 10_000, "kualitas": 85, "waktu": 90},
    "Supplier B": {"harga":  9_000, "kualitas": 80, "waktu": 85},
    "Supplier C": {"harga": 11_000, "kualitas": 90, "waktu": 95},
    "Supplier D": {"harga":  8_500, "kualitas": 75, "waktu": 80},
}

# ═══════════════════════════════════════════════════════════════
# KRITERIA DAN BOBOT  (total bobot harus = 1.00)
# ═══════════════════════════════════════════════════════════════
criteria = {
    "harga":    {"bobot": 0.40, "jenis": "cost"},    # semakin rendah semakin baik
    "kualitas": {"bobot": 0.35, "jenis": "benefit"}, # semakin tinggi semakin baik
    "waktu":    {"bobot": 0.25, "jenis": "benefit"}, # semakin tinggi semakin baik
}


# ───────────────────────────────────────────────────────────────
# FUNGSI UTAMA
# ───────────────────────────────────────────────────────────────

def tampilkan_header():
    print("=" * 65)
    print("    SPK PEMILIHAN SUPPLIER UMKM – METODE SAW")
    print("=" * 65)


def tambah_supplier(data: dict) -> dict:
    """Interaktif: meminta input data supplier baru dari pengguna."""
    print("\n" + "─" * 45)
    print("  TAMBAH SUPPLIER BARU")
    print("─" * 45)

    while True:
        nama = input("  Nama supplier baru : ").strip()
        if not nama:
            print("  ⚠  Nama tidak boleh kosong.")
            continue
        if nama in data:
            print(f"  ⚠  '{nama}' sudah ada. Gunakan nama lain.")
            continue
        break

    while True:
        try:
            harga = int(input("  Harga bahan baku (Rp/kg, contoh: 9500) : ").replace(".", "").replace(",", ""))
            if harga <= 0:
                raise ValueError
            break
        except ValueError:
            print("  ⚠  Masukkan angka bulat positif untuk harga.")

    while True:
        try:
            kualitas = float(input("  Skor kualitas (0–100) : "))
            if not (0 <= kualitas <= 100):
                raise ValueError
            break
        except ValueError:
            print("  ⚠  Masukkan angka 0–100 untuk kualitas.")

    while True:
        try:
            waktu = float(input("  Skor ketepatan waktu (0–100) : "))
            if not (0 <= waktu <= 100):
                raise ValueError
            break
        except ValueError:
            print("  ⚠  Masukkan angka 0–100 untuk ketepatan waktu.")

    data[nama] = {"harga": harga, "kualitas": kualitas, "waktu": waktu}
    print(f"\n  ✅ '{nama}' berhasil ditambahkan!\n")
    return data


def hapus_supplier(data: dict) -> dict:
    """Interaktif: menghapus supplier dari daftar."""
    if not data:
        print("  ⚠  Tidak ada supplier yang tersedia.")
        return data

    print("\n" + "─" * 45)
    print("  HAPUS SUPPLIER")
    print("─" * 45)
    for i, s in enumerate(data.keys(), 1):
        print(f"  {i}. {s}")
    pilihan = input("  Ketik nama supplier yang ingin dihapus : ").strip()
    if pilihan in data:
        del data[pilihan]
        print(f"  ✅ '{pilihan}' berhasil dihapus.\n")
    else:
        print(f"  ⚠  '{pilihan}' tidak ditemukan.\n")
    return data


def lihat_daftar(data: dict):
    """Tampilkan semua supplier yang terdaftar."""
    print("\n" + "─" * 65)
    print(f"  Daftar Supplier ({len(data)} supplier terdaftar)")
    print("─" * 65)
    print(f"  {'No':<4} {'Nama':<18} {'Harga (Rp)':>12} {'Kualitas':>10} {'Waktu':>8}")
    print("  " + "-" * 57)
    for i, (s, d) in enumerate(data.items(), 1):
        print(f"  {i:<4} {s:<18} {d['harga']:>12,.0f} {d['kualitas']:>10.1f} {d['waktu']:>8.1f}")
    print()


def hitung_saw(data: dict, criteria: dict):
    """Jalankan seluruh proses SAW dan cetak setiap langkah."""
    suppliers = list(data.keys())

    if len(suppliers) < 2:
        print("\n  ⚠  Minimal 2 supplier diperlukan untuk perbandingan.\n")
        return

    # ── LANGKAH 1 – Matriks Keputusan ───────────────────────────
    print("\n[LANGKAH 1] Matriks Keputusan")
    print(f"  {'Supplier':<18} {'Harga (Rp)':>12} {'Kualitas':>10} {'Waktu':>8}")
    print("  " + "-" * 52)
    for s in suppliers:
        d = data[s]
        print(f"  {s:<18} {d['harga']:>12,.0f} {d['kualitas']:>10.1f} {d['waktu']:>8.1f}")

    # ── LANGKAH 2 – Normalisasi ──────────────────────────────────
    print("\n[LANGKAH 2] Normalisasi Nilai")

    min_harga    = min(data[s]["harga"]    for s in suppliers)
    max_kualitas = max(data[s]["kualitas"] for s in suppliers)
    max_waktu    = max(data[s]["waktu"]    for s in suppliers)

    normalized = {}
    for s in suppliers:
        d = data[s]
        normalized[s] = {
            "harga":    min_harga    / d["harga"],       # cost  → min/xij
            "kualitas": d["kualitas"] / max_kualitas,    # benefit → xij/max
            "waktu":    d["waktu"]    / max_waktu,       # benefit → xij/max
        }

    print(f"  Formula: cost → r = min(xij)/xij  |  benefit → r = xij/max(xij)")
    print(f"  min(Harga)={min_harga:,.0f}  max(Kualitas)={max_kualitas:.1f}  max(Waktu)={max_waktu:.1f}")
    print(f"\n  {'Supplier':<18} {'r_Harga':>10} {'r_Kualitas':>12} {'r_Waktu':>10}")
    print("  " + "-" * 54)
    for s in suppliers:
        r = normalized[s]
        print(f"  {s:<18} {r['harga']:>10.4f} {r['kualitas']:>12.4f} {r['waktu']:>10.4f}")

    # ── LANGKAH 3 – Nilai Preferensi ────────────────────────────
    w_h = criteria["harga"]["bobot"]
    w_k = criteria["kualitas"]["bobot"]
    w_w = criteria["waktu"]["bobot"]

    print(f"\n[LANGKAH 3] Perhitungan Nilai Preferensi")
    print(f"  V = {w_h}×r_Harga + {w_k}×r_Kualitas + {w_w}×r_Waktu")
    print(f"\n  {'Supplier':<18} {'V_Harga':>10} {'V_Kualitas':>12} {'V_Waktu':>10} {'Total V':>10}")
    print("  " + "-" * 64)

    scores = {}
    for s in suppliers:
        r  = normalized[s]
        vh = w_h * r["harga"]
        vk = w_k * r["kualitas"]
        vw = w_w * r["waktu"]
        vi = vh + vk + vw
        scores[s] = vi
        print(f"  {s:<18} {vh:>10.4f} {vk:>12.4f} {vw:>10.4f} {vi:>10.4f}")

    # ── LANGKAH 4 – Perangkingan ─────────────────────────────────
    print(f"\n[LANGKAH 4] Hasil Perangkingan Supplier")
    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    print(f"\n  {'Peringkat':<11} {'Supplier':<20} {'Nilai V':>10}  Keterangan")
    print("  " + "-" * 58)
    for rank, (s, v) in enumerate(ranked, start=1):
        label = "  ← TERBAIK ✓" if rank == 1 else ""
        print(f"  {rank:<11} {s:<20} {v:>10.4f}{label}")

    best = ranked[0][0]
    print(f"\n  ✅ Rekomendasi Sistem : {best}")
    print(f"     Nilai preferensi SAW = {scores[best]:.4f}")
    print("=" * 65)


# ───────────────────────────────────────────────────────────────
# MENU UTAMA
# ───────────────────────────────────────────────────────────────

def menu():
    tampilkan_header()
    while True:
        print("\n  MENU UTAMA")
        print("  1. Lihat daftar supplier")
        print("  2. Tambah supplier baru")
        print("  3. Hapus supplier")
        print("  4. Jalankan analisis SAW")
        print("  5. Keluar")
        pilihan = input("\n  Pilih menu [1-5] : ").strip()

        if pilihan == "1":
            lihat_daftar(data)

        elif pilihan == "2":
            tambah_supplier(data)

        elif pilihan == "3":
            hapus_supplier(data)

        elif pilihan == "4":
            tampilkan_header()
            hitung_saw(data, criteria)

        elif pilihan == "5":
            print("\n  Program selesai. Terima kasih!\n")
            break

        else:
            print("  ⚠  Pilihan tidak valid. Masukkan angka 1–5.")


# ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    menu()

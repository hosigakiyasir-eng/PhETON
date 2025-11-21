#!/usr/bin/env python3
# main_superkomplit.py
import math
import sys

# ==========================
# Konstanta
# ==========================
g = 9.8                     # gravitasi m/s^2
NA = 6.022e23               # Avogadro
R = 0.082057                # konstanta gas ideal L·atm/(mol·K)
Kw = 1e-14                  # ion product air

# ==========================
# Util helpers
# ==========================
def ask(prompt, default=None):
    """Ambil input string, jika kosong kembalikan default (jika ada)."""
    try:
        s = input(prompt)
    except (EOFError, KeyboardInterrupt):
        print("\nInput terhenti. Keluar.")
        sys.exit(0)
    if s.strip() == "":
        return default
    return s

def ask_float(prompt, default=None):
    while True:
        s = ask(prompt, default=None if default is None else str(default))
        if s is None:
            return default
        try:
            return float(s)
        except ValueError:
            print("Input tidak valid — masukkan angka (contoh: 3.5).")

def pause():
    input("\nTekan ENTER untuk kembali...")

# ==========================
# FISIKA: Gerak Parabola
# ==========================
def posisi(v0, sudut, t, y_awal=0):
    rad = math.radians(sudut)
    x = v0 * math.cos(rad) * t
    y = y_awal + v0 * math.sin(rad) * t - 0.5 * g * t * t
    return x, y

def kecepatan(v0, sudut, t):
    rad = math.radians(sudut)
    vx = v0 * math.cos(rad)
    vy = v0 * math.sin(rad) - g * t
    return vx, vy

def tinggi_maksimum(v0, sudut):
    rad = math.radians(sudut)
    vy0 = v0 * math.sin(rad)
    t_peak = vy0 / g
    h_max = (vy0 ** 2) / (2 * g)
    return t_peak, h_max

def jarak_maksimum(v0, sudut, y_awal=0):
    rad = math.radians(sudut)
    vy0 = v0 * math.sin(rad)
    a = -0.5 * g
    b = vy0
    c = y_awal
    D = b*b - 4*a*c
    if D < 0:
        return None, None
    # hitung akar positif
    t1 = (-b + math.sqrt(D)) / (2*a)
    t2 = (-b - math.sqrt(D)) / (2*a)
    t_total = max(t1, t2)
    x_total = v0 * math.cos(rad) * t_total
    return t_total, x_total



# ==========================
# FISIKA: Bola Basket
# ==========================
def tembakan_basket(y_awal, jarak_x, y_ring, v0, sudut):
    rad = math.radians(sudut)
    vx = v0 * math.cos(rad)
    if vx == 0:
        return None, None
    t = jarak_x / vx
    x, y = posisi(v0, sudut, t, y_awal=y_awal)
    return y, t

def sudut_minimal_bruteforce(v0, jarak_x, y_awal, y_ring):
    best = None
    best_s = None
    for s in [i * 0.1 for i in range(1, 900)]:  # 0.1° steps 0.1..89.9
        rad = math.radians(s)
        vx = v0 * math.cos(rad)
        if vx == 0:
            continue
        t = jarak_x / vx
        _, y = posisi(v0, s, t, y_awal)
        diff = abs(y - y_ring)
        if best is None or diff < best:
            best = diff
            best_s = s
    return best_s, best

def kecepatan_minimal_bruteforce(sudut, jarak_x, y_awal, y_ring):
    best = None
    best_v = None
    for v in [i * 0.1 for i in range(1, 2000)]:  # 0.1 .. 199.9 m/s
        rad = math.radians(sudut)
        vx = v * math.cos(rad)
        if vx == 0:
            continue
        t = jarak_x / vx
        _, y = posisi(v, sudut, t, y_awal)
        diff = abs(y - y_ring)
        if best is None or diff < best:
            best = diff
            best_v = v
    return best_v, best

# ==========================
# KIMIA: Stoikiometri
# ==========================
def stoikiometri_konversi():
    while True:
        print("\n=== KONVERSI DASAR STOIKIOMETRI ===")
        print("1. Gram → Mol")
        print("2. Mol → Gram")
        print("3. Mol → Partikel")
        print("4. Partikel → Mol")
        print("5. Konsentrasi (M = n / V)")
        print("6. Gas ideal (PV = nRT)")
        print("0. Kembali")
        p = ask("Pilih(1/2/3>>): ", "0")
        if p == "0":
            return
        if p == "1":
            gram = ask_float("Gram: ")
            mr = ask_float("Mr: ")
            print("Mol =", gram / mr)
        elif p == "2":
            mol = ask_float("Mol: ")
            mr = ask_float("Mr: ")
            print("Gram =", mol * mr)
        elif p == "3":
            mol = ask_float("Mol: ")
            print("Partikel =", mol * NA)
        elif p == "4":
            partikel = ask_float("Partikel: ")
            print("Mol =", partikel / NA)
        elif p == "5":
            print("a. Hitung M dari mol & V")
            print("b. Hitung mol dari M & V")
            print("c. Hitung V dari mol & M")
            s = ask("Pilih (a/b/c): ", "a")
            if s == "a":
                mol = ask_float("Mol: ")
                V = ask_float("Volume (L): ")
                print("M =", mol / V)
            elif s == "b":
                M = ask_float("M: ")
                V = ask_float("Volume (L): ")
                print("Mol =", M * V)
            elif s == "c":
                mol = ask_float("Mol: ")
                M = ask_float("M: ")
                print("Volume (L) =", mol / M)
        elif p == "6":
            print("Variabel yang ingin dicari?")
            print("a. n (mol)")
            print("b. P (atm)")
            print("c. V (L)")
            print("d. T (K)")
            s = ask("Pilih (a/b/c/d): ", "a")
            if s == "a":
                P = ask_float("P (atm): ")
                V = ask_float("V (L): ")
                T = ask_float("T (K): ")
                print("n =", (P * V) / (R * T))
            elif s == "b":
                n = ask_float("n (mol): ")
                V = ask_float("V (L): ")
                T = ask_float("T (K): ")
                print("P =", (n * R * T) / V)
            elif s == "c":
                n = ask_float("n (mol): ")
                P = ask_float("P (atm): ")
                T = ask_float("T (K): ")
                print("V =", (n * R * T) / P)
            elif s == "d":
                n = ask_float("n (mol): ")
                P = ask_float("P (atm): ")
                V = ask_float("V (L): ")
                print("T =", (P * V) / (n * R))
        else:
            print("Pilihan tidak valid!")

        pause()

def stoikiometri_pengenceran():
    print("\n=== PENGENCERAN (M1V1 = M2V2) ===")
    print("Variabel mana yang ingin dicari?")
    print("1. M1")
    print("2. V1")
    print("3. M2")
    print("4. V2")
    p = ask("Pilih(1/2/3>>): ", "0")
    if p == "1":
        M2 = ask_float("M2: ")
        V2 = ask_float("V2 (L): ")
        V1 = ask_float("V1 (L): ")
        print("M1 =", M2 * V2 / V1)
    elif p == "2":
        M2 = ask_float("M2: ")
        V2 = ask_float("V2 (L): ")
        M1 = ask_float("M1: ")
        print("V1 =", M1 * V1 / M2)  
    elif p == "3":
        M1 = ask_float("M1: ")
        V1 = ask_float("V1 (L): ")
        V2 = ask_float("V2 (L): ")
        print("M2 =", M1 * V1 / V2)
    elif p == "4":
        M1 = ask_float("M1: ")
        V1 = ask_float("V1 (L): ")
        M2 = ask_float("M2: ")
        print("V2 =", M1 * V1 / M2)
    else:
        print("Pilihan salah!")

    pause()

def stoikiometri_percent_yield():
    print("\n=== PERSEN HASIL (% yield) ===")
    actual = ask_float("Massa hasil aktual: ")
    theoretical = ask_float("Hasil teoritis: ")
    print("Percent yield = {:.4f} %".format(actual / theoretical * 100))
    pause()

def limiting_reagent():
    print("\n=== REAKTAN PEMBATAS (format sederhana) ===")
    print("Untuk reaksi : a A + b B -> c C")
    a = ask_float("Koef a: ")
    b = ask_float("Koef b: ")
    molA = ask_float("Mol A tersedia: ")
    molB = ask_float("Mol B tersedia: ")

    rasioA = molA / a
    rasioB = molB / b

    if rasioA < rasioB:
        pembatas = "A"
        max_produk = rasioA
    else:
        pembatas = "B"
        max_produk = rasioB

    print(f"Reaktan pembatas = {pembatas}")
    print("Mol produk maksimum (berdasarkan koefisien 1 produk) =", max_produk)
    pause()

def stoikiometri_menu():
    while True:
        print("\n=== MENU STOIKIOMETRI  ===")
        print("1. Konversi dasar")
        print("2. Pengenceran (M1V1=M2V2)")
        print("3. Percent yield")
        print("4. Reaktan pembatas")
        print("0. Kembali")
        p = ask("Pilih(1/2/3>>): ", "0")
        if p == "1":
            stoikiometri_konversi()
        elif p == "2":
            stoikiometri_pengenceran()
        elif p == "3":
            stoikiometri_percent_yield()
        elif p == "4":
            limiting_reagent()
        elif p == "0":
            return
        else:
            print("Pilihan salah!")

# ==========================
# KIMIA: Asam-Basa lengkap
# ==========================
def pH_asam_basa_kuat():
    print("\n=== ASAM / BASA KUAT ===")
    tipe = ask("Asam (A) atau Basa (B)? (A/B): ", "A").upper()
    M = ask_float("Konsentrasi (M): ")
    if tipe == "A":
        if M <= 0:
            print("Konsentrasi harus > 0")
        else:
            pH = -math.log10(M)
            pH = max(0, pH)
            print("pH =", round(pH, 4))
    else:
        if M <= 0:
            print("Konsentrasi harus > 0")
        else:
            pOH = -math.log10(M)
            pOH = min(14, pOH)
            pOH = max(0, pOH)
            print("pH =", round(14 - pOH, 4))
    pause()

def pH_asam_lemah():
    print("\n=== ASAM LEMAH ===")
    M = ask_float("Konsentrasi asam (M): ")
    Ka = ask_float("Ka: ")
    # pendekatan x = sqrt(Ka * C) valid jika Ka << C
    H = math.sqrt(Ka * M)
    pH = -math.log10(H)
    print("pH ≈", round(pH, 4))
    pause()

def pH_basa_lemah():
    print("\n=== BASA LEMAH ===")
    M = ask_float("Konsentrasi basa (M): ")
    Kb = ask_float("Kb: ")
    OH = math.sqrt(Kb * M)
    pOH = -math.log10(OH)
    pH = 14 - pOH
    print("pH ≈", round(pH, 4))
    pause()

def buffer_henderson():
    print("\n=== BUFFER ===")
    pKa = ask_float("pKa asam lemah: ")
    A = ask_float("Mol / konsentrasi basa konjugasi [A-] (atau jumlah mol): ")
    HA = ask_float("Mol / konsentrasi asam lemah [HA] (atau jumlah mol): ")
    if HA <= 0:
        print("HA harus > 0")
    else:
        pH = pKa + math.log10(A / HA)
        print("pH buffer =", round(pH, 4))
    # simulasikan penambahan (opsional)
    tanya = ask("Ingin mensimulasikan penambahan asam/basa? (y/n): ", "n").lower()
    if tanya == "y":
        jenis_tambah = ask("Tambah asam atau basa? (asam/basa): ", "asam").lower()
        mol_tambah = ask_float("Mol yang ditambahkan: ")
        if jenis_tambah == "asam":
            HA += mol_tambah
        else:
            A += mol_tambah
        print("Setelah penambahan -> pH =", round(pKa + math.log10(A / HA), 4))
    pause()

def hidrolisis_garam():
    print("\n=== HIDROLISIS GARAM ===")
    print("1. Garam dari asam lemah + basa kuat (sifat basa)")
    print("2. Garam dari asam kuat + basa lemah (sifat asam)")
    p = ask("Pilih (1/2): ", "1")
    M = ask_float("Konsentrasi garam (M): ")
    if p == "1":
        Ka = ask_float("Ka asam lemah (masukkan Ka): ")
        Kb = Kw / Ka
        OH = math.sqrt(Kb * M)
        pOH = -math.log10(OH)
        pH = 14 - pOH
        print("pH ≈", round(pH, 4))
    else:
        Kb = ask_float("Kb basa lemah (masukkan Kb): ")
        Ka = Kw / Kb
        H = math.sqrt(Ka * M)
        pH = -math.log10(H)
        print("pH ≈", round(pH, 4))
    pause()

# TITRASI
def titrasi_ak_bk():
    print("\n--- TITRASI ASAM KUAT + BASA KUAT ---")
    Ma = ask_float("Konsentrasi asam (M): ")
    Va_ml = ask_float("Volume asam (mL): ")
    Mb = ask_float("Konsentrasi basa (M): ")
    Vb_ml = ask_float("Volume basa ditambahkan (mL): ")
    n_asam = Ma * Va_ml / 1000
    n_basa = Mb * Vb_ml / 1000
    V_total = (Va_ml + Vb_ml) / 1000
    if n_basa < n_asam:
        H = (n_asam - n_basa) / V_total
        pH = -math.log10(H)
        print("pH (sebelum titik ekivalen) ≈", round(pH, 4))
    elif n_basa > n_asam:
        OH = (n_basa - n_asam) / V_total
        pOH = -math.log10(OH)
        print("pH (setelah titik ekivalen) ≈", round(14 - pOH, 4))
    else:
        print("pH ≈ 7 (titik ekivalen untuk asam kuat + basa kuat)")
    pause()

def titrasi_al_bk():
    print("\n--- TITRASI ASAM LEMAH + BASA KUAT ---")
    Ma = ask_float("Konsentrasi asam (M): ")
    Va_ml = ask_float("Volume asam (mL): ")
    Mb = ask_float("Konsentrasi basa (M): ")
    Vb_ml = ask_float("Volume basa ditambahkan (mL): ")
    Ka = ask_float("Ka asam lemah: ")
    n_asam = Ma * Va_ml / 1000
    n_basa = Mb * Vb_ml / 1000
    V_total = (Va_ml + Vb_ml) / 1000
    if n_basa < n_asam:
        HA = n_asam - n_basa
        A = n_basa
        if A == 0:
            print("Belum ada basa konjugasi -> gunakan rumus asam lemah")
            H = math.sqrt(Ka * (n_asam / V_total))
            print("pH ≈", round(-math.log10(H), 4))
        else:
            pKa = -math.log10(Ka)
            pH = pKa + math.log10(A / HA)
            print("pH (buffer region) ≈", round(pH, 4))
    elif abs(n_basa - n_asam) < 1e-12:
        # titik ekivalen -> larutan garam basa lemah -> hitung Kb
        Kb = Kw / Ka
        C = n_asam / V_total
        OH = math.sqrt(Kb * C)
        pH = 14 - (-math.log10(OH))
        print("pH (titik ekivalen) ≈", round(14 - (-math.log10(OH)), 4))
    else:
        OH = (n_basa - n_asam) / V_total
        pH = 14 - (-math.log10(OH))
        print("pH (setelah ekivalen) ≈", round(14 - (-math.log10(OH)), 4))
    pause()

def titrasi_bl_ak():
    print("\n--- TITRASI BASA LEMAH + ASAM KUAT ---")
    Mb = ask_float("Konsentrasi basa (M): ")
    Vb_ml = ask_float("Volume basa (mL): ")
    Ma = ask_float("Konsentrasi asam (M): ")
    Va_ml = ask_float("Volume asam (mL): ")
    Kb = ask_float("Kb basa lemah: ")
    n_basa = Mb * Vb_ml / 1000
    n_asam = Ma * Va_ml / 1000
    V_total = (Va_ml + Vb_ml) / 1000
    if n_asam < n_basa:
        B = n_basa - n_asam
        BH = n_asam
        if BH == 0:
            H = math.sqrt((Kw / Kb) * (n_basa / V_total))
            print("pH ≈", round(-math.log10(H), 4))
        else:
            pKb = -math.log10(Kb)
            pOH = pKb + math.log10(B / BH)
            pH = 14 - pOH
            print("pH (buffer region) ≈", round(pH, 4))
    elif abs(n_asam - n_basa) < 1e-12:
        Ka = Kw / Kb
        C = n_basa / V_total
        H = math.sqrt(Ka * C)
        print("pH (titik ekivalen) ≈", round(-math.log10(H), 4))
    else:
        H = (n_asam - n_basa) / V_total
        print("pH (setelah ekivalen) ≈", round(-math.log10(H), 4))
    pause()

def titrasi_menu():
    while True:
        print("\n=== MENU TITRASI ===")
        print("1. Asam kuat + Basa kuat")
        print("2. Asam lemah + Basa kuat")
        print("3. Basa lemah + Asam kuat")
        print("0. Kembali")
        p = ask("Pilih(1/2/3): ", "0")
        if p == "1":
            titrasi_ak_bk()
        elif p == "2":
            titrasi_al_bk()
        elif p == "3":
            titrasi_bl_ak()
        elif p == "0":
            return
        else:
            print("Pilihan salah!")

def asam_basa_menu():
    while True:
        print("\n=== MENU ASAM-BASA ===")
        print("1. Asam/Basa kuat (pH langsung)")
        print("2. Asam lemah (pendekatan)")
        print("3. Basa lemah (pendekatan)")
        print("4. Buffer (Henderson-Hasselbalch)")
        print("5. Hidrolisis garam")
        print("6. Titrasi (lengkap)")
        print("0. Kembali")
        p = ask("Pilih(1/2/3>>): ", "0")
        if p == "1":
            pH_asam_basa_kuat()
        elif p == "2":
            pH_asam_lemah()
        elif p == "3":
            pH_basa_lemah()
        elif p == "4":
            buffer_henderson()
        elif p == "5":
            hidrolisis_garam()
        elif p == "6":
            titrasi_menu()
        elif p == "0":
            return
        else:
            print("Pilihan salah!")

# ==========================
#        Menu Fisika
# ==========================
def gerak_parabola_menu():
    print("\n=== GERAK PARABOLA ===")
    v0 = ask_float("Masukkan kecepatan awal v0 (m/s): ")
    sudut = ask_float("Masukkan sudut (derajat): ")
    y_awal = ask_float("Tinggi awal y0 (m) [default 0]: ", 0.0) or 0.0

    t_peak, h_max = tinggi_maksimum(v0, sudut)
    t_total, range_x = jarak_maksimum(v0, sudut, y_awal=y_awal)
    print("\n-- Hasil utama --")
    print(f"Waktu ke puncak: {t_peak:.4f} s")
    print(f"Tinggi maksimum (relatif y0): {h_max + y_awal:.4f} m")
    if t_total is None:
        print("Tidak ada waktu jatuh (tidak menyentuh y=0 berdasarkan input).")
    else:
        print(f"Waktu total sampai menyentuh y=0 (jika y0=0): {t_total:.4f} s")
        print(f"Jarak maksimum (range) : {range_x:.4f} m")

    t = ask_float("\nIngin melihat kondisi pada detik ke berapa? (t) : ")
    x, y = posisi(v0, sudut, t, y_awal=y_awal)
    vx, vy = kecepatan(v0, sudut, t)

    if t_total is not None and t > t_total:
        y = 0
        vy = 0

    print(f"Pada t={t:.3f} s -> x={x:.4f} m, y={y:.4f} m")
    print(f"Kecepatan -> vx={vx:.4f} m/s, vy={vy:.4f} m/s")
    pause()

def simulasi_basket_menu():
    print("\n=== SIMULASI TEMBAKAN BASKET ===")
    print("1. Cek tembakan (masuk/tidak) untuk v0 & sudut yang diberikan")
    print("2. Cari sudut terbaik (bruteforce)")
    print("3. Cari kecepatan minimum (bruteforce)")
    print("0. Kembali")
    p = ask("Pilih(1/2/3): ", "0")
    if p == "0":
        return
    h_player = ask_float("Tinggi Pelepasan Bola (m) — contoh tinggi tangan: ")
    h_ring = ask_float("Tinggi Ring (m) [default 3.05]: ", 3.05) or 3.05
    jarak = ask_float("Jarak horizontal ke ring (m): ")

    if p == "1":
        v0 = ask_float("Kecepatan awal (m/s): ")
        sudut = ask_float("Sudut (°): ")
        y_at_ring, t = tembakan_basket(h_player, jarak, h_ring, v0, sudut)
        if y_at_ring is None:
            print("Tidak dapat menghitung (kecepatan horizontal 0).")
        else:
            print(f"Tinggi bola saat mencapai x=jarak : {y_at_ring:.4f} m (waktu {t:.4f} s)")
            if abs(y_at_ring - h_ring) <= 0.20:
                print(">> 🎯 MASUK (selisih <= 20 cm)")
            else:
                print(">> ❌ TIDAK MASUK (selisih > 20 cm)")
    elif p == "2":
        v0 = ask_float("Kecepatan awal (m/s): ")
        s, err = sudut_minimal_bruteforce(v0, jarak, h_player, h_ring)
        if s is None:
            print("Tidak ditemukan sudut yang cocok.")
        else:
            print(f"Sudut terbaik ≈ {s:.2f}° (selisih ≈ {err:.4f} m)")
    elif p == "3":
        sudut = ask_float("Sudut lempar yang ingin digunakan (°): ")
        v_min, err = kecepatan_minimal_bruteforce(sudut, jarak, h_player, h_ring)
        if v_min is None:
            print("Tidak ditemukan kecepatan yang cocok.")
        else:
            print(f"Kecepatan minimum ≈ {v_min:.2f} m/s (selisih ≈ {err:.4f} m)")
    else:
        print("Pilihan salah.")
    pause()

def menu_fisika():
    while True:
        print("\n=== MENU FISIKA ===")
        print("1. Gerak parabola (lengkap)")
        print("2. Simulasi tembakan basket")
        print("0. Kembali")
        p = ask("Pilih(1/2): ", "0")
        if p == "1":
            gerak_parabola_menu()
        elif p == "2":
            simulasi_basket_menu()
        elif p == "0":
            return
        else:
            print("Pilihan salah!")

# ==========================
#        Menu Kimia
# ==========================
def menu_kimia():
    while True:
        print("\n=== MENU KIMIA ===")
        print("1. Stoikiometri (konversi, limiting reagent, pengenceran, dll.)")
        print("2. Asam-Basa (pH, buffer, hidrolisis, titrasi)")
        print("0. Kembali")
        p = ask("Pilih(1/2): ", "0")
        if p == "1":
            stoikiometri_menu()
        elif p == "2":
            asam_basa_menu()
        elif p == "0":
            return
        else:
            print("Pilihan salah!")

# ==========================
#         MAIN MENU 
# ==========================
def main():
    print("=== PhETON APLIKASI SIMULATOR FISIKA & KIMIA ===")
    while True:
        print("\n--- MENU UTAMA ---")
        print("1. Fisika")
        print("2. Kimia")
        print("0. Keluar")
        p = ask("Pilih(1/2): ", "0")
        if p == "1":
            menu_fisika()
        elif p == "2":
            menu_kimia()
        elif p == "0":
            print("Terima kasih — keluar program.")
            break
        else:
            print("Pilihan salah!")

if __name__ == "__main__":
    main()

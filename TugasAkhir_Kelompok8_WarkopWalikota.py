# ==================================================
# (Kelompok 8)
# Anggota 1 : [Nurul Khairah Lationo  ] - [266250067]  (menu dan stok)
# Anggota 2 : [Putmadani Butas        ] - [266250075]  (diskon dan biaya)
# Anggota 3 : [Butsainah Ulya Taqiyyah] - [266250089]  (voucher)
# Anggota 4 : [Nurul Salsabila Geni   ] - [266250068]  (struk dan laporan)
# ==================================================

# Data menu (list paralel: urutan yang sama = menu yang sama)
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12]
# Indeks: 0 = Kopi Susu, 1 = Es Teh, 2 = Pisang Epe, 3 = Jalangkote
# Indeks 0 dan 1 adalah minuman, indeks 2 dan 3 adalah makanan
file_laporan = "laporan_kelompok8.txt"


# ---------- ANGGOTA 1: MENU DAN STOK ----------
def nurul_pesan():
    pesanan = [0, 0, 0, 0]  # jumlah porsi tiap menu
    while True:
        print("\n=== DAFTAR MENU ===")
        for i in range(4):
            print(i + 1, nama_menu[i], "- Rp", harga_menu[i], "| stok:", stok_menu[i])
        print("0 Selesai")

        pilih = input("Pilih menu (0-4): ")
        if pilih == "0":
            return pesanan
        if pilih not in ["1", "2", "3", "4"]:
            print("Menu tidak ada!")
            continue
        i = int(pilih) - 1

        jumlah = input("Jumlah porsi: ")
        if not jumlah.isdecimal() or int(jumlah) == 0:
            print("Jumlah harus angka, minimal 1!")
        elif int(jumlah) > stok_menu[i]:
            print("Stok tidak cukup!")
        elif input("Tambahkan ke pesanan? (y/n): ").lower() == "y":
            pesanan[i] += int(jumlah)
            stok_menu[i] -= int(jumlah)

# ---------- ANGGOTA 2: DISKON DAN BIAYA ----------
def putma_hitung(pesanan):
    subtotal = 0
    for i in range(4):
        subtotal += harga_menu[i] * pesanan[i]

    # Potongan Rp 10.000 jika subtotal kelipatan Rp 10.000
    diskon = 0
    if subtotal % 10000 == 0:
        diskon = 10000

# Biaya kemasan Rp 1.000 per gelas minuman
biaya =  (pesan[0] + pesanan [1] * 1000
return subtotal,diskon, biaya


# ---------- ANGGOTA 3: CEK VOUCHER ----------
def gina_cek_voucher(kode):
    # 8 karakter, 4 karakter akhir angka dan jumlahnya genap
    if len(kode) != 8 or not kode[-4:].isdecimal():
        return False
    jumlah = 0
    for angka in kode[-4:]:
        jumlah += int(angka)
    return jumlah % 2 == 0
    # ---------- ANGGOTA 4: STRUK DAN LAPORAN ----------
def anggota4_struk(nama, pesanan, subtotal, diskon, voucher, biaya, total):
    print("\n========== STRUK ==========")
    print("SISTEM KASIR DIRLI BEBAN")
    print("Pelanggan:", nama)
    for i in range(4):
        if pesanan[i] > 0:
            print(nama_menu[i], "x", pesanan[i], "= Rp", harga_menu[i] * pesanan[i])
    print("Subtotal : Rp", subtotal)
    print("Diskon   : Rp", diskon)
    print("Voucher  : Rp", voucher)
    print("Kemasan  : Rp", biaya)
    print("TOTAL    : Rp", total)

    file = open(file_laporan, "a")  # 'a' = tambah data
    file.write(nama + "," + str(total) + "\n")
    file.close()
    def acha_rekap():
    open(file_laporan, "a").close()  # buat file jika belum ada
    file = open(file_laporan, "r")   # 'r' = baca data
    pendapatan = 0
    print("\n===== LAPORAN HARIAN =====")
    for baris in file:
        print(baris.strip())
        pendapatan += int(baris.split(",")[-1])
    file.close()
    print("TOTAL PENDAPATAN: Rp", pendapatan)
    # ---------- PROGRAM UTAMA ----------
print("===== SISTEM KASIR DIRLI BEBAN =====")
while True:
    print("\n1. Pelanggan baru\n2. Tutup kasir")
    pilihan = input("Pilih (1/2): ")
    if pilihan == "2":
        acha_rekap()
        break
    if pilihan != "1":
        print("Pilihan tidak valid!")
        continue

    nama = input("Nama pelanggan: ").strip() or "Umum"
    pesanan = nurul_pesan()
    if sum(pesanan) == 0:
        print("Tidak ada pesanan.")
        continue
        subtotal, diskon, biaya = putma_hitung(pesanan)
    voucher = 0
    kode = input("Kode voucher (kosongkan jika tidak ada): ")
    if gina_cek_voucher(kode):
        voucher = 5000
        print("Voucher valid!")
    elif kode != "":
        print("Voucher tidak valid!")
    total = subtotal - diskon - voucher + biaya
    if total < 0:  # total bayar tidak boleh minus
        total = 0

    anggota4_struk(nama, pesanan, subtotal, diskon, voucher, biaya, total)


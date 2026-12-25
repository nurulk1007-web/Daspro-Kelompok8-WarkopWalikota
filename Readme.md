# (Kelompok 8)

## Cara Menjalankan Program

### Persiapan

1. Pastikan Python 3 sudah terpasang. Cek dengan `python --version` di Command Prompt atau Terminal.
2. Simpan file `TugasAkhir_Kelompok8_WarkopWalikota.py` di satu folder. Tidak perlu memasang library tambahan.
3. Buka Command Prompt atau Terminal di folder tersebut, lalu ketik:

```
python TugasAkhir_Kelompok8_WarkopWalikota.py
```

Di Mac atau Linux, gunakan `python3`. Bisa juga dibuka lewat IDLE lalu tekan F5.

### Langkah Penggunaan

1. Pilih `1` untuk melayani pelanggan baru, lalu isi nama pelanggan (jika kosong, menjadi "Umum").
2. Pilih nomor menu (1–4), isi jumlah porsi, lalu ketik `y` untuk menambahkan ke pesanan.
3. Ulangi untuk menu lain, atau ketik `0` jika sudah selesai.
4. Masukkan kode voucher, atau tekan Enter jika tidak ada. Kode valid terdiri dari 8 karakter, dengan 4 karakter terakhir berupa angka yang jumlahnya genap.
5. Struk akan tampil dan transaksi disimpan ke `laporan_kelompok8.txt`.
6. Pilih `2` untuk menutup kasir dan melihat laporan pendapatan.

**Contoh:** pesan 2 Kopi Susu Gula Aren dengan voucher `ABCD1234` (1+2+3+4 = 10, genap).

Subtotal Rp30.000 − diskon Rp10.000 − voucher Rp5.000 + kemasan Rp2.000 = **total Rp17.000**

## Anggota dan Pembagian Tugas

| No | Nama | NIM | Tugas | Fungsi |
|----|------|-----|-------|--------|
| 1 | Nurul Khairah Lationo | 266250067 | Menu dan stok | `nurul_pesan()` |
| 2 | Putmadani Butas | 266250075 | Diskon dan biaya | `putma_hitung()` |
| 3 | Butsainah Ulya Taqiyyah | 266250089 | Voucher | `gina_cek_voucher()` |
| 4 | Nurul Salsabila Geni | 266250068 | Struk dan laporan | `anggota4_struk()`, `acha_rekap()` |

## Catatan

Stok kembali ke jumlah awal setiap program dijalankan ulang, sedangkan isi file laporan tetap tersimpan. Jadi "Laporan Harian" bisa ikut menghitung transaksi hari sebelumnya.

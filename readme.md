# Bruteforce Bitcoin Address Checker

Skrip ini digunakan untuk menghasilkan alamat Bitcoin dari private key secara acak, input manual, atau dalam rentang tertentu, lalu memeriksa saldo alamat tersebut menggunakan API [mempool.space](https://mempool.space/).

## Fitur

- **Randomgenerate**: Menghasilkan private key secara acak dan memeriksa saldo alamat Bitcoin yang dihasilkan.
- **Inputgenerate**: Memasukkan private key dalam bentuk angka desimal, lalu menghasilkan dan memeriksa saldo alamat Bitcoin.
- **Rangegenerate**: Memasukkan rentang angka untuk private key, menghasilkan alamat Bitcoin untuk setiap angka dalam rentang, dan memeriksa saldo.

## Cara Penggunaan

1. **Instalasi Dependensi**

   Pastikan Python sudah terinstal, lalu install semua library yang dibutuhkan:

   ```sh
   pip install ecdsa base58 requests colorama tabulate pyfiglet
   ```

2. **Jalankan Program**

   ```sh
   python main.py
   ```

3. **Pilih Mode**

   Setelah dijalankan, pilih salah satu mode:
   - `1` untuk Randomgenerate
   - `2` untuk Inputgenerate
   - `3` untuk Rangegenerate

   Ikuti instruksi yang muncul di terminal.

## Penjelasan Kode

- Fungsi `generate_from_private_key(private_key_bytes)` menghasilkan alamat Bitcoin, public key, dan format WIF dari private key.
- Fungsi `get_balance(address)` mengambil saldo alamat Bitcoin menggunakan API mempool.space.
- Terdapat tiga mode utama: Randomgenerate, Inputgenerate, dan Rangegenerate, masing-masing untuk metode generate yang berbeda.
- Hasil akan ditampilkan di terminal, termasuk detail private key, public key, alamat BTC, dan saldo.

## Peringatan

- **Peluang menemukan saldo sangat kecil.**
- Jangan gunakan private key milik orang lain.
- Jika menemukan saldo, segera amankan menggunakan wallet yang terpercaya.

---
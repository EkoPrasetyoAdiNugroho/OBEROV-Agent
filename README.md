# OBEROV Learn

Latihan Python untuk membuat video vertikal dari beberapa kalimat. Mulai dengan
kasus dua kotak pensil. Mana yang lebih hemat jika jumlah pensilnya berbeda?

Ini proyek belajar mandiri, **bukan aplikasi produksi yang tampil saat showcase**.
Contoh ini memiliki satu tampilan kartu teks, tanpa suara, riset web, atau
unggah otomatis. Tidak ada akun atau kunci API yang perlu dimasukkan.

## Mulai dari laptop

Ekstrak ZIP. Buka terminal di folder yang berisi `belajar.py`. Gunakan Python
3.11 sampai 3.13. Contoh di bawah untuk PowerShell Windows dengan Python 3.13.

**Tanpa instalasi pustaka:** buat naskah dan jadwal kartu saja.

```powershell
py -3.13 belajar.py --teks
```

**Untuk membuat MP4:** dua perintah pertama menyiapkan lingkungan lokal
sekali saja. Unduhan pustaka membutuhkan internet.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe belajar.py
```

Di macOS atau Linux gunakan `python3` untuk membuat lingkungan, lalu
`.venv/bin/python` sebagai pengganti `.\.venv\Scripts\python.exe`.

Setiap percobaan membuat folder baru di `hasil/`. Terminal menampilkan
lokasinya. Buka `video.mp4` untuk melihat lima kartu contoh. Berkas
`naskah.json` berisi teks, sedangkan `adegan.json` berisi waktu mulai dan
durasi tiap kartu dalam detik. Mode bawaan tidak menjalankan AI.

## Latihan pertama: ganti satu angka

Salin `contoh.json` ke `latihan.json`. Ubah harga kotak B, hitung ulang
harga satuan dan sesuaikan kesimpulan. Simpan sebagai UTF-8. Jalankan:

```powershell
.\.venv\Scripts\python.exe belajar.py --file latihan.json
```

Gunakan satu `judul`, satu sampai empat kalimat dalam daftar `isi`, dan
satu `penutup`. Maksimal 80 karakter per kartu. Gunakan huruf Latin tanpa
emoji untuk font bawaan. Aplikasi memeriksa format, bukan kebenaran hitungan.

## Latihan kedua: dua peran AI opsional

Gunakan [Ollama](https://docs.ollama.com/) dengan model **lokal** yang sudah
diunduh dan mendukung keluaran JSON terstruktur. Nyalakan Ollama dan lihat
nama model dengan `ollama list`. Ganti `NAMA_MODEL` dengan nama yang terpasang.

```powershell
.\.venv\Scripts\python.exe belajar.py --model NAMA_MODEL --ide "Bandingkan 6 pensil seharga Rp12000 dan 10 pensil seharga Rp15000" --teks
```

1. `penulis.txt` mengarahkan model untuk menulis `draf.json`.
2. `penyunting.txt` mengarahkan model yang sama untuk membaca bahan awal
   beserta draf, lalu menghasilkan `naskah.json`.
3. Bandingkan kedua berkas. Periksa isinya sendiri, lalu buat video dari
   naskah yang sudah diperbaiki dengan `--file` tanpa `--model`.

Tanpa `--teks`, perintah di atas juga membuat MP4. Coba ubah satu instruksi
di `penyunting.txt`, jalankan lagi, lalu amati perbedaannya. Program hanya
menghubungi `127.0.0.1:11434` bila `--model` dipilih. Pastikan server model
memproses permintaan secara lokal. Jangan gunakan data pribadi atau rahasia.
Jika model gagal, program berhenti dan tidak menyamarkan contoh sebagai hasil AI.

## Membaca kode

- `belajar.py`: ikuti `proses()` untuk melihat perpindahan data antartugas.
  Ubah satu kalimat menjadi kosong untuk mencoba aturan di `periksa()`.
- `video.py`: ganti warna di `PALET` atau atur jarak baris di `gambar()`.
  Pillow menggambar kartu dan PyAV menyandikan MP4 540 x 960 pada 30 fps.
- `python -m unittest -q`: jalankan dari lingkungan yang sudah dipasangi
  pustaka. Respons AI di pengujian adalah simulasi, bukan panggilan model.

## Hak pakai

**Gratis untuk belajar, menguji dan memodifikasi secara pribadi. Penggunaan
komersial memerlukan lisensi berbayar tertulis.** Jangan mengunggah ulang
paket, memberikan kodenya kepada alat analisis AI atau memakai paket untuk
pelatihan model. Penggunaan instruksi latihan dengan model lokal diperbolehkan.
Lihat [LICENSE](LICENSE) untuk rincian. Untuk izin komersial, hubungi pemegang
hak OBEROV melalui penyelenggara showcase sebelum memulai penggunaan.

Python, Pillow, PyAV, FFmpeg dan model opsional tidak disertakan. Lisensi
masing-masing tetap berlaku.

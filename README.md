![OBEROV Learn — One Brief. Eight Roles. One Video.](docs/kantor.svg)

<p align="center">
  <a href="#mulai">Mulai</a> &nbsp; · &nbsp;
  <a href="#galeri">10 template</a> &nbsp; · &nbsp;
  <a href="#tim">8 agen</a> &nbsp; · &nbsp;
  <a href="#api">API dan model lokal</a> &nbsp; · &nbsp;
  <a href="LICENSE">Lisensi</a>
</p>

# OBEROV Learn

**Kotak pensil yang lebih mahal bisa lebih hemat. Kok bisa?** Di latihan pertama, kamu akan mengubah pertanyaan ini menjadi video vertikal 20 detik. Setelah itu, coba ganti naskah, pilih desain lain, atau beri delapan agen AI topik baru.

Ini **edisi belajar mandiri**, bukan aplikasi produksi yang ditampilkan saat showcase. Kamu bisa membuka hasil kerja setiap agen sebagai berkas JSON. Video yang dihasilkan berupa kartu teks 2D tanpa audio. Tidak ada unggahan otomatis.

## Mulai

Ekstrak ZIP, lalu buka terminal di folder yang berisi `belajar.py`. Gunakan **Python 3.11–3.13**. Contoh berikut untuk PowerShell dengan Python 3.13.

**Coba dulu tanpa instalasi, akun, atau internet.**

```powershell
py -3.13 belajar.py --tim --teks
```

Ini simulasi dengan [jawaban contoh](contoh-tim.json) dan [naskah pensil](contoh.json), bukan panggilan AI. Buka `riset.json`, `naskah.json`, lalu `adegan.json` di folder `hasil/` yang dicetak terminal. Cari di kartu mana selisih harga per pensil mulai terlihat.

**Buat MP4 pertama.** Dua perintah pertama hanya perlu dijalankan saat menyiapkan lingkungan. Instalasi pustaka memerlukan internet.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe belajar.py --tim --template piksel
```

<details>
<summary>macOS dan Linux</summary>

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python belajar.py --tim --template piksel
```

Gunakan `.venv/bin/python` untuk menggantikan `.\.venv\Scripts\python.exe` pada contoh berikutnya.

</details>

Setiap percobaan mendapat folder baru. Buka `hasil/<waktu>/video.mp4` untuk menonton hasilnya: **9:16 · 540 × 960 · 30 fps · H.264**. Tanpa `--model` atau `--cari`, program bekerja offline.

## Galeri

![Kartu pertama naskah pensil dalam sepuluh desain: piksel, komik, catatan, orbit, koran, papan, struk, bioskop, poster dan kaset.](docs/galeri.png)

Nama di bawah setiap gambar adalah nilai `--template`. Tanpa pilihan, program memakai `poster`. [Kode gambar](template.py) yang membuat galeri juga menggambar kartu MP4. Model tidak bisa mengganti desain pilihanmu. Teks baru akan dibungkus ulang agar muat, dan warna `poster` berganti setiap kartu.

**Ganti desain tanpa mengulang AI.** Salin `naskah.json` dari hasil sebelumnya ke folder proyek, beri nama `latihan.json`, lalu jalankan:

```powershell
.\.venv\Scripts\python.exe belajar.py --file latihan.json --template struk
.\.venv\Scripts\python.exe belajar.py --file latihan.json --template komik
```

Buat naskah sendiri dengan mengikuti [format contoh](contoh.json): satu `judul`, satu hingga empat kalimat di `isi`, dan satu `penutup`. Maksimal 80 karakter per kartu. Gunakan huruf Latin tanpa emoji, hindari kata yang sangat panjang, dan simpan sebagai UTF-8.

## Tim

Dengan `--tim --model`, **satu model lokal menerima delapan tugas berurutan**. Setiap peran punya instruksi dan format jawaban sendiri. Klik nama peran untuk membaca instruksinya.

| Peran | Keputusan yang dibuat | Berkas hasil |
| :--- | :--- | :--- |
| [Produser](peran/produser.txt) | Siapa penontonnya dan apa yang harus mereka pahami? | `produser.json` |
| [Pencari Topik](peran/topik.txt) | Pertanyaan apa yang cocok untuk penonton itu? | `topik.json` |
| [Periset Fakta](peran/riset.txt) | Bahan mana yang mendukung jawaban? Apa yang perlu dicek? | `riset.json` |
| [Penulis Naskah](peran/penulis.txt) | Bagaimana menjelaskannya dalam tiga sampai enam kartu? | `naskah.json` |
| [Sutradara Visual](peran/visual.txt) | Kapan memakai transisi geser, buka, atau potong? | `visual.json` |
| [Pengisi Suara](peran/suara.txt) | Seberapa lama kartu dibaca dan kata mana yang ditekankan? | `suara.json` |
| [Komposer](peran/komposer.txt) | Bunyi apa yang cocok dan di kartu mana bunyi itu masuk? | `komposer.json` |
| [Publisher](peran/publisher.txt) | Apa judul, deskripsi, dan tag yang sesuai? | `publisher.json` |

Tempo baca menentukan durasi kartu. `adegan.json` menyimpan waktu mulai, durasi, teks, dan posisi isyarat bunyi. Pengisi Suara dan Komposer memberi **arahan untuk latihan rekaman**, bukan berkas audio. Publisher hanya membuat draf.

## API

| Fungsi | Layanan atau pustaka | Data yang digunakan |
| :--- | :--- | :--- |
| Pencarian opsional | [MediaWiki Action API](https://www.mediawiki.org/wiki/API:Search) · `GET id.wikipedia.org/w/api.php` | Hanya kata kunci `--cari` yang dikirim sebagai kueri. Tidak perlu kunci API. |
| Delapan peran AI | [Ollama](https://docs.ollama.com/capabilities/structured-outputs) · `POST 127.0.0.1:11434/api/chat` | Instruksi peran, bahan dan hasil tahap terkait, termasuk cuplikan bila diminta. |
| Gambar dan video | [Pillow](https://pillow.readthedocs.io/) dan [PyAV](https://pyav.org/docs/stable/) | Menggambar dan menyandikan video di laptop, tanpa API render. |

### Cari bahan, tanpa model

```powershell
py -3.13 belajar.py --cari "gerhana bulan"
```

Perintah ini hanya membuat `sumber.json` berisi maksimal tiga judul, tautan, dan cuplikan Wikipedia Indonesia. Buka artikel dan periksa sumber aslinya sebelum memakai klaim. Cuplikan bukan verifikasi fakta. Perhatikan ketentuan atribusi jika mengutip.

### Beri tim sebuah ide

Pasang [Ollama](https://docs.ollama.com/), unduh model **lokal** yang mendukung keluaran JSON terstruktur, kemudian nyalakan Ollama. Ganti `NAMA_MODEL` dengan nama dari `ollama list`. Jangan gunakan data rahasia atau model yang meneruskan permintaan ke layanan cloud.

```powershell
ollama list
.\.venv\Scripts\python.exe belajar.py --tim --model NAMA_MODEL --ide "Mengapa Bulan bisa tampak merah saat gerhana?" --cari "gerhana bulan" --template orbit --teks
```

Hapus `--cari "gerhana bulan"` untuk memakai bahan sendiri tanpa Wikipedia. Hapus `--teks` untuk sekaligus membuat video. Cek `rujukan` di `riset.json`: `S1` menunjuk hasil pertama di `sumber.json`, sedangkan `bahan` menunjuk masukan sendiri.

<details>
<summary>Latihan singkat: bandingkan draf dengan hasil suntingan</summary>

Tanpa `--tim`, opsi `--model` menjalankan duet Penulis dan [Penyunting](peran/penyunting.txt). Bandingkan `draf.json` dengan `naskah.json` dan cek sendiri hitungannya.

```powershell
.\.venv\Scripts\python.exe belajar.py --model NAMA_MODEL --ide "Bandingkan 6 pensil seharga Rp12000 dan 10 pensil seharga Rp15000" --teks
```

</details>

## Membaca kode

Mulai di `tim()` dalam [belajar.py](belajar.py). Ikuti aliran data ke [kontrak agen](agen.py), [pencarian](cari.py), [template](template.py), lalu [encoder](video.py). Ubah satu instruksi atau satu warna setiap kali mencoba agar perbedaannya mudah diamati.

```powershell
.\.venv\Scripts\python.exe template.py
.\.venv\Scripts\python.exe -m unittest -b -q
```

Perintah pertama memperbarui `docs/galeri.png` dari judul contoh. Perintah kedua membandingkan frame video dengan galeri dan menguji alur peran memakai respons simulasi, tanpa menghubungi model atau Wikipedia.

| Kendala | Yang perlu diperiksa |
| :--- | :--- |
| `No module named av` atau `PIL` | Jalankan instalasi dan program dengan Python dari `.venv` yang sama. |
| Ollama tidak menjawab | Pastikan layanan aktif, nama model benar dan model mendukung format JSON terstruktur. |
| Rujukan tidak valid atau teks terlalu panjang | Buka keluaran tahap sebelumnya. Perbaiki bahan atau instruksi peran yang disebutkan. Program tidak mengganti jawaban gagal dengan data contoh. |

## Hak pakai

**Belajar, menguji, dan memodifikasi secara pribadi untuk tujuan nonkomersial diperbolehkan.** Penggunaan komersial memerlukan perjanjian tertulis dan pembayaran terlebih dahulu. Hubungi pemegang hak melalui penyelenggara showcase.

Jangan menerbitkan ulang paket, menyerahkan kode atau dokumentasinya kepada layanan AI, atau menggunakannya untuk pelatihan model. Instruksi latihan boleh digunakan dengan model lokal sesuai [LICENSE](LICENSE). Ketentuan pustaka, model, dan sumber eksternal berlaku masing-masing.

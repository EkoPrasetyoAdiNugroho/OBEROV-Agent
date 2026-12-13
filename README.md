![OBEROV Agent — One Brief. Eight Roles. One Video.](docs/kantor.svg)

<p align="center">
  <a href="#mulai">Mulai</a> &nbsp; · &nbsp;
  <a href="#galeri">10 template</a> &nbsp; · &nbsp;
  <a href="#tim">8 agen</a> &nbsp; · &nbsp;
  <a href="#api">Alat dan API</a> &nbsp; · &nbsp;
  <a href="LICENSE"><code>Lisensi MIT</code></a>
</p>

# OBEROV Agent

**Beri satu ide ke agen AI yang sudah kamu pakai.** Agen itu mengambil delapan peran, dari Produser sampai Publisher. OBEROV Agent menyediakan instruksi, sepuluh desain, dan alat untuk membuat MP4 di laptop.

Ini **edisi belajar mandiri**, bukan aplikasi produksi yang ditampilkan saat showcase. Kamu bisa membuka hasil kerja setiap agen sebagai berkas JSON. Video yang dihasilkan berupa kartu teks 2D tanpa audio. Tidak ada unggahan otomatis.

## Mulai

1. Buka folder repo atau hasil ekstraksi ZIP di aplikasi agen AI yang bisa membaca berkas dan menjalankan perintah.
2. Gunakan model pilihanmu di aplikasi itu, misalnya **Claude Opus**, **GPT Astra**, atau model lokal melalui **Ollama**. Tidak perlu mengunduh model lain atau memasukkan kunci API ke repo ini.
3. Kirim pesan berikut. Ganti topik dan nama template sesukamu.

> Baca AGENTS.md. Buat video untuk anak sekolah dengan template komik. Mana yang lebih hemat per buah, 4 buku seharga Rp16.000 atau 6 buku seharga Rp21.000? Tunjukkan hitungannya dan berikan file MP4.

**Hasil:** video MP4 vertikal 9:16, 540 × 960, 30 fps, naskah, jadwal kartu, dan draf publikasi di `hasil/`. Agen menyiapkan berkas dan menjalankan render. Laptop memerlukan Python 3.11–3.13 serta dua pustaka untuk video. Pemasangan pustaka pertama kali memerlukan internet.

Kalau aplikasimu hanya mendukung chat, berikan [panduan agen](AGENTS.md), [referensi produksi](.agents/skills/oberov-agent/SKILL.md), [instruksi peran](peran/) dan [contoh lengkap](contoh-tim.json) sebagai konteks. Minta berkas `produksi.json`. Pembuatan MP4 tetap memerlukan akses ke komputer yang bisa menjalankan Python.

## Galeri

![Kartu pertama naskah pensil dalam sepuluh desain: piksel, komik, catatan, orbit, koran, papan, struk, bioskop, poster dan kaset.](docs/galeri.png)

Sebutkan nama di bawah gambar saat memberi arahan. [Kode yang menggambar galeri](template.py) juga menggambar kartu MP4. Teks baru akan dibungkus ulang agar muat, dan warna `poster` berganti setiap kartu.

> Pakai lagi `produksi.json` tadi. Ganti template ke struk, jangan ubah naskah atau ulangi riset.

## Tim

**Satu sesi, delapan peran.** Setiap peran memakai hasil kerja sebelumnya. Klik nama peran untuk membaca instruksinya.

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
| Delapan peran AI | Model yang aktif di aplikasi agenmu | Agen menulis `produksi.json`. Jalur `--agen` tidak memanggil API model. Penggunaan dan biaya model mengikuti layanan pilihanmu. |
| Gambar dan video | [Pillow](https://pillow.readthedocs.io/) dan [PyAV](https://pyav.org/docs/stable/) | Menggambar dan menyandikan video di laptop, tanpa API render. |

Untuk topik faktual, agen bisa memakai pencarian yang tersedia di sesinya atau meminta hingga tiga cuplikan Wikipedia Indonesia. Periksa artikel asli sebelum memakai klaim. Jangan kirim data rahasia ke penyedia model atau layanan pencarian.

<details>
<summary>Referensi teknis untuk agen dan pengguna terminal</summary>

Gunakan [kontrak produksi](.agents/skills/oberov-agent/SKILL.md) dan [contoh delapan jawaban](contoh-tim.json). Contoh berikut untuk PowerShell. Di macOS/Linux gunakan `python3` dan `.venv/bin/python`.

```powershell
py -3.13 belajar.py --agen contoh-tim.json --template piksel --teks
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe belajar.py --agen contoh-tim.json --template piksel
```

Untuk brief baru, ganti `contoh-tim.json` dengan berkas buatan agen. `--teks` memeriksa format dan menyimpan hasil tiap peran tanpa perlu pustaka tambahan. Tanpa `--teks`, perintah juga membuat MP4.

`--cari "gerhana bulan"` dipakai terpisah untuk mencari sumber. `--file contoh.json` hanya memakai [naskah](contoh.json). `--tim` tanpa model memperagakan simulasi pensil. Opsi lama `--model` khusus untuk koneksi langsung ke Ollama lokal, **bukan** cara memilih model sesi.

Mulai di [belajar.py](belajar.py). Ikuti aliran data ke [validasi](agen.py), [pencarian](cari.py), [template](template.py), lalu [encoder](video.py). Dari lingkungan virtual, `python template.py` memperbarui galeri dan `python -m unittest -b -q` menjalankan pengujian offline.

</details>

## Lisensi MIT

**Edisi OBEROV Agent di repo ini gratis untuk penggunaan pribadi maupun komersial.** Kamu boleh memakai, mengubah, membagikan ulang, dan menjual salinannya. Sertakan pemberitahuan hak cipta dan teks [lisensi MIT](LICENSE) dalam setiap salinan atau bagian substansial dari perangkat lunak ini.

Lisensi ini hanya mencakup materi yang disertakan di repo ini, bukan aplikasi produksi yang tampil saat showcase. Pustaka, model, dan sumber eksternal mengikuti ketentuan masing-masing.

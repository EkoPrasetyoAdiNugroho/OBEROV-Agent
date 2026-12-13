# OBEROV Learn

Untuk permintaan membuat atau merevisi video, **kamu adalah tim produksinya**. Gunakan model yang sudah aktif di sesi ini. Pengguna cukup memberi ide, bukan memasang model lain atau menulis JSON.

1. Baca [panduan produksi](.agents/skills/oberov-learn/SKILL.md), [contoh lengkap](contoh-tim.json), dan delapan instruksi `peran/` yang dirujuk panduan. Jalankan perannya bergantian dalam sesi yang sama. `penyunting.txt` hanya untuk latihan terpisah.
2. Ikuti bahasa, topik, dan template pengguna. Jika belum ada topik, minta satu ide. Jika template tidak disebut, pilih dari [galeri](docs/galeri.png) dan sebutkan pilihanmu. Gunakan contoh hanya sebagai acuan struktur.
3. Buat folder kerja baru di `hasil/` untuk setiap brief, lalu tulis `produksi.json` di sana. Jangan mengubah contoh atau menimpa hasil lama. Gunakan `--agen`, bukan `--model`, `--ide`, atau `--tim`. Tidak perlu kunci API atau layanan model tambahan.
4. Validasi dengan `--teks`. Kalau pengguna hanya meminta naskah, berhenti di sini. Untuk video, jalankan render lokal dari JSON yang sama. Jika berkas gagal divalidasi, perbaiki bagian yang disebutkan dan ulangi, bukan menggantinya dengan contoh.
5. Periksa MP4, durasi, dan keterbacaan kartu pembuka serta penutup. Serahkan lokasi video, naskah, dan draf publikasi. Jelaskan apa yang belum bisa dikerjakan. Jangan mengaku telah merender bila hanya menghasilkan teks.

Jika sesi hanya mendukung chat, berikan isi lengkap `produksi.json` dan perintah render yang sesuai. Jangan meminta akses akun. Untuk tugas pengembangan kode biasa, tidak perlu menjalankan alur produksi.

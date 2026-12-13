"""Coba satu naskah, duet penyuntingan, atau satu tim dengan delapan peran."""

import argparse
from datetime import datetime
import json
from pathlib import Path

from agen import baca_produksi, panggil, periksa
from cari import cari
from template import GAYA

ROOT = Path(__file__).resolve().parent


def simpan(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(path)


def jadwal(naskah, tempo="normal"):
    ms_per_kata = {"santai": 650, "normal": 500, "cepat": 400}[tempo]
    adegan = []
    mulai = 0
    for teks in [naskah["judul"], *naskah["isi"], naskah["penutup"]]:
        durasi = max(3, (len(teks.split()) * ms_per_kata + 999) // 1000)
        adegan.append({"mulai": mulai, "detik": durasi, "teks": teks})
        mulai += durasi
    return adegan


def proses(bahan, folder, model=None):
    if model:
        draf = panggil("penulis", model, bahan)
        simpan(folder / "draf.json", draf)
        naskah = panggil("penyunting", model, {"bahan": bahan, "draf": draf})
    else:
        print("Mode latihan tanpa AI: memakai teks masukan apa adanya.")
        naskah = periksa(bahan)
    simpan(folder / "naskah.json", naskah)
    adegan = jadwal(naskah)
    simpan(folder / "adegan.json", adegan)
    return adegan


def tim(bahan, folder, model=None, sumber=(), template="poster"):
    def tugas(peran, masukan):
        print(f"  > {peran}")
        hasil = panggil(peran, model, masukan) if model else bahan[peran]
        if peran == "visual":
            hasil = {**hasil, "template": template}
        nama = "naskah" if peran == "penulis" else peran
        simpan(folder / f"{nama}.json", hasil)
        return hasil

    brief = tugas("produser", {"bahan": bahan})
    topik = tugas("topik", {"bahan": bahan, "brief": brief})
    riset = tugas("riset", {"bahan": bahan, "topik": topik, "sumber": sumber})
    naskah = tugas("penulis", {"bahan": bahan, "brief": brief, "topik": topik, "riset": riset})
    visual = tugas("visual", {"naskah": naskah, "template": template})
    suara = tugas("suara", {"naskah": naskah, "penonton": brief["penonton"]})
    adegan = jadwal(naskah, suara["tempo"])
    komposer = tugas("komposer", {"adegan": adegan, "visual": visual, "suara": suara})
    aksen = 0 if komposer["momen"] == "pembuka" else -1
    adegan[aksen]["isyarat_bunyi"] = komposer["bunyi"]
    simpan(folder / "adegan.json", adegan)
    tugas("publisher", {"brief": brief, "naskah": naskah, "adegan": adegan})
    return adegan, visual


def main():
    parser = argparse.ArgumentParser(description="OBEROV Learn | latihan video kartu teks")
    sumber = parser.add_mutually_exclusive_group()
    sumber.add_argument("--agen", type=Path, metavar="PRODUKSI.json",
                        help="Hasil delapan peran dari agen aktif, tanpa koneksi model")
    sumber.add_argument("--file", type=Path, help="Naskah JSON")
    sumber.add_argument("--ide", help="Arahan singkat untuk model lokal")
    parser.add_argument("--tim", action="store_true", help="Simulasi contoh atau tim dengan --model")
    parser.add_argument("--template", choices=GAYA, help="Gaya kartu (bawaan: poster)")
    parser.add_argument("--cari", metavar="KATA", help="Cari cuplikan Wikipedia Indonesia")
    parser.add_argument("--model", help="Opsional: koneksi langsung ke Ollama lokal, terpisah dari --agen")
    parser.add_argument("--teks", action="store_true", help="Berhenti sebelum membuat MP4")
    args = parser.parse_args()
    if args.agen and (args.tim or args.model is not None or args.cari is not None):
        parser.error("--agen hanya dipakai dengan --template atau --teks. Jalankan --cari terpisah.")
    if args.ide is not None and (not args.ide.strip() or not args.model):
        parser.error("--ide harus diisi dan disertai --model.")
    if args.model is not None and (not args.model.strip() or "cloud" in args.model.lower()):
        parser.error("Pilih model Ollama lokal yang sudah diunduh.")
    if args.tim and args.file and not args.model:
        parser.error("Simulasi --tim memakai contoh bawaan. Untuk --file, pakai model atau hapus --tim.")
    if args.cari is not None:
        if not 2 <= len(args.cari.strip()) <= 120:
            parser.error("--cari memerlukan 2 sampai 120 karakter.")
        if (args.tim or args.model or args.file or args.template) and not (args.tim and args.model):
            parser.error("Gunakan --cari sendiri atau bersama --tim dan --model.")
    try:
        referensi = []
        if args.agen:
            bahan, referensi = baca_produksi(args.agen)
            print("Memakai hasil agen dari berkas. Tidak memanggil model lain.")
        elif args.tim and not args.model:
            bahan, referensi = baca_produksi(ROOT / "contoh-tim.json")
            print("Simulasi offline: delapan jawaban contoh, tanpa AI atau pencarian.")
        elif args.file or not (args.ide or args.cari):
            path = args.file or ROOT / "contoh.json"
            bahan = periksa(json.loads(path.read_text(encoding="utf-8-sig")))
        else:
            bahan = args.ide or args.cari
        if args.cari:
            referensi = cari(args.cari.strip())
        folder = ROOT / "hasil" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        folder.mkdir(parents=True)
        if referensi:
            simpan(folder / "sumber.json", referensi)
            for item in referensi:
                print(f"{item['id']} | {item['judul']} | {item['url']}")
        if args.cari and not args.tim:
            return
        template = args.template or "poster"
        if args.agen or args.tim:
            adegan, visual = tim(bahan, folder, args.model, referensi, template)
        else:
            adegan = proses(bahan, folder, args.model)
            visual = {"template": template, "transisi": "geser"}
        if not args.teks:
            from video import buat_video
            buat_video(adegan, folder, visual)
            print(folder / "video.mp4")
    except ModuleNotFoundError as exc:
        parser.exit(1, f"{exc}. Jalankan python -m pip install -r requirements.txt\n")
    except (ValueError, OSError, RuntimeError) as exc:
        parser.exit(1, f"Gagal: {exc}\n")


if __name__ == "__main__":
    main()

"""Latihan dua peran: lihat masukan, draf, naskah, dan hasilnya."""

import argparse
from datetime import datetime
from http.client import HTTPConnection, HTTPException
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KARTU = {"type": "string", "minLength": 1, "maxLength": 80}
FORMAT = {
    "type": "object",
    "properties": {
        "judul": KARTU,
        "isi": {"type": "array", "items": KARTU, "minItems": 1, "maxItems": 4},
        "penutup": KARTU,
    },
    "required": ["judul", "isi", "penutup"],
    "additionalProperties": False,
}


def periksa(data):
    if not isinstance(data, dict) or set(data) != set(FORMAT["required"]):
        raise ValueError("Naskah harus memuat tepat tiga kolom: judul, isi, penutup.")
    if not isinstance(data["isi"], list) or not 1 <= len(data["isi"]) <= 4:
        raise ValueError("Isi harus berupa daftar berisi 1 sampai 4 kartu.")
    for teks in [data["judul"], *data["isi"], data["penutup"]]:
        if not isinstance(teks, str) or not teks.strip() or len(teks) > 80:
            raise ValueError("Setiap kartu harus berisi teks sepanjang 1 sampai 80 karakter.")
    return data


def panggil(peran, model, bahan):
    instruksi = (ROOT / f"{peran}.txt").read_text(encoding="utf-8-sig")
    pesan = {
        "model": model,
        "stream": False,
        "format": FORMAT,
        "messages": [
            {"role": "system", "content": instruksi + "\nFormat: " + json.dumps(FORMAT)},
            {"role": "user", "content": json.dumps(bahan, ensure_ascii=False)},
        ],
    }
    koneksi = HTTPConnection("127.0.0.1", 11434, timeout=180)
    try:
        koneksi.request("POST", "/api/chat", json.dumps(pesan), {"Content-Type": "application/json"})
        respons = koneksi.getresponse()
        if respons.status != 200:
            raise RuntimeError(f"Ollama HTTP {respons.status}. Cek model dengan ollama list.")
        hasil = json.loads(respons.read())
    except (OSError, HTTPException) as exc:
        raise RuntimeError(f"{peran}: cek apakah Ollama lokal aktif. {exc}") from exc
    finally:
        koneksi.close()
    if not isinstance(hasil, dict) or hasil.get("done") is not True:
        raise ValueError(f"{peran}: respons model belum selesai.")
    pesan = hasil.get("message")
    if not isinstance(pesan, dict) or not isinstance(pesan.get("content"), str):
        raise ValueError(f"{peran}: tidak ada teks dari model.")
    return periksa(json.loads(pesan["content"]))


def simpan(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(path)


def proses(bahan, folder, model=None):
    if model:
        draf = panggil("penulis", model, bahan)
        simpan(folder / "draf.json", draf)
        naskah = panggil("penyunting", model, {"bahan": bahan, "draf": draf})
    else:
        print("Mode latihan tanpa AI: memakai teks masukan apa adanya.")
        naskah = periksa(bahan)
    simpan(folder / "naskah.json", naskah)
    kartu = [naskah["judul"], *naskah["isi"], naskah["penutup"]]
    adegan = []
    mulai = 0
    for teks in kartu:
        durasi = max(3, (len(teks.split()) + 1) // 2)
        adegan.append({"mulai": mulai, "detik": durasi, "teks": teks})
        mulai += durasi
    simpan(folder / "adegan.json", adegan)
    return adegan


def main():
    parser = argparse.ArgumentParser(description="OBEROV Learn | latihan video kartu teks")
    sumber = parser.add_mutually_exclusive_group()
    sumber.add_argument("--file", type=Path, default=ROOT / "contoh.json", help="Naskah JSON")
    sumber.add_argument("--ide", help="Arahan singkat untuk model lokal")
    parser.add_argument("--model", help="Nama model lokal yang tersedia di Ollama")
    parser.add_argument("--teks", action="store_true", help="Berhenti sebelum membuat MP4")
    args = parser.parse_args()
    if args.ide is not None and (not args.ide.strip() or not args.model):
        parser.error("--ide harus diisi dan disertai --model.")
    if args.model is not None and (not args.model.strip() or "cloud" in args.model.lower()):
        parser.error("Pilih model Ollama lokal yang sudah diunduh.")
    try:
        bahan = args.ide if args.ide is not None else periksa(
            json.loads(args.file.read_text(encoding="utf-8-sig"))
        )
        folder = ROOT / "hasil" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        folder.mkdir(parents=True)
        adegan = proses(bahan, folder, args.model)
        if not args.teks:
            from video import buat_video
            buat_video(adegan, folder)
            print(folder / "video.mp4")
    except ModuleNotFoundError as exc:
        parser.exit(1, f"{exc}. Jalankan python -m pip install -r requirements.txt\n")
    except (ValueError, OSError, RuntimeError) as exc:
        parser.exit(1, f"Gagal: {exc}\n")


if __name__ == "__main__":
    main()

from contextlib import redirect_stderr
from io import BytesIO, StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import belajar
from cari import cari
from template import GAYA


class Latihan(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.bahan = {"judul": "Mana lebih murah?", "isi": ["A 10, B 20."], "penutup": "A."}

    @patch("agen.HTTPConnection")
    def test_lokal_tanpa_model(self, koneksi):
        import av
        from video import buat_video

        adegan = belajar.proses(self.bahan, self.folder)
        koneksi.assert_not_called()
        self.assertEqual([a["mulai"] for a in adegan], [0, 3, 6])
        buat_video(adegan, self.folder)
        with av.open(str(self.folder / "video.mp4")) as file:
            jumlah = 0
            warna = []
            for frame in file.decode(video=0):
                if jumlah % 90 == 15:
                    self.assertEqual((frame.width, frame.height), (540, 960))
                    warna.append(frame.to_image().getpixel((0, 0)))
                jumlah += 1
            self.assertEqual(jumlah, 9 * 30)
            self.assertEqual(len(set(warna)), 3)

    @patch("agen.HTTPConnection")
    def test_penyunting_menerima_draf_dan_bahan(self, koneksi):
        revisi = {**self.bahan, "penutup": "A lebih murah."}
        server = koneksi.return_value
        respons = server.getresponse.return_value
        respons.status = 200
        respons.read.side_effect = [
            json.dumps({"done": True, "message": {"content": json.dumps(data)}}).encode()
            for data in [self.bahan, revisi]
        ]
        adegan = belajar.proses("Bandingkan A dan B", self.folder, "model-uji")
        permintaan = json.loads(server.request.call_args.args[2])
        kiriman = json.loads(permintaan["messages"][1]["content"])
        self.assertEqual(kiriman, {"bahan": "Bandingkan A dan B", "draf": self.bahan})
        self.assertEqual(adegan[-1]["teks"], revisi["penutup"])

    @patch("agen.HTTPConnection")
    def test_respons_rusak_tidak_diganti_contoh(self, koneksi):
        respons = koneksi.return_value.getresponse.return_value
        respons.status = 200
        respons.read.return_value = b'{"done":true,"message":{"content":"{}"}}'
        with self.assertRaises(ValueError):
            belajar.proses("Ide baru", self.folder, "model-uji")
        self.assertEqual(list(self.folder.iterdir()), [])

    def jalankan_agen(self, data, *opsi):
        path = self.folder / "produksi.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        with patch.object(belajar, "ROOT", self.folder), patch(
            "sys.argv", ["belajar.py", "--agen", str(path), *opsi]
        ), redirect_stderr(StringIO()) as pesan:
            try:
                belajar.main()
            except SystemExit as exc:
                return exc.code, pesan.getvalue()
        return 0, pesan.getvalue()

    @patch("cari.urlopen", side_effect=AssertionError("Pencarian tidak diminta"))
    @patch("agen.HTTPConnection", side_effect=AssertionError("Model kedua tidak diminta"))
    def test_agen_aktif_tanpa_server_model(self, _model, _web):
        data = json.loads(Path(__file__).with_name("contoh-tim.json").read_bytes())
        data["penulis"] = {**self.bahan, "isi": ["Satu dua tiga empat lima enam tujuh delapan."]}
        data["suara"]["tempo"] = "santai"
        data["visual"]["transisi"] = "buka"
        data["sumber"] = [{"id": "S1", "judul": "Bahan kelas", "url": "https://id.wikipedia.org",
                           "cuplikan": "Perbandingan harga."}]
        data["riset"]["rujukan"] = "S1"
        status, pesan = self.jalankan_agen(data, "--template", "kaset", "--teks")
        self.assertEqual(status, 0, pesan)
        hasil, = (self.folder / "hasil").iterdir()
        self.assertEqual(json.loads((hasil / "naskah.json").read_bytes()), data["penulis"])
        self.assertEqual(json.loads((hasil / "sumber.json").read_bytes()), data["sumber"])
        self.assertEqual(json.loads((hasil / "visual.json").read_bytes()),
                         {**data["visual"], "template": "kaset"})
        adegan = json.loads((hasil / "adegan.json").read_bytes())
        self.assertEqual(adegan[-1]["mulai"], 9)
        self.assertEqual(adegan[-1]["isyarat_bunyi"], data["komposer"]["bunyi"])

    def test_agen_tidak_mengisi_peran_kosong_dengan_contoh(self):
        data = json.loads(Path(__file__).with_name("contoh-tim.json").read_bytes())
        del data["komposer"]
        status, pesan = self.jalankan_agen(data, "--teks")
        self.assertEqual(status, 1, pesan)
        self.assertIn("komposer", pesan)
        self.assertFalse(list(self.folder.rglob("naskah.json")))

    @patch("cari.urlopen")
    @patch("agen.HTTPConnection")
    def test_simulasi_dan_masukan_sendiri_tetap_offline(self, model, web):
        with patch.object(belajar, "ROOT", self.folder):
            for nama in ("contoh.json", "contoh-tim.json"):
                (self.folder / nama).write_bytes(Path(__file__).with_name(nama).read_bytes())
            with patch("sys.argv", ["belajar.py", "--tim", "--teks", "--template", "komik"]):
                belajar.main()
            with patch("sys.argv", ["belajar.py", "--tim", "--cari", "bulan"]):
                with self.assertRaises(SystemExit) as stop:
                    belajar.main()
                self.assertEqual(stop.exception.code, 2)
        web.assert_not_called()
        model.assert_not_called()
        hasil, = (self.folder / "hasil").iterdir()
        self.assertEqual(json.loads((hasil / "visual.json").read_bytes())["template"], "komik")
        self.assertFalse((hasil / "video.mp4").exists())

    @patch("agen.HTTPConnection")
    def test_delapan_peran_meneruskan_hasil(self, koneksi):
        data = json.loads(Path(__file__).with_name("contoh-tim.json").read_bytes())
        data["riset"] = {"rujukan": "S1", "catatan": "Fakta contoh.", "cek": "Cek sumber."}
        data["suara"]["tempo"] = "santai"
        naskah = {**self.bahan, "isi": ["Satu dua tiga empat lima enam tujuh delapan."]}
        jawaban = [data["produser"], data["topik"], data["riset"], naskah,
                   data["visual"], data["suara"], data["komposer"], data["publisher"]]
        server = koneksi.return_value
        respons = server.getresponse.return_value
        respons.status = 200
        respons.read.side_effect = [
            json.dumps({"done": True, "message": {"content": json.dumps(d)}}).encode()
            for d in jawaban
        ]
        sumber = [{"id": "S1", "cuplikan": "Bahan contoh."}]
        adegan, visual = belajar.tim("Ide", self.folder, "model-uji", sumber, "koran")
        pesan = [json.loads(c.args[2])["messages"] for c in server.request.call_args_list]
        self.assertEqual(len(set(p[0]["content"] for p in pesan)), 8)
        masukan = [json.loads(p[1]["content"]) for p in pesan]
        self.assertEqual(masukan[1]["brief"], data["produser"])
        self.assertEqual(masukan[2]["sumber"], sumber)
        self.assertEqual(masukan[3]["riset"], data["riset"])
        self.assertEqual(masukan[4]["template"], visual["template"])
        self.assertEqual(masukan[5]["naskah"], naskah)
        self.assertEqual(masukan[6]["adegan"][1]["detik"], 6)
        self.assertEqual(masukan[7]["adegan"][-1]["isyarat_bunyi"], data["komposer"]["bunyi"])
        self.assertEqual(adegan[-1]["mulai"], 9)
        self.assertEqual(json.loads((self.folder / "publisher.json").read_bytes()), data["publisher"])

    @patch("cari.urlopen")
    def test_pencarian_dan_rujukan_palsu(self, buka):
        artikel = {"pageid": 42, "title": "A dan B", "snippet": "<span>A</span> &amp; B"}
        buka.side_effect = [
            BytesIO(json.dumps({"query": {"search": [artikel]}}).encode()),
            BytesIO(b'{"query":{"search":[]}}'),
            BytesIO(b'{"error":{"code":"invalid"}}'),
        ]
        sumber = cari("A & B")
        url = urlsplit(buka.call_args.args[0].full_url)
        self.assertEqual(url.hostname, "id.wikipedia.org")
        self.assertEqual(parse_qs(url.query)["srsearch"], ["A & B"])
        self.assertEqual(sumber[0]["cuplikan"], "A & B")
        self.assertEqual(sumber[0]["url"], "https://id.wikipedia.org/?curid=42")
        with self.assertRaisesRegex(ValueError, "rujukan"):
            belajar.periksa({"rujukan": "S2", "catatan": "A", "cek": "B"}, "riset", sumber)
        for _ in range(2):
            with self.assertRaisesRegex(ValueError, "Wikipedia"):
                cari("tanpa hasil")

    def test_frame_mp4_sesuai_galeri_readme(self):
        import av
        from PIL import Image, ImageChops, ImageStat
        from video import buat_video

        judul = json.loads((belajar.ROOT / "contoh.json").read_bytes())["judul"]
        with Image.open(belajar.ROOT / "docs" / "galeri.png") as galeri:
            for i, nama in enumerate(GAYA):
                with self.subTest(template=nama):
                    buat_video([{"mulai": 0, "detik": 1, "teks": judul}], self.folder,
                               {"template": nama, "transisi": "geser"})
                    with av.open(str(self.folder / "video.mp4")) as video:
                        frame = next(video.decode(video=0)).to_image()
                    x, y = 25 + 300*(i % 5), 20 + 560*(i // 5)
                    acuan = galeri.crop((x, y, x+270, y+480))
                    kecil = frame.resize(acuan.size, Image.Resampling.LANCZOS)
                    beda = ImageStat.Stat(ImageChops.difference(acuan, kecil))
                    # Kompresi H.264 dan konversi warna tidak identik per piksel.
                    self.assertLess(max(beda.mean), 5)


if __name__ == "__main__":
    unittest.main()

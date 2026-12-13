import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import belajar


class Latihan(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.bahan = {"judul": "Mana lebih murah?", "isi": ["A 10, B 20."], "penutup": "A."}

    @patch("belajar.HTTPConnection")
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

    @patch("belajar.HTTPConnection")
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

    @patch("belajar.HTTPConnection")
    def test_respons_rusak_tidak_diganti_contoh(self, koneksi):
        respons = koneksi.return_value.getresponse.return_value
        respons.status = 200
        respons.read.return_value = b'{"done":true,"message":{"content":"{}"}}'
        with self.assertRaises(ValueError):
            belajar.proses("Ide baru", self.folder, "model-uji")
        self.assertEqual(list(self.folder.iterdir()), [])


if __name__ == "__main__":
    unittest.main()

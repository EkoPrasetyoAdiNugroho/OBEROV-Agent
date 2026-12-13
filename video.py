"""Kartu teks vertikal tanpa suara. Satu gambar per kartu, bukan per frame."""

import av

from template import LEBAR, TINGGI, gambar

FPS = 30


def buat_video(adegan, folder, visual=None):
    gaya = visual["template"] if visual else "poster"
    transisi = visual["transisi"] if visual else "geser"
    sementara = folder / "proses.mp4"
    try:
        with av.open(str(sementara), "w") as wadah:
            video = wadah.add_stream("libx264", rate=FPS)
            video.width, video.height = LEBAR, TINGGI
            video.pix_fmt = "yuv420p"
            video.options = {"preset": "veryfast", "crf": "21"}
            sebelumnya = None
            for i, kartu in enumerate(adegan):
                im = gambar(kartu["teks"], gaya, i)
                for f in range(kartu["detik"] * FPS):
                    layar = im
                    if transisi != "potong" and sebelumnya is not None and f < 8:
                        lebar = LEBAR * (f + 1) // 8
                        x = (LEBAR - lebar) // 2 if transisi == "buka" else 0
                        layar = sebelumnya.copy()
                        layar.paste(im.crop((x, 0, x+lebar, TINGGI)), (x, 0))
                    frame = av.VideoFrame.from_image(layar)
                    frame.pts = kartu["mulai"] * FPS + f
                    wadah.mux(video.encode(frame))
                sebelumnya = im
            wadah.mux(video.encode())
        sementara.replace(folder / "video.mp4")
    finally:
        sementara.unlink(missing_ok=True)

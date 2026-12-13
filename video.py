"""Satu format latihan: kartu teks vertikal tanpa suara."""

import av
from PIL import Image, ImageDraw, ImageFont

LEBAR, TINGGI, FPS = 540, 960, 30
PALET = [
    ("#1a2143", "#fffaf0", "#ffab68"),
    ("#ffe9bd", "#182044", "#cc4823"),
    ("#bcecca", "#132841", "#245bcc"),
]


def tata_teks(teks):
    for ukuran in range(52, 23, -2):
        font = ImageFont.load_default(size=ukuran)
        baris = [""]
        for kata in teks.split():
            uji = (baris[-1] + " " + kata).strip()
            if font.getlength(uji) <= LEBAR - 100:
                baris[-1] = uji
            else:
                baris.append(kata)
        if len(baris) <= 6 and all(font.getlength(b) <= LEBAR - 100 for b in baris):
            return font, baris
    raise ValueError(f"Kata terlalu lebar untuk kartu. Persingkat: {teks[:32]}")


def gambar(teks, warna):
    latar, tinta, aksen = warna
    im = Image.new("RGB", (LEBAR, TINGGI), latar)
    pena = ImageDraw.Draw(im)
    for x, y in [(72, 158), (455, 776)]:
        pena.rectangle((x-8, y-27, x+8, y+27), fill=aksen)
        pena.rectangle((x-27, y-8, x+27, y+8), fill=aksen)
    font, baris = tata_teks(teks)
    for i, kalimat in enumerate(baris):
        y = TINGGI / 2 + (i - (len(baris)-1) / 2) * font.size * 1.3
        pena.text((LEBAR / 2, y), kalimat, fill=tinta, font=font, anchor="mm", stroke_width=1)
    return im


def buat_video(adegan, folder):
    sementara = folder / "proses.mp4"
    try:
        with av.open(str(sementara), "w") as wadah:
            video = wadah.add_stream("libx264", rate=FPS)
            video.width, video.height = LEBAR, TINGGI
            video.pix_fmt = "yuv420p"
            video.options = {"preset": "veryfast", "crf": "21"}
            sebelumnya = None
            for i, kartu in enumerate(adegan):
                im = gambar(kartu["teks"], PALET[i % len(PALET)])
                for f in range(kartu["detik"] * FPS):
                    layar = im
                    if sebelumnya is not None and f < 8:
                        tepi = LEBAR * (f + 1) // 8
                        layar = sebelumnya.copy()
                        layar.paste(im.crop((0, 0, tepi, TINGGI)), (0, 0))
                    frame = av.VideoFrame.from_image(layar)
                    frame.pts = kartu["mulai"] * FPS + f
                    wadah.mux(video.encode(frame))
                sebelumnya = im
            wadah.mux(video.encode())
        sementara.replace(folder / "video.mp4")
    finally:
        sementara.unlink(missing_ok=True)

"""Sepuluh ilustrasi kartu. Katalog dan encoder memakai gambar() yang sama."""

from math import cos, pi, sin
from pathlib import Path
from random import Random

LEBAR, TINGGI = 540, 960
TINTA = "#17172b"
KERTAS = "#fff7dd"


def tulis(p, posisi, teks, ukuran, warna, tebal=0, jangkar="mm"):
    from PIL import ImageFont

    p.text(posisi, teks, fill=warna, font=ImageFont.load_default(size=ukuran),
           anchor=jangkar, stroke_width=tebal)


def judul(p, teks, kotak, warna, maksimum=64, kiri=False, tebal=1):
    """Cari ukuran yang muat berdasarkan batas tinta, bukan jumlah karakter."""
    from PIL import ImageFont

    x, y, kanan, bawah = kotak
    for ukuran in range(maksimum, 19, -2):
        font = ImageFont.load_default(size=ukuran)
        baris = [""]
        for kata in teks.split():
            coba = (baris[-1] + " " + kata).strip()
            if baris[-1] and font.getlength(coba) + tebal * 2 > kanan - x:
                baris.append(kata)
            else:
                baris[-1] = coba
        blok = "\n".join(baris)
        gaya = dict(font=font, spacing=ukuran // 5, stroke_width=tebal,
                    align="left" if kiri else "center")
        l, t, r, b = p.multiline_textbbox((0, 0), blok, **gaya)
        if r-l <= kanan-x and b-t <= bawah-y:
            dx = 0 if kiri else (kanan-x-r+l) // 2
            p.multiline_text((x+dx-l, y+(bawah-y-b+t)//2-t), blok, fill=warna, **gaya)
            return
    raise ValueError(f"Teks tidak muat. Persingkat kata yang terlalu panjang: {teks[:32]}")


def bintang(p, x, y, r, warna):
    p.polygon([(x, y-r), (x+r//4, y-r//4), (x+r, y), (x+r//4, y+r//4),
               (x, y+r), (x-r//4, y+r//4), (x-r, y), (x-r//4, y-r//4)], warna)


def piksel(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#75cfff")
    for x, y in [(20, 140), (264, 60), (376, 228), (-60, 292)]:
        for a, b, w in [(0, 0, 180), (24, -20, 128), (56, -40, 48)]:
            p.rectangle((x+a, y+b, x+a+w, y+b+22), "#fff8df")
    for x, h in [(0, 240), (64, 294), (122, 320), (254, 364), (414, 322), (478, 260)]:
        p.rectangle((x, h, x+162, 744), "#4da8dc")
        p.rectangle((x, h, x+14, h+96), "#a5f2ff")
    for x in range(0, 540, 36):
        tanah = 752 if x < 108 or x > 424 else 812
        p.rectangle((x, tanah, x+35, 960), "#875161", "#623e5c", 2)
        p.rectangle((x, tanah, x+35, tanah+32), "#47ae78")
        p.rectangle((x, tanah, x+35, tanah+10), "#d2f982")
        p.rectangle((x+8, tanah+48, x+22, tanah+59), "#bc795e")
    p.rectangle((38, 364, 514, 704), TINTA)
    p.rectangle((26, 352, 502, 692), KERTAS, TINTA, 9)
    p.rectangle((44, 370, 484, 674), outline="#eea247", width=5)
    judul(p, teks, (64, 384, 464, 654), TINTA, 56)
    # Maskot kecil di atas kotak dialog.
    wajah = ["...XXXXXX...", "..XYYYYYYX..", ".XYWWYYYYYX.", ".XYXYYYYXYX.",
             ".XYXYYYYXYX.", ".XYYXXXXYYX.", "XYYYYYYYYYYX", "XRXYYYYYYXRX",
             ".XXYYYYYYXX.", "..XXXXXXXX..", "..XRRXXRRX..", "..XXXX.XXXX."]
    warna = {"X": TINTA, "Y": "#ffcf43", "R": "#f2714b", "W": "white"}
    for v, baris in enumerate(wajah):
        for u, simbol in enumerate(baris):
            if simbol != ".":
                x, y = 168+u*16, 160+v*16
                p.rectangle((x, y, x+15, y+15), warna[simbol])
    for x, y in [(118, 226), (410, 140), (442, 310)]:
        bintang(p, x, y, 26, KERTAS)


def komik(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#ffcf32")
    for n in range(20):
        a = n*pi/10
        p.polygon([(270, 480), (270+700*cos(a), 480+700*sin(a)),
                   (270+700*cos(a+.13), 480+700*sin(a+.13))], "#ff873d")
    for y in range(0, 960, 19):
        for x in range(y % 2 * 10, 540, 19):
            p.ellipse((x, y, x+5, y+5), "#ee5837")
    for d, warna in [(16, TINTA), (0, "#fffdf4")]:
        p.rounded_rectangle((25+d, 264+d, 498+d, 694+d), 100, warna, TINTA, 9)
    p.polygon([(310, 697), (408, 820), (400, 690)], TINTA)
    p.polygon([(316, 682), (393, 783), (387, 682)], "#fffdf4")
    judul(p, teks, (58, 309, 466, 645), TINTA, 62, tebal=2)
    for x, y, simbol in [(112, 176, "!"), (388, 152, "?")]:
        p.ellipse((x-55, y-55, x+55, y+55), "#4350ce", TINTA, 7)
        tulis(p, (x, y-4), simbol, 79, "white", 3)


def catatan(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#f5a46d")
    p.rounded_rectangle((34, 88, 532, 914), 14, "#8b4852")
    p.rounded_rectangle((16, 70, 514, 896), 14, "#fffaf0", TINTA, 3)
    for y in range(214, 876, 46):
        p.line((18, y, 512, y), "#a5d5e7", 2)
    p.line((72, 74, 72, 892), "#f69180", 3)
    for x in range(50, 502, 47):
        p.ellipse((x-10, 103, x+10, 123), TINTA)
        p.rounded_rectangle((x-5, 44, x+6, 114), 5, "#36546d", TINTA, 2)
    p.polygon([(110, 174), (390, 152), (396, 215), (118, 237)], "#ffda54")
    tulis(p, (253, 190), "CATATAN", 33, TINTA, 1)
    judul(p, teks, (94, 300, 478, 653), "#203757", 60, kiri=True)
    p.line([(100, 700), (340, 682), (166, 712), (390, 700)], "#ee614e", 6)
    p.polygon([(236, 800), (296, 775), (296, 825)], "#bc8349", TINTA)
    p.polygon([(236, 800), (258, 791), (258, 809)], TINTA)
    p.rectangle((296, 775, 539, 825), "#f9c52c", TINTA, 3)
    p.rectangle((300, 798, 539, 821), "#f48934")


def orbit(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#131136")
    acak = Random(47+i)
    for _ in range(135):
        x, y = acak.randrange(540), acak.randrange(960)
        if y < 290 or y > 670 or x < 40 or x > 500:
            bintang(p, x, y, acak.choice([2, 3, 4, 10]), "#a89dfa")
    p.ellipse((68, 128, 470, 238), outline="#8ce9fc", width=9)
    p.ellipse((154, 51, 384, 281), "#fb7597")
    p.chord((154, 51, 384, 281), 196, 339, "#ffd599")
    p.chord((154, 51, 384, 281), 20, 160, "#bc5999")
    p.arc((68, 128, 470, 238), 0, 180, "#8ce9fc", 9)
    p.ellipse((90, 100, 122, 132), "#fffce8")
    judul(p, teks, (43, 318, 497, 644), "#fff7e6", 64)
    for r in range(576, 460, -10):
        warna = "#654bba" if r % 20 == 16 else "#131136"
        p.ellipse((270-r, 1300-r, 270+r, 1300+r), "#261c5b", warna, 3)
    p.ellipse((270-467, 833, 270+467, 1767), "#8ce9fc")


def koran(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#f2ecdc")
    for y, w in [(74, 7), (86, 2), (210, 2), (260, 6), (676, 6), (891, 3)]:
        p.line((33, y, 507, y), "#211e1b", w)
    tulis(p, (270, 143), "HARIAN", 88, "#211e1b", 4)
    tulis(p, (36, 232), "EDISI KELAS", 19, "#211e1b", 1, "lm")
    tulis(p, (504, 232), "PENDIDIKAN", 19, "#a43729", 1, "rm")
    judul(p, teks, (34, 284, 502, 644), "#211e1b", 78, kiri=True, tebal=2)
    p.rectangle((34, 702, 237, 866), "#b8442d")
    p.ellipse((61, 710, 211, 860), outline="#f2ecdc", width=5)
    for d in (24, 54):
        p.ellipse((136-d, 710, 136+d, 860), outline="#f2ecdc", width=3)
        p.ellipse((61, 785-d, 211, 785+d), outline="#f2ecdc", width=3)
    for x in (262, 388):
        for j in range(12):
            p.line((x, 706+14*j, x+(76 if j % 5 == 4 else 116), 706+14*j), "#575449", 5)


def papan(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#153c39", "#b37744", 20)
    p.rectangle((21, 21, 518, 938), outline="#0c2729", width=10)
    for x in range(46, 510, 42):
        p.line((x, 33, x, 927), "#234947")
    for y in range(44, 924, 42):
        p.line((32, y, 508, y), "#234947")
    for x, y, r in [(90, 156, 23), (387, 202, 14), (445, 778, 25), (116, 825, 12)]:
        bintang(p, x, y, r, "#f9d670")
    for r in (0, 5):
        p.ellipse((185+r, 87-r, 341, 243), outline="#c4e3ca", width=3)
    tulis(p, (265, 159), "?", 104, "#f9d670", 2)
    judul(p, teks, (58, 284, 482, 667), "#f8f7dc", 60)
    p.line([(106, 726), (217, 715), (435, 712), (194, 730)], "#f9d670", 4)
    p.rectangle((242, 878, 472, 926), "#132625")
    p.rectangle((242, 844, 472, 883), "#e1a860", "#935538", 4)
    p.rectangle((110, 906, 203, 927), KERTAS)


def struk(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#354deb")
    for x in range(0, 540, 42):
        p.line((x, 0, x, 960), "#5468ef", 2)
    for y in range(0, 960, 42):
        p.line((0, y, 540, y), "#5468ef", 2)
    for d, warna in [(14, "#172783"), (0, "#fffcef")]:
        p.rectangle((38+d, 114+d, 494+d, 835+d), warna)
        for x in range(38+d, 494+d, 24):
            for y, h in [(114+d, -16), (835+d, 16)]:
                p.polygon([(x, y), (x+12, y+h), (x+24, y)], warna)
    tulis(p, (266, 189), "STRUK MINI", 43, TINTA, 2)
    for y in [254, 671]:
        for x in range(66, 460, 22):
            p.line((x, y, x+13, y), TINTA, 3)
    judul(p, teks, (72, 284, 460, 642), TINTA, 56, kiri=True)
    acak = Random(i)
    x = 92
    while x < 438:
        w = acak.randint(1, 7)
        p.rectangle((x, 717, x+w, 777), TINTA)
        x += w + acak.randint(3, 8)


def bioskop(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#270f25")
    for x in range(0, 540, 54):
        p.rectangle((x, 0, x+40, 960), "#631837")
        p.rectangle((x+4, 0, x+17, 960), "#952441")
    for r, warna in [(110, "#ffb752"), (94, "#411427"), (84, "#d22d3c")]:
        p.ellipse((270-r, 209-r, 270+r, 209+r), warna)
    bintang(p, 270, 185, 54, KERTAS)
    p.rounded_rectangle((13, 262, 527, 714), 42, "#621135", "#ffb752", 5)
    p.rounded_rectangle((42, 291, 498, 685), 26, KERTAS, "#ffb752", 5)
    for x in range(54, 500, 36):
        for y in (277, 699):
            p.ellipse((x-6, y-6, x+6, y+6), "#fff896")
    judul(p, teks, (65, 316, 475, 650), "#4b132b", 60, tebal=2)
    for y, warna in [(800, "#341022"), (869, "#190f1e")]:
        for x in range(-60 if y == 800 else 0, 540, 134):
            p.rounded_rectangle((x, y, x+130, y+150), 36, warna, "#ba3951", 4)


def poster(p, teks, i):
    latar, tinta, aksen = [
        ("#1a2143", "#fffaf0", "#ffab68"),
        ("#ffe9bd", "#182044", "#cc4823"),
        ("#bcecca", "#132841", "#245bcc"),
    ][i % 3]
    p.rectangle((0, 0, 540, 960), latar)
    for x in range(35, 485, 94):
        p.pieslice((x, 70, x+224, 294), 90, 270, aksen)
        p.pieslice((x-90, 700, x+134, 924), -90, 90, tinta)
    judul(p, teks, (42, 317, 498, 663), tinta, 76, kiri=True, tebal=2)


def kaset(p, teks, i):
    p.rectangle((0, 0, 540, 960), "#f59fbd")
    for j, warna in enumerate(["#fd7242", "#ffe596", "#47b399", "#5b4fa4"]):
        x = 150+60*j
        p.rectangle((x, 0, x+60, 960), warna)
    p.rounded_rectangle((14, 126, 526, 834), 38, TINTA, "#464562", 8)
    p.rounded_rectangle((38, 158, 502, 724), 24, "#fff4d9")
    p.rounded_rectangle((62, 527, 478, 689), 76, "#36335a", TINTA, 6)
    for x in (149, 391):
        for r, warna in [(58, TINTA), (50, "#f59fbd"), (36, KERTAS), (23, TINTA)]:
            p.ellipse((x-r, 608-r, x+r, 608+r), warna)
        for j in range(6):
            a = j*pi/3+i*.3
            p.line((x+15*cos(a), 608+15*sin(a), x+25*cos(a), 608+25*sin(a)), KERTAS, 7)
    judul(p, teks, (60, 181, 480, 489), TINTA, 58)
    p.polygon([(81, 828), (130, 750), (410, 750), (459, 828)], "#454263")
    for x in (162, 378):
        p.ellipse((x-13, 778, x+13, 804), TINTA)


GAYA = {gaya.__name__: gaya for gaya in (
    piksel, komik, catatan, orbit, koran, papan, struk, bioskop, poster, kaset
)}


def gambar(teks, gaya, indeks):
    from PIL import Image, ImageDraw

    im = Image.new("RGB", (LEBAR, TINGGI))
    GAYA[gaya](ImageDraw.Draw(im), teks, indeks)
    return im


def katalog(teks):
    from PIL import Image, ImageDraw

    im = Image.new("RGB", (1520, 1136), "#10162b")
    pena = ImageDraw.Draw(im)
    for i, nama in enumerate(GAYA):
        x, y = 25 + 300*(i % 5), 20 + 560*(i // 5)
        im.paste(gambar(teks, nama, 0).resize((270, 480), Image.Resampling.LANCZOS), (x, y))
        tulis(pena, (x+135, y+506), nama, 29, "#fff1c7", 1)
    return im


if __name__ == "__main__":
    import json

    root = Path(__file__).resolve().parent
    contoh = json.loads((root / "contoh.json").read_text(encoding="utf-8-sig"))
    katalog(contoh["judul"]).save(root / "docs" / "galeri.png", optimize=True)

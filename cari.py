"""Pencarian terbatas ke Wikipedia Indonesia, hanya atas permintaan pengguna."""

from html import unescape
from http.client import HTTPException
import json
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

WIKI = "https://id.wikipedia.org"


def cari(kata):
    query = urlencode({
        "action": "query", "list": "search", "srsearch": kata, "srnamespace": 0,
        "srlimit": 3, "srprop": "snippet", "format": "json", "formatversion": 2,
    })
    permintaan = Request(f"{WIKI}/w/api.php?{query}", headers={
        "User-Agent": "OBEROVLearn/1.1 (https://github.com/EkoPrasetyoAdiNugroho/OBEROV-Learn) Python-urllib",
    })
    try:
        with urlopen(permintaan, timeout=15) as respons:
            data = json.load(respons)
    except (OSError, HTTPException, ValueError) as exc:
        raise RuntimeError(f"Wikipedia tidak dapat dibaca: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("query"), dict):
        raise ValueError("Wikipedia tidak mengembalikan hasil pencarian yang valid.")
    hasil = data["query"].get("search")
    if not isinstance(hasil, list):
        raise ValueError("Daftar hasil Wikipedia tidak tersedia.")
    if not hasil:
        raise ValueError("Wikipedia tidak menemukan artikel. Coba kata kunci lain.")
    sumber = []
    for i, item in enumerate(hasil[:3], 1):
        if not (isinstance(item, dict) and isinstance(item.get("pageid"), int)
                and isinstance(item.get("title"), str) and item["title"].strip()
                and isinstance(item.get("snippet"), str)):
            raise ValueError("Format artikel Wikipedia tidak lengkap.")
        cuplikan = unescape(re.sub(r"<[^>]+>", "", item["snippet"]))
        sumber.append({
            "id": f"S{i}", "judul": item["title"], "url": f"{WIKI}/?curid={item['pageid']}",
            "cuplikan": " ".join(cuplikan.split())[:400],
        })
    return sumber

#!/usr/bin/env python3
"""Entry for make.fun: Cerita Pendek Terbaik untuk Animasi AI (varian 2).

Writes one original short story in Indonesian to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set). Pure stdlib, deterministic,
no network access.
"""

import os
import sys

STORY = (
    "Setiap malam, seseorang menyelipkan selembar gambar di bawah pintu "
    "toko fotokopi tempat Laras berjaga.\n"
    "\n"
    "Gambar pertama: rumah kecil beratap seng. Gambar kedua: anjing "
    "dengan telinga sebelah terlipat. Gambar ketiga: sepeda beroda kotak.\n"
    "\n"
    "Laras memfotokopi setiap gambar, lalu menempelkan salinannya di kaca "
    "etalase, supaya si pengirim tahu gambarnya sampai.\n"
    "\n"
    "Malam ketujuh, gambarnya adalah dirinya sendiri: Laras duduk di balik "
    "meja, secangkir kopi mengepul di tangannya. Di bawahnya tertulis huruf "
    "miring yang goyah: \u201cTerima kasih sudah menempel.\u201d\n"
)

STORY += (
    "\n"
    "Laras menoleh ke jendela. Di seberang jalan, di bawah lampu toko yang "
    "berkedip, seorang anak lelaki mengangkat tangan. Di tangannya, selembar "
    "kertas kosong.\n"
    "\n"
    "Laras membuka laci, mengambil spidol, dan menulis di kertas itu: "
    "\u201cBesok, gambar apa lagi?\u201d\n"
)


def main() -> int:
    text = STORY
    if not (1 <= len(text) <= 1000):
        print(f"story length {len(text)} out of range 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("story is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Scarica le miniature di BF Companion e salva una versione 32x32 RGBA di ciascuna
# (serve per testare il riconoscimento offline).
import json, urllib.request, io, concurrent.futures as cf
from PIL import Image

SRC = "https://bfcompanion.app"
U = json.load(urllib.request.urlopen(SRC + "/data/units.json"))
ids = list(U.keys())


def one(i):
    try:
        b = urllib.request.urlopen(f"{SRC}/thumbs/u/{i}.webp", timeout=30).read()
        im = Image.open(io.BytesIO(b)).convert("RGBA").resize((32, 32), Image.BILINEAR)
        return i, im.tobytes()
    except Exception:
        return i, None


out, ok = bytearray(), []
with cf.ThreadPoolExecutor(16) as ex:
    for i, raw in ex.map(one, ids):
        if raw:
            ok.append(i)
            out += raw
open("data/thumbs32.bin", "wb").write(out)
json.dump({"ids": ok, "units": U}, open("data/thumbs32.json", "w"))
print(len(ok), "thumbs")

# copia della pagina e dei dati del sito, per studiare il team builder di BF Companion
for name in ["", "data/tags.json", "data/details.json", "data/version.json"]:
    try:
        b = urllib.request.urlopen(f"{SRC}/{name}", timeout=60).read()
        open("data/site_" + (name.replace("/", "_") or "index.html"), "wb").write(b)
    except Exception as e:
        print("skip", name, e)

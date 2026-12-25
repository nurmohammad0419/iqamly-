"""Packs the on-phone text reader for /studio/rates into small numbered pieces, so a slow or broken connection
continues from the last finished piece. Run again only when tesseract.js is updated:

    npm i tesseract.js@6 @tesseract.js-data/eng   (in any scratch folder)
    python3 tools/pack_ocr.py <scratch>/node_modules

Then raise PACK in static/assets/ocr/load.js if the pieces changed, and paste the printed numbers there."""
import gzip, pathlib, shutil, sys
nm = pathlib.Path(sys.argv[1]); out = pathlib.Path(__file__).parent.parent / "static/assets/ocr"
PIECE = 128 * 1024
js = [(nm / "tesseract.js/dist/tesseract.min.js").read_bytes(),
      (nm / "tesseract.js-core/tesseract-core-simd-lstm.wasm.js").read_bytes() + b"\n;" + (nm / "tesseract.js/dist/worker.min.js").read_bytes()]
code = gzip.compress(b"".join(js), 9, mtime=0)
lang = (nm / "@tesseract.js-data/eng/4.0.0_best_int/eng.traineddata.gz").read_bytes()
data = code + lang
p = out / "p1"; shutil.rmtree(p, ignore_errors=True); p.mkdir(parents=True)
n = 0
for i in range(0, len(data), PIECE): (p / f"{n}.bin").write_bytes(data[i:i + PIECE]); n += 1
print(f"SIZE = {len(data)}, PIECES = {n}, CODE = {len(code)}, MAIN = {len(js[0])}")

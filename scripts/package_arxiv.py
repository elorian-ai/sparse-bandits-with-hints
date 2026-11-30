"""Build a clean source ZIP with only the files required to typeset the paper."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "dist"
DEST.mkdir(exist_ok=True)
files = [ROOT / "main.tex", ROOT / "preamble.tex", ROOT / "main.bbl", ROOT / "references.bib"]
files += sorted((ROOT / "sections").glob("*.tex"))
files += sorted((ROOT / "appendices").glob("*.tex"))
files += [ROOT / "figures" / "rate_comparison.pdf"]
for file in files:
    if not file.is_file():
        raise SystemExit(f"Missing required submission file: {file.relative_to(ROOT)}")
archive = DEST / "sparse-bandits-hints-arxiv-source.zip"
with ZipFile(archive, "w", ZIP_DEFLATED) as z:
    for file in files:
        z.write(file, file.relative_to(ROOT).as_posix())
manifest = {file.relative_to(ROOT).as_posix(): hashlib.sha256(file.read_bytes()).hexdigest() for file in files}
(DEST / "source-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
print(archive)
print(f"{len(files)} source files; {archive.stat().st_size} bytes")

"""Build a Pages artifact containing only the two finished editions."""
import json
import re
import shutil
from pathlib import Path

out = Path("_site")
out.mkdir()
chapters = {}
for folder in Path("comics").glob("chapter *"):
    if not re.fullmatch(r"chapter [1-9][0-9]*", folder.name):
        continue
    editions = [folder / lang for lang in ("english", "hindi")]
    if not all((edition / "0.png").is_file() for edition in editions):
        continue
    count = len(list(editions[0].glob("*.png")))
    expected = {f"{n}.png" for n in range(count)}
    for edition in editions:
        if {p.name for p in edition.glob("*.png")} != expected:
            raise ValueError(f"Missing or unmatched pages in {edition}")
        (out / edition).mkdir(parents=True)
        for name in expected:
            shutil.copyfile(edition / name, out / edition / name)
    chapters[folder.name.split()[1]] = count

if not chapters:
    raise ValueError("No bilingual chapters found")
html = Path("index.html").read_text()
html, changes = re.subn(r"const chapters = .*?;", f"const chapters = {json.dumps(chapters)};", html)
if changes != 1:
    raise ValueError("Missing chapter list")
(out / "index.html").write_text(html)

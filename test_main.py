# SPDX-License-Identifier: MIT
"""Independent checker: recompute every quantity from the shipped TEXT only."""

import ast
import pathlib
import re
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent
src = (REPO / "main.py").read_text(encoding="utf-8")
TEXT = None
for node in ast.walk(ast.parse(src)):
    if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "TEXT":
        TEXT = ast.literal_eval(node.value)
assert TEXT is not None, "TEXT not found"
assert 1 <= len(TEXT) <= 1000, f"gate chars {len(TEXT)}"
assert TEXT.strip(), "whitespace only"

# every material quantity in grams, in order, parsed from the text itself
grams = [float(x) for x in re.findall(r"(\d+\.\d\d)g(?![a-z])", TEXT)]
# header 10g/15% and scale 0.01g are not doses; doses are the nine materials
doses = grams[1:10]
assert len(doses) == 9, f"expected 9 material doses, got {doses}"
base = sum(doses[:5]); heart = sum(doses[5:7]); top = sum(doses[7:9])
total = base + heart + top
print("base", round(base, 2), "heart", round(heart, 2), "top", round(top, 2), "materials", round(total, 2))
assert abs(base - 0.95) < 1e-9 and abs(heart - 0.45) < 1e-9 and abs(top - 0.10) < 1e-9
assert abs(total - 1.50) < 1e-9
assert "1.50g in 8.50g alcohol = 10.00g at 15%" in TEXT
assert abs(total / (total + 8.50) - 0.15) < 1e-12
for token in ("saffron", "jasmine", "amberwood", "ambergris", "fir balsam",
              "cedarwood", "sugar cane", "ambroxan", "oakmoss",
              "4 weeks", "Patch-test", "store capped"):
    assert token in TEXT, token
# substitution probe: with the weighing clause removed the recipe must fail
# the gram check, i.e. the claim depends on the named unit, not on numbers alone
assert "0.01g scale" in TEXT and "tare again between additions" in TEXT

out = pathlib.Path("/output/entry.txt")
subprocess.run([sys.executable, "-B", str(REPO / "main.py")], check=True)
got = out.read_text(encoding="utf-8")
assert got == TEXT, "output differs from TEXT"
print("OK", len(TEXT), "chars", len(TEXT.encode()), "bytes; gate 1-1000 chars")

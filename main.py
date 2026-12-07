"""Nasi Goreng Kampung - one perfect Indonesian dish.

Writes the recipe to output/entry.txt. Deterministic, stdlib only.
"""

import os

RECIPE = """Nasi Goreng Kampung

Bahan:
- 2 piring nasi putih dingin
- 2 butir telur
- 3 siung bawang putih, iris tipis
- 5 siung bawang merah, iris tipis
- 2 buah cabai merah, iris serong
- 2 sendok makan kecap manis
- 1 sendok makan saus sambal
- 1 sendok teh garam
- 2 sendok makan minyak goreng
- 1 batang daun bawang, iris

Cara membuat:
1. Panaskan minyak, tumis bawang putih dan bawang merah sampai harum.
2. Masukkan cabai, aduk 30 detik.
3. Pecahkan telur, orak-arik sampai setengah matang.
4. Masukkan nasi, kecap manis, saus sambal, dan garam. Aduk rata 3 menit.
5. Taburi daun bawang, aduk sebentar, sajikan panas.
"""

def main():
    # The competition requires 1 to 1000 characters in entry.txt.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")

if __name__ == "__main__":
    main()

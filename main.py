"""Nasi Goreng Kampung - one perfect Indonesian dish.

Writes the recipe to entry.txt. Deterministic, stdlib only.

The output folder is resolved in this order:
  1. MAKEFUN_OUTPUT_DIR, when set.
  2. The shared /output folder, when it exists and is writable.
  3. An "output" folder next to this file (local runs).

The program never creates folders under its own location in the
grading sandbox: the sandbox copy of this file lives in a read-only
directory, so the fallback in step 3 only applies locally.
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

SHARED_OUTPUT_DIR = "/output"


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir, True
    if os.path.isdir(SHARED_OUTPUT_DIR) and os.access(SHARED_OUTPUT_DIR, os.W_OK):
        return SHARED_OUTPUT_DIR, False
    local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    return local_dir, True


def main():
    # The shared /output folder is managed by the grader; this program
    # only writes its own entry.txt inside it, never touches the folder.
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    out_dir, may_create = resolve_output_dir()
    if may_create:
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()

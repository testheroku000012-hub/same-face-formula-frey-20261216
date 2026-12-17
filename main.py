#!/usr/bin/env python3
"""One Formula, Same Face: write the reusable image formula to /output/entry.txt."""
import os

ENTRY = """Paste ANCHOR verbatim, change only [slots].
ANCHOR: Mara Voss,61,ferry mechanic; oblong square jaw; deep-set eyes,gap=1 eye-width; straight brows,scar thru left; long nose,wide nostrils; thin lips,left corner lower; olive skin,pores+sun-lines,unsmoothed; low hairline,grey center-part hair; mole 4 o'clock,right cheek; no lookalike/de-aging.
LOCK: 35mm photo,fine grain,matte; #2E3B3A/#C98A4B/#E8DCC8; key 3200K 45°L,rim 5600K behind-R,fill 1:4,contrast.
TEMPLATE: [ANCHOR]+[LOCK] [pose=¾ chin-level][wardrobe=oiled jacket][camera=50mm f/2.8][scene=dawn dock]
SCENES (same anchor+light): 1 dawn dock,wrench,mist; 2 night market,laughing,steam,apron; 3 engine-room profile,gauge,sweat.
CHECK→FIX: eye-gap=1 width?→'wide-set'; mole+scar?→repeat markers; pores/lines gone?→'no beauty filter'; 5 fingers,short nails?→'hands in pockets'; key L/rim R?→swap angles; 3 hexes? creep→'no blue/red'; not plastic?→'matte fine grain'.
REUSE: swap ANCHOR for any character; lock/slots/checklist stay."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()

"""The World Today — Saturday 28 November 2026.

Entry for the make.fun bounty news-image-20261128 ("Sum up 28 November's
world news in one image"). The entry image is a vintage newspaper front
page with eight panels, one per story:

1. Blast beside Afghan school in Kunar — 7 pupils killed, nearly 100 hurt.
2. Drone war escalates — Russia claims 1,246 drones downed; Kyiv offers a Black Sea ceasefire.
3. Taiwan votes — local polls and nuclear referendum held under Chinese pressure.
4. Victoria turns blue — Labor loses after 12 years; Jess Wilson to lead.
5. Two MSF staff killed — Israeli strike in Gaza City, charity says.
6. Missile over Riyadh — Saudi defences stop a Houthi cruise missile.
7. Cult leader guilty — Kenya: Paul Mackenzie convicted over 123 deaths.
8. Germany passes record budget — Bundestag approves EUR 556bn for 2027.

This script copies entry.png byte-for-byte to /output/entry.png and
verifies the copy size matches the source.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


def main() -> None:
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    os.chmod(DEST, 0o644)
    src_size = os.path.getsize(SOURCE)
    dst_size = os.path.getsize(DEST)
    if src_size != dst_size:
        raise SystemExit(
            f"size mismatch: source {src_size} bytes, copy {dst_size} bytes"
        )
    print(f"copied entry.png ({src_size} bytes) to {DEST}")


if __name__ == "__main__":
    main()

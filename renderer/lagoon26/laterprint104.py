"""Replay the first three minutes in the photograph beside the cat.

Each page is a 960 × 960 PNG with its final framing and exposure. The
renderer reads the four archives directly. Run this file to verify the
original sequence after downloading or copying the project.
"""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile


FOLIO = Path(__file__).resolve().with_name("folio")
COUNT = 249
PER_VOLUME = 64
SEQUENCE_SHA256 = "ea80874cb662f3425387d7874133cddae88d3f6e644bd157acc30c8fea2a4b7c"


class Album:
    def read(self, name):
        """Return the encoded page requested by yearbook.frame."""
        index = int(name)
        if not 0 <= index < COUNT:
            raise IndexError(index)
        first = index // PER_VOLUME * PER_VOLUME
        last = min(first + PER_VOLUME, COUNT) - 1
        with ZipFile(FOLIO / f"photos-{first:03d}-{last:03d}.zip") as volume:
            return volume.read(f"{index:03d}.png")


def turn():
    return Album()


def install():
    import yearbook

    yearbook.frame.cache_clear()
    yearbook.reel = turn


if __name__ == "__main__":
    album = turn()
    digest = sha256()
    for i in range(COUNT):
        digest.update(album.read(str(i)))
    if digest.hexdigest() != SEQUENCE_SHA256:
        raise SystemExit("The photo sequence differs from the original release.")
    print(f"Verified all {COUNT} photographs in playback order.")

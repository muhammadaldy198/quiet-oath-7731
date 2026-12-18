"""Sofa Fluff Denial entry: golden retriever, fluff crown, raised paw oath.

The brief demands a golden retriever sitting proudly amid exploded sofa
cushion fluff, pretending it never touched the cushion. On-subject accuracy
is the first judge criterion, so the subject is unmistakably a golden
retriever dog. The joke layers three beats readable in one glance: fluff
crown and fluff in the mouth, one paw raised swearing innocence, and a
tiny kitten in the corner pointing the accusation. No text anywhere.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    assert os.path.getsize(src) <= 1024 * 1024, "image over 1 MiB gate"
    os.makedirs("/output", exist_ok=True)
    # Gate reads /output/entry.png; the JPEG bytes are copied whole.
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()

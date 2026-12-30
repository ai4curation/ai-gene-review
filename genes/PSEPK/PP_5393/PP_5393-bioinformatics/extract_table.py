"""Print the PP_5393 data from van Duuren, chapter 2, Table 3 (printed page 39)."""
import argparse
from pathlib import Path

import pymupdf


def excerpt(pdf):
    with pymupdf.open(pdf) as document:
        page = document[39]
        blocks = [" ".join(block[4].split()) for block in page.get_text("blocks")]
    caption = next(text for text in blocks if text.startswith("Table 3. Proteomics data"))
    measurements = next(text for text in blocks if text.startswith("3/4 ") and "PP_5393 " in text)
    entry = measurements.split("PP_5393 ", 1)[1].split(" PP_", 1)[0]
    protein, fold_change, score = entry.rsplit(" ", 2)
    print("Source: https://edepot.wur.nl/176647#page=40")
    print(caption[caption.index("Comparison 3:"):])
    print("Comparison\tLocus ID\tProtein name\tFold change\tMOWSE score")
    print("\t".join(["3/4", "PP_5393", protein, fold_change, score]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="PDF from Wageningen eDepot record 176647")
    excerpt(parser.parse_args().pdf)

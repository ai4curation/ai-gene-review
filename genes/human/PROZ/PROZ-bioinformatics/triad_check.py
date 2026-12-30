"""Locate the catalytic-triad-equivalent positions of human protein Z (PROZ).

UniProt's CAUTION for PROZ states it "has lost two of the essential catalytic
residues and therefore lacks protease activity" but does not say which. This
script answers that by aligning the PROZ peptidase S1 domain against its closest
annotated paralogue, coagulation factor X (F10, P00742), whose catalytic triad is
annotated with ACT_SITE features, and reading off what PROZ carries at the
aligned columns.

Inputs are the UniProt flat files already committed in the gene folders; nothing
is fetched and no result is hardcoded. Run:  python triad_check.py
"""
import re
import pathlib
from Bio import Align

HERE = pathlib.Path(__file__).resolve()
GENES = HERE.parents[3]


def sequence(acc_path: pathlib.Path) -> str:
    """Return the amino-acid sequence from a UniProt flat file."""
    text = acc_path.read_text()
    match = re.search(r"(?ms)^SQ\s+SEQUENCE.*?\n(.*?)\n//", text)
    if not match:
        raise ValueError(f"no SQ block in {acc_path}")
    return re.sub(r"[^A-Z]", "", match.group(1))


def act_sites(acc_path: pathlib.Path) -> list[int]:
    """Return 1-based ACT_SITE positions from a UniProt flat file."""
    return [int(m) for m in re.findall(r"(?m)^FT\s+ACT_SITE\s+(\d+)\s*$", acc_path.read_text())]


def main() -> None:
    proz_file = GENES / "human" / "PROZ" / "PROZ-uniprot.txt"
    f10_file = GENES / "human" / "F10" / "F10-uniprot.txt"
    proz, f10 = sequence(proz_file), sequence(f10_file)
    triad = act_sites(f10_file)
    print(f"PROZ length: {len(proz)}")
    print(f"F10  length: {len(f10)}; annotated ACT_SITE positions: {triad}")
    if len(triad) != 3:
        print("WARNING: expected three ACT_SITE features on F10; got "
              f"{len(triad)}. Reporting what was found rather than assuming.")

    aligner = Align.PairwiseAligner(scoring="blastp", mode="global")
    aln = aligner.align(f10, proz)[0]
    # aligned blocks: [[(f10_start, f10_end), ...], [(proz_start, proz_end), ...]]
    blocks = list(zip(aln.aligned[0], aln.aligned[1]))
    print(f"alignment score: {aln.score:.0f}; aligned blocks: {len(blocks)}")

    print("\nF10 triad position -> PROZ equivalent")
    for pos in triad:
        idx = pos - 1  # 0-based
        mapped = None
        for (fs, fe), (ps, pe) in blocks:
            if fs <= idx < fe:
                mapped = ps + (idx - fs)
                break
        f10_aa = f10[idx]
        if mapped is None:
            print(f"  F10 {f10_aa}{pos}: no aligned PROZ column (gap)")
        else:
            print(f"  F10 {f10_aa}{pos}: PROZ {proz[mapped]}{mapped + 1}")


if __name__ == "__main__":
    main()

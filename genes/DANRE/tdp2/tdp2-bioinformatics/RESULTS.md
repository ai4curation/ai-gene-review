# tdp2 bioinformatics results

| script | output | question |
|---|---|---|
| `morpholino_map.py` | `morpholino_map_output.md` | where each published tdp2a/tdp2b morpholino binds |

All numbers below come from that script, which queries Ensembl live (GRCz11 at the
time of writing), so reruns against later releases may differ. Morpholino sequences
are taken verbatim from ZFIN's `Morpholinos.txt` download.

## Why this was done

Ten GO annotations on tdp2b (gastrulation, convergent extension, left-right
symmetry, negative regulation of TGF-beta receptor signalling) are IMP rows from
Esguerra et al. 2007 (PMID:18039968), made with three morpholinos. Anticevic et al.
2024 (PMID:39228401) injected a different morpholino, saw no gross phenotype, and
concluded that the 2007 reagents were design-flawed and their phenotypes
non-specific. That conclusion is the sole basis on which this review previously
removed all ten rows, so the reagents were placed on the transcripts directly.

## Morpholino positions on tdp2b (ENSDARG00000035954, canonical ENSDART00000103612)

The canonical transcript is 1727 nt with the annotated start codon at cDNA 278 and
the first exon ending at cDNA 433.

| morpholino | ZFIN id | study | mismatches | cDNA | relative to start codon | note |
|---|---|---|---|---|---|---|
| MO1-tdp2b | ZDB-MRPHLNO-080307-1 | PMID:18039968 | 0 | 419-443 | +141 | spans the exon1/exon2 junction |
| MO2-tdp2b | ZDB-MRPHLNO-080309-1 | PMID:18039968 | 0 | 365-389 | +87 | inside the coding sequence |
| MO3-tdp2b | ZDB-MRPHLNO-080309-2 | PMID:18039968 | 0 | 278-302 | +0 | sits exactly on the start codon |
| MO4-tdp2b | ZDB-MRPHLNO-250225-2 | PMID:39228401 | 0 | 251-275 | -27 | 5' UTR, immediately upstream |

All four are perfect matches to tdp2b and have at least nine mismatches to tdp2a, so
none of them is expected to cross-react with the paralog. The tdp2a reagent of
PMID:39228401 (MO1-tdp2a, ZDB-MRPHLNO-250225-1) matches neither spliced cDNA, which
is expected: that study describes it as targeting the exon3-intron3 boundary, and an
intron-spanning oligo cannot match a spliced transcript.

## What this does and does not support

Two of the three criticisms in PMID:39228401 are confirmed by the mapping. MO1 lies
across an exon-exon junction of the mature message rather than at a splice site, so
it cannot block splicing, and MO2 lies 87 nt into the coding sequence, further from
the start codon than translation-blocking oligos are normally placed.

The third reagent is not covered by that argument. PMID:39228401 discusses two
morpholinos, while ZFIN records three for PMID:18039968, and the one left out,
MO3-tdp2b, is positioned exactly on the annotated start codon, which is the
canonical position for a translation-blocking morpholino. Two of the ten GO rows
(GO:0007368 and GO:0007369, both with ZFIN:ZDB-MRPHLNO-080309-2 in WITH/FROM) rest
on MO3 alone, and four more pair MO1 with MO2.

This analysis places the reagents; it does not measure knockdown, and it cannot say
whether any of the 2007 phenotypes is real. The full text of PMID:18039968 could not
be retrieved here, so the figures that bear on reagent validation were read only as
the figure legends hosted on the ZFIN publication record (ZDB-PUB-071129-9): a
western blot of HA-tagged Ttrap knocked down by MO1 and MO2 together
(ZDB-FIG-071227-23), and a rescue experiment in which a T88A/T92A TTRAP mutant is
described as incapable of rescuing the morpholino defects (ZDB-FIG-071227-18).

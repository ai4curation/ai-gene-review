# PGA45 manual curation notes

## Fetch and source status

`just fetch-gene CANAL PGA45` created a six-row review stub: two CGD
`GO_REF:0000015` ND root rows for molecular function and biological process,
one UniProtKB-SubCell plasma-membrane IEA row, a CGD extracellular-region row
from Sorgo et al. 2010, and CGD cell-surface and yeast-form cell-wall rows
from Castillo et al. 2008.

The fetched Q5AA33 UniProt record has no PANTHER cross-reference. It identifies
Pga45 as a predicted secretory, GPI-anchored protein with a signal peptide at
residues 1-17, a predicted GPI-anchor amidated glycine at residue 441, and the
Candida PGA45-family signatures `InterPro; IPR063250; PGA45_C`, `Pfam;
PF29143; PGA45_C` and `Pfam; PF29144; PGA45_N`.

## Literature search

On 2026-12-09, a PubMed title/abstract search for PGA45/Q5AA33/ORF aliases and
Candida albicans returned only the 2019 Shih chitosan/SAGA expression paper as
a direct PGA45 abstract hit; local exact-string searches found only proteomics
or expression contexts and no PGA45 mutant, biochemical or ligand-binding
paper.

UniProt cites Enjalbert et al. 2006 and Bonhomme et al. 2011 for induction
notes, and both are cached locally. The Enjalbert full text and the Bonhomme
abstract do not identify PGA45 by name in the cached text, so the UniProt
induction block is treated as expression context only rather than evidence for
a PGA45 biological-process annotation.

## Castillo et al. 2008

The cached `PMID:18712765` record is abstract-only. The abstract confirms that
Castillo et al. analyzed C. albicans cell-wall proteins by LC-MS from
HF-pyridine material and whole SDS-extracted walls and compared blastospore and
mycelial walls.

Manual inspection of the full-text Table 2 found the Pga45 row as `Pga45
Unknown function YSGALSQILQDLEK 351-364 3 75`. Sample 3 is a whole-wall,
yeast-form SDS extraction, so the table supports the existing yeast-form wall
and surface rows but not a hyphal-cell-wall row.

## Sorgo et al. 2010

The cached `PMID:20641015` record is abstract-only. The abstract confirms that
Sorgo et al. used LC-MS/MS to identify proteins in C. albicans growth media
under conditions that differed in pH, temperature and GlcNAc-induced hyphal
growth.

Manual inspection of the full-text Table 2 found the Pga45 row among
wall-related proteins, `Pga45 GPI-WP, unknown 0 0.4 0.3 0.2 0.4`, indicating
low-level release into growth medium under each of the four tested conditions.
The authors interpreted many proteins in the secretome as wall-related proteins
that were probably released accidentally from walls.

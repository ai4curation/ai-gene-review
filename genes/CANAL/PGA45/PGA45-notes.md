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
Candida albicans returned PMID:30972050, the 2019 Shih chitosan/SAGA expression
paper, as the only direct PGA45 abstract hit; local exact-string searches found
only proteomics or expression contexts and no PGA45 mutant, biochemical or
ligand-binding paper.

Shih et al. 2019 assayed PGA45 only as an Ada2-regulated and
chitosan-repressed transcript. The paper did not assay a pga45 mutant or a
Pga45 molecular activity. Supplementary Table S4 recorded 11 significant
cell-surface mutant hits from the 186 cell-surface mutants screened with
chitosan; PGA45 was not among the hits named in the paper text, which selected
ADA2 rather than a PGA45 mutant for follow-up.

UniProt cites Garcia-Sanchez et al. 2005 (PMID:15814841), Enjalbert et al. 2006
(PMID:16339080), Bruno et al. 2006 (PMID:16552442), and Bonhomme et al. 2011
(PMID:21414038) for induction notes. The Garcia-Sanchez and Bonhomme local
caches are abstract-only; the Bruno and Enjalbert full-text caches do not expose
a PGA45-specific main-text sentence. The UniProt induction block is therefore
treated as expression context only rather than evidence for a PGA45
biological-process annotation.

## Castillo et al. 2008

The cached `PMID:18712765` record is abstract-only. The abstract confirms that
Castillo et al. analyzed C. albicans cell-wall proteins by LC-MS from
HF-pyridine material and whole SDS-extracted walls and compared blastospore and
mycelial walls.

Manual inspection of Table 2 in the public Proteomics PDF mirror at the
Instituto de Salud Carlos III Repisalud repository found the Pga45 row as
`Pga45 Unknown function YSGALSQILQDLEK 351-364 3 75`. Sample 3 is a whole-wall,
yeast-form SDS extraction by the sample-to-condition mapping in Table 1, so the
table supports the existing yeast-form wall and surface rows but not a
hyphal-cell-wall row. The recovered peptide, `YSGALSQILQDLEK`, maps to residues
352-365 in current Q5AA33 sequence version 2; the 351-364 table coordinates
therefore reflect the pre-2017 Q5AA33 sequence.

## Sorgo et al. 2010

The cached `PMID:20641015` record is abstract-only. The abstract confirms that
Sorgo et al. used LC-MS/MS to identify proteins in C. albicans growth media
under conditions that differed in pH, temperature and GlcNAc-induced hyphal
growth.

Manual inspection of Table 2 in the UvA-DARE University of Amsterdam PDF found
the Pga45 row among wall-related proteins, `Pga45 GPI-WP, unknown 0 0.4 0.3
0.2 0.4`. The leading 0 is the Table 2 "No. of PP" column, not a fifth medium.
The four mean peptide-identification columns map through Table 1 to pH 7.4 at
37 C yeast+hyphae, pH 7.4 at 37 C plus GlcNAc hyphae, pH 7.4 at 30 C yeast,
and pH 4 at 37 C yeast samples, indicating low-level release into growth medium
under each of the four condition-specific columns. The abstract named seven
other proteins, not Pga45, as consistently present under all tested conditions.
The authors interpreted many proteins in the secretome as wall-related proteins
that were probably released accidentally from walls.

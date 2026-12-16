# PGA30 manual curation notes

## Fetch and source status

`just fetch-gene CANAL PGA30` created the PGA30 review stub with six GOA rows:
two CGD `ND` root rows, three CGD `PMID:18712765` direct localization rows
for cell surface, yeast-form cell wall and hyphal cell wall, and one
UniProtKB-SubCell `membrane` IEA.

The fetched Q5A5U6 UniProt record has no PANTHER cross-reference. It identifies
Pga30 as a predicted secretory, GPI-anchored SRP1/TIP1/PGA-family cell-wall
precursor with `InterPro; IPR063437; PGA` and `Pfam; PF29361; PGA`.

Provider deep research was unavailable for PGA30 in this child checkout:
`just deep-research CANAL PGA30 --provider perplexity` failed because
Perplexity was not an installed provider, so this review used manual source
checking instead.

## Literature search

On 2026-12-08, a PubMed title/abstract search for `"PGA30"[Title/Abstract] OR
"LDG6"[Title/Abstract] OR "Q5A5U6"[Title/Abstract] OR
"CaO19.12763"[Title/Abstract] OR "CaO19.5303"[Title/Abstract] OR
"C4_04070C_A"[Title/Abstract]` returned no Candida albicans PGA30 mutant,
biochemical or functional paper. The `PGA30` and `LDG6` search strings returned
PMID:39161347, a human-gait false positive; PMID:33921809, a
Candida parapsilosis Pga30-homolog wall-proteome paper; and PMID:11154436 and
PMID:11053391, which describe unrelated Porphyromonas gingivalis loci named
Pga30.

## Castillo et al. 2008

The cached `PMID:18712765` record is abstract-only. The abstract confirms that
Castillo et al. analyzed C. albicans cell-wall proteins by LC-MS from
HF-pyridine material and whole SDS-extracted walls and compared blastospore and
mycelial walls.

Manual inspection of a public Proteomics PDF mirror at the Instituto de Salud
Carlos III Repisalud repository found the Pga30 row in Castillo et al. Table 2.
The row lists the Pga30 peptide DSFAVVTNGGEGSIPFK as residues 133-149 and
assigns it to extraction samples 3, 7, 9 and 10, which Table 1 defines as
whole yeast-form walls, HF-pyridine yeast-form walls, HF-pyridine mycelial
walls and trypsin-shaved yeast-form walls.

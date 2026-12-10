# PGA1 manual curation notes

## Fetch and source status

`just fetch-gene CANAL PGA1` created a nine-row review stub: a CGD
`GO_REF:0000015` molecular-function ND row, a UniProtKB-SubCell plasma-membrane
IEA row, an InterPro2GO KRE1-family `GO:0031505` row, and six CGD IMP rows from
Hashash et al. 2011 for cell-wall organization, adhesion, biofilm formation and
filamentation.

The fetched Q5ACL7 UniProt record has no PANTHER cross-reference. It records
PGA1 as the synonym KRE102, as ordered locus `CAALFM_CR10480WA` and ORF
`CaO19.7625`, and predicts a secretory precursor with signal peptide residues
1-19, mature chain residues 20-100, a removed C-terminal propeptide at residues
101-132 and a GPI-anchor amidated asparagine at residue 100.

`just deep-research CANAL PGA1 --provider perplexity` failed because this
checkout's available provider set only included `claude_code`, so no provider
deep-research file was generated for PGA1. These manual notes record the
literature search instead.

## Literature search

On 2026-12-09, a PubMed title/abstract search for PGA1/Pga1 and C. albicans
found Hashash et al. 2011 and Awad et al. 2018; local exact-string searches for
Q5ACL7, KRE102, CaO19.7625, CAALFM_CR10480WA, CR_10480W_A and Pga1 found no
additional PGA1 biochemical, ligand-binding or localization papers.

## Hashash et al. 2011

The cached Hashash et al. 2011 record, PMID:20406396, is abstract-only. The
abstract states that the study created a homozygous pga1 null strain and
compared it with the parental strain. It reports lower oxidative-stress
tolerance, increased Calcofluor white susceptibility with a 40% drop in
cell-wall chitin, a 50% reduction in adhesion, a 33% reduction in biofilm
formation, a slight virulence reduction, and overfilamentation on both liquid
and solid media.

The abstract supports fungal-type cell wall organization and the signed
negative-regulation filamentation row directly. Its adhesion and biofilm
sentences support those CGD rows as real phenotypes, but the cached abstract
does not name the exact host-cell adhesion substrate or expose the full biofilm
assay. The host-adhesion row is therefore retained by deferring to CGD's
full-text IMP curation rather than by claiming the cached abstract alone
specifies the assay. The oxidative-stress tolerance defect is not curated as a
new GO oxidative-stress term because the accessible text does not show whether
Pga1 directly participates in reactive-oxygen defense or whether the phenotype
is secondary to the mutant's wall and surface-protein defects.

## Awad et al. 2018

Awad et al. 2018, PMID:29928583, followed up the pga1 mutant by extracting
wall/surface proteins from wild-type and pga1 null strains grown under
filamentous and nonfilamentous conditions and identifying peptides by
MALDI-TOF/TOF and BLAST. The paper reported many wall/surface proteins in
wild-type extracts that were not detected from the pga1 null strain and
interpreted the result as a defective, altered wall proteome.

The proteomics paper reinforces a cell-surface defect in pga1 cells but is not
a localization assay for Pga1 itself and does not identify a direct molecular
activity. Its own Discussion cautions that failure to detect a protein in one
sample "does not necessarily imply the protein is absent", so the result is
used here only as broad cell-envelope context.

# PIMMS2 Notes

## Deep Research

`just deep-research-falcon PLABA PIMMS2 --fallback perplexity-lite` could not
run in this checkout because neither `falcon` nor `perplexity-lite` was an
available provider. I therefore reviewed the fetched Swiss-Prot record and the
cached PIMMS2/SOPT primary papers directly.

## PMID:28559405

Ukegbu et al. named PBANKA_1106900 `PIMMS2` and found that it is transcribed
only in mosquito-midgut stages and accumulates in mature ookinetes. Anti-PIMMS2
staining of fixed parasites was strong at the ookinete surface only after Triton
permeabilization, and the approximately 100 kDa band partitioned into the
Triton-soluble fraction, supporting a membrane/surface location with the
subtilisin-like domain on the internal side of the ookinete surface.

The knockout data put PIMMS2 after normal gametogenesis, ookinete conversion and
motility. PIMMS2-disrupted parasites formed fewer oocysts in Anopheles gambiae
and Anopheles stephensi, and in the L3-5 A. gambiae melanization assay produced
fewer epithelial-traversal events, so the phenotype is a failure to traverse the
midgut epithelium efficiently rather than a failure to mature or move.

The S8/subtilisin-like assignment is structural rather than biochemical. The
predicted domain resembles the P. vivax SUB1 catalytic domain, and a triple
mutation of the aspartate, histidine and serine residues that align with the
subtilase catalytic triad only partially complements the knockout. However, the
canonical HGT and GTS motifs are missing, the authors call PIMMS2 a potential
pseudoenzyme, and the Discussion says that the sequence discrepancies preclude
inference of a PIMMS2 enzymatic function.

## PMID:29873127

The SOPT paper is cached as an abstract-only record, so review text quotes only
the abstract. The abstract identifies P. falciparum SOPT as a PIMMS2 ortholog
with a predicted non-canonical subtilisin-like fold and reports a conserved
loss-of-function phenotype: SOPT/PIMMS2 disruption reduces oocyst and sporozoite
formation in mosquitoes without detectably blocking asexual growth, sexual
development or ookinete formation.

## PANTHER And PAINT

`just fetch-gene PLABA PIMMS2` reported no PANTHER family, the cached
Swiss-Prot record has no `DR   PANTHER` cross-reference, and `just paint-losses
PLABA PIMMS2` reported:

> No PANTHER family in PIMMS2-uniprot.txt; losses not checked.

There is no current PANTHER family that could propagate an IBA row to PIMMS2
even if the P. berghei PAINT terminal-export gap were fixed. A future family
covering Plasmodium PIMMS2/SOPT orthologs should not assert
serine-type endopeptidase activity without a substrate or direct activity assay;
the current evidence supports an ookinete membrane protein required for
efficient mosquito-midgut traversal, with the molecular activity still dark.

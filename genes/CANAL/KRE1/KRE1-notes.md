# KRE1 manual curation notes

## Evidence triage

`just fetch-gene CANAL KRE1 --no-fetch-titles` seeded four current GOA rows: a CGD MF ND row, a UniProt SubCell plasma-membrane IEA row, a CGD IGI row to `(1->6)-beta-D-glucan biosynthetic process` from PMID:1938890, and an InterPro2GO row to fungal-type cell wall organization from the Kre1 family signature.

Publication caching retrieved PMID:1938890 as abstract-only because the PMC full text is a scanned article. No PANTHER family or PAINT IBA rows were present in the UniProt flat file.

Automated deep research failed because the Falcon and Perplexity wrappers require the unavailable `agentapi` provider stack. I therefore used the cached Boone et al. abstract, the UniProt flat file, existing local C. albicans cell-wall reviews, and a manual PubMed title/abstract search for `(KRE1 OR CaKRE1 OR CR_03790C_A OR CaO19.11855 OR CAL0000185859 OR P0CY22) AND Candida`. The PubMed search found 10 title/abstract hits; apart from the cached Boone et al. KRE1 cloning paper, the hits were biofilm-expression or Candida glabrata studies that did not define C. albicans Kre1's molecular activity.

## Decisions

PMID:1938890 cloned `canKRE1` by complementation of an S. cerevisiae `kre1` mutation, restoring K1 killer toxin sensitivity in the heterologous yeast assay. Because S. cerevisiae `kre1` mutants have structurally altered cell wall beta-1,6-glucan, the complementation result is enough to keep the CGD `(1->6)-beta-D-glucan biosynthetic process` row for C. albicans KRE1.

The Boone et al. abstract does not identify a catalytic activity for Kre1. UniProt's by-similarity FUNCTION comment hypothesizes addition of linear 1,6-linked Glc side chains to branched glucan, and its sequence features are a signal peptide, a predicted N-linked glycosylation site, a C-terminal hydrophobic tract, and KRE1-family membership. Together these point to a small secretory/GPI-anchored cell-surface protein but not to a C. albicans-defined glucosyltransferase, glucan-binding, or other molecular activity.

UniProt infers a GPI-anchored cell-membrane and cell-wall localization from the KRE1-family precursor topology. In the absence of a C. albicans localization assay, this supports the current plasma-membrane row as a topology/homology inference rather than direct experimental evidence.

# ERBB4 curation notes

## Search scope

No provider deep-research file was generated for this review. Literature was read from the
publications cached for this gene's GOA rows (abstracts for most; full text where the cache
holds it), plus the UniProt record Q15303. The papers behind every experimental and TAS row
were read at abstract level or better. I did not run open web searches; claims below are
limited to what these sources state.

## Identity and architecture

- HER4/ERBB4 is the fourth EGFR-family receptor: a 180-kDa single-pass transmembrane tyrosine
  kinase [source: PMID:8383326 "The HER4/erbB4 gene encodes a 180-kDa transmembrane tyrosine kinase (HER4/p180erbB4)"].
- Splice variants: juxtamembrane JM-A/JM-B (JM-A is cleavable by ADAM17) and cytoplasmic
  CYT-1/CYT-2 (CYT-2 lacks the PI3K-binding Tyr1056 site) [source: PMID:10353604 "one of the ErbB4 isoforms (ErbB4 CYT-2) lacked a 16 amino acid sequence including a putative PI3-K binding site"].
- Kinase activation uses the same asymmetric dimer as EGFR [source: PMID:18334220 "Active ErbB4 kinase adopts an asymmetric dimer conformation essentially identical to that observed to be important for activation of the EGF receptor/ErbB1 kinase."].

## Ligands (receptor-term decisions)

- Neuregulins are the main ligands: NRG1 [source: PMID:10353604 "NRG-1 bound to and stimulated equivalent tyrosine phosphorylation of both isoforms."],
  NRG2-beta, NRG3, NRG4 [source: PMID:12466964 "Neuregulin2beta, but not Neuregulin2alpha, stimulates ErbB4 tyrosine phosphorylation and coupling to biological responses."];
  [source: PMID:9275162 "NRG3 binds to ErbB4 expressed on cells and stimulates tyrosine phosphorylation of this receptor."];
  [source: PMID:10348342 "Here we characterize a fourth neuregulin, NRG-4, that acts through ErbB-4."].
- ERBB4 also binds some EGFR ligands: HB-EGF [source: PMID:9135143 "HB-EGF binds to NIH 3T3 cells overexpressing either HER1 or HER4 alone, but not HER2 or HER3 alone."]
  and epiregulin [source: PMID:9419975 "Our findings indicate that ErbB-4 and EGFR are receptors for epiregulin"]; UniProt adds BTC.
  EGF itself does not bind ERBB4 [source: PMID:9135143 "EGF which binds to HER1, but not to HER4"].
- GO:0038131 neuregulin receptor activity is the ligand-named term that fits ERBB4's main
  ligands. In the GO snapshot used here it is_a GO:0004888 transmembrane signaling receptor
  activity only, not GO:0004714, so ERBB4 needs both terms.
- GO:0005006 epidermal growth factor receptor activity is defined as combining with an EGFR
  ligand; ERBB4 does bind HB-EGF, EREG and BTC, so the term is literally true, but it is is_a
  GO:0004714 and part_of GO:0007173, which GO defines as ERBB1-initiated signalling. Kept as
  non-core, with a question about the part_of link.
- Comparison with the rat Nrg2 review (origin/main, read only): that review corrected an RGD row
  putting EGF receptor activity on the ligand NRG2, noting NRG2 binds ErbB3/ErbB4 but not EGFR.
  That argument concerns a ligand carrying a receptor term and does not bear on ERBB4, which is
  a receptor that genuinely binds some EGFR ligands.

## Signalling and processing

- Ligand-activated ERBB4 phosphorylates PI3K p85 and SHC and forms EGFR heterodimers
  [source: PMID:8617750 "This demonstrates that HER1 and HER4 can exist in a heterodimer complex and likely activate each other by transphosphorylation."].
- JM-A isoforms are cleaved by ADAM17 then gamma-secretase, releasing the 80-kDa intracellular
  domain (4ICD/s80) and a soluble ectodomain (UniProt PTM; Reactome R-NUL-1251988).
- 4ICD carries an NLS and chaperones STAT5A into the nucleus to drive beta-casein expression
  [source: PMID:15534001 "nuclear localization of STAT5A and subsequent stimulation of the beta-casein promoter requires nuclear translocation of 4ICD"].
  The ChIP result (both proteins at the beta-casein promoter) does not show ERBB4 binding DNA
  itself; the GO:0000976 row is treated as over-annotation.
- 4ICD accumulates at mitochondria and acts like a BH3-only protein
  [source: PMID:16778220 "Our results indicate that 4ICD is functionally similar to BH3-only proteins"].
  Its partner BCL2 is an outer-membrane protein; nothing read shows import into the matrix, so
  the Reactome mitochondrial matrix row is queried.
- HB-EGF drives chemotaxis but not proliferation through HER4
  [source: PMID:9135143 "HB-EGF is not a mitogen for cells expressing HER4"]; the UniProt IMP row for
  positive regulation of proliferation citing this paper is queried at CHECK level only.
- Constitutively active ERBB4 inhibits colony formation of some mammary lines [PMID:17120616].

## Localisation

- Plasma membrane receptor; basolateral in polarised airway epithelia
  [source: PMID:12646923 "physically separated from erbB2-4, which segregate to the basolateral membrane"].
- C-terminal T-V-V is a PDZ ligand; binds PSD-95/93, SAP102 at postsynaptic densities
  [source: PMID:10725395 "As with N-methyl-D-aspartate (NMDA) receptors, ErbB4 interacts with the first two PDZ domains of PSD-95."].

## Protein-binding rows

- Partners with a defined interaction type were refined: EGFR (GO:0005154), ERBB2 (GO:0005176),
  ERBB3 (GO:0043125), NRG1 (GO:0038132), HB-EGF and epiregulin (GO:0019838), PDZ proteins
  (GO:0030165), WW proteins YAP1 and WWP1 (GO:0050699), E3 ligases ITCH, WWP2, RNF41
  (GO:0031625).
- Others (nuclear proteins from the 4ICD screen, chaperones, 14-3-3, LRIG1, S100A4, TROAP/BYSL,
  SHC1/ABL2 peptide-array hits, high-throughput hits) removed as bare protein binding.
- PMID:16767099 carries a 2024 expression of concern (seen in the cached record); its rows are removed.

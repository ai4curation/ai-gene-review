# Fbxw7as1 / DEspR (mouse, Q2QKR2) review notes

## Symbol

- MGI:3614654, official MGI symbol **Fbxw7as1** ("F-box and WD-40 domain
  protein 7 antisense transcript 1"; checked on the MGI marker page and the
  Alliance gene API, 2026-12-10). UniProt gives the gene name Fbxw7-as1 with
  synonyms Dear, Dear1 and Fbxw7as1; the literature calls the product Dear or
  DEspR (dual endothelin-1/VEGF signal peptide receptor). The folder and
  `gene_symbol` use the MGI symbol. `just fetch-gene mouse Fbxw7as1` resolved
  to an unrelated TrEMBL entry (B2RUM2), so the gene was fetched by accession
  (`just fetch-gene mouse Q2QKR2 --alias Fbxw7as1`).

## Literature search (2026-12-10)

No provider deep research was available. PubMed query:
`DEspR[tiab] OR "Dear gene"[tiab] OR "Dear receptor"[tiab] OR "dual
endothelin-1/VEGF signal peptide receptor"[tiab] OR "dual endothelin/angiotensin
II receptor"[tiab] OR FBXW7-AS1[tiab] OR FBXW7AS1[tiab]` (27 hits, about 20
relevant, all from the Herrera/Ruiz-Opazo laboratory or its collaborators), plus
`"dual endothelin" AND angiotensin AND endothelin AND receptor` (5 hits).
I found no paper from an independent group testing the receptor function or the
coding status. Papers read: PMID:9508787 (rat Dear, abstract), PMID:15561758
(rat Dahl S/R variants, abstract), PMID:16293765 (mouse Dear knockout, abstract
only; publisher full text returned 403), PMID:18780760 (mouse
haploinsufficiency, abstract), PMID:24465725 (human DEspR in tumours, full
text), PMID:27301377 (human translatability, full text). For the Fbxw7
comparison: PMID:14766969 and PMID:14672936 (Fbw7 knockouts, abstracts).

## Key facts with provenance

- Rat Dear was isolated by screening a brain cDNA library with AngII and ET-1
  antisense oligonucleotide probes (molecular recognition theory); it has one
  predicted transmembrane region and showed ET-1 and AngII binding and
  Ca2+ mobilisation [source: PMID:9508787 "Structural analysis revealed a receptor polypeptide containing a single predicted transmembrane region with distinct ET-1 and AngII putative binding domains"].
- AngII binding is strain-specific in rat (Dahl S only) [source: PMID:15561758 "Dahl R S44P/M74T variant, which exhibits absent ANG II binding but effective ET-1 binding"]. Mouse Dear does not bind AngII but binds ET-1 and the VEGF
  signal peptide [source: PMID:16293765 "Interestingly, mouse Dear does not bind ANG II, similar to Dahl R/JRHS rat Dear, but binds ET-1 and vascular endothelial growth factor (VEGF) signal peptide (VEGFsp) with equal affinities"].
  UniProt: "Does not bind the VEGFA mature protein (PubMed:16293765)".
- Dear-/- mice die by E12.5 with impaired angiogenesis and abnormal
  neuroepithelium [PMID:16293765]. Male Dear+/- mice show cognitive deficits,
  neuronal loss and increased neuronal autophagy [PMID:18780760].
- In human cells, ET-1 and VEGFsp change phosphoprotein profiles of
  DEspR-transfected Cos1 cells (antibody microarray) [PMID:24465725].
- Coding status: the mouse UniProt entry is at protein existence level 2
  (transcript). The human gene was listed by NCBI as a transcribed pseudogene
  because of a stop codon at codon 14; the same group reported a TGG codon and
  detected a 17.5 kDa glycosylated protein with their antibodies
  [PMID:27301377]. The human UniProt entry now attributes the codon to RNA
  editing (PMID:33853558, not read). The locus overlaps FBXW7 on the opposite
  strand [source: PMID:27301377 "since DEspR overlaps with a larger transcript, FBXW7, on the opposite strand"].
- Fbw7-null mice die around E10.5-E11.5 with vascular defects [PMID:14766969;
  PMID:14672936]. Because Dear lies within the antisense strand of the Fbxw7
  locus, a Dear targeted allele could in principle alter Fbxw7 expression. I do
  not know whether PMID:16293765 checked Fbxw7 expression (full text not read).
  This is recorded as an open question, not as a finding.

## Curation decisions

- GO:0005021 VEGF receptor activity (IDA, MGI): REMOVE with a source defect.
  The term is is_a GO:0004714 receptor tyrosine kinase activity (go-ontology
  33056 ruling relayed for this batch); the 127-residue protein has no kinase
  domain, and its reported ligand is the cleaved VEGF-A signal peptide, not
  VEGF. No accurate replacement is supported by this row's evidence.
- GO:0038085 VEGF binding and GO:0038084 VEGF signaling pathway: over-annotated
  (the ligand is the signal peptide, which is not part of the growth factor).
- GO:0004962 endothelin receptor activity, GO:0007186 and GO:0086100 (G
  protein-coupled terms): over-annotated. The protein is single-pass, not a
  7TM receptor, and no G-protein coupling has been shown.
- GO:0004945 angiotensin type II receptor activity (ISO from rat) and its IEA
  child pathway: REMOVE; contradicted by the mouse paper.
- Process rows from knockout/heterozygote phenotypes kept as non-core, with a
  knowledge gap on whether the phenotypes come from the protein or from the
  overlapping Fbxw7 locus; hippocampus development UNDECIDED.

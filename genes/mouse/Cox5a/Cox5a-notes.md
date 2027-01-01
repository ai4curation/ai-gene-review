# Cox5a (Mus musculus, UniProtKB:P12787) — curation notes

Review opened from the LitScan gene-gap handoff issue #7278, whose lead paper is
PMID:43076181 (HRD1-mediated ubiquitination of COX5A in doxorubicin cardiotoxicity).

## Deep research

No provider deep-research file exists for this gene and none could be generated in
this environment: no Perplexity/OpenAI/Falcon credentials are available to the runner,
so `just deep-research mouse Cox5a --provider perplexity` cannot run. Per `CLAUDE.md`
I have **not** written my own file under a `-deep-research-<provider>.md` name. These
notes record the manual literature read instead, from the cached `publications/` entries
seeded by `just fetch-gene` plus the lead paper, which I fetched with `just fetch-pmid 43076181`.

## What the protein is

Cox5a is a nuclear-encoded, non-catalytic (supernumerary) structural subunit of
mitochondrial respiratory chain complex IV (cytochrome c oxidase), the terminal enzyme
of the electron transport chain. The redox centres are in the three mtDNA-encoded core
subunits; the 11 nuclear-encoded subunits including COX5A surround and stabilise that core
[source: file:mouse/Cox5a/Cox5a-uniprot.txt "a catalytic core of 3 subunits MT-CO1, MT-CO2 and MT-CO3, encoded in the mitochondrial DNA, and 11 supernumerary subunits COX4I, COX5A, COX5B, COX6A, COX6B, COX6C, COX7A, COX7B, COX7C, COX8 and COXFA4, which are encoded in the nuclear genome"] (CC SUBUNIT). The mature chain (38–146, after a 37-residue mitochondrial transit
peptide) is a peripheral inner-membrane protein on the **matrix side**
[source: file:mouse/Cox5a/Cox5a-uniprot.txt "Mitochondrion inner membrane"] (CC SUBCELLULAR LOCATION) [source: file:mouse/Cox5a/Cox5a-uniprot.txt "Peripheral membrane protein"] [source: file:mouse/Cox5a/Cox5a-uniprot.txt "Matrix side"].

Mouse-specific direct evidence for both the complex and the compartment comes from the
Vercellino & Sazanov cryo-EM series, done on mouse (and ovine) tissue:
[source: PMID:34616041 "Here we present the first, to our knowledge, structures of mammalian (mouse and ovine) CIII2CIV and its assembly intermediates, in different conformations."] and
[source: PMID:38575788 "using cryogenic electron microscopy, we demonstrate that mammalian (mouse) tissues contain three defined types of 'respirasome', supercomplexes made of CI, CIII2 and CIV"].
Organellar proteomics place it in mouse mitochondria and specifically in the purified inner
membrane [source: PMID:14651853 "we performed a proteomic survey of mitochondria from mouse brain, heart, kidney, and liver"], [source: PMID:12865426 "highly purified mouse liver mitochondrial inner membranes"], [source: PMID:18614015 "machine learning to create a mitochondrial compendium of 1098 genes and their protein expression across 14 mouse tissues"].

## The handoff paper (PMID:43076181): what it does and does not support

**Question asked by the handoff: does this paper report an experimental function for Cox5a
itself, or mention it in passing?** Neither exactly. COX5A is central to the paper, but as the
*substrate* of an E3 ligase, and almost all of the COX5A experiments are in rat and human cells,
not mouse.

- The co-immunoprecipitation is on GFP-tagged COX5A [source: PMID:43076181 "Co‐immunoprecipitation showed that HRD1 was recovered in GFP‐tagged COX5A immunoprecipitates, supporting an association between the two proteins"]; the CHX-chase and ubiquitination assays are in human
  AC16 cells; the ER co-localisation is in HEK293A cells [source: PMID:43076181 "Immunofluorescence staining was performed for HRD1 and COX5A co‐localization in endoplasmic reticulum (ER) in HEK293A cells"]; the mitochondrial-COX5A immunofluorescence is in NRVMs, i.e. neonatal **rat**
  ventricular myocytes [source: PMID:43076181 "we also observed HRD1 knockdown led to an increase in mitochondrial COX5A in NRVMs treated with DOX"]. The mouse work in the paper is the in vivo
  doxorubicin/HRD1-inhibition arm, which does not assay Cox5a function.
- The one mouse-specific COX5A statement is a prediction, not a measurement
  [source: PMID:43076181 "Candidate ubiquitination‐site prioritization identified a conserved lysine residue, mouse Cox5a K68 corresponding to human COX5A K72, as a potential ubiquitination‐related site for further consideration"].

Two annotations this paper could wrongly motivate, and why they are not proposed here:

1. **No ubiquitination/ERAD process term for Cox5a.** Being ubiquitinated is being acted upon;
   `CLAUDE.md` is explicit that a substrate does none of the work of the process. The work is
   HRD1's (SYVN1). Any annotation from this paper belongs on the ligase, with COX5A as its input.
2. **No ER or ER-membrane location.** The ER signal is co-localisation of an overexpressed,
   GFP-tagged COX5A with overexpressed HRD1 in HEK293A cells. Under `projects/ORGANELLES.md`,
   retention of an overexpressed protein is not ER residence, and a cytosolically translated
   precursor meeting a membrane-embedded ligase before import is transit at most. UniProt already
   records the analogous pre-import quality-control route by similarity
   [source: file:mouse/Cox5a/Cox5a-uniprot.txt "In response to mitochondrial stress, the precursor protein is ubiquitinated by the SIFI complex in the cytoplasm before mitochondrial import, leading to its degradation"] (CC PTM), which is also a pre-import event and is not annotated as an ER
   location.

What the paper does add, and what is recorded in the review as a reference finding, is that
COX5A abundance is rate-limiting for mitochondrial function in doxorubicin-stressed
cardiomyocytes (knockdown abolishes the protection conferred by HRD1 loss
[source: PMID:43076181 "COX5A knockdown largely abolished this improvement"]) and that the loss is
proteasomal [source: PMID:43076181 "reduced COX5A levels could be rescued by the proteasome inhibitor MG132"]. That is consistent with the core function already annotated and does not change it.

## Annotation decisions worth recording

- **`GO:0004129` cytochrome-c oxidase activity with `enables` (IEA from rat, ISO from RGD) is
  marked over-annotated.** COX5A carries no redox centre; the catalysis is in MT-CO1/MT-CO2
  [source: file:mouse/Cox5a/Cox5a-uniprot.txt "Electrons originating from reduced cytochrome c in the intermembrane space (IMS) are transferred via the dinuclear copper A center (CU(A)) of subunit 2 and heme A of subunit 1 to the active site in subunit 1"] (CC FUNCTION). At most the subunit
  `contributes_to` that activity, which is how the review's `core_functions` records it, matching
  the sibling human review `genes/human/COX5A`.
- **`GO:0005515` protein binding (IPI, RAB5IF/Q9CQT9) is removed as uninformative**, per the
  protein-binding policy. The interaction itself is real and was confirmed in mouse tissue
  [source: PMID:31536960 "We confirmed these interactions in NTera2 (ECSCs, DNLCs) and/or in mouse brain lysates by co-IP (Figure 5A)"]; removal says nothing against it. RAB5IF/C20orf24 is a
  respirasome assembly factor [source: PMID:31536960 "C20orf24 was found to interact with several known members of the mt respirasome complexes, including CI (10 of 45), CIII (4 of 11), and CIV (7 of 13)"], so the informative claim from that paper is the complex-IV membership row (kept), not a
  bare binding row.
- **`GO:0043209` myelin sheath (HDA, PMID:17634366) is marked over-annotated.** Density-purified
  CNS myelin membranes routinely co-isolate axonal and oligodendroglial mitochondria, and the
  cached record is abstract-only [source: PMID:17634366 "By gel-based proteome analysis, we identified >160 proteins in purified myelin membranes"], so the protein list cannot be checked. Same call as the
  mouse Hspd1, Mdh1, Mdh2 and Atp5pd reviews for this dataset; not `REMOVE`, because the hit list
  is unverifiable here.
- **`GO:0031966` mitochondrial membrane (IEA, ISO) is `TOO_GENERAL`.** Which membrane is not
  resolved by the term, and `GO:0005743` mitochondrial inner membrane is asserted on five rows
  with direct and projected evidence. Both rows are propagated, so neither carries evidence of its
  own that would justify `MODIFY`.
- **`GO:0005739` mitochondrion rows are accepted, not refined.** Root-organelle policy: the
  organelle claim is informative, the sub-compartment is added rather than substituted, and it is
  already present.

## Possible source defect: the PMID:22792342 mitochondrion IDA

MGI annotated `Cox5a located_in GO:0005739` IDA from PMID:22792342 (SCaMC-1L/Slc25a54 in testis).
The cached full text of that paper names its mitochondrial marker only as **COX-I**, explicitly
defined as subunit I: "COX-I (subunit I of cytochrome c oxidase, Figure 2D)", and lists the
antibody as "COX-I (1∶200; Molecular Probes)". COX5A is not named anywhere in the cached text.
A reference-level view supports MGI having annotated the paper's markers deliberately — the same
reference carries Slc25a54 (the subject), plus Eif4e and Ddx4 for the chromatoid body
(`GO:0033391`) — so the practice is marker annotation, and the question is only which subunit was
meant. The candidate correction is mt-Co1 (UniProtKB:P00397, COX1_MOUSE). Filed as `PROBABLE` with
`requested_change: CHECK`, not as a confirmed repoint: figure source data and any supplementary
antibody list are outside the cached text. The row's own claim is independently true, so it stays
`ACCEPT` and nothing is removed.

For contrast, the other IDA mitochondrion row, PMID:14645204, is *not* flagged: that reference
carries MGI rows for both Cox5a **and** Cox5b alongside Nol3/ARC, which fits an antibody against
the subunit V proteins rather than a subunit-I confusion, and the cached record is abstract-only.

## Open questions

- Is mouse Cox5a K68 actually ubiquitinated, and by which ligase in vivo? The site is a
  prediction in PMID:43076181 and the SIFI/UBR4 route in UniProt is `By similarity`.
- Does HRD1/SYVN1 engage the Cox5a **precursor** before import (the model the ER co-localisation
  implies) or mature Cox5a retro-translocated from mitochondria? This decides whether anything in
  this axis is annotatable to a Cox5a-containing compartment at all.

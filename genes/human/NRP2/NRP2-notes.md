# NRP2 (Neuropilin-2) curation notes

UniProt: O60462 (NRP2_HUMAN). 931 aa single-pass type I transmembrane protein
(precursor). Domain architecture mirrors NRP1: signal peptide 1-20; large
extracellular region 21-864 (two CUB/a1-a2, two coagulation-factor/b1-b2, one
MAM/c domain); transmembrane 865-889; short cytoplasmic tail 890-931.
**No kinase domain and no other catalytic domain.** NRP1 and NRP2 arose by gene
duplication (17 exons each) [PMID:11112349].

## Core biology

NRP2 is a non-catalytic cell-surface co-receptor, the paralog of NRP1, with
partly distinct ligand specificity:

1. **Class 3 semaphorin co-receptor**, with a specificity that distinguishes it
   from NRP1: NRP2 binds SEMA3C and SEMA3F (historically Sema E / Sema IV) with
   high affinity but, unlike NRP1, not Sema III/SEMA3A. Signalling is transduced
   with plexin partners. Underlies axon guidance and neuronal development.
   [source: PMID:9331348 "neuropilin-2 shows high affinity binding only to Sema E and Sema IV"]
   [source: PMID:9288754 "neuropilin and neuropilin-2 are expressed in overlapping, yet distinct, populations of neurons"]

2. **VEGF co-receptor**, with a lymphatic emphasis: NRP2 binds VEGF-165 and
   VEGF-145 isoforms of VEGF-A and, most distinctively, the mature form of
   VEGF-C, acting as co-receptor with VEGFR-3 (FLT4) in lymphangiogenesis.
   [source: PMID:25752543 "Vascular endothelial growth factor C (VEGF-C) is a potent lymphangiogenic cytokine that signals via the coordinated action of two cell surface receptors, Neuropilin-2 (Nrp2) and VEGFR-3"]

3. **Soluble isoform.** An alternatively spliced secreted form (s9NRP2) lacking
   the TM and cytoplasmic domains is released by cells; the structural work shows
   the endogenous s9Nrp2 splice form can act as a selective VEGF-C inhibitor.
   [source: PMID:11112349 "there are truncated NRPs as well, which contain only the extracellular a/CUB and b/coagulation factor domains. These genes encode proteins that are soluble (sNRP)"]
   [source: PMID:25752543 "the endogenous secreted splice form of Nrp2, s9Nrp2, may function as a selective inhibitor of VEGF-C"]

4. **Pathogen entry.** NRP2 (like NRP1) is bound by the SARS-CoV-2 spike CendR
   motif, and it is a receptor for human cytomegalovirus pentamer-dependent entry
   (UniProt, PMID:30057110).
   [source: PMID:33082294 "cell surface neuropilin-1 (NRP1) and NRP2 receptors"]

## Annotation-review decisions (key points)

- **GO:0005021 vascular endothelial growth factor receptor activity (NAS/TAS/IEA).**
  As for NRP1, `GO:0005021` is `is_a GO:0004714` transmembrane receptor protein
  tyrosine kinase activity, which NRP2 (kinase-less) cannot perform. NRP2 is a
  VEGF/VEGF-C co-receptor, not a signalling RTK. MODIFY every row to `GO:0015026`
  coreceptor activity (lateral correction). The IEA row (GO_REF:0000002 /
  GO_REF:0000120) rests on the InterPro2GO mapping `IPR014648` (Neuropilin) ->
  `GO:0005021`; recorded as a `source_defects` entry against INTERPRO.
- **GO:0017154 semaphorin receptor activity** is accurate and core -> ACCEPT.
- **GO:0038023 signaling receptor activity (TAS PMID:9288754)**: `GO:0017154`
  semaphorin receptor activity (asserted here) is a descendant; TOO_GENERAL.
- **GO:0019838 growth factor binding** and **GO:0019955 cytokine binding (NAS)**:
  MODIFY -> `GO:0038085` VEGF binding (the documented ligands are VEGF-C/VEGF-165).
- **GO:0005515 protein binding (IPI PMID:25752543, with VEGF-C)**: REMOVE per the
  protein-binding policy; the VEGF-C interaction is captured by VEGF binding and
  the core co-receptor function.
- **GO:0016020 membrane** rows: TOO_GENERAL (`GO:0005886` plasma membrane asserted).
- IBA rows (plasma membrane, axon, postsynaptic membrane, glutamatergic synapse,
  semaphorin receptor activity, axon guidance) sit at family / Euteleostomi PAINT
  nodes with NRP2 inside the clade (NRP2-phylo.yaml); kept as ACCEPT /
  KEEP_AS_NON_CORE, no adverse-tree argument.
- Developmental ISS/IEA process terms (cranial nerve, ganglion, sympathetic
  neuron projection, outflow tract, neuron migration) are genuine pleiotropic
  roles downstream of the two core functions -> KEEP_AS_NON_CORE.

Provenance: cached `publications/PMID_*.md` (abstract-only for 9288754, 9331348,
11112349; full text for 25752543, 33082294), UniProt O60462, `NRP2-phylo.yaml`
(PANTHER PTHR46806). GO ancestry checked in local GO sqlite via OLS/runoak.

## Review round 1 (PR 7829) revisions

- **Row-specific reasons** replace the single template reason that had been applied
  to 41 rows; neuronal BP rows grouped under the semaphorin co-receptor role.
- **GO:0038084 VEGF signaling pathway** -> ACCEPT (core). NRP2 has no
  GO:0048010/GO:0038190 row, so this term carries its VEGF/VEGF-C co-receptor role;
  added to that core function's directly_involved_in.
- **GO:0002116 semaphorin receptor complex** -> ACCEPT, consistent with NRP1; added as
  in_complex of the semaphorin co-receptor core function.
- **GO:0005576 extracellular region**: explained by the secreted soluble isoform
  s9NRP2 (O60462-6) [source: PMID:25752543 "We find that s9Nrp2 forms a stable dimer that potently inhibits VEGF-C/Nrp2 binding and cellular signaling"].
- **GO:0005021 TAS PMID:9331348** (Neuron 1997 Sep) predates the first identification
  of a neuropilin as a VEGF receptor (PMID:9529250, Cell 1998 Mar 20): WRONG_REFERENCE
  source defect against PINC (CONFIRMED, CHECK).
- **GO:0038023 TAS PMID:9288754**: the abstract identifies neuropilin-2 but shows no
  NRP2 receptor activity; queried as SUSPECTED / CHECK (full text unread; candidate
  PMID:9331348). The GO:0016020 TAS row on the same paper is apt and not queried.
- Protein-binding REMOVE reason corrected: the interactor is mouse VEGF-C
  (P97953-1), not the NRP1 partner list.

## Review rounds 2-3 (PR 7829) revisions, recorded 2026-12-11

These were made in ai4curation/ai-gene-review#7829 but recorded only inside `reason` strings;
they are written down here, with the queries re-run on 2026-12-11.

- **New GO:0001946 lymphangiogenesis row (ISO from mouse Nrp2, MGI:MGI:1100492).**
  - *Participation.* NRP2 binds VEGF-C and presents it to VEGFR3 on lymphatic tip cells,
    doing part of the signalling work of sprouting
    [source: PMID:20065093 "Thus, interaction between Nrp2 and VEGFR3 mediates proper lymphatic vessel sprouting in response to VEGF-C."];
    the loss-of-function phenotype is in
    [source: PMID:12361971 "Homozygous Nrp2 mutants show absence or severe reduction of small lymphatic vessels and capillaries during development."].
  - *Comparator check, by term id.* QuickGO annotation search with goId=GO:0001946 and
    descendants. The receptor-side genes of the same pathway carry it: human FLT4 (P35916)
    returns 3 rows, including GO:0001946 by IMP from PMID:19779139.
  - *Positive control.* The FLT4 query above is the control: it shows the query shape returns
    rows, so the empty result for mouse Nrp2 (O35375, 0 rows for GO:0001946 or descendants) is
    a real absence and not a malformed query.
  - *By-reference query.* QuickGO by reference returns 0 rows for PMID:12361971 and 0 for
    PMID:20065093, against 8 rows (all FLT4, UniProt) for PMID:19779139. The two Nrp2 papers
    have not been curated by any group, so the absence on Nrp2 orthologs is uncurated
    literature rather than a GO convention.
  - Because mouse Nrp2 has no such row, the ISO has no source annotation to transfer; the row
    now says it is equally a request to MGI.
- **HCMV entry (GO:0046718, NEW).** The UniProt statement behind it, curated with the paper
  [source: file:human/NRP2/NRP2-uniprot.txt "(Microbial infection) Acts as a receptor for human cytomegalovirus pentamer-dependent entry in epithelial and endothelial cells."]
  and the paper itself
  [source: PMID:30057110 "We identify neuropilin-2 (Nrp2) as the receptor for HCMV-pentamer infection in epithelial/endothelial cells"].
- **PMID:21245381 rows (GO:0001938, GO:0010595, GO:0019838).** BHF-UCL curated this paper to
  NRP1 (14 rows) and NRP2 (3 rows) on the same day, 2011-08-25 (QuickGO by reference,
  2026-12-11). A same-day batch across the family is deliberate practice, so no
  wrong-reference claim is raised even though the cached abstract is about NRP1.

# KPNA7 (human, UniProtKB:A9QM74) review notes

## What the gene product is

KPNA7 encodes importin subunit alpha-8 (karyopherin alpha 7), the seventh and most
recently described human importin alpha. It has the family architecture: an
N-terminal importin-beta-binding (IBB) domain followed by armadillo repeats that
form the NLS-binding groove
[source: file:human/KPNA7/KPNA7-uniprot.txt "Belongs to the importin alpha family."].
PANTHER family PTHR23316 (subfamily SF11); closest human paralog is KPNA2
(importin alpha-1).

Nomenclature trap: protein names and gene names are offset. "Importin alpha8" is
KPNA7; "importin alpha1" is KPNA2.

## Molecular function: classical NLS import adaptor working with importin beta-1

- IBB domain binds importin beta, more strongly than other family members
  [source: PMID:20701745 "shows stronger binding to importin beta than the IBB domains from of other importin alpha family members"],
  and the complex is released by RanGTP as for other import complexes
  [source: PMID:20701745 "We also found that preformed complexes of importin β with IBB domains of KPNA2 and KPNA7 were dissociated by addition of RanGTP"].
- Transport was shown directly with purified protein in permeabilised cells
  [source: PMID:26220098 "purified recombinant importin α8 can transport SV40T antigen cNLS-containing cargo into the nucleus of HeLa cells, in conjunction with importin β1"],
  with DDB2 as one validated cargo
  [source: PMID:26220098 "(DDB2) was actually transported into the nucleus via the importin α8/β1 pathway"].
- The disease paper repeated the reconstituted transport assay and showed that
  patient variants reduce it
  [source: PMID:36647821 "in vitro nuclear transport assays showed that mutant KPNA7 showed significantly reduced SV40TNLS protein transport activity compared with WT"].
- Cargo in oocytes/embryos: RSL1D1 (candidate chosen by NLS similarity and
  oocyte expression, then tested)
  [source: PMID:36647821 "GST pull-down assays and in vitro transport assays further supported the substrate property of RSL1D1 toward KPNA7"],
  [source: PMID:36647821 "all missense variants significantly reduced the ability of KPNA7 to bind to RSL1D1"].
- Cargo candidates in cancer cell lines (affinity chromatography)
  [source: PMID:27664836 "identified 377 putative KPNA7 cargo proteins"], two confirmed
  [source: PMID:27664836 "transport to the nucleus was hindered by siRNA based KPNA7 silencing"].
- Importin alpha8 also heterodimerises with other importin alpha subtypes
  [source: PMID:26220098 "indeed form heterodimers with importin α8"].

### A discrepancy in NLS specificity between papers

The first characterisation reported that KPNA7 does NOT bind the SV40 NLS
[source: PMID:20701745 "KPNA7 binds to the retinoblastoma (RB) NLS to a similar degree as KPNA2, but it fails to bind the SV40-NLS and the human nucleoplasmin (NPM) NLS"].
That assay used in vitro translated protein in reticulocyte lysate. Two later
studies with purified recombinant protein show binding and transport of SV40
T-antigen NLS cargo (PMID:26220098 and PMID:36647821, quoted above). UniProt's
SUBUNIT text still carries the 2010 statement ("but not to the SV40, nor NPM1
NLSs"). The later, reconstituted-transport results are the stronger evidence, so
KPNA7 is treated here as a functional classical-NLS receptor; its cargo range
relative to other importin alphas is not well defined.

## Location

Steady-state nuclear, unlike most importin alphas
[source: PMID:20701745 "This revealed that KPNA7 is predominantly nuclear under conditions where KPNA2 is largely cytoplasmic"];
disease variants lower the protein level without relocalising it
[source: PMID:36647821 "although the nuclear localization of KPNA7 was not affected in the mutant groups"].
As an import adaptor it must load cargo in the cytosol and release it in the
nucleoplasm; the cytosol and nucleoplasm rows in GOA (ComplexPortal NAS, Reactome
TAS) rest on that general cycle, not on KPNA7 imaging. Mouse KPNA7 was reported at
the nucleus or spindle of oocytes/zygotes
[source: PMID:20699224 "which is predominantly expressed in mouse oocytes and zygotes and localizes to the nucleus or spindle"];
no spindle localisation has been reported for the human protein.

## Expression and physiological role: maternal importin alpha of the human oocyte and early embryo

- [source: PMID:36647821 "we found that KPNA7 was highly and specifically expressed in human oocytes and early embryos, but was nearly undetectable in most somatic tissues"]
- [source: PMID:36647821 "In humans, KPNA7 showed the highest expressed karyopherin α, while in mice, Kpna2 showed the highest"]
- Biallelic variants cause preimplantation embryo arrest (OZEMA17, MIM 620319);
  mechanism in vitro is reduced protein level plus impaired cargo binding
  [source: PMID:36647821 "impaired KPNA7 capacity for binding to its substrate ribosomal L1 domain-containing protein 1 (RSL1D1), and affected KPNA7 nuclear transport activity"].
- The embryo-arrest mechanism (failed zygotic genome activation) was shown in
  mouse Kpna2 knockouts, NOT for KPNA7 itself
  [source: PMID:36647821 "Kpna2-/- female mice showed embryo arrest due to zygotic genome activation defects"],
  linked to human KPNA7 by cross-species rescue
  [source: PMID:36647821 "complementary RNA (cRNA) microinjection of human KPNA7, but not mouse Kpna7, was able to rescue the embryo arrest phenotype in Kpna2-/- mice"].
  So "KPNA7 is required for zygotic genome activation" is an inference from a
  paralog's knockout in another species plus rescue; no human-embryo ZGA
  measurement exists. I do not propose a ZGA process annotation: KPNA7 would be
  upstream (it imports factors), and the direct evidence is on mouse KPNA2.

### Species difference and a conflict about the mouse knockout

- Wang et al. 2023: [source: PMID:36647821 "Unexpectedly, homozygous Kpna7–/– female mice with both C57BL/6 and ICR backgrounds were also healthy and fertile"].
- Hu et al. 2010 (different allele): [source: PMID:20699224 "Mutation of Kpna7 gene caused reproductivity reduction and sex imbalance by inducing preferential fetal lethality in females"].

The two mouse reports disagree on whether loss of Kpna7 reduces fertility. Either
way mouse Kpna7 is not the functional counterpart of human KPNA7 in the embryo;
by the PANTHER tree mouse Kpna7 (MGI:2141165) is the one-to-one ortholog.

## Other reported disease associations (for context, not used for annotation)

A 2026 report attributes autosomal dominant otosclerosis to a heterozygous
nonsense variant
[source: PMID:42278511 "we identified a nonsense mutation in Karyopherin subunit α7 (KPNA7, c.49C>T, p.R17X)"];
single family, mechanism speculative. The same abstract cites earlier claims of
recessive KPNA7 variants in a neurodevelopmental/epilepsy phenotype. Heterozygous
carriers of PREMBA alleles (parents of affected women) are not described as having
otosclerosis in PMID:36647821, so the dominant claim needs replication.

## Annotation-specific observations

- All four IBA rows sit at PTN000593662, the eukaryotic root of the importin alpha
  family; KPNA7 is itself a seed for the nucleus and complex rows.
  `just paint-losses human KPNA7`: no IRD or IKR on the lineage. Nothing to dispute.
- protein binding IPI with KPNB1 (PMID:20701745): the same paper supports the
  complex annotation; bare protein binding adds nothing.
- protein binding IPI with RSL1D1 (PMID:36647821): this is cargo recognition,
  i.e. nuclear import signal receptor activity. GO:0008139 "nuclear localization
  sequence binding" is obsolete (QuickGO, 2026-12-05), so it is not used.
- ComplexPortal NAS rows cite PMID:20818336 (an importin alpha/beta-dependent
  import study of MAL/MRTF-A). The cached full text never names KPNA7; the same
  rows are on mouse Kpna7. This looks like ComplexPortal's family-wide reference
  for importin alpha:beta complexes, not a slip, and the locations are right for
  an importin alpha. Kept; reference marked low relevance.
- Reactome TAS rows (influenza NS1 nuclear import, R-HSA-1176059 and
  R-HSA-6791035): KPNA7 is there as a member of the importin alpha set. KPNA7 is
  barely expressed in somatic tissue, so its participation in influenza NS1 import
  is not physiological; the location terms themselves are true of the import cycle.
- spindle IEA: Ensembl Compara transfer of the mouse Kpna7 IDA row.

## Provider deep research

This review was made without provider deep research. The coordinator's queued
`just deep-research-openscientist human KPNA7` run had not started when the review
was finished (no `dr_KPNA7.log` and no `KPNA7-deep-research-openscientist.md` as of
2026-12-05 05:02 UTC, after waiting beyond the agreed interval). The review rests
on the cached publications cited above, the UniProt record, the PANTHER tree
extract and QuickGO lookups. If a provider report arrives later it should be
reconciled against these notes; nothing here was taken from one.

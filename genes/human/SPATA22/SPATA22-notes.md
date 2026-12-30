# SPATA22 (human, UniProtKB:Q8NHS9) review notes

## What the protein is

SPATA22 is a vertebrate, germ-cell-specific protein that exists as an obligate heterodimer with
MEIOB, the meiosis-specific paralog of RPA1. The pair binds single-stranded DNA at resected
meiotic double-strand breaks, alongside RPA.

- Identified by the mouse repro42 mutation; expression is germ-cell restricted
  [source: PMID:22011390 "The Spata22 gene is essential for one or more key events of early meiotic prophase, as homologous chromosomes of mutant germ cells do not achieve normal synapsis or repair meiotic DNA double-strand breaks."].
- MEIOB and SPATA22 need each other for stability and chromatin association
  [source: PMID:24240703 "MEIOB forms a complex with RPA and with SPATA22, and these three proteins co-localize in foci that are associated with meiotic chromosomes. Strikingly, chromatin localization and stability of MEIOB depends on SPATA22 and vice versa."]
  [source: PMID:28453612 "We find that MEIOB and SPATA22 form an obligate complex and contain defined interaction domains."]
  [source: PMID:28453612 "MEIOB and SPATA22 are recruited to induced DNA double-strand breaks (DSBs) together but not alone."].

## Molecular function: single-stranded DNA binding

Two groups assayed SPATA22 itself, not only the heterodimer.

- [source: PMID:33812231 "Here, we show that like MEIOB, SPATA22 resembles RPA subunits and binds ssDNA."]
  and, on RPA, [source: PMID:33812231 "MEIOB and SPATA22 interact with the preformed RPA complex through their interacting domain and condense RPA-coated ssDNA in vitro."]. Abstract only in the cache.
- Purified human proteins, EMSA, magnetic tweezers and bio-layer interferometry (full text cached)
  [source: PMID:40296718 "The results show that hMEIOB has low ssDNA-binding affinity and stability alone, but hSPATA22 binds to ssDNA faster and more stably and promotes ssDNA condensation. Strong binding affinity and stability to ssDNA are present when the hMEIOB-hSPATA22 heterodimer is formed."].
  The same paper's discussion notes that each protein alone binds weakly
  [source: PMID:40296718 "In our study, EMSA and BLI assay showed that hMEIOB and hSPATA22 alone has a weak affinity with ssDNA."],
  so the functional unit is the heterodimer.

GOA has this paper as a protein-binding IPI row on SPATA22 (with MEIOB), while MEIOB carries
GO:0003697 single-stranded DNA binding by IDA from the same paper (QuickGO, 2026-12-05).
The paper measured ssDNA binding for both proteins, so the SPATA22 row is modified to
GO:0003697.

## Location

- Nucleus, in transfected human cells; SPATA22 carries the nuclear localisation signal that
  brings MEIOB in
  [source: PMID:36331299 "When hMEIOB and hSPATA22 were coexpressed, this heterodimer could enter the nucleus and be enriched at DSB sites."]
  [source: PMID:36331299 "hMEIOB can enter the nucleus effectively only when the hSPATA22 fragment contains both the NLS (aa 1–31) and the hMEIOB-interacting domains (aa 237–363)."].
- Foci on meiotic chromosomes in mouse
  [source: PMID:28297563 "Analysis of SPATA22 distribution reveals that it localizes to foci associated with meiotic chromosomes during prophase I and that the number of foci peaks at zygonema"].
- Loading at breaks does not need RPA
  [source: PMID:30716097 "Surprisingly, loading of MEIOB, SPATA22, and ATR to DNA double strand breaks is RPA-independent and does not promote RAD51/DMC1 recruitment in the absence of RPA."].

## Process: which step of recombination

- Breaks form and recombination starts; the defect is in completing repair
  [source: PMID:32388826 "mutant cells appear to form DSBs and initiate meiotic recombination, but are unable to complete DSB repair, leading to meiotic prophase arrest, apoptosis and sterility."].
- Recombinase foci form and are then lost early
  [source: PMID:25142975 "the maintenance, but not the formation, of Rad51 foci requires Spata22"]
  [source: PMID:32388826 "shani mutants show precocious loss of DMC1 foci and improper accumulation of BLM-positive recombination foci"].
- SPATA22 is needed for MEIOB localisation but not for RPA
  [source: PMID:28297563 "SPATA22 is required for localization of MEIOB but not RPA"].

So SPATA22-MEIOB acts after break formation and initial recombinase loading, on the
ssDNA-containing intermediates. What exactly it does there (second-end capture, stabilising
the D-loop, displacing or handing over RPA) is not settled; a 2026 review still lists this
among open questions (PMID:42133574 "highlight unresolved questions for further investigation").

The mouse annotations that feed the human IEA and IBA rows are all phenotype-based and qualified
`acts_upstream_of_or_within` (MGI, IMP, PMID:22011390): meiotic DNA repair synthesis, homologous
chromosome pairing at meiosis, gamete generation, regulation of meiotic cell cycle. The failure
of synapsis and the prophase arrest are consequences of unrepaired breaks. Nothing shows a role
in repair DNA synthesis specifically, and SPATA22 does not regulate the meiotic cell cycle; the
arrest is the checkpoint response to unrepaired breaks.

Comparator for the process term: MEIOB, the partner in the same complex, carries GO:0007131
reciprocal meiotic recombination (ISS) and GO:0000724 double-strand break repair via homologous
recombination (IBA) in human (QuickGO by gene product, 2026-12-05, 39 hits).

## Human disease

- Non-obstructive azoospermia: a homozygous frameshift that abolishes MEIOB binding
  [source: PMID:34392356 "The SPATA22 mutation destroyed the interaction with MEIOB."].
- Primary ovarian insufficiency and azoospermia in one family, zygotene-like arrest in the man
  [source: PMID:35285020 "this is the first report identifying SPATA22 as the causative gene for human POI"].
- A 2026 report proposes that heterozygous variants cause ovarian insufficiency through a
  somatic role in granulosa cells
  [source: PMID:42098781 "provides the first definitive demonstration of a non-canonical somatic function of SPATA22 in GCs"].
  The evidence is one pedigree and Spata22+/- mice. It is at odds with the germ-cell-restricted
  expression reported at discovery (PMID:22011390 "Expression of both transcript and protein is restricted predominantly to germ cells of both sexes")
  and with the recessive inheritance in the two reports above, where heterozygous carriers were
  fertile parents. Not used for any annotation here; flagged for the disease cross-check.

## Interaction rows

- MEIOB (PMID:36331299, PMID:40296718): the real partner.
- HSF2BP (PMID:32296183, the HuRI binary interactome): a yeast two-hybrid hit. UniProt records an
  interaction with the BRME1-HSF2BP-BRCA2 complex by similarity to mouse, so the hit is plausible,
  but the cited screen gives no function.
- GOLGA2 (PMID:25416956) and seventeen neurodegeneration-related baits (PMID:32814053, HTT, SNCA,
  SOD1, TARDBP, FUS and others): high-throughput yeast two-hybrid screens. No functional claim
  follows from them.

All bare protein-binding rows are handled by the protein-binding policy: the MEIOB row from the
single-molecule paper is modified to ssDNA binding, which that paper measures; the rest are
removed as uninformative, without disputing the interactions.

## PANTHER tree

The single IBA row (regulation of meiotic cell cycle) is placed at the family root
(PTN002173776, Eumetazoa, 22 leaves, one subfamily); the seed is mouse Spata22, a one-to-one
ortholog. The propagation is sound. The objection is to the term.

## Provider deep research

This review was made without provider deep research. The coordinator queued an OpenScientist run for
SPATA22, but the queue had not reached it when the review was finished (no
`SPATA22-deep-research-openscientist.md` in this folder and no run log at 04:55 UTC on 2026-12-05,
after waiting as instructed). The review rests on the cached publications, the UniProt record,
QuickGO and OLS lookups and, where the gene has IBA rows, the PANTHER tree extract. If a provider
report arrives later it should be read against this review; nothing here was taken from one.

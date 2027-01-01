# MCM8 (human, UniProtKB:Q9UJA3) review notes

## What the protein is

MCM8 is a paralog of the MCM2-7 replicative helicase subunits. It does not join MCM2-7; with
its sister paralog MCM9 it forms a separate hexameric AAA+ helicase, MCM8-9, that acts in
homologous recombination (HR).

- Not part of MCM2-7
  [source: PMID:12527764 "Overall, our data identify a new Mcm protein, which does not form part of the Mcm2-7 complex"].
- MCM8 and MCM9 form a complex, in chicken DT40 cells
  [source: PMID:22771115 "Mcm8 and Mcm9, forms a complex required for HR repair induced by ICLs."],
  in human cells
  [source: PMID:23401855 "We found that MCM8 and MCM9 physically associate with each other and that MCM8 is required for the stability of MCM9 protein in mammalian cells."],
  in mouse (PMID:22771120) and in Xenopus egg extract (PMID:23518502).
- The purified human complex is a 3'-5' DNA helicase and a DNA-stimulated ATPase that binds
  single-stranded DNA
  [source: PMID:37309874 "human MCM8/9 (HsMCM8/9) is an ATP dependent DNA helicase that unwinds fork DNA substrates with a 3'-5' polarity."]
  [source: PMID:37309874 "High affinity ssDNA binding occurs in the presence of nucleoside triphosphates, while ATP hydrolysis weakens the interaction with DNA."].
  It is a heterohexamer, a trimer of MCM8-MCM9 heterodimers
  [source: PMID:37309874 "The cryo-EM structure of the HsMCM8/9 heterohexamer was solved at 4.3 Å revealing a trimer of heterodimer configuration"]
  [source: PMID:38678026 "MCM8-9 unwinds DNA as a hexamer that assembles from dimers on DNA in the presence of ATP."].
- HROB (MCM8IP, C17orf53) binds the complex, brings it to damage sites and stimulates unwinding
  [source: PMID:31467087 "C17orf53/HROB is an OB-fold-containing factor involved in HR that acts by recruiting the MCM8-MCM9 helicase to sites of DNA damage to promote DNA synthesis."]
  [source: PMID:32528060 "Mechanistically, MCM8IP stimulates the helicase activity of MCM8-9."].
- MCM8 has no nuclear localisation signal of its own
  [source: PMID:12527764 "hMcm8 localises to the nucleus, although it is devoid of a nuclear localisation signal, suggesting that it binds to a nuclear protein."];
  the signal is in the C-terminal extension of MCM9
  [source: PMID:33539926 "is required for the nuclear import of both MCM8 and MCM9."].

## Which step of HR

Three placements have been proposed, and they are not all compatible.

1. Upstream of RAD51, promoting its recruitment
   [source: PMID:23401855 "MCM8 and MCM9 proteins are rapidly recruited to DNA damage sites and promote RAD51 recruitment."].
2. At resection, with MRN
   [source: PMID:26215093 "MCM8-9 interacts with MRN and is required for the nuclease activity and stable association of MRN with DSBs."].
3. Downstream of RAD51, in recombination-associated DNA synthesis
   [source: PMID:22771115 "Mcm8-9 works downstream of the FA and BRCA2/Rad51 pathways, and is required for HR that promotes sister chromatid exchanges, probably as a hexameric ATPase/helicase."]
   [source: PMID:28487407 "We show that MCM8-9 functions in a homologous recombination-based pathway downstream from RAD51, which is promoted by DSB induction."]
   [source: PMID:31467087 "The HROB-MCM8-MCM9 pathway acts redundantly with the HELQ helicase, and cells lacking both HROB and HELQ have severely impaired HR, suggesting that they underpin two major routes for the completion of HR downstream from RAD51."]
   [source: PMID:32528060 "MCM8IP-deficient cells exhibit HR defects, especially in long-tract gene conversion, occurring downstream of RAD51 loading, consistent with a role for MCM8IP in HR-dependent DNA synthesis."].

The later, genetically cleaner work (auxin degrons, HROB/HELQ epistasis, long-tract gene
conversion reporters) supports placement 3: MCM8-9 unwinds the donor duplex ahead of the D-loop
so that repair synthesis can continue. I treat the process as double-strand break repair via
HR (and its interstrand-crosslink form) and record the RAD51-recruitment and resection claims as
contested, non-core rows.

## Replication: claimed, then largely withdrawn

- Early papers put MCM8 in pre-replication complex assembly or elongation
  [source: PMID:15684404 "These results suggest that hMCM8 is a crucial component of the pre-RC and that the interaction between hMCM8 and hcdc6 is required for pre-RC assembly."]
  (also PMID:18072282 for co-localisation with CDC6 at the c-MYC replicator, and
  PMID:15707891 for a Xenopus elongation-helicase claim).
- Knockout animals and cells are viable and replicate DNA. For the partner MCM9
  [source: PMID:21987787 "Ablation of Mcm9 was compatible with cell proliferation and mouse viability, showing that it is nonessential for MCM2-7 loading or DNA replication."];
  for both in Xenopus extract
  [source: PMID:23518502 "we do not find Mcm9 essential for loading of Mcm2-7 complex onto chromatin during origin licensing nor detect its interaction with Cdt1 origin licensing factor."];
  DT40 knockouts of either gene are viable (PMID:22771115).
- GOA records this as a NOT annotation to DNA replication (IGI with MCM9, PMID:23401855).
- What remains is HR-dependent DNA synthesis at broken or stalled forks
  [source: PMID:28487407 "Remarkably, these cells maintain some DNA synthesis in the absence of MCM2, and this requires the MCM8-9 complex, a paralog of the MCM2-7 replicative helicase."].
- Reactome still has MCM8 inside the pre-replicative complex: the nucleoplasm TAS rows
  R-HSA-68916, 68917, 68918, 68919, 68940, 68944, 176298 and 176318 are pre-RC events whose
  cached summaries do not name MCM8, and R-HSA-9749215 "MCM8 binds CDC6" rests on PMID:15684404.
  The location those rows assert (nucleoplasm) is right; the pathway context is the contested
  part. I have not read Reactome's participant lists, so this is recorded here as a query, not
  as a source defect.

## Mismatch repair

One primary study reports that MCM9 is needed for mismatch repair and binds the MutS and MutL
complexes
[source: PMID:26300262 "MCM9, a protein involved in replication and homologous recombination, forms a complex with MMR initiation proteins (MSH2, MSH3, MLH1, PMS1, and the clamp loader RFC) and is essential for MMR."].
The abstract speaks of MCM9 and "the MCM9 complex"; it does not name MCM8. Only the abstract is
cached and the publisher full text could not be fetched with the repository tooling, so the
MCM8 rows from this paper (MutSalpha, MutSbeta and MutLbeta complex binding by IDA, and the NAS
row to GO:0070716) are left UNDECIDED.

A second paper is consistent but indirect: ectopic HORMAD1 keeps MCM8-MCM9 out of the nucleus and
the cells are mismatch-repair deficient
[source: PMID:32647118 "HORMAD1 interacts with MCM8-MCM9 complex and prevents its efficient nuclear localization. As a consequence, HORMAD1-expressing cancer cells have reduced MLH1 chromatin binding and DNA mismatch repair defects."].
It does not test loss of MCM8.

GO:0070716 "mismatch repair involved in maintenance of fidelity involved in DNA-dependent DNA
replication" has GO:0006260 DNA replication among its ancestors (QuickGO, 2026-12-05). MCM8
carries a NOT annotation to GO:0006260, so GOA currently asserts and denies the same ancestor
for this gene.

## Mitochondria

One study reports MCM8 in the mitochondrial matrix, near mtDNA
[source: PMID:36355348 "We further show that MCM8, the human ortholog of REC, also localizes to mitochondria and limits the accumulation of mtDNA mutations."]
[source: PMID:36355348 "MCM8 in the crude mitochondrial fraction was resistant to proteinase K digestion after the mitochondrial outer membrane was permeabilized"]
[source: PMID:36355348 "MCM8 is predominantly in the mitochondrial fraction, although it was also found in cytoplasmic and nuclear fractions"].
Direct evidence on the human protein from one group; the UniProt record annotates no
mitochondrial transit peptide. Kept as non-core. Whether MCM9 (which carries the nuclear localisation signal)
goes with it is not addressed.

## Gametogenesis and disease

- Mouse knockouts of either gene are sterile or subfertile with HR defects
  [source: PMID:22771120 "We generated knockout mice for MCM8 and MCM9 and show that deficiency for these genes impairs homologous recombination (HR)-mediated DNA repair during gametogenesis and somatic cells cycles."].
- Human biallelic MCM8 variants cause primary ovarian insufficiency with chromosomal instability
  (PMID:25437880; title "Exome sequencing reveals MCM8 mutation underlies ovarian failure and
  chromosomal instability").
- Helicase-dead knock-in mice separate the two germline requirements
  [source: PMID:42085144 "this activity is dispensable for meiotic recombination but critically required for mitotic HR and primordial germ cell (PGC) development."].
  So the ovarian insufficiency is explained by loss of the germ-cell pool during primordial germ
  cell proliferation, not by a failure of meiotic recombination as such. This matters for how
  the disease mechanism is described: "meiotic recombination helicase" is not what the mouse
  data show for the enzymatic activity.
- GeneReviews "MCM8/MCM9-Related Syndromes" (PMID:42302138) was fetched; the cached text is the
  clinical summary and says nothing usable about gene function, so it is not cited for function.

All of this shows MCM8 is necessary for gametogenesis. The process it performs a step of is HR
repair; the gamete-generation rows are kept as non-core consequences.

## PANTHER tree (MCM8-phylo.yaml)

- PANTHER 19.0: MCM8 is in PTHR11630:SF47. The MCM complex, single-stranded DNA binding and
  single-stranded DNA helicase IBA rows are placed at the Archaea-Eukaryota root of the whole MCM
  family (PTN000179711, 905 leaves), and their seeds are MCM2-7 paralogs (for the complex row,
  MCM8 itself and two orthologs are also seeds).
- The HR row is placed at the Deuterostomia node of the MCM8 subfamily (PTN000179849), seeded by
  MCM8 itself and its orthologs. `just paint-losses` reports no losses on the path.
- Reading: helicase activity and single-stranded DNA binding are ancestral to the family and
  directly shown for human MCM8-9, so those rows stand. "MCM complex" at the root is true only
  because GO:0097362 MCM8-MCM9 complex is_a GO:0042555 MCM complex; for this gene the informative
  term is the child.

## Protein-binding rows

- MCMBP (PMID:22540012, PMID:24299456, PMID:25036637): the cached texts do not mention MCM8
  (22540012 full text has no MCM8 string; 24299456 abstract is about MCM7, MCM3 and MCM5;
  25036637 is a chaperone interactome). Uninformative; removed under the protein-binding policy.
- RAD51 (PMID:23401855), MLH1 and MSH2 (PMID:26300262), MLH1 (PMID:33961781, BioPlex), MCM9
  (PMID:26300262, PMID:33961781), HROB (PMID:31467087): removed as bare protein binding. The MCM9
  and HROB interactions are real and central; they are stated in the core function and by the
  MCM8-MCM9 complex rows.

## Provider deep research

This review was made without provider deep research. The coordinator queued an OpenScientist run for
MCM8, but the queue had not reached it when the review was finished (no
`MCM8-deep-research-openscientist.md` in this folder and no run log at 04:55 UTC on 2026-12-05,
after waiting as instructed). The review rests on the cached publications, the UniProt record,
QuickGO and OLS lookups and, where the gene has IBA rows, the PANTHER tree extract. If a provider
report arrives later it should be read against this review; nothing here was taken from one.

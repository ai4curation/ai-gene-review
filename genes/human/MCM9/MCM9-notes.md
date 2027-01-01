# MCM9 (human, UniProtKB:Q9NXL9) review notes

## What the protein is

MCM9 is a paralog of the MCM2-7 replicative helicase subunits. With MCM8 it forms a separate
hexameric AAA+ helicase, MCM8-9, that acts in homologous recombination (HR). The displayed
isoform (L, Q9NXL9-1) has the MCM helicase core plus a long C-terminal extension that MCM8 lacks.

- Complex with MCM8, in chicken DT40 cells
  [source: PMID:22771115 "Mcm8 and Mcm9, forms a complex required for HR repair induced by ICLs."],
  in human cells
  [source: PMID:23401855 "We found that MCM8 and MCM9 physically associate with each other and that MCM8 is required for the stability of MCM9 protein in mammalian cells."],
  in mouse (PMID:22771120) and in Xenopus egg extract (PMID:23518502).
- The purified human complex is a 3'-5' DNA helicase that binds single-stranded DNA
  [source: PMID:37309874 "human MCM8/9 (HsMCM8/9) is an ATP dependent DNA helicase that unwinds fork DNA substrates with a 3'-5' polarity."]
  [source: PMID:37309874 "High affinity ssDNA binding occurs in the presence of nucleoside triphosphates, while ATP hydrolysis weakens the interaction with DNA."],
  and works as a hexamer
  [source: PMID:38678026 "MCM8-9 unwinds DNA as a hexamer that assembles from dimers on DNA in the presence of ATP."].
- HROB (MCM8IP) recruits it to damage and stimulates unwinding
  [source: PMID:31467087 "C17orf53/HROB is an OB-fold-containing factor involved in HR that acts by recruiting the MCM8-MCM9 helicase to sites of DNA damage to promote DNA synthesis."]
  [source: PMID:32528060 "Mechanistically, MCM8IP stimulates the helicase activity of MCM8-9."].
- The C-terminal extension carries the nuclear localisation signal for both subunits and a
  BRC-like motif that binds RAD51
  [source: PMID:33539926 "is required for the nuclear import of both MCM8 and MCM9."]
  [source: PMID:33539926 "The MCM9-BRCv directly interacts with and recruits RAD51 downstream to MMC-induced damage to aid in DNA repair."].

## Which step of HR

As for MCM8 (see MCM8-notes.md in the MCM8 folder for the full argument): early studies placed
the complex before RAD51 loading
[source: PMID:23401855 "MCM8 and MCM9 proteins are rapidly recruited to DNA damage sites and promote RAD51 recruitment."]
or at MRN-dependent resection
[source: PMID:26215093 "MCM8-9 interacts with MRN and is required for the nuclease activity and stable association of MRN with DSBs."];
degron, epistasis and reporter studies place it after RAD51, in recombination-associated DNA
synthesis
[source: PMID:28487407 "We show that MCM8-9 functions in a homologous recombination-based pathway downstream from RAD51, which is promoted by DSB induction."]
[source: PMID:31467087 "The HROB-MCM8-MCM9 pathway acts redundantly with the HELQ helicase, and cells lacking both HROB and HELQ have severely impaired HR, suggesting that they underpin two major routes for the completion of HR downstream from RAD51."].
The MRN co-immunoprecipitation itself is direct
[source: PMID:26215093 "MCM9 immunoprecipitates contained not only MCM8 but also MRE11, NBS1 and RAD50"],
so the protein-containing complex binding row is kept as non-core.

## Replication

- MCM9 was first reported to bind Cdt1 and be needed for pre-replication complex assembly in
  Xenopus extract (PMID:18657502, title "MCM9 binds Cdt1 and is required for the assembly of
  prereplication complexes").
- That was not reproduced
  [source: PMID:23518502 "we do not find Mcm9 essential for loading of Mcm2-7 complex onto chromatin during origin licensing nor detect its interaction with Cdt1 origin licensing factor."],
  and mice without Mcm9 are viable
  [source: PMID:21987787 "Ablation of Mcm9 was compatible with cell proliferation and mouse viability, showing that it is nonessential for MCM2-7 loading or DNA replication."].
- GOA has a NOT annotation to DNA replication (IGI with MCM8, PMID:23401855), and UniProt states
  the complex "is dispensable for DNA replication and S phase progression (PubMed:23401855)".

## Mismatch repair

[source: PMID:26300262 "MCM9, a protein involved in replication and homologous recombination, forms a complex with MMR initiation proteins (MSH2, MSH3, MLH1, PMS1, and the clamp loader RFC) and is essential for MMR."]
[source: PMID:26300262 "The MCM9 complex has a helicase activity that is required for efficient MMR since wild-type but not helicase-dead MCM9 restores MMR activity in Mcm9-/- cells."]
[source: PMID:26300262 "MCM9 loading onto chromatin is MSH2-dependent, and in turn MCM9 stimulates the recruitment of MLH1 to chromatin."]

- One primary study tests MCM9 loss directly; only its abstract is cached and the full text
  could not be fetched with the repository tooling. A PubMed search of 2026-12-05
  ("MCM9 AND (mismatch repair OR microsatellite instability)") returned it, a review
  (PMID:37378315), clinical reports, and one further primary paper that is consistent with it but
  indirect: ectopic HORMAD1 keeps MCM8-MCM9 out of the nucleus and the cells show less MLH1 on
  chromatin and a mismatch-repair defect
  [source: PMID:32647118 "HORMAD1 interacts with MCM8-MCM9 complex and prevents its efficient nuclear localization. As a consequence, HORMAD1-expressing cancer cells have reduced MLH1 chromatin binding and DNA mismatch repair defects."].
  The cached text of that paper reports no MCM8 or MCM9 depletion experiment (no match for
  knockdown, depletion or knockout of either).
- The MutSalpha, MutSbeta and MutLbeta complex binding rows are experimental (IDA) from this
  paper; they are kept as non-core on the curator's reading.
- GO:0070716 (the term GOA uses) has GO:0006260 DNA replication among its ancestors (QuickGO,
  2026-12-05), while MCM9 has a NOT annotation to GO:0006260. I propose the genus, GO:0006298
  mismatch repair, and drop the replication context.
- The repository's mismatch-repair module (modules/eukaryotic_mismatch_repair.yaml) lists "the
  MCM9 helicase and WRN, which modulate MMR but are not RGD members" as out of scope. That is
  consistent with this review: mismatch repair is recorded on the annotation rows, not as a
  core function.
- The homologous-recombination module (modules/homologous_recombination_dsb_repair.yaml) does
  not mention MCM8, MCM9, HROB or HELQ. Its D-loop extension step names polymerases delta and
  eta only. This review places MCM8-9 at that step, as the helicase that supports
  recombination-associated synthesis; the module has no helicase there.

## Gametogenesis and disease

- Mouse: germ-cell depletion in both sexes
  [source: PMID:21987787 "Mcm9 mutants underwent p53-independent embryonic germ-cell depletion in both sexes, with males also exhibiting defective spermatogonial stem-cell renewal."]
  [source: PMID:22771120 "We generated knockout mice for MCM8 and MCM9 and show that deficiency for these genes impairs homologous recombination (HR)-mediated DNA repair during gametogenesis and somatic cells cycles."].
- Human: recessive primary ovarian insufficiency with short stature and chromosomal instability
  [source: PMID:25480036 "A combination of SNP arrays, comparative genomic hybridization arrays, and whole-exome sequencing analyses identified homozygous pathogenic variants in MCM9, a gene implicated in homologous recombination and repair of double-stranded DNA breaks."].
- Helicase-dead knock-in mice
  [source: PMID:42085144 "this activity is dispensable for meiotic recombination but critically required for mitotic HR and primordial germ cell (PGC) development."].
  The germ-cell loss is embryonic, in proliferating germ cells, and is not a failure of meiotic
  recombination.
- GeneReviews "MCM8/MCM9-Related Syndromes" (PMID:42302138) was fetched; the cached text is
  clinical and is not cited for gene function.

## PANTHER tree (MCM9-phylo.yaml)

PANTHER 19.0: MCM9 is in PTHR11630:SF48. Same pattern as MCM8: MCM complex, single-stranded DNA
binding and single-stranded DNA helicase rows sit at the Archaea-Eukaryota family root
(PTN000179711) with MCM2-7 paralog seeds; the HR row sits at the Eukaryota node of the MCM9
subfamily (PTN000179800), seeded by MCM9 itself and its orthologs. No PAINT losses on the path.

## Protein-binding rows

Nine bare protein-binding rows: MCM8 (PMID:26215093, PMID:26300262, PMID:33961781), RAD51
(PMID:23401855), mismatch-repair proteins (PMID:26300262, three rows), MLH1 (PMID:33961781,
BioPlex) and MSH6 (PMID:35271311, OpenCell). All removed under the protein-binding policy as
uninformative; the MCM8 partnership is carried by the MCM8-MCM9 complex rows and the
mismatch-repair interactions by the MutS/MutL complex binding rows.

## Isoforms

UniProt lists four isoforms (L displayed, M, S, 4). GOA has no isoform-specific rows and I did
not find function assigned to a specific isoform in the papers read, so no functional isoforms
are recorded. Isoforms without the C-terminal extension would lack the nuclear localisation
signal and the RAD51-binding motif; whether they are made as protein was not checked.

## Provider deep research

This review was made without provider deep research. The coordinator queued an OpenScientist run for
MCM9, but the queue had not reached it when the review was finished (no
`MCM9-deep-research-openscientist.md` in this folder and no run log at 04:55 UTC on 2026-12-05,
after waiting as instructed). The review rests on the cached publications, the UniProt record,
QuickGO and OLS lookups and, where the gene has IBA rows, the PANTHER tree extract. If a provider
report arrives later it should be read against this review; nothing here was taken from one.

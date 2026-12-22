# CNGA2 (Q16280) — research notes

Human cyclic nucleotide-gated channel alpha-2, the pore-forming ("principal") subunit of the
olfactory CNG channel. 664 aa, X-linked (Xq28 region, chrX:150.9 Mb), MANE NM_005140.3 /
NP_005131.1. PANTHER PTHR45638 (Cyclic Nucleotide-Gated Cation Channel), subfamily
PTHR45638:SF3 "CYCLIC NUCLEOTIDE-GATED OLFACTORY CHANNEL", shared with rat Q00195, bovine
Q03041 and catfish P55934 (`interpro/panther/PTHR45638/PTHR45638-entries.csv`).

Selected for this batch because its GOA has **no positive experimental row of any kind**: 7 IBA,
7 IEA, 6 ISS and 4 Reactome TAS rows (26 total; counts are exact rows in `CNGA2-goa.tsv`, not
descendant-inclusive).

## Headline finding: there IS direct human experimental evidence, published after the Affinage run

**PMID:41131016** (Xue, Gan, Zeng & Jiang, *Nat Commun* 2025;16:9380; PDB 9UPF/9UPG, both
cross-referenced from the UniProt entry) determines cryo-EM structures of the **human** olfactory
CNG channel and characterises it functionally. The construct is unambiguously human:

> "A tri-cistronic construct containing the human genes CNGA2, CNGA4, and CNGB1b, with each pair
> of neighboring genes linked by a P2A self-cleaving peptide, was used for the expression of
> heterotetrameric channel proteins" (METHODS)

What it establishes for human CNGA2:

- **2:1:1 heterotetramer** — "The expression of this tri-cistronic construct in HEK293F cells
  using the BacMam system yielded a CNGA2/A4/B1b complex in 2:1:1 stoichiometry." The two A2
  subunits sit diagonally: "the two principal A2 subunits are positioned diagonally rather than
  adjacently, yielding an A2-B1b-A2-A4 complex assembly" (RESULTS).
- **cAMP activation of the human channel** — "it can be activated by cytosolic cAMP with an EC50
  of ~5 μM and blocked by extracellular Ca2+ with a Ki of about 160 μM"; Fig. 1a gives
  "EC50 = 4.9 ± 0.5 µM, and n = 1.51 ± 0.15" from excised patches (RESULTS).
- **cAMP bound in the A2 CNBD** — "The density from the bound cAMP is visible in all CNBDs, which
  are highly conserved among all subunits" (RESULTS). cAMP is in the *anti* conformation; cGMP
  binds CNG/HCN channels in *syn*.
- **Pore chemistry in human numbering** — "In the selectivity filter, A2 and A4 contain an acidic
  residue (Glu340 in A2 and Asp234 in A4) at the external entrance of the channel important for
  Ca2+ binding within the filter that blocks monovalent currents"; the gate is Phe364/Val368 in A2
  (RESULTS). These are exactly the residues UniProt annotates (FT REGION 337..340 "Selectivity
  filter"; FT SITE 364, 368 "Central gate") but **cites only as ECO:0000250 by-similarity from
  human CNGA1 P29973**.
- **CaM does not bind CNGA2 in the native channel** — "This is consistent with our structural
  analysis showing that CaM binding in the native channel does not involve the A2 subunit."
  Cross-linking MS puts both CaM lysines exclusively on B1b; CaM1 is B1b 557-587 and CaM2 is B1b
  1107-1119, and deleting either abolishes Ca2+/CaM inhibition. CaM *does* bind and inhibit the
  CNGA2 homomer (older work, cited there as refs 21,25,31,39), so the UniProt keyword
  "Calmodulin-binding" on Q16280 is not wrong, but the native-channel site is on CNGB1b.

This paper is **absent from the Affinage record** (Affinage run 2026-06-09; paper published
2025-10-23) and is cited nowhere in the GOA rows. It is the single most relevant reference for
this gene and the reason several rows can now be grounded on human protein rather than on rodent
orthologues.

### Direct precedent for the cAMP-binding proposal

UniProt curated **GO:0030552 cAMP binding, IDA, PMID:34699778** onto human CNGA1 (P29973) and
human CNGB1 (Q14028) — Barret et al., *Neuron* 2022, "Structural mechanisms of assembly,
permeation, gating, and pharmacology of native human rod CNG channel", the rod counterpart from
the same laboratory (checked in QuickGO by `geneProductId` + `goId=GO:0030552&goUsage=exact`;
the query returns 20,674 annotations to that term overall, so it is not a false-negative query).
GO:0030552 is a leaf term — its only descendant is itself — so exact and descendant-inclusive
counts are identical throughout; every per-protein count below was run both ways and agreed.
Human CNGA2 has **0** rows for GO:0030552 (exact or descendant-inclusive), and so do rat Q00195,
mouse Q62398, bovine Q03041, human CNGA3 Q16281, CNGA4 Q8IV77 and CNGB3 Q9NQW8. The olfactory
channel is the one CNG channel whose physiological ligand is cAMP, so this is a conspicuous gap:
GOA gives CNGA2 cGMP binding (IBA) and no cAMP binding.

## Human genetics: CNGA2 loss of function causes isolated congenital anosmia

- **PMID:28572688** (Sailani et al., *Sci Rep* 2017). Large consanguineous Iranian family
  segregating isolated congenital anosmia (ICA) in an X-linked pattern; exome sequencing of five
  affected and five healthy members left one candidate after frequency filtering, a stop gain in
  *CNGA2*: c.577C>T; p.Arg193*. RESULTS: "We confirmed this variant by Sanger sequencing (Fig. 1B)
  and showed that the variant co-segregates with the disease as all the five affected individuals
  have a hemizygous mutation (one mutation on the X chromosome in males), while unaffected family
  members are heterozygous or homozygous for the reference allele." Smell-test scores in Table 1
  are 0/24 or 7/24 for affected males against 19-20/24 for unaffected relatives.
  - Checked against the sequence in `CNGA2-uniprot.txt`: residue 193 is indeed Arg, and it lies
    inside the S2 helix (FT TRANSMEM 177..197), so p.Arg193* removes S3-S6, the pore, the
    selectivity filter and the whole CNBD. Unambiguous loss of function.
  - Internal inconsistency in the paper, noted but not GO-relevant: the abstract and Table 1 give
    c.577C>T while the Fig. 1B legend says "c.950 C > T (p.Arg193*)". c.577 is the first base of
    codon 193, so the abstract/Table 1 coordinate is the self-consistent one.
- **PMID:38148624** (2024, ICA candidate-gene study) independently found "a rare stop gain mutation
  in CNGA2 (rs1396710739) with a dominant inheritance pattern in Family 25", and lists CNGA2 first
  among the nine genes implicated in ICA to date.
- Karstensen et al. 2015 (two anosmic brothers with a *CNGA2* truncating variant) is the first
  report; cited by both papers above, not separately fetched.
- Orphanet 88620 "Isolated congenital anosmia" and OMIM 300338 are cross-referenced from the
  UniProt entry.

Together these are IMP-grade human evidence that CNGA2 is required for the sense of smell, and
they match the mouse genetics exactly (mouse Cnga2 Q62398 carries GO:0007608 sensory perception of
smell by IMP twice, PMID:10798394 and PMID:21516098, assigned by MGI — checked in QuickGO). Human
CNGA2 carries no GO:0007608 row and no descendant of it.

## What the rest of the "CNGA2" literature actually studied — species matters

Every mechanistic paper in the Affinage record is rodent, bovine or a rodent cell line. None of
them is human, and the record never says so:

| PMID | What it studied | Species |
|---|---|---|
| 10531436 | OCNC1/Cnga2 knockout: thinner olfactory epithelium, smaller bulbs, reduced OMP/GAP-43/TH | **mouse** |
| 11257220 | X-inactivation mosaic: Cnga2-deficient OSNs depleted, odorant-exposure dependent | **mouse** |
| 15928936 | E342 and voltage/state-dependent dequalinium block | **rat** (same system as below) |
| 16533895 | E342K/R switches cation→anion selectivity: "two mutant homomeric **rat** olfactory CNGA2 channels expressed in HEK293 cells" (ABSTRACT) | **rat** |
| 24287615 | Ligand-binding hysteresis: "inside-out patches of Xenopus laevis oocytes expressing **bovine** homotetrameric CNGA2 channels (accession number: X55010)" (METHODS) | **bovine** |
| 18292397 | Adenosine/A2B-driven Ca2+ influx: H5V cells (mouse endothelial line), bovine aortic endothelial cells, mouse aortic strips | **mouse/bovine** |
| 19729961 | ATP/P2Y1 non-capacitative Ca2+ entry, same system | **mouse/bovine** |
| 22009938 | Axonal convergence, Cyp26B1 feedback | **mouse** |
| 34186026 | H2S sensing by type B cells of the main olfactory epithelium, Cnga2-dependent | **mouse** |

**Residue-numbering check.** Affinage repeatedly calls the pore glutamate "E342". That is the
**rat** number. Rat Q00195 and human Q16280 are both 664 aa, but the sequences are offset by two
residues through the pore region: rat 330-350 is `LYWSTLTLTTIGETPPPVKDE` (342 = Glu), human
330-350 is `WSTLTLTTIGETPPPVKDEEY` (340 = Glu, **342 = Pro**). The human selectivity filter is
T337-I338-G339-**E340**, exactly as PMID:41131016 reports for the human A2 subunit and as UniProt
annotates. So "CNGA2 E342" is a true statement about rat CNGA2 and a false one about this entry.

**Homotetramer vs heterotetramer.** Affinage says "The channel assembles as a homotetramer". The
homotetramer is the heterologous-expression form used in the rat/bovine biophysics; the native
olfactory channel is the 2:1:1 CNGA2/CNGA4/CNGB1b heterotetramer, as UniProt's SUBUNIT line and
PMID:41131016 both state. PMID:24287615's own introduction says the same: wild-type olfactory CNG
channels are heterotetramers of two CNGA2, one CNGA4 and one CNGB1b, "of which only CNGA2 subunits
can form functional homotetrameric channels".

## Trafficking, and the three Reactome Golgi rows

GOA carries `located_in GO:0030660 Golgi-associated vesicle membrane` three times, as TAS from
three reactions of Reactome's "VxPx cargo-targeting to cilium" pathway (R-HSA-5623524 exocyst
binds RAB3IP, R-HSA-5623525 cargo vesicles bud from the TGN, R-HSA-5623527 delivery to the ciliary
membrane), plus `located_in GO:0060170 ciliary membrane` from R-HSA-5623527. The three cached
Reactome entries (`reactome/R-HSA-5623524.md`, `-5623525.md`, `-5623527.md`) are the pathway
summaries only; **none of them names CNGA2**, and the cache holds no participant list. Two
observations:

1. Human CNGA2 has no cytoplasmic VxPx motif. Scanning the sequence for `V.P.` returns exactly one
   hit, V308-Y-P-N, and residues 297-319 are the **extracellular** loop (FT TOPO_DOM
   297..319 Extracellular). A VxPx ciliary-targeting motif is read on the cytoplasmic face by
   ARF4/ASAP1, so a motif in an extracellular loop cannot be it.
2. The ciliary-targeting determinant of the olfactory channel is on the modulatory subunits, not
   on CNGA2. **PMID:16980309** (Michalakis et al., mouse Cngb1 knockout): "This CNGA2/CNGA4 channel
   was targeted to the plasma membrane of olfactory knobs, but failed to be trafficked into
   olfactory cilia", with a similar defect in Cnga4-null mice.

So CNGA2 most likely does ride in post-Golgi ciliary cargo vesicles — as part of the assembled
channel — but Reactome's basis for placing it in a *VxPx-containing* cargo set is not visible from
here and is probably inherited from its partners. The rows are kept as non-core (transit, not
residence) and the set membership is raised as a `CHECK` query to Reactome rather than asserted as
an error, since the participant list could settle it either way.

R-HSA-381753 "Olfactory Signaling Pathway" is cross-referenced from UniProt but is not a GOA row
here and has no cached entry, so nothing is quoted from it.

## PAINT: the IBA rows, read offline

`data.pantherdb.org` is blocked in this environment, so `just phylo` could not be run and no
`CNGA2-phylo.yaml` exists; the PANTHER tree itself was not inspected. The repo's local PAINT
extract `interpro/panther/PTHR45638/PTHR45638-paint.tsv` does exist and accounts for all seven IBA
rows, with seed lists that match the GOA WITH/FROM column exactly:

- **PTN000025806** (taxon:33213, Bilateria): GO:0005222 cAMP-activated cation channel activity,
  GO:0030553 cGMP binding, GO:0007606 sensory perception of chemical stimulus.
- **PTN000811708** (taxon:6072, Eumetazoa): GO:0005886 plasma membrane, GO:0017071 CNG channel
  complex, GO:0005223 cGMP-activated cation channel activity, GO:0098655 monoatomic cation
  transmembrane transport.

Two things worth recording:

- CNGA2's own orthologues are among the seeds (rat RGD:2367 = Cnga2, bovine Q03041), and that is
  the expected and correct pattern, not circularity.
- The file carries one IRD: `PTHR45638 PTN002900733 GO:0007606 P IRD true PANTHER:PTN000025806
  taxon:117571`, i.e. chemosensation is *withdrawn* at a Euteleostomi node that also gains
  GO:0060041 visual perception from MGI:MGI:1341818. That is the rod/CNGA1 branch, not CNGA2's; no
  PAINT loss sits on the path to CNGA2, which still receives GO:0007606 (GOA date 20250408, the
  same day as the IRD). Nothing here is overruled, so no `propagation_review` argues against a
  node placement.

## ISS donors — all verified, all carry the term experimentally

Checked each donor in QuickGO (`geneProductId=UniProtKB:<acc>`), reading the `assignedBy` field
rather than assuming the MOD:

| Human row | Donor | Donor's own evidence for the term | Assigned by (donor row) |
|---|---|---|---|
| GO:0006813 potassium ion transport | Q00195 **rat** Cnga2 | IDA, PMID:10377344 | UniProt |
| GO:0006814 sodium ion transport | Q00195 **rat** Cnga2 | IDA, PMID:10377344 | UniProt |
| GO:0006816 calcium ion transport | Q00195 **rat** Cnga2 | IDA, PMID:9878057 | UniProt |
| GO:0060170 ciliary membrane | Q62398 **mouse** Cnga2 | IDA, PMID:28053034 | ARUK-UCL |
| GO:0098804 non-motile cilium membrane | Q62398 **mouse** Cnga2 | IDA, PMID:16980309 and PMID:34186026 | UniProt |
| GO:1904880 response to hydrogen sulfide | Q62398 **mouse** Cnga2 | IDA, PMID:34186026 | UniProt |

Every donor carries the transferred term by direct experiment, so none of these is the
"donor does not carry the term" case that the batch-5 convention covers. The human GO:0060170 ISS
row is itself assigned by **ARUK-UCL**, and the GO:0098804 / GO:1904880 ISS rows by **UniProt**;
the IEA projections of the same three terms come from **Ensembl** (GO_REF:0000107) and **UniProt**
(GO_REF:0000120, GO_REF:0000044-style SubCell mapping).

## Expression

UniProt records `HPA; ENSG00000183862; Not detected.` and `Bgee; ENSG00000183862; Expressed in
testis and 1 other cell type or tissue.` Protein existence is nonetheless PE 1 (evidence at protein
level). The "not detected" is almost certainly a sampling artefact: HPA and GTEx do not sample
olfactory epithelium, which is the only tissue where this channel is known to be abundant. The
human genetics above show the gene is expressed and essential in that tissue. This is worth saying
explicitly because a low-expression record could otherwise be read as an argument against the
olfactory annotations.

## Open questions / curation gaps

1. **cAMP binding is missing from GOA for CNGA2** while CNGA1 and CNGB1 have it by IDA from the
   analogous rod structure. Proposed here as a NEW IDA row on PMID:41131016.
2. **GO:0007608 sensory perception of smell is missing from human CNGA2** while mouse Cnga2 has it
   by IMP twice and bovine CNGA2 has it by ISS. Proposed here as a NEW IMP row on PMID:28572688.
   (Curation gap, not a knowledge gap: three human families settle it.)
3. **UniProt has not yet taken up PMID:41131016.** Entry version 189 (04-NOV-2026) adds PDB
   9UPF/9UPG and `ECO:0007829|PDB:9UPG` secondary-structure features, but FUNCTION, SUBUNIT,
   SUBCELLULAR LOCATION, the cyclic-nucleotide BINDING sites, the selectivity filter and the gate
   are all still `ECO:0000250` by-similarity from Q00195/Q62398/P29973. The 2:1:1 stoichiometry
   and the Glu340/Phe364/Val368 assignments can now be cited to the human structure directly.
4. **Is the human olfactory channel's K+ flux physiologically relevant?** The rat IDA shows K+
   permeation; nothing identifies a role for K+ movement through this channel in olfactory
   transduction, where the signal is Na+/Ca2+ influx. Kept non-core for that reason.
5. **The extra-olfactory CNGA2 literature is entirely non-human and siRNA/pharmacology-based**
   (endothelial Ca2+ entry, carotid-body glomus cells). No GOA row asserts it, and none is
   proposed: "A CNGA2-specific siRNA markedly decreased the Ca2+ influx and the cation current in
   H5V cells" (PMID:18292397) is mouse-line evidence for a mouse channel.
6. **Are there human type B olfactory sensory neurons?** The H2S annotation rests entirely on a
   mouse cell class (PMID:34186026). Kept non-core on the human entry for that reason.
7. **CaM binding to CNGA2.** The native-channel CaM sites are on CNGB1b (PMID:41131016), yet the
   CNGA2 homomer is CaM-inhibited through an N-terminal site. UniProt's `KW Calmodulin-binding` on
   Q16280 therefore describes the homomer, not the native channel. No GO row asserts
   calmodulin binding for CNGA2, which is the right outcome; worth stating so a future curator
   does not add one from the keyword.

## Verdict summary

Core: CNGA2 is the pore-forming subunit of the olfactory CNG channel — a cAMP-gated, non-selective
cation channel in the ciliary membrane of olfactory sensory neurons, assembled 2:1:1 with CNGA4
and CNGB1b, whose Na+/Ca2+ influx is the receptor current of smell.

- ACCEPT (core): GO:0005222 (cAMP-activated cation channel activity), GO:0017071 (channel
  complex), GO:0005886 (plasma membrane, `is_active_in`), GO:0098655 (cation transmembrane
  transport), GO:0060170 ×3 and GO:0098804 ×2 (ciliary / non-motile cilium membrane),
  GO:0006814 and GO:0006816 (Na+ and Ca2+ transport).
- KEEP_AS_NON_CORE: GO:0005223 and GO:0030553 (cGMP gating and cGMP binding — real, but the
  physiological ligand here is cAMP), GO:0006813 (K+ permeation with no identified role),
  GO:0030660 ×3 (post-Golgi transit), GO:1904880 ×2 (mouse type-B-cell H2S response).
- TOO_GENERAL: GO:0005216, GO:0005221, GO:0006811, GO:0055085, GO:0016020, GO:0007606 — each an
  ancestor of a term this review asserts; none of them MODIFYable, because each rests on a
  family-wide InterPro signature or a clade-wide PAINT node that cannot reach the deeper term.
- NEW: GO:0030552 cAMP binding (IDA, PMID:41131016) and GO:0007608 sensory perception of smell
  (IMP, PMID:28572688).
- No REMOVE and no MARK_AS_OVER_ANNOTATED: nothing in this GOA is false.

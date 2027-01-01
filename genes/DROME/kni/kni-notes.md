# knirps (kni / NR0A1 / CG4717; UniProt P10734) — curation notes

Drosophila melanogaster. FlyBase FBgn0001320. 429 aa. PE1 (evidence at protein level).

## Summary of what kind of protein this is

Knirps is a zygotic **gap gene** product and a member of the **nuclear receptor superfamily,
subfamily NR0A** (AltName in UniProt: "Nuclear receptor subfamily 0 group A member 1"). It is a
sequence-specific, nuclear **transcriptional repressor**.

Architecture (from UniProt P10734 features):
- N-terminal **C4-type (two Zn-finger) nuclear-receptor DNA-binding domain**: `DNA_BIND 2..78`
  ("Nuclear receptor"), with `ZN_FING 5..25` and `ZN_FING 42..66` both "NR C4-type".
- The rest of the 429-aa protein is largely **intrinsically disordered / low-complexity**
  (`REGION 112..148, 223..250, 338..357, 375..397` "Disordered"; several low-complexity /
  polar COMPBIAS regions). **There is NO ligand-binding domain (LBD).** This is the hallmark of
  the NR0 ("knirps-like") subfamily: they retained the NR-type DBD but lost the LBD, so they act
  as **ligand-independent / orphan** factors, not hormone-activated receptors.
- UniProt SIMILARITY: "Belongs to the nuclear hormone receptor family. NR0 subfamily."
- PANTHER family: `PTHR48092`, cross-referenced from the UniProt record itself
  (`kni-uniprot.txt:175`, `DR   PANTHER; PTHR48092; KNIRPS-RELATED PROTEIN-RELATED; 1.`), and
  fetched to `interpro/panther/PTHR48092/`. Note the naming discrepancy: InterPro/PANTHER's own
  entry name for this family is "Nuclear hormone receptor family NR3 subfamily" (integrated into
  IPR050200), which does **not** match the NR0A subfamily assignment UniProt gives kni. The
  UniProt `DR` line is what places kni in this family; the family's NR3 name reflects the
  vertebrate steroid receptors that dominate it, and is a further illustration of why the
  vertebrate-receptor IBAs (`nuclear receptor activity`, `estrogen response element binding`)
  over-propagate onto this LBD-less orphan factor.
- UniProt FUNCTION: "Transcriptional repressor. Binds to multiple sites in the eve stripe 3
  enhancer element. Plays an essential role in the segmentation process both by refining the
  expression patterns of gap genes and by establishing pair-rules stripes of gene expression."
  (ECO:0000269|PubMed:8670869)
- UniProt SUBCELLULAR LOCATION: Nucleus.
- UniProt INTERACTION block lists physical partners **CtBP (O46036)** and **gro/Groucho (P16371)**.

## Molecular function: short-range transcriptional repression

Knirps is the prototypical **short-range repressor**: it acts locally (~100 bp) to quench
activators or block basal promoters, in contrast to long-range repressors such as Hairy (>1 kb).

- [source: PMID:19805071 "Short-range repressors function in a local fashion to interfere with the activity of activators or basal promoters within ≈100 bp. In contrast, long-range repressors such as Hairy act over distances >1 kb."]
- [source: PMID:10982842 "Repressors such as Knirps, Krüppel, and Snail mediate short-range repression and interact with the dCtBP corepressor."]

Structure-function work identified **two separable repression activities** in Knirps, one dependent
on dCtBP and one independent of it:

- [source: PMID:10982842 "Two distinct repression functions were identified in Knirps."]
- [source: PMID:10982842 "One repression activity depends on dCtBP binding, and this function maps to a C-terminal region of Knirps that contains a dCtBP binding motif."]
- [source: PMID:10982842 "an N-terminal region was identified that represses in a CtBP mutant background and does not bind to the dCtBP protein in vitro."]

The CtBP-independent activity is executed through **Groucho**, recruited via an eh1-like motif —
i.e., Groucho is a genuine cofactor of a *short-range* repressor, overturning the older "CtBP =
short-range / Groucho = long-range" model:

- [source: PMID:19805071 "we report that Groucho is a functional part of the Knirps short-range repression complex."]
- [source: PMID:19805071 "The corepressor interaction is mediated via an eh-1 like motif present in the N terminus and a conserved region present in the central portion of Knirps."]
- [source: PMID:19805071 "We also show that this interaction is important for the CtBP-independent repression activity of Knirps and is required for regulation of even-skipped."]

So the **core molecular function** is best captured as: DNA-binding transcription **repressor**
activity (RNA Pol II-specific; GO:0001227), enabled by **sequence-specific DNA binding** through the
C4 Zn-finger DBD (GO:0043565 / GO:0008270 zinc-ion binding), and mechanistically executed by
**transcription corepressor binding** (GO:0001222) to dCtBP and Groucho.

### DNA binding demonstrated in vivo
Genome-wide ChIP (blastoderm) using anti-KNI antibodies shows kni is one of the six maternal/gap
factors binding thousands of genomic regions:
- [source: PMID:18271625 "Data were obtained using affinity-purified antibodies to KNI, KR, HB, GT, BCD, and CAD."]
- [source: PMID:18271625 "these sequence-specific DNA binding proteins bind with quantitatively different specificities to highly overlapping sets of several thousand genomic regions in blastoderm embryos."]

## Biological processes

### 1. Trunk/abdominal segmentation and A-P axis (the canonical, core role)
kni is one of the four zygotic gap genes (with hb, Kr, gt) acting downstream of Bicoid/Caudal to
segment the trunk:
- [source: PMID:18271625 "four targets of BCD and CAD—hunchback (hb), Krüppel (Kr), knirps (kni), and giant (gt)—the gap genes"]
- [source: PMID:18271625 "These six genes encode transcription factors that work together to segment the A-P axis of the embryonic trunk"]
- UniProt: "Plays an essential role in the segmentation process both by refining the expression
  patterns of gap genes and by establishing pair-rules stripes of gene expression."

### 2. Tracheal (open tracheal system) cell migration and branch morphogenesis
Redundantly with its paralog knrl, kni controls tracheal branching, in part by repressing *spalt*
downstream of Dpp:
- [source: PMID:9811580 "two genes encoding the transcription factors KNIRPS and KNIRPS RELATED possess multiple and redundant functions during tracheal development."]
- [source: PMID:9811580 "knirps/knirps related activity is necessary to mediate DPP signaling which is required for tracheal cell migration and formation of the dorsal and ventral branches."]
- [source: PMID:9811580 "in dorsal tracheal cells knirps/knirps related activity represses the transcription factor SPALT; this repression is essential for secondary and terminal branch formation."]
- [source: PMID:9811580 "the border between cells acquiring dorsal branch and dorsal trunk identity is established by the direct interaction of KNIRPS with a spalt cis-regulatory element."]

This is a genuine, well-documented developmental deployment but is a *secondary* biological role
relative to embryonic segmentation; it uses the same repressor MF.

### 3. Endoreduplication domains in the gut
kni/knrl spatially restrict endocycle (endoreduplication) domains in the fore- and hindgut by
repressing S-phase genes:
- [source: PMID:11118880 "the Drosophila knirps and knirps-related genes are key components to spatially restrict endoreduplication domains."]
- [source: PMID:11118880 "knirps and knirps-related which encode nuclear orphan receptors transcriptionally repress S-phase genes of the cell cycle required for DNA replication and that this down-regulation is crucial for gut morphogenesis."]

Note: FlyBase annotates this paper to GO:0007088 "regulation of mitotic nuclear division." The paper
is about **endoreduplication (endocycles)**, not mitosis, so a more accurate term is
**GO:0032875 regulation of DNA endoreduplication** (candidate MODIFY). Also non-core.

## Physical interactions / protein binding annotations

Several bare `GO:0005515 protein binding` (IPI) annotations exist. "protein binding" is
uninformative, and in every case here the partner **is** known — the GOA `WITH/FROM` column names
it, and `kni-uniprot.txt` resolves the accession. The `CC INTERACTION` block lists exactly two
physical partners for kni: **dCtBP (O46036)** and **gro/Groucho (P16371)** (`kni-uniprot.txt:97-98`).
Partner identity is therefore curated input data, not something to be recovered from an abstract, so
none of these rows needs to be left UNDECIDED:
- PMID:10982842 (`WITH/FROM = FB:FBgn0020496`) documents the **dCtBP** interaction. dCtBP is a
  **corepressor**, so the accurate MF is **GO:0001222 transcription corepressor binding**.
- PMID:19805071 (`WITH/FROM = UniProtKB:P16371`) documents the **Groucho** interaction (also a
  corepressor) → GO:0001222.
- PMID:30995488 is a genome-wide Y2H interactome, but its `WITH/FROM` for kni is
  `UniProtKB:O46036` = **dCtBP**, not a sequence-specific TF — so GO:0140297 would be wrong here and
  the correct term is **GO:0001222**. The paper itself places non-DNA-binding cofactors outside the
  screened set.
  [source: PMID:30995488 "a broader PPI screen including non-DNA-binding cofactors and chromatin-associated proteins may reveal additional co-regulatory interactions"]
- PMID:14605208 (Giot) is a general two-hybrid **proteome** map, but its `WITH/FROM` is likewise
  `UniProtKB:O46036` = **dCtBP** → GO:0001222.
  [source: PMID:14605208 "we present a two-hybrid-based protein-interaction map of the fly proteome"]
- PMID:17972097 is an **Arabidopsis ANGUSTIFOLIA vs dCtBP** paper (abstract-only in cache) whose
  `WITH/FROM` is `UniProtKB:O46036` = **dCtBP** → GO:0001222. The abstract independently establishes
  that dCtBP is "a transcriptional corepressor for ... DNA-binding repressors containing the short
  amino acid motif, PXDLS", and kni is such a PXDLS repressor, so the assay context matches the
  curated partner.
  [source: PMID:17972097 "Drosophila CtBP (dCtBP) functions as a transcriptional corepressor for deoxyribonucleic acid (DNA)-binding repressors containing the short amino acid motif, PXDLS"]

## Over-annotation / questionable annotations flagged

- **GO:0004879 nuclear receptor activity (IBA)** — knirps is an *orphan* NR that **lost the LBD**;
  it is not a ligand-activated receptor. Propagated from the NR clade. MODIFY toward the actual
  function GO:0001227 (repressor activity).
- **GO:0034056 estrogen response element binding (IBA)** — knirps binds its own knirps-response
  elements / gap-gene enhancers, not estrogen response elements (there is no ERE / vertebrate ER in
  the fly gap network). Over-propagation from vertebrate steroid receptors. MODIFY toward
  GO:0000978 (RNA polymerase II cis-regulatory region sequence-specific DNA binding).
- **GO:0030522 intracellular receptor signaling pathway (IEA, GO_REF:0000108)** — an automated
  inter-ontology inference triggered by the "Receptor" keyword. With no LBD and no ligand, knirps
  does not transduce a receptor signal. Demonstrably inapplicable → REMOVE.
- **GO:0048731 system development / GO:0160108 animal gross anatomical part developmental process
  (IEA ARBA)** — correct but extremely general; keep as non-core.

## Core function synthesis

- MF: **DNA-binding transcription repressor activity, RNA Pol II-specific** (GO:0001227), acting as a
  **short-range** repressor.
- MF: **sequence-specific DNA binding** (GO:0043565) via a C4 **zinc-finger** DBD (GO:0008270).
- MF: **transcription corepressor binding** (GO:0001222) — recruits dCtBP and Groucho.
- Location: **nucleus** (GO:0005634).
- Directly involved in: **trunk segmentation** (GO:0035290) / **zygotic A-P axis determination**
  (GO:0007354) via **negative regulation of transcription** (GO:0045892); redeployed in tracheal
  branch morphogenesis (GO:0007427) and gut endoreduplication control (non-core).

Note on Campli et al. 2026 (bioRxiv): flags kni as an adaptively-expanding "Family 11" TF at
metamorphic origins in Pancrustacea. This is comparative/phylogenomic project context only and is
**not** evidence for any D. melanogaster GO annotation; not used to support annotations here.

## Reference-block sweep (round 2 review follow-up)

The `reference_review` blocks were not updated alongside the IPI action changes, so three still
described the superseded verdicts. Corrected for `PMID:14605208`, `PMID:17972097` and
`PMID:30995488`; all three now record `WITH/FROM = UniProtKB:O46036` (dCtBP, `kni-uniprot.txt:97`)
as the basis for `MODIFY → GO:0001222`. `PMID:17972097` keeps `correctness: UNVERIFIED`, which is a
statement about the abstract-only cache, not about the partner.

The `PMID:30995488` `findings.statement` had preserved the refuted inference ("Knirps partners
detected in this screen are transcription factors") in a machine-readable field; it now states only
what the paper reports. The screen-scope quote is likewise re-framed in the annotation `reason`:
read as evidence *about this partner* it argued against the very annotation it defended, since
dCtBP is among the partners the screen detected. It now serves its actual purpose — showing why the
screen's nominal TF-only scope was never a safe way to infer a partner's class.

## IBA propagation audit

Rechecked the five `GO_REF:0000033` rows against the GOA `WITH/FROM` values, the local
`interpro/panther/PTHR48092/PTHR48092-paint.tsv` snapshot, and the project guidance in
`projects/IBA_REVIEW.md`.

- `GO:0005634`, `GO:0000785`, and `GO:0006357` remain acceptable family-level transfers:
  nuclear/chromatin residency and broad Pol II transcriptional regulation are compatible with
  Knirps' experimentally supported nuclear DNA-binding repressor function.
- `GO:0004879` remains a `MODIFY`. The row traces through `PANTHER:PTN002377694`, a
  steroid/nuclear-receptor node with bona fide receptor seeds; the source biology is real, but the
  transfer oversteps for an LBD-less NR0A orphan whose curated molecular function is DNA-bound
  transcriptional repression.
- `GO:0034056` remains a `MODIFY`. The row traces through `PANTHER:PTN001182563`, whose seeds are
  estrogen receptors and related vertebrate NR3 family members; the source-side estrogen response
  element binding is not a safe transfer to a fly gap-gene factor that binds Knirps-response
  enhancers.

Neither problematic IBA row is a self-seed case: `P10734`/`kni` is absent from both
`WITH/FROM` lists. The structured `propagation_review.source_entities` entries therefore point at
the PANTHER PTN node, not the extant seed list, and use `SUPPORTS_SOURCE_BUT_NOT_TARGET` rather
than `CIRCULAR_OR_REDUNDANT`.

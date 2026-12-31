# TMEM94 (ERMA, KIAA0195) — curation notes

UniProt: Q12767 · HGNC:28983 · 1356 aa · PANTHER PTHR13219 (TRANSMEMBRANE PROTEIN 94) ·
InterPro IPR039720 (TMEM94)

Reviewed 2026-12-21 while shadowing go-annotation 6744, which questions the
`GO:0015444` P-type magnesium transporter activity annotation on human TMEM94 and
its propagation from PANTHER node PTN000325201.

## 1. What the entry asserts and where it comes from

Every molecular-function and magnesium-related annotation on Q12767 traces to one
paper, PMID:38513662, directly (IDA/IMP) or by propagation:

- the PAINT IBD on `PTN000325201` is seeded by exactly two proteins,
  `MGI:MGI:1919197` (mouse Tmem94) and `UniProtKB:Q12767` (human TMEM94) —
  see `interpro/panther/PTHR13219/PTHR13219-paint.tsv`, which carries IBDs for
  `GO:0005789`, `GO:0015444` and `GO:0160176` at that node, dated 20241120;
- the Ensembl Compara IEAs (`GO_REF:0000107`) and the UniProt ISS
  (`GO_REF:0000024`) transfer from mouse `UniProtKB:Q7TSH8`.

So there is one source annotation and three propagation routes out of it. The
PAINT node is not an independent judgement about where the function arose: the
human protein under dispute is itself one of the two seeds, which is expected and
not circular (it marks that experimental grounding exists on the target), but it
does mean that correcting the source corrects the node.

## 2. The P-type ATPase claim

PMID:38513662 named the protein ERMA and argued it is an ER Mg2+-pumping P-type
ATPase. The structural part of that argument is explicitly predictive:
[source: PMID:38513662 "Conventional and AlphaFold2 predictions suggest that ERMA (TMEM94) is a multi-pass transmembrane protein with large cytosolic headpiece actuator, nucleotide, and phosphorylation domains, analogous to P-type ATPases."]
The functional part is cellular: ER Mg2+ refilling assays, mutagenesis of a
putative phosphorylation aspartate (D417/K418), a putative Mg2+-coordinating
tyrosine (Y1132) and a C-terminal GMN motif, cardiac phenotypes in *Erma*+/- mice
and silencing in human iPSC-cardiomyocytes.

Three things are worth noting from the sequence record itself:

- the motif UniProt records at 417-422 is `DKQGIL`
  [source: file:human/TMEM94/TMEM94-uniprot.txt "DKQGIL"] (`/note=), not the canonical
  P-type phosphorylation motif DKTGT: the threonines that coordinate the
  catalytic Mg2+ at the phosphorylation site are not there;
- the `GMN` motif at 1351-1353 is the Mg2+ selectivity signature of the
  CorA/Mrs2 **channel** family, not of any P-type ATPase;
- the only family/domain signatures on the entry are `IPR023298`
  (P-type ATPase, transmembrane domain superfamily, from Gene3D/SUPFAM) and the
  TMEM94-specific `IPR039720`. There is no match to a HAD-like hydrolase
  (P) domain or to an E1-E2 ATPase domain, which every bona fide P-type ATPase
  carries.

A commentary by three P-type ATPase structural biologists, PMID:38879951
("TMEM94 cannot be called a P-type ATPase"), disputed the classification on the
grounds that phosphorylation-site-dependent phosphoenzyme formation and the
characteristic vanadate/hydroxylamine sensitivity were never demonstrated. Only
the title is in the publication cache (the piece has no PubMed abstract), so this
note does not rest on it. UniProt took it up as a CAUTION:
[source: file:human/TMEM94/TMEM94-uniprot.txt "Although it has been proposed to function as a new cation transport ATPase (P-type) and serve as an endoplasmic reticulum magnesium-transporting P-type ATPase, these claims are debated and require further confirmation."]

## 3. The decisive evidence: PMID:40461468 (not cited in the issue)

A 2025 cryo-EM study (Cell Discovery; full text cached) solved full-length human
TMEM94 at 2.45-3.24 Å in six conditions chosen to mimic the states of the
Post-Albers cycle. It tests the P-type ATPase hypothesis directly and fails it on
every axis:

- **No catalysis.** [source: PMID:40461468 "In addition, no detectable ATPase activity was observed for TMEM94, in contrast to the positive control SERCA2b, which exhibited obvious ATPase activity."]
- **No dephosphorylation motif.** [source: PMID:40461468 "Comparison of the CTD1 with the A domain of sarco/endoplasmic reticulum calcium ATPase (SERCA) reveals the absence of the crucial dephosphorylation motif TGES in CTD1."]
- **No nucleotide at the proposed phosphorylation site**, which is also
  sterically occluded. [source: PMID:40461468 "we did not observe nucleotides surrounding the previously proposed phosphorylation site D4175, even at a higher AMPPCP concentration"]
- **No catalytic cycle.** [source: PMID:40461468 "all six structures exhibit a nearly identical conformation, with the mean RMSD value relative to the Condition 5 structure being ~0.49 Å"]

It goes further and undercuts the magnesium claim itself, which the issue's
proposal preserves:

- **No bound Mg2+ anywhere.** [source: PMID:40461468 "even under extremely high Mg2+ conditions, no discernible density corresponding to Mg2+ was observed in the vicinity of the GMN motif, the Y1132 residue (Fig. 1k, l), or any other resolved regions of TMEM94"]
- **No Mg2+ binding in solution.** [source: PMID:40461468 "Notably, the MST binding assay indicates that no interaction between TMEM94 and Mg2+ was detected."]
- **The wrong electrostatics for a cation route.** [source: PMID:40461468 "these features exhibit a preference for entry of anion rather than cation, in contrast to the recent identification of TMEM94 as a Mg2+ transporter"] The canonical
  substrate cavity instead holds a phosphatidic-acid-like lipid, and the GMN motif
  sits at the cytoplasmic end of M10, away from that route.

The authors are careful about what this does and does not settle: [source: PMID:40461468 "However, we cannot rule out the possibility that TMEM94 undergoes autoinhibition under detergent micelle conditions or that essential factors may be missing during protein purification."] and [source: PMID:40461468 "Therefore, whether TMEM94 can function as a P-type Mg2+ ATPase remains to be further validated."]

## 4. What survives

The cellular requirement does. Knockdown and mutant data in PMID:38513662 show
that ER Mg2+ refilling needs TMEM94, and the structural paper does not address
that; it reports binding and catalysis on detergent-solubilised protein. A
cellular requirement establishes necessity, not that the protein carries the ion.
So the BP claim ("ER Mg2+ uptake requires TMEM94") stands while the MF claim
("TMEM94 is an ATP-driven Mg2+ pump") does not. The ER-membrane localisation,
10-TM topology and N-glycosylation are now confirmed independently by the
structure and are not in doubt.

## 5. Dispositions taken in this review

| Term | Evidence | Action |
|---|---|---|
| `GO:0015444` P-type magnesium transporter activity | IDA, IBA, IEA | `MODIFY` → `GO:0015095` magnesium ion transmembrane transporter activity |
| `GO:0160176` Mg2+ transport from cytosol to ER | IMP, IBA, IEA | `ACCEPT` |
| `GO:0005789` endoplasmic reticulum membrane | IDA, IBA, IEA | `ACCEPT` |
| `GO:0010961` intracellular magnesium ion homeostasis | ISS, IEA | `KEEP_AS_NON_CORE` |
| `GO:0005654` nucleoplasm | IDA (HPA) | `MARK_AS_OVER_ANNOTATED` |

`GO:0015095` is a direct is_a parent of `GO:0015444` (checked in QuickGO; the
other parent is `GO:0015662` P-type ion transporter activity), so dropping to it
removes exactly the ATP-hydrolysis/phosphoenzyme claim and keeps the transport
claim. That is the change go-annotation 6744 proposes, and it is right as far as
it goes.

It does not go all the way. After PMID:40461468 even `GO:0015095` asserts more
than has been shown: nobody has detected TMEM94 binding Mg2+, let alone
translocating it. The reason this review still carries the parent term rather
than removing the MF altogether is that the only direct test was on
detergent-solubilised protein and its own authors decline to call the question
closed. That makes `GO:0015095` the calibrated position and a `NOT` or an outright
removal premature — but a curator should know that the term may not survive the
next round, and this is flagged accordingly in the shadow record.

The HPA nucleoplasm row (`GO_REF:0000052`, reliability "Supported", main location
Nucleoplasm, additional Nuclear bodies in
`projects/HUMAN_PROTEIN_ATLAS/data/subcellular_location.tsv`) is irreconcilable
with a glycosylated ten-pass ER membrane protein whose structure has been solved
with its N-linked glycans. Antibody off-target staining is the parsimonious
reading, so the row is marked over-annotated rather than removed: it is an
experimental row and the judgement is ours, not the curator's.

## 6. Open questions

- Is TMEM94 the translocase, or a required accessory/regulatory subunit of an ER
  Mg2+ uptake system whose pore is another protein? Reconstitution into
  proteoliposomes with a Mg2+ flux readout would decide it.
- What is the phosphatidic-acid-like lipid in the canonical substrate cavity
  doing? The structural authors raise lipid transport or lipid-dependent
  regulation as alternatives; neither has been tested.
- Does the GMN motif, a CorA/Mrs2 channel signature sitting at the cytoplasmic
  end of M10, do anything in TMEM94? Its mutation to IKL abolished cellular Mg2+
  uptake and increased degradation
  [source: file:human/TMEM94/TMEM94-uniprot.txt "GMN->IKL: Loss of function in magnesium transport. Increased degradation. No effect on homooligomerization."], so the
  loss of function may be a folding/stability effect rather than a transport one.

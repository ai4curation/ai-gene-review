# LTB4R (leukotriene B4 receptor 1, BLT1; UniProt Q15722) — review notes

## Sources used

- `LTB4R-goa.tsv`: 22 rows, **no experimental evidence code**. 4 IBA (GO_Central,
  GO_REF:0000033), 6 IEA (InterPro2GO GO_REF:0000002; UniProt GO_REF:0000120 ARBA/InterPro;
  UniProt SubCell GO_REF:0000044), 4 Reactome TAS (plasma membrane), 8 PINC TAS from two
  papers: PMID:9177352 (Yokomizo 1997, the LTB4 receptor cloning paper) and PMID:8702478
  (Akbar 1996, the same 352-residue ORF cloned as a putative ATP receptor, "P2Y7").
- `LTB4R-uniprot.txt` (release 2026_04). The CC FUNCTION block still opens with the 1996
  P2Y7 claim ("Receptor for extracellular ATP > UTP and ADP", "May be the cardiac P2Y
  receptor involved in the regulation of cardiac muscle contraction"), untagged by any
  evidence code, before stating that the protein is a receptor for leukotriene B4. The
  nucleotide claim was refuted in 1997 (PMID:9207227).
- `LTB4R-deep-research-affinage.md` (8 PMIDs; audited below).
- Literature: Europe PMC searches (BLT1 / leukotriene B4 receptor + human; BLT1 structures;
  BLT1 knockouts), QuickGO queried by term id for comparator checks. Every GO id authored
  here was checked in OLS and is not obsolete.
- PANTHER, Reactome, rest.uniprot.org and the GO term database host are blocked in this
  environment, so there is no `just phylo` tree extract and no Reactome reaction text.
  [Superseded for Reactome: three of the four events are in the local `reactome/` cache; see
  Independent review fixes.]

## Summary of core function

LTB4R encodes BLT1, the high-affinity, leukocyte-expressed, seven-transmembrane G
protein-coupled receptor for the arachidonic-acid-derived lipid chemoattractant
leukotriene B4 (LTB4). LTB4 binds in an orthosteric pocket that is open both to solvent
and, through a membrane-buried channel, to the bilayer. The receptor couples chiefly to
Gi/o — adenylyl cyclase inhibition and pertussis-toxin-sensitive chemotaxis — and also to
the Gq family, giving InsP3 accumulation and a cytosolic calcium rise. In neutrophils BLT1
receives the LTB4 that the neutrophils themselves secrete in response to primary
chemoattractants, amplifying and sustaining directional migration; it also drives
migration and activation of eosinophils, effector T cells, NK cells and mast cells.
Signalling is desensitized by GRK6 phosphorylation of Thr308 in the cytoplasmic tail.

## Key papers

- **PMID:9177352** (Yokomizo et al. 1997, Nature; abstract only in cache). Cloning of the
  cell-surface LTB4 receptor from retinoic-acid-differentiated HL-60 cells. Human receptor
  in COS-7 membranes binds LTB4 with Kd 0.154 nM; in CHO cells LTB4 raises intracellular
  calcium and InsP3 and inhibits adenylyl cyclase; CHO cells expressing the receptor
  chemotax to low LTB4 in a pertussis-toxin-sensitive manner.
  [source: PMID:9177352 "Membrane fractions of Cos-7 cells transfected with an expression construct containing the open reading frame of HL-5 showed specific LTB4 binding"],
  [source: PMID:9177352 "LTB4 induced increases in intracellular calcium, D-myo-inositol-1,4,5-triphosphate (InsP3) accumulation, and inhibition of adenylyl cyclase"], [source: PMID:9177352 "CHO cells expressing exogenous BLTR showed marked chemotactic responses towards low concentrations of LTB4 in a pertussis-toxin-sensitive manner"].
  This is direct-assay-grade human evidence for LTB4 receptor activity, the leukotriene
  signaling pathway and adenylyl-cyclase-inhibiting signalling, yet PINC recorded only TAS
  rows from it and GOA carries no experimental code at all for this gene.
- **PMID:8702478** (Akbar et al. 1996, JBC; abstract only). The same 352-residue ORF, cloned
  from human erythroleukemia cells and named P2Y7: [35S]dATPaS binding in COS-7 cells, an
  ATP-evoked phospholipase C response, and the closing speculation that the receptor
  "probably plays a role in the regulation of cardiac muscle contraction". This paper is the
  sole source of the nucleotide binding, muscle contraction and PLC-pathway rows.
- **PMID:9207227** (Herold et al. 1997, BBRC; abstract only). Epitope-tagged p2y7 shown at
  the cell surface of 1321N1 cells by intact-cell ELISA gives no second-messenger response
  to nucleotides, and the authors point out that COS-7 cells carry endogenous P2Y2 that
  confounded the original assay and that [35S]dATPaS is not a general P2Y radioligand.
  [source: PMID:9207227 "ATP, UTP, ADP, UDP, and dATP alphaS had no effect on phospholipase C or adenylyl cyclase activities in cells expressing the p2y7 receptor."],
  [source: PMID:9207227 "indicate that the p2y7 is not a member of the P2Y family of signaling molecules"]. Directly refutes the two PMID:8702478-derived claims.
- **PMID:34016973** (Michaelian et al. 2021, Nat Commun; full text). 2.9 A crystal structure
  of human BLT1 with the selective antagonist MK-D-046 (PDB 7K15). IP1 assays give LTB4
  EC50 0.64 nM at wild-type hBLT1; mutation of pocket residues (H94(3.29), R156(4.64),
  Y237(6.51), I271(7.39)) shifts LTB4 potency 28- to 400-fold; a membrane-buried channel
  between TM4 and TM5 is proposed as the access route for the lipid agonist.
- **PMID:35241677** (Wang et al. 2022, Nat Commun; full text). 2.91 A cryo-EM structure of
  LTB4-bound human BLT1 in complex with heterotrimeric Gi, with the agonist resolved in the
  pocket and Gi engaged through TM3, TM5, TM6, the TM7-H8 kink and F123 of ICL2. The most
  direct structural evidence that the human protein is the LTB4 receptor and that it
  activates Gi.
- **PMID:12721292** (Masuda et al. 2003, JBC; abstract only). Human BLT1 reconstituted on
  budded baculovirus particles shows GTP-sensitive high-affinity LTB4 binding only when
  co-expressed with Galphai1-beta1-gamma2 or GalphaoA-beta1-gamma2, and not with Gs, G11,
  G14, G16, G12 or G13 in that system.
- **PMID:12077128** (Gaudreau et al. 2002, JBC; abstract only). LTB4-induced inositol
  phosphate accumulation in BLT1-transfected COS-7 cells; GRK6-mediated desensitization
  depends on Thr308 in the cytoplasmic tail. This is the one human-experimental statement
  UniProt tags with ECO:0000269 for this entry (CC PTM).
- **PMID:30158177** (Subramanian et al. 2018, J Cell Sci; full text). CRISPR knockout of
  endogenous BLT1 in human PLB-985 cells differentiated to neutrophil-like cells abolishes
  chemotaxis up an LTB4 gradient, and a CRISPR-resistant BLT1-EGFP transgene rescues it;
  loss of BLT1 (or its blockade with LY223982) also impairs chemotaxis to the primary
  chemoattractants fNLFNYK and C5a by allowing FPR1 and C5aR1 to internalize.
  [source: PMID:30158177 "BLT1 -/- dPLBs (both sgRNAs) failed to chemotax in response to a LTB 4 gradient"], [source: PMID:30158177 "expression of a CRISPR-resistant BLT1-EGFP in BLT1 -/- PLB cells (sgRNA1 clone) rescued the chemotaxis defect in response to an LTB 4 gradient"].
  Human loss-of-function plus rescue: the basis for the NEW neutrophil chemotaxis row.
- **PMID:22542839** (Afonso et al. 2012, Dev Cell; full text). Primary human neutrophils:
  the BLT1 antagonist LY223982 and the FLAP inhibitor MK886 both reduce fMLP-induced
  polarization and transwell migration, establishing LTB4-BLT1 as the relay that amplifies
  chemotaxis to primary chemoattractants. Corroborates the chemotaxis row.
- **PMID:10934232** (Tager et al. 2000, J Exp Med; full text). Mouse BLTR knockout: the
  receptor alone mediates LTB4-induced leukocyte calcium flux, chemotaxis and firm adhesion
  in vivo, and dominates eosinophil accumulation in peritonitis. Mouse support for the
  inflammatory-response and chemotaxis claims.
- **PMID:26696753** (Wang et al. 2015; full text). Human NK cells: a selective BLT1
  antagonist blocks LTB4-induced migration and augmented cytotoxicity. Read but not
  annotated — antagonist-only evidence for a cell-type-specific response already covered by
  the general chemotaxis claim.
- **PMID:15749899** (Gaudreault et al. 2005). Human neutrophil degranulation requires BLT1
  endocytosis and Yes kinase activation. Read; degranulation is a downstream cellular
  response rather than a process the receptor performs, so no row was proposed.
- **PMID:10438511** (Devchand et al. 1999) is mostly about which synthetic BLTR ligands also
  act on PPARalpha; **PMID:10085095** (Martin et al. 1999) characterises the *mouse* receptor
  and shows the human receptor is not an HIV coreceptor. Both background only.

## Verdicts on the 22 GOA rows

| Term | Code / reference | Action | Why |
|---|---|---|---|
| GO:0000166 nucleotide binding | TAS PMID:8702478 | REMOVE | The P2Y7/purinoceptor identity was refuted (PMID:9207227); the protein is the LTB4 receptor. Source defects filed against PINC and against the UniProt FUNCTION text. |
| GO:0001632 LTB4 receptor activity | IBA GO_REF:0000033 | ACCEPT | The core activity; human direct evidence (PMID:9177352, PMID:34016973, PMID:35241677) cited on the row per the batch policy of not duplicating as NEW. |
| GO:0004930 GPCR activity | IEA InterPro | ACCEPT | True and respectably specific; an InterPro2GO mapping's evidence stops here, so it is the general statement of the core activity, not a MODIFY and not TOO_GENERAL. |
| GO:0004974 leukotriene receptor activity | IEA GO_REF:0000120 | ACCEPT [superseded: MODIFY → GO:0001632, see Review bot fixes (PR 8534)] | True ligand-class statement; the row's evidence is electronic (ARBA plus InterPro signatures), so it is kept at this depth. |
| GO:0004974 leukotriene receptor activity | TAS PMID:9177352 | MODIFY → GO:0001632 [superseded: ACCEPT, see Independent review fixes; superseded again: MODIFY → GO:0001632, see Review bot fixes (PR 8534)] | This row's own paper identifies the ligand as LTB4 and measures Kd 0.154 nM, which is exactly what the deeper term asserts. |
| GO:0005886 plasma membrane (×7: IBA, IEA SubCell, TAS PMID:9177352, 4 Reactome TAS) | — | ACCEPT | A cell-surface receptor; surface expression confirmed by intact-cell ELISA (PMID:9207227) and by the crystal and cryo-EM structures. |
| GO:0006936 muscle contraction | TAS PMID:8702478 | REMOVE | Rests on the refuted purinoceptor identity plus heart/skeletal-muscle mRNA; the paper itself only speculates, and BLT1 protein is leukocyte-restricted. Source defect to PINC. |
| GO:0006954 inflammatory response | TAS PMID:9177352 | KEEP_AS_NON_CORE | True context (mouse knockout: eosinophil recruitment in peritonitis) but a broad organismal outcome, not what the receptor itself performs. |
| GO:0006955 immune response | TAS PMID:9177352 | KEEP_AS_NON_CORE | Same: true but broad. |
| GO:0007186 GPCR signaling pathway | IEA InterPro | ACCEPT | True; the family mapping's evidence stops here. |
| GO:0007186 GPCR signaling pathway | TAS PMID:9177352 | MODIFY → GO:0007193 [superseded: ACCEPT plus NEW GO:0007193 IDA, see Independent review fixes] | The row's own paper shows LTB4-driven inhibition of adenylyl cyclase, a deeper, mechanism-specific child that GOA does not carry. |
| GO:0007200 PLC-activating GPCR pathway | TAS PMID:8702478 | KEEP_AS_NON_CORE | The claim is true of the gene (LTB4 gives InsP3/IP1: PMID:9177352, PMID:12077128, PMID:34016973), but this row's cited evidence is the refuted ATP response; defect filed asking PINC to re-point the reference. BLT1 couples mainly to Gi, so the PLC arm is non-core. |
| GO:0007218 neuropeptide signaling pathway | IBA GO_REF:0000033 | REMOVE | The agonist is a lipid, resolved in the pocket by cryo-EM; this is over-propagation from a peptide-receptor clade. |
| GO:0008528 G protein-coupled peptide receptor activity | IBA GO_REF:0000033 | REMOVE | Same: the term's definition requires combining with a peptide. |
| GO:0016020 membrane | IEA InterPro | TOO_GENERAL | The textbook case: "which membrane?" — plasma membrane is asserted and accepted on seven other rows. |
| GO:0061737 leukotriene signaling pathway | IEA GO_REF:0000120 | ACCEPT | Core process; human evidence cited on the row. |

NEW row proposed: **GO:0030593 neutrophil chemotaxis, IMP, PMID:30158177** (with
PMID:22542839 as additional reference).

- The entity that performs the step: the receptor does the sensing arm of chemotaxis — it
  binds the gradient-forming ligand and transduces it to the motility machinery. It is not
  merely necessary for someone else's step.
- Comparator check (QuickGO, queried **by term id**, which returns positives: 30 human rows
  and 190 mouse rows carry GO:0030593): chemoattractant GPCRs in the same role do carry it —
  human CXCR2 (P25025) by IDA (PMID:10820279), IBA and NAS, human C5AR1 (P21730) by IEA,
  mouse C3ar1 by IMP. So the absence on LTB4R is a gap, not a convention.
- LTB4R carries no chemotaxis or migration term at all in GOA (QuickGO: 0 rows for
  GO:0006935/GO:0030593 on Q15722), and GO:0030593 is not a descendant of any term the gene
  already carries (its ancestors are taxis/locomotion/leukocyte migration and immune system
  process, not inflammatory or immune response), so the NEW row adds coverage rather than
  redundancy.
- Evidence: CRISPR knockout of endogenous BLT1 in a human neutrophil-like cell line abolishes
  chemotaxis up an LTB4 gradient and a CRISPR-resistant transgene rescues it (PMID:30158177);
  antagonist and FLAP-inhibitor experiments in primary human neutrophils agree
  (PMID:22542839); the mouse knockout loses LTB4-induced chemotaxis in vivo (PMID:10934232).

## The P2Y7 legacy, and why it still matters

The same open reading frame was cloned twice within a year: as "P2Y7", a putative ATP
receptor (PMID:8702478, August 1996), and as "BLTR", the LTB4 receptor (PMID:9177352, June
1997). The nucleotide claim was tested and refuted in the same year (PMID:9207227): with the
receptor demonstrably at the cell surface of 1321N1 cells, no nucleotide produced any PLC or
adenylyl cyclase response, and the original COS-7 assay is explained by endogenous P2Y2 plus
a non-specific radioligand. Three of the eight PINC TAS rows for this gene (nucleotide
binding, muscle contraction, PLC-activating pathway) still descend from the refuted paper,
and UniProt's FUNCTION block still leads with the nucleotide text. That is the main
over-annotation found here: a thirty-year-old misidentification preserved in two resources,
with GOA carrying no experimental evidence of its own that would outweigh it.

## Audit of the Affinage record

The mechanistic narrative is accurate and, unusually, it names the refutation explicitly
("despite an early alias (p2y7), it does not respond to nucleotides and is not a P2Y
purinergic receptor"), which is the single most useful statement in the file for this review.
Defects found:

1. **Shallow and half-wrong GO grounding.** `molecular_activity` is given as GO:0060089
   molecular transducer activity and GO:0048018 receptor ligand activity. The first is a
   distant ancestor of the right answer; the second denotes the *ligand* side of a
   signalling pair, which is LTB4, not this receptor. The correct grounding is GO:0001632
   leukotriene B4 receptor activity. Recorded as a source defect.
2. **Low recall on the papers that establish the function.** It cites neither cloning paper
   (PMID:9177352, PMID:8702478), neither structure (PMID:34016973, PMID:35241677), nor the
   human neutrophil chemotaxis work (PMID:30158177, PMID:22542839) — all used here. Its
   citations lean to recent cancer, obesity and transcriptional-regulation papers.
3. The `pathway` grounding (R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction) is
   at the level of whole Reactome top-level pathways and adds nothing.

Its localization call (GO:0005886 plasma membrane) is right, and the dated findings table
matches the abstracts I could check.

## Open questions

- Should GOA carry experimental rows for this gene at all? PMID:9177352 is an ordinary IDA
  paper for ligand binding, calcium/InsP3 signalling, adenylyl cyclase inhibition and
  chemotaxis, but only TAS rows were ever made, in 2003 by PINC. Rat Ltb4r1 has an IDA row
  (GO:0004974, PMID:10471406) and zebrafish ltb4r has one (GO:0001632, PMID:25738285), so the
  human entry is the thinnest of the orthologue set.
- Which G protein should be recorded? Gi/o is established (adenylyl cyclase inhibition,
  pertussis-toxin sensitivity, the Gi complex structure), and the baculovirus reconstitution
  (PMID:12721292) found coupling only to Gαi1 and GαoA. Other work has BLT1 signalling
  through G16 of the Gq family, which is what makes the PLC/InsP3 arm real; GO has no term
  that distinguishes the two couplings on the receptor side beyond the pathway children used
  here.
- The desensitization mechanism (GRK6 phosphorylation of Thr308, PMID:12077128) is curated by
  UniProt with ECO:0000269 but has no GO annotation. A process term for receptor
  desensitization was not proposed: what the receptor does is be phosphorylated, which is the
  kinase's activity, not the receptor's.
- PANTHER was unreachable, so the two IBA rows that were removed could not be argued against
  at the node (PTN000660491). A reviewer with the tree should check whether that node's
  peptide-receptor assertions ought to be pruned above the lipid-receptor clade, since the
  same two rows appear on CYSLTR1 and on mouse Ltb4r2.

## Validation

`ai-gene-review validate --verbose genes/human/LTB4R/LTB4R-ai-review.yaml` reports **Valid**,
with warnings that are expected rather than unresolved:

- Two "IBA row ... overruled (REMOVE) without citing the gene's PANTHER tree placement" warnings,
  on GO:0007218 and GO:0008528. `just phylo human LTB4R` cannot run here: it needs
  `.cache/panther_release/PANTHER19.0.sqlite`, and `just fetch-panther-release` downloads from
  data.pantherdb.org, which is blocked in this environment. Both rows carry a
  `propagation_review` with the node and its seed entities classified, and both reasons state
  that the argument rests on ligand identity (a lipid resolved in the pocket, sub-nanomolar
  LTB4 binding) rather than on the tree, so a curator with the tree can check the node
  independently.
- [Superseded: these warnings no longer occur; see Independent review fixes.] Two "Inconsistent review actions" warnings, for GO:0004974 and GO:0007186, each ACCEPT on an
  electronic row and MODIFY on the 2003 PINC TAS row. This is deliberate and is spelled out in
  both members of each pair: an InterPro2GO or ARBA row cannot support a term deeper than
  family membership, so it is accepted at its own depth, while the TAS row's own paper
  (PMID:9177352) measures the ligand and the transducer and therefore supports the refinement.
- The remaining warning is the `UV_NATIVE_TLS` deprecation notice from the environment, not a
  property of the file.

## Independent review fixes

- GO:0008528 (IBA) propagation_review: removed the UniProtKB:Q15722 (this gene) source entity,
  which is not in the row's WITH/FROM. All other source_entities on GO:0008528 and GO:0007218
  were checked against the GOA WITH/FROM column and are present.
- [Superseded for GO:0004974 by Review bot fixes (PR 8534); GO:0007186 unchanged.] Same-term consistency: GO:0004974 leukotriene receptor activity and GO:0007186 GPCR signaling
  pathway are now ACCEPT on both rows of each pair (the general terms are true). The specific
  claims PMID:9177352 supports sit elsewhere: GO:0001632 leukotriene B4 receptor activity is
  already on the gene (IBA, accepted, core), and GO:0007193 adenylate cyclase-inhibiting GPCR
  signaling pathway, absent from GOA, is added as a NEW IDA row from PMID:9177352 (LTB4 inhibits
  adenylyl cyclase in CHO cells stably expressing the receptor; pertussis-toxin-sensitive
  chemotaxis), corroborated by PMID:12721292 and PMID:35241677. GO:0007193 checked in OLS (not
  obsolete). Only the abstract of PMID:9177352 is cached, so the quotes are its statements of
  results. Comparator: QuickGO has 180 human GO:0007193 rows, including C3AR1, C5AR1 and OXER1
  by IDA.
- Reactome cache: R-HSA-379048, R-HSA-749448 and R-HSA-749452 are cached; their summaries are
  quoted on the plasma membrane rows and the "could not be read" wording is removed. The
  summaries are generic Gq events that do not name the receptor. R-HSA-391941 is not cached and
  reactome.org is unreachable, so its title stays TODO and that row keeps the caveat.

## Review bot fixes (PR 8534)

- **record_section backfilled.** `ai-gene-review backfill-record-sections` added it to all six
  UniProt quotes (one `CC:SIMILARITY`, five `CC:SUBCELLULAR LOCATION`); nothing unlocated or
  ambiguous.
- **GO:0004974 leukotriene receptor activity, both rows: MODIFY → GO:0001632 leukotriene B4
  receptor activity.** The earlier wording ("establishes membership of the leukotriene receptor
  family and nothing more precise") misread the row. The maintainer ruling keys on whether the
  row's own evidence reaches the deeper term, and here it does: the IEA row's sources are
  InterPro IPR003981 "Leukotriene B4 receptor" and IPR003983 "Leukotriene B4 type 1 receptor"
  (family entries, checked in the InterPro API 2026-12-16; InterPro2GO maps both only to
  GO:0004974) and rat Ltb4r1 Q9R0Q2, the BLT1 orthologue. All name LTB4 as the ligand. The TAS
  row was moved to MODIFY too, so the two rows on GO:0004974 agree again: its own paper
  (PMID:9177352) measures LTB4 binding and signalling, which is the case the ruling gives for
  MODIFY, and leaving it ACCEPT beside a MODIFY electronic row would invert the evidence. This
  replaces the "Independent review fixes" choice of ACCEPT on both rows. The GO_REF:0000120
  reference note is updated to match.
- **Reactome title:** R-HSA-391941 still has no `reactome/` cache entry and no other review gives
  a title, so it stays TODO.

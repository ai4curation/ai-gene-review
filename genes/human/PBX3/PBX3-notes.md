# PBX3 (human, UniProtKB:P40426) — curation notes

Reviewer notes for `PBX3-ai-review.yaml`. Everything asserted here is cited; the
provenance convention is `[source: PMID:nnnn "<verbatim text>"]`.

## 1. What the entry says about itself

- `P40426`, PBX3_HUMAN, **434 aa, 47,190 Da**, read off the SQ line of
  `PBX3-uniprot.txt` (`SQ   SEQUENCE   434 AA;  47190 MW;`), not from any paper.
  Entry version 212, 04-NOV-2026.
- Architecture: PBC domain 41..234 (PBC-A 48..127, PBC-B 130..234, PROSITE
  PRU01322) and a **TALE-type homeobox DNA-binding region 235..297**
  (PRU00108). Three MobiDB-lite disordered regions (20..41, 326..349, 403..434).
  No transmembrane segment, no signal peptide, no catalytic domain.
- Curated function, with **no evidence attribution of any kind**:
  `CC   -!- FUNCTION: Transcriptional activator that binds the sequence 5'-ATCAATCAA-3'.`
  Location: `Nucleus {ECO:0000305}` — a curator inference, not an experiment.
  The only `ECO:0000269` statement in the whole record is the PBXIP1 interaction
  from PMID:10825160.
- Five named isoforms. `VSP_002275` removes residues **1..181** in PBX3c and
  PBX3d, which deletes the whole of PBC-A (48..127) and most of PBC-B (130..234)
  while leaving the homeodomain (235..297) intact. That is exactly the
  architecture one would predict from PMID:11579467, where PBX3C and PBX3D lose
  PREP1 binding: the PBC domain, not the homeodomain, is the partner-binding
  module. `VSP_002276`/`VSP_002277` swap and truncate the C-terminus in PBX3b and
  PBX3d (338..351 substituted, 352..434 missing); `VSP_046311` removes 1..75 in
  isoform 5. Coordinates compared against the entry's own FT block.
- PANTHER family **PTHR11850** ("HOMEOBOX PROTEIN TRANSCRIPTION FACTORS" on the
  `DR PANTHER` line; InterPro's own name for the family is "Three Amino acid Loop
  Extension (TALE) homeobox", `PTHR11850-metadata.yaml`). Mouse Pbx3 (O35317) is
  in the same family and is also 434 aa
  (`PTHR11850-entries.csv`), consistent with 1:1 orthology.

## 2. Annotation state (the point of the exercise)

QuickGO, 2026-12-24, `geneProductId=UniProtKB:P40426`: **23 rows, of which 0 are
experimental** — 9 IBA, 10 IEA, 2 ISA, 2 TAS. That matches the 23 data rows of
`PBX3-goa.tsv` exactly. Descendant-inclusive queries (is_a/part_of) on the same
day: `GO:0003677` 4 rows, `GO:0043565` 3, `GO:0000981` 4, `GO:0005634` 2,
`GO:0006355` 8, and **zero** for `GO:0005515`, `GO:0140297`, `GO:0001227` and
`GO:0000122`. So the gene carries no protein-binding row of any kind, and nothing
at all for transcription-factor binding or for transcriptional repression.

There are **no Reactome rows on this gene**, so no `reactome/R-*.md` cache entry
applies and none is quoted. There is no `PBX3-phylo.yaml`: `just phylo` needs
`data.pantherdb.org`, which is blocked here. The offline substitute used
throughout is `interpro/panther/PTHR11850/PTHR11850-paint.tsv` (the real PAINT
export) plus `PTHR11850-entries.csv`, which is a 125-row **representative subset**
of a family of 39,595 proteins and is cited only as a lead.

## 3. Who the IBA donors actually are

Resolved, not guessed (NCBI Gene via eutils, 2026-12-24; ZFIN and MGI web hosts
are blocked):

| WITH/FROM id | gene | organism |
|---|---|---|
| MGI:MGI:97495 | Pbx1 | mouse |
| **MGI:MGI:97496** | **Pbx3** | **mouse (the orthologue)** |
| MGI:MGI:1341793 | Pbx2 | mouse |
| MGI:MGI:104717 | Meis1 | mouse |
| MGI:MGI:1201409 | Pknox1 (Prep1) | mouse |
| MGI:MGI:108519 | Meis3 | mouse |
| MGI:MGI:1194497 | Tgif1 | mouse |
| MGI:MGI:2445415 | Pknox2 | mouse |
| ZFIN:ZDB-GENE-000201-18 | **pbx4** | zebrafish |
| ZFIN:ZDB-GENE-000405-5 | **pbx2** | zebrafish |
| ZFIN:ZDB-GENE-000405-1 | pbx1a | zebrafish |
| FB:FBgn0000611 | exd (extradenticle) | fly |
| UniProtKB:P40424 / P40425 | PBX1 / PBX2 | human |
| UniProtKB:O00470 / O14770 | MEIS1 / MEIS2 | human |
| UniProtKB:Q15583 / Q9GZN2 / Q96KN3 | TGIF1 / TGIF2 / PKNOX2 | human |
| UniProtKB:P79937 / Q8QGC4 | meis1 / pbx1 | *Xenopus laevis* |
| UniProtKB:P24345 / P46609 | KN-1 / OSH1 | maize / rice |
| UniProtKB:O35317 | Pbx3 | mouse |

One id in the nucleus row's WITH/FROM column, `MGI:MGI:108564`, is deliberately
left out of the table: the eutils lookup for it returned a human *EGFR* record,
which is plainly a cross-reference artefact rather than the gene MGI means, and
ZFIN/MGI/Alliance are all blocked here, so I could not resolve it a second way.
It is not named anywhere in the review.

**MGI:MGI:97496 is mouse Pbx3, not Pbx2** — this is the single most load-bearing
identification in the review, and I checked it because the numbering invites the
opposite guess. It means the orthologue is itself a PAINT seed for
`GO:0000978`, `GO:0001228`, `GO:0005634`, `GO:0045944` and `GO:0048666`, which
CLAUDE.md says is a marker of experimental grounding on the target lineage, not
circularity.

Conversely, the **eye-development and brain-development node (PTN000219936) is
seeded by exactly two genes, zebrafish pbx4 and pbx2** — both paralogues of
PBX3. See §7.

## 4. PAINT extract vs the GOA rows

Compared item by item. Eight of the nine IBA rows' WITH/FROM lists match the
`PTHR11850-paint.tsv` seed list for the same node and term exactly, and the dates
agree too (`GO:0000978` 20260528, `GO:0001228` 20250701, `GO:0045944` 20250902,
`GO:0001654`/`GO:0007420`/`GO:0009887`/`GO:0048568`/`GO:0048666` all 20200205).
The exception is **`GO:0005634` nucleus**: the GOA row is dated 20260528 with 40
seeds (its WITH/FROM column has 41 items, the 41st being the PANTHER node id), while
the PAINT extract's row for PTN000219731/GO:0005634 is dated
**20260828** and adds two zebrafish seeds, `ZFIN:ZDB-GENE-020122-1` and
`ZFIN:ZDB-GENE-020122-5`. The extract post-dates the row; nothing was dropped.

## 5. Human experimental evidence (what the review actually leans on)

There is more human experimental work on this protein than its GO record admits.

1. **Direct, sequence-specific DNA binding by the human protein.**
   [source: PMID:7910944 "Here we demonstrate that the homeodomains encoded by PBX1, as well as by the highly related PBX2 and PBX3 genes, bind the DNA sequence ATCAATCAA."] This is the experiment behind UniProt's FUNCTION line. The
   construct is the PBX3 **homeodomain**, i.e. the gene's own DNA-binding region
   (235..297), and PBX3 was assayed beside, not instead of, its paralogues.
   Cached abstract only (`full_text_available: false`; Europe PMC reports
   `isOpenAccess N` and `/PMC358760/fullTextXML` returns HTTP 500), but the
   sentence is unambiguous and species-explicit.
   The same abstract also says [source: PMID:7910944 "E2A-Pbx1 strongly activates transcription in vivo through this motif, while Pbx1 does not."] — i.e. a bare
   PBX homeodomain protein is *not* an autonomous activator. That bears directly
   on UniProt's unqualified "Transcriptional activator" (see §8).

2. **Promoter occupancy in human cells, three independent loci, three
   independent groups, all with an anti-PBX3 antibody.**
   - *G6PD*, HCT116 colon carcinoma: [source: PMID:37781025 "we performed a ChIP assay utilizing a set of primers flanking the predicted PBX3 binding site on the G6PD promoter, and detected the fragment of the -2,134 to -1,868 region of the G6PD promoter in the chromatin immunoprecipitated using the anti-PBX3 antibody"], with the functional controls that matter: mutating the four-base
     TGAC core abolishes the knockdown response, and a DBD-deleted PBX3 cannot
     activate the reporter [source: PMID:37781025 "while overexpressing PBX3 could significantly promote G6PD-luc activity, overexpressing PBX3DBDdel had no significant effect"]. Full text cached.
   - *HMGCR*, HCC-LM3 and MHCC-97H hepatoma: [source: PMID:40508020 "we performed ChIP using an anti-PBX3 antibody and found that PBX3 specifically binds to the −337 to −112 region of the HMGCR promoter, but fails to bind to other predicted binding sites on the HMGCR promoter"]. The negative result at the
     other three predicted sites is the useful part — it is a specificity
     control. Full text cached.
   - *TET2*, oesophageal carcinoma: [source: PMID:39668567 "ChIP assay verified the binding between PBX3 and the TET2 promoter region in esophageal cancer cells."] Full text cached.

3. **Transcriptional output in human cells.** siRNA against PBX3 in the human
   MLL-AF9 line MonoMac-6 [source: PMID:26747896 "As expected, knockdown of PBX3 and MEIS1 each alone or together resulted in a significant down-regulation of expression of HOXA genes"]. Note this is the *human* half of that paper; its
   interface-mutant transformation work used mouse constructs (§6).

4. **Repression as well as activation.** PBX3 represses *TET2* [source: PMID:39668567 "PBX3 then transcriptionally repressed TET2 expression"] and *TP53*
   [source: PMID:33526870 "suppressor p53, as PBX3 binds to the p53 promoter and suppresses its"] (the latter abstract-only). This is the clearest gap in the
   gene's GO record and is taken up in §9.

5. **Isoform-specific partner binding.** [source: PMID:11579467 "Functional studies showed that PBX3C and PBX3D proteins were unable to interact with the PBX-interacting factor PREP1 and weakly interacted with MEIS proteins."]
   Human PBX3 isoforms; abstract-only. The paper's title ("…with distinct
   interaction specificities") implies the canonical PBX3A/B were the comparator,
   but the abstract does not state the positive result, so the review does not
   lean on it for a positive claim.

6. **HOX–PBX interaction as a drug target in human leukaemic cells.**
   [source: PMID:23264595 "we show that a small peptide, namely HXR9, which was developed to specifically disrupt the interactions between HOX and PBX proteins, can selectively kill leukemic cells with overexpression of HOXA/PBX3 genes"].
   Abstract-only; a pharmacological, not a binding, result.

## 6. Evidence that is NOT human, and must not be presented as such

This is where the gene is easy to get wrong, in two different ways.

**Paralogue leakage.** PBX1, PBX2 and PBX4 are much better studied. Checked the
construct in every paper used:
- PMID:34446717 (TALE/HOX code, paraxial mesoderm) does run EMSAs that include
  PBX3 — but the PBX3-specific data sit only in supplementary figure legends
  (`PBX3/MEIS2 = ~114 kDa`, `PBX3/MEIS2/HOXA1 = ~149 kDa`, `PBX3/PREP1 = ~114
  kDa`), the main-text Results speak of "PBX" generically, the system is **mouse
  129 EpiSCs** with the mouse *Msgn1* promoter, and the methods name an OriGene
  catalogue number for the PBX3A clone without stating its species. Treated as
  rodent evidence of unstated construct provenance, and used as corroboration
  only.
- PMID:30355621 models a human PBX3 p.A136V variant in **zebrafish pbx4**
  (p.A131V) — a paralogue in another species. Not used for any PBX3 claim.
- PMID:40397886 (SHH/FEZ) is entirely **avian**: RCAS overexpression and
  microRNA knockdown in chick embryos, ChIP-seq on chick FEZ. Worth knowing that
  "birds do not have a gene encoding PBX2", which is why the paper contrasts PBX1
  with PBX3. Not human.

**Rodent in vivo work.** The whole developmental phenotype of this gene is
mouse:
- *Pbx3*-null mice die within hours of birth of central respiratory failure
  [source: PMID:15466398 "We report here that lack of Pbx3 results in neonatal death due to central respiratory failure"], and the same paper shows the complex:
  [source: PMID:15466398 "This indicated that Rnx has the capacity to assemble into a higher order, trimeric DNA-binding complex with TALE homeodomain proteins Pbx3 and Meis1a"] and the location [source: PMID:15466398 "Immunofluorescence analysis demonstrated that both Rnx and Pbx3a proteins were present in the nuclei of neurons of the caudal portion of the medulla"]. Full text cached.
- Conditional *Pbx3* loss caudal to the hindbrain gives dorsal-horn and
  locomotor deficits [source: PMID:18155191 "Loss of Pbx3 function thus leads to the incorrect specification of some glutamatergic neurons in the dorsal horn and alters the integration of peripheral sensation into the spinal circuitry regulating locomotion."].
- Pbx3/Meis1 dimerisation in Hox-driven leukaemia is explicitly **murine**
  [source: PMID:25911551 "This correlated with the requirement of Meis1 to bind Pbx3 in order to form high affinity DNA/Hoxa9/Meis1/Pbx3 complexes in vitro."].

I found **no human genetic evidence** linking PBX3 to congenital central
hypoventilation: a Europe PMC search for `("PBX3" OR "Pbx3") AND (hypoventilation
OR "respiratory failure" OR "respiratory rhythm" OR CCHS)` returned 44 hits, none
of them a human PBX3 variant study. The respiratory phenotype is the mouse
knockout's, and the review says so.

**Cancer-biology overreach.** A large fraction of the PBX3 literature is
expression-correlates-with-proliferation. Those papers (PMID:25561793 MAPK/ERK,
PMID:27900025 EMT/AKT, PMID:29391352 WNT/miR-200, PMID:30016974 LIN28,
PMID:33608482 letrozole resistance, PMID:35414770 ATRAP/USP14,
PMID:32165482 P2X7, PMID:36418376 P2X1/BCAT1, PMID:35592389 DLG1-AS1,
PMID:32712782 SNHG10, PMID:33389498 H19/CYP1B1, PMID:26420065 HCC TICs,
PMID:40048803 CA9/ferroptosis) establish that PBX3 abundance matters for tumour
cell behaviour. They do **not** establish that PBX3 performs EMT, apoptosis,
migration or metabolism. Nothing in this review proposes a process term from
them; the only thing taken from the solid-tumour literature is the promoter-ChIP
evidence in §5, which is about the molecular function.

## 7. The two IBA rows the review pushes back on, and the two it does not

**`GO:0001654` eye development — marked over-annotated.** The PAINT node
PTN000219936 has exactly two seeds, zebrafish *pbx4* and *pbx2*, confirmed
against both the GOA WITH/FROM column and `PTHR11850-paint.tsv` (identical
lists, identical date 20200205). Both are paralogues; the mouse orthologue is not
a seed and carries no experimental eye row (QuickGO on O35317: `GO:0001654` is
present only as the same IBA). No eye phenotype is reported for *Pbx3*-null mice
in PMID:15466398 or PMID:18155191, and a Europe PMC search for PBX3 with eye,
retina, anophthalmia or microphthalmia returns nothing about this gene. I cannot
read the tree (PANTHER blocked), so this is an argument from the seed
composition and the absence of mammalian support, not from node placement.

**`GO:0007420` brain development — kept, non-core.** Same node, same two
zebrafish paralogue seeds, so the propagation itself is no better grounded than
the eye row. But the claim is independently true for the orthologue: the
*Pbx3*-null medullary inspiratory phenotype is a hindbrain phenotype
(PMID:15466398), and mouse Pbx3 carries `GO:0021516` dorsal spinal cord
development by IMP from PMID:18155191. The verdicts differ because the evidence
behind the *claims* differs, not because the propagations differ.

`GO:0009887` and `GO:0048568` rest on mouse Pbx1 plus zebrafish paralogues with
no Pbx3 seed, but they are broad and true of the family; `GO:0048666` has mouse
Pbx3 itself as a seed and the orthologue carries the term by IMP. All three are
kept as non-core developmental roles, which is what the `KEEP_AS_NON_CORE`
docstring describes for a pleiotropic gene.

## 8. The two TAS rows, and why they are the worst rows on the entry

`GO:0007387` anterior compartment pattern formation and `GO:0007388` posterior
compartment specification, both TAS from **PMID:1682799** (PINC/ProtInc, dated
2003-09-04). PMID:1682799 is the 1991 cloning paper. Its abstract reports
isolation by homology, chromosomal mapping, splice variants, and — the opposite
of a patterning claim — [source: PMID:1682799 "Expression of PBX2 or PBX3 was not restricted to particular states of differentiation or development, as mRNA transcripts of these genes were detected in most fetal and adult tissues and all cell lines, unlike PBX1, which is not expressed in lymphoid cell lines."] Its
only functional sentence is a hedge: [source: PMID:1682799 "Their extensive sequence similarity and widespread expression suggest a generalized, overlapping role for Pbx proteins in most cell types."]

Both GO terms are defined over "the segmented embryo", a *Drosophila*
compartment concept. The comparator check is decisive: QuickGO (2026-12-24,
`goUsage=exact`, all species) returns **one** annotation in the whole database
for `GO:0007387` — this PBX3 row — and **two** for `GO:0007388` — this row and
*Drosophila* engrailed. A term whose only non-fly annotation in GO is the row
under review is not a convention this gene belongs to.

The honest limit: the full text is not available (checked, not assumed), a TAS
needs only an author statement, and a 1991 homeobox paper's Discussion plausibly
did invoke *Drosophila* compartment specification by analogy. CLAUDE.md is
explicit that faulting a TAS because "the paper does not assay the process" is a
query, not a correction. So the rows are `MARK_AS_OVER_ANNOTATED` (not REMOVE),
and the defects are filed as `PROBABLE` / `CHECK`, with the mechanism named as
speculation promoted to assertion.

**UniProt's FUNCTION line** is the other source problem. "Transcriptional
activator that binds the sequence 5'-ATCAATCAA-3'" carries no evidence tag at
all. The motif half is PMID:7910944's result; the "activator" half is
contradicted for a bare PBX protein by that same abstract ("while Pbx1 does
not"), and the human literature since shows PBX3 both activating (*G6PD*,
*HMGCR*) and repressing (*TET2*, *TP53*). Filed as a `WRONG_STATEMENT` query
against UNIPROT on the uniprot-file reference, asking for attribution and for the
bidirectional activity, not for deletion.

## 9. Repression: a real gap that this review deliberately does not fill

The obvious additions would be `GO:0001227` DNA-binding transcription repressor
activity, RNA polymerase II-specific and `GO:0000122` negative regulation of
transcription by RNA polymerase II. Both are well supported (§5.4, plus the
avian SHH work). **Neither is proposed**, because QuickGO (2026-12-24,
is_a/part_of) places `GO:0001227` among the descendants of `GO:0000981` and
`GO:0003700`, and `GO:0000122` among the descendants of `GO:0006355` — all three
of which the gene already carries. CLAUDE.md forbids a `NEW` term that is a
descendant of one the gene already has, and that rule is not mine to override.
The question goes to `suggested_questions` instead, which is where the same
situation was put for MEIKIN/`GO:0031619`.

## 10. The one NEW row

`GO:0140297` DNA-binding transcription factor binding, ISS, donor
UniProtKB:O35317 (mouse Pbx3).

- **The gap is real and not redundant.** QuickGO descendant-inclusive on
  P40426: `GO:0140297` 0 rows, `GO:0005515` 0 rows. `GO:0140297`'s ancestors are
  `GO:0008134`, `GO:0005515`, `GO:0140297`'s own roots — none on the gene, and no
  descendant of it on the gene either, so the flat ancestor/descendant rule is
  satisfied.
- **The comparator check is positive, not negative.** Human PBX1 (P40424)
  carries `GO:0140297` by Ensembl IEA, plus `GO:0001221` transcription
  coregulator binding and `GO:0001222` transcription corepressor binding by IPI;
  human PBX2 (P40425) carries `GO:0140297` by IPI from PMID:18973687 (QuickGO,
  2026-12-24). So the family convention for the TALE/HOX partnership is
  `GO:0140297`, and PBX3 is the member missing it.
- **Why not the Pol II-specific child `GO:0061629`.** Neither PBX1 nor PBX2 nor
  MEIS1 carries it, and the assays available for PBX3 identify the partners
  (PREP1, MEIS, Rnx/TLX3, HOXA9) without establishing which polymerase's
  promoters the resulting complex acts at. Taking the parent is the
  convention-matching and evidence-matching choice.
- **Why ISS and not IPI or ISO.** The clean, quotable binding experiments are on
  the mouse orthologue (PMID:25911551, PMID:15466398), so the row records an
  inference from a similar protein's experimental data: ECO:0000250. The donor
  O35317 does **not** itself carry `GO:0140297` (QuickGO, 2026-12-24: it carries
  `GO:0005515` IPI twice, from PMID:10381567 and PMID:20211142, and `GO:0005667`
  IDA, but not `GO:0140297`), so ISO — which requires the donor to carry the term
  — would be wrong, and the repo's settled convention is to keep ISS and say so.
  **The orthologue's missing `GO:0140297` is itself a curation gap**: mouse Pbx3
  has two IPI rows on bare `GO:0005515` where the specific term is available and
  the papers identify the partners as homeodomain transcription factors.

## 11. Assessment of the Affinage record

Mostly accurate and genuinely useful: the mechanistic narrative gets the
activator/repressor duality right, flags the zebrafish *pbx4* substitution in
PMID:30355621 rather than hiding it, and reproduces PMID:1682799's "94% identical
to Pbx1 over … 266 amino acids" correctly. Two defects filed:

1. **A five-year date error.** The dated-findings table lists the TOP2A /
   allergic-rhinitis paper as 2021 with PMID:42006311. Europe PMC resolves that
   identifier to a **2026** iScience paper ("PBX3 regulates mast cell parthanatos
   via TOP2A mediated DNA damage in allergic rhinitis"). Confirmed against the
   live record, so filed as a correction. I checked the neighbouring suspicious
   row too: PMID:32165482 really is 2021 in Europe PMC despite its 2020-range
   identifier, so that one is *not* a defect.
2. **A wrong GO grounding.** The mechanism profile lists `GO:0140313` molecular
   sequestering activity among PBX3's molecular activities. The underlying datum
   is that Pbx3 binding protects Meis1 from ubiquitin-proteasome degradation
   (PMID:25911551, murine). That is protein stabilisation — a process,
   `GO:0050821` — not sequestering, whose definition is about preventing a ligand
   from interacting with other partners or reaching where it is active. Filed as
   a query.

One thing I decided *not* to file: the narrative says PBX3C/PBX3D lose PREP1
binding "in contrast to canonical PBX3A/B isoforms", a comparison the cached
abstract of PMID:11579467 does not state. The paper's title does
("…with distinct interaction specificities"), so the gloss is fair rather than
invented, and the review does not rely on it.

## 12. Open questions

- Does human PBX3 bind HOXA9 or MEIS1 directly? Every direct binding assay in
  hand is murine or of unstated construct provenance; the human work is siRNA,
  expression correlation, or a peptide inhibitor. A single co-IP or ITC on the
  human proteins would convert the `GO:0140297` ISS row into an IPI.
- Which isoform does the cancer literature actually measure? PBX3c, the
  leukaemia-favoured isoform (PMID:11579467), lacks residues 1..181 and therefore
  the PBC partner-binding module, yet none of the ChIP papers states which
  isoform their antibody or overexpression construct corresponds to. All the
  promoter-binding rows in this review are therefore left without an `isoform:`
  qualifier.
- Is `GO:0005667` really the right granularity, or should it be `GO:0090575`
  RNA polymerase II transcription regulator complex? The mouse IDA rows behind
  the Ensembl transfer (PMID:10381567, PMID:15466398) put Pbx3 in a trimeric
  TALE/homeodomain complex on a Pol II enhancer, which would support the child.
  Not proposed here: `GO:0090575` is a descendant of `GO:0005667`, which the gene
  already carries, and the row's own evidence is a propagation, which batch
  policy says cannot be MODIFYed to a deeper term.

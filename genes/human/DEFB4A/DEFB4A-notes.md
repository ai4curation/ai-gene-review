# DEFB4A (human beta-defensin 2, hBD-2; UniProtKB O15263) — curation notes

Working journal for the GO annotation review of DEFB4A. Appended to as the review proceeded.
Provenance is given inline as `[source: PMID:nnnn "quote"]`, `[source: Reactome:R-HSA-nnnn "quote"]` or
`[source: file:... "quote"]`.

## 1. What the gene is, and the two traps in its identity

A 64-residue precursor with a predicted cleavable signal peptide (`SIGNAL 1..23`,
ECO:0000255) and a 41-residue mature peptide (`PEPTIDE 24..64`), folded by three
disulfides (31–60, 38–53, 43–61 in precursor numbering) into the beta-defensin fold.
UniProt curates the subcellular location as `Secreted` and nothing else, with
ECO:0000269 from PubMed:10837369.

Two identity traps, both of which bear on how the annotations should be read.

**One entry, two genes.** O15263 carries `GN Name=DEFB4A; ... and GN Name=DEFB4B`, i.e.
HGNC:2767 and HGNC:30193, whose products are identical. No annotation in GOA can be
attributed to one locus rather than the other, and the deep-research file makes the same
point
[source: file:human/DEFB4A/DEFB4A-deep-research-claude-code.md "O15263 covers both DEFB4A (HGNC:2767) and DEFB4B (HGNC:30193) [10]. Most studies cannot tell which gene produced the peptide."].
This is recorded as a knowledge gap rather
than as a defect, since it is a fact about the genome and not about the record.

**Mouse beta-defensin names are not orthologue names.** PMID:20068036 calls mouse
Defb4 [source: PMID:20068036 "its functional orthologue hBD2"]; PMID:21115716 calls mouse
Defb3 a murine ortholog of hBD-2
[source: PMID:21115716 "In vivo experiments showed that the loss of murine β-defensin 3 (mBD-3), a murine ortholog of hBD-2, enhanced corneal susceptibility to P. aeruginosa."].
Both are defensible, because the PANTHER 19 tree records **no one-to-one orthologue of
DEFB4A anywhere in PTHR20515** — `one_to_one_orthologs: 0` on every IBA row. The
beta-defensin cluster at 8p23.1 is copy-number variable and has expanded independently in
each lineage, so "the mouse hBD-2" is a functional designation, not a phylogenetic one.
Relevant because it is the standing hazard for IBA propagation in this family.

## 2. Two functions, deliberately kept apart

### 2a. Direct microbicidal activity

Discovered twice over against Gram-negative organisms: as a skin peptide antibiotic
[PMID:9202117, title only — PubMed holds no abstract for this one-page Nature Letter], and
as the major bactericidal compound in the supernatant of Pseudomonas-stimulated A549 cells
[source: PMID:10837369 "we purified antimicrobial activity from supernatants of the A549 lung epithelial cell line, previously stimulated with PA bacteria, by subsequent high performance liquid chromatography"]
and
[source: PMID:10837369 "NH(2)-terminal sequencing of a major bactericidal compound revealed it to be identical with human beta-defensin-2 (hBD-2)."].

Spectrum, per UniProt's curated FUNCTION with ECO:0000269 from five publications:
[source: file:human/DEFB4A/DEFB4A-uniprot.txt "Exhibits antimicrobial activity against Gram-negative bacteria and Gram-positive bacteria, with highest activity against Gram-negative bacteria"];
[source: file:human/DEFB4A/DEFB4A-uniprot.txt "Antimicrobial activity against P.aeruginosa seems to be salt-sensitive and is reduced with high salt concentrations greater than 25 mM"];
[source: file:human/DEFB4A/DEFB4A-uniprot.txt "Also exhibits antimicrobial activity against the yeast C.albicans"].
Bals et al. add the cooperativity [source: PMID:9727055 "The fully processed peptide has broad antibacterial activity against many organisms, which is salt sensitive and synergistic with lysozyme and lactoferrin."].

Mechanism against *Candida albicans* is the best-resolved thing the peptide does
[PMID:30050988]: binding to PIP2-containing but not PC-only liposomes, lysis of the former
[source: PMID:30050988 "HBD-2 readily lysed PIP2-enriched unilamellar liposomes but had no effect on PC-only liposomes, as measured by calcein release assays (Fig. 1E)"], a 1.85 Å co-crystal with two
distinct PIP2 sites, and a six-mutant series that moves lipid binding, liposome lysis and
antifungal IC50 together. Residue mapping between the paper's mature numbering and
UniProt's precursor numbering: K10→K33, R22→R45, R23→R46, Y24→Y47, K25→K48, K36→K59
(mature *n* = precursor *n*+23); UniProt records the binding region as `REGION 33..48`.
The deep-research file gets all six mappings right.

Two caveats the authors raise themselves, both recorded on the rows:
- PIP2 binding is **necessary but not sufficient**. K36A (K59) keeps PIP2 binding and
  liposome lysis and yet
  [source: PMID:30050988 "had no effect on fungal growth up to 10 μM"].
- Fungal PIP2 is on the inner leaflet
  [source: PMID:30050988 "In contrast to artificial liposomes, yeast cell membranes only present PIP2 on the inside of their plasma membrane."], so an unexplained
  step gets the peptide across the wall and outer leaflet.

Against **bacteria** the mechanism is unresolved, and PIP2 cannot be transferred because it
is a eukaryotic lipid. The octamer structure argues for charge-based disruption rather than
pores [source: PMID:10906336 "The structural and electrostatic properties of the hBD2 octamer support an electrostatic charge-based mechanism of membrane permeabilization by beta-defensins, rather than a mechanism based on formation of bilayer-spanning pores."],
which is why `GO:0140911 pore-forming activity` was considered and not proposed.

### 2b. Chemoattraction

A separate activity on host cells with a separate partner class. Yang et al. reported
chemotaxis of immature dendritic cells and memory T cells, selectivity for CCR6
transfectants, pertussis-toxin sensitivity, anti-CCR6 blockade and competitive displacement
of iodinated LARC/CCL20 [PMID:10521347]. Roehrl et al. then measured binding directly with
an hBD2:IgG1 fusion [source: PMID:20068036 "Furthermore, these beta-defensin fusion proteins showed specific binding to CCR6-expressing cells as revealed by flow cytometry."], with CCL20
competition and reciprocal chemotactic desensitisation, plus CCR6-**independent** chemotaxis
of human PBMC. The same group then identified CCR2
[source: PMID:20483750 "hBD2:Ig, hBD3:Ig, mBD4:Ig, and mBD14:Ig bound to human CCR2-expressing HEK293 cells independently of species specificity (Fig. 2A)."]
and
[source: PMID:20483750 "Peritoneal exudate cells from CCR2-deficient mice failed to migrate toward these fusion proteins."].

Against this, Soruri et al.
[source: PMID:17705135 "In support of our findings, however, RBL-2H3 as well as 300.19 cells stably expressing CCR6 proved to be unresponsive to HBD-2 and -3."]
and
[source: PMID:17705135 "However, CCR6 is not a functional receptor for beta-defensins."]. The reading taken: the
binding is established in three independent formats, the functional weight of CCR6 for the
**native** peptide is not; Soruri's own positive results (macrophages, mast cells, Galpha-i,
homologous desensitisation among hBD-1 to -4) support chemoattraction and point at a shared
receptor, for which CCR2 is a candidate. Every binding measurement in the literature used
Ig fusions; the one study that used synthetic peptide on CCR6 lines saw nothing. That is the
sharpest open question on this gene and is written up as a knowledge gap and a suggested
experiment.

Reactome records both receptor interactions as named events
[source: Reactome:R-HSA-1471338 "The chemotactic activity of beta-defensins 1, 4A and 103 (hBD1-3) for immune and inflammatory cells such as memory T cells and immature dendritic cells is mediated through binding to the chemokine receptor CCR6."] and
[source: Reactome:R-HSA-1973968 "human beta-defensin (hBD)4A and 103 interact with CCR2, a chemokine receptor expressed on monocytes, macrophages, and neutrophils."].

## 3. The altitude question, row by row

The gene was assigned for this. Each defence-response row was placed in one of three cases.

| Term | Rows | Case | Action |
|---|---|---|---|
| `GO:0006952` defense response | IEA InterPro2GO | propagated, imprecise on its own, descendants asserted | TOO_GENERAL |
| `GO:0006955` immune response | TAS | author statement at that level, descendants asserted | TOO_GENERAL |
| `GO:0045087` innate immune response | IEA ARBA | ARBA rule reaches no further; `GO:0061760` entails it | TOO_GENERAL |
| `GO:0042742` defense response to bacterium | IBA + IMP | propagated/IMP; Gram-type children asserted | TOO_GENERAL ×2 |
| `GO:0050829` Gram-negative | IDA ×2 + IEA | already Gram-type-specific; nothing deeper | ACCEPT ×3 (core) |
| `GO:0050830` Gram-positive | IDA ×2 + IEA | already Gram-type-specific; real but secondary | KEEP_AS_NON_CORE ×3 |
| `GO:0050832` defense response to fungus | IDA | pathogen-axis term, same altitude as `GO:0050829` | ACCEPT (core) |
| `GO:0061760` antifungal innate immune response | IDA | the two-axis intersection term | ACCEPT (core) |
| `GO:0061844` AMP-mediated humoral response | IDA + IMP | the mechanism term, exactly right here | ACCEPT ×2 (core) |

**The LYZ mirror holds.** LYZ accepted `GO:0050830` as core (exposed peptidoglycan) and kept
`GO:0050829` non-core (outer membrane shields it), with `GO:0042742` too general. For a
cationic membrane-permeabilising peptide the two swap: the Gram-negative outer membrane is
the easier target and the thick, D-alanylatable Gram-positive wall the harder one, and
UniProt's own ordering says so. So the same three terms, the same three actions, with the
two Gram terms exchanged.

**The one asymmetry worth stating.** `GO:0061760` has two parents, `GO:0045087` and
`GO:0050832`, and they are treated oppositely. `GO:0061760` refines `GO:0045087` on the
mediation axis and "innate immune response" is imprecise on its own → TOO_GENERAL. It
refines `GO:0050832` on no axis that matters for an antimicrobial peptide: the pathogen
class is the informative dimension, `GO:0050832` names it, and it sits at the same altitude
as the accepted `GO:0050829` → ACCEPT. Both relationships checked against live QuickGO.

**`GO:0061844` and the PGLYRP1 contrast.** PGLYRP1 was moved off this term in the same PR
because the mediation clause failed — a 196-residue N-glycosylated disulfide-linked
homodimer is not a peptide and it kills by envelope stress while staying bound. Every
element reverses here: 41 residues, annotated by UniProt as `PEPTIDE` not as a chain, no
carbohydrate feature, strongly cationic, and killing by measured membrane permeabilisation.
LYZ also declined the term, for the intermediate reason that a folded 14.7 kDa four-disulfide
enzyme is a protein. DEFB4A is the case the term was written for; CAMP (LL-37) is the other.
Comparator: 156 human annotations to `GO:0061844`, including DEFA1, DEFA3, DEFA4, DEFB1,
CAMP, HTN1, HTN3, LTF and GNLY.

## 4. IBA rows — reading the tree

`just paint-losses human DEFB4A`: "No IRD or IKR loss on this gene's lineage."

All five IBA rows sit at **PTN000464032, the root of PTHR20515 at Amniota** — 128 leaves,
13 species, 11 subfamilies. That is the deepest placement the family affords, so exposure to
leakage is maximal; what differs between the rows is whether the exposure is realised, which
(per the DHX58/CD209 refinement) depends on where the evidence sits relative to the node.

| Row | Seeds | Target a seed? | In seed clade? | Reading |
|---|---|---|---|---|
| `GO:0042742` | 11, both branches | yes | yes | strongest in the set |
| `GO:0005576` | 3, both branches | yes | yes | sound; secretion is the family's defining property |
| `GO:0031731` | 2, one Euarchontoglires clade 5 steps below node | yes | yes | sound for DEFB4A; family-wide reach is weaker |
| `GO:0042056` | 1 mouse **paralog**, 7 steps below node | no | **no** | weakest; right only on the gene's own evidence |
| `GO:0060326` | same single paralog seed | no | **no** | as above |

**Alpha-defensin check (negative).** Every seed on every row resolves to a beta-defensin:
human DEFB103A (P81534) and DEFB114 (Q30KQ6); mouse Defb3 (Q9WTL0), Defb4 (P82019),
Defb6 (Q91VD6), Defb8 (Q91V82) and Defb14 (Q7TNV9); chicken gallinacins GAL4 (Q6GXJ1),
GAL7 (Q6QLR2) and GAL9 (Q6QLR1). **No alpha-defensin (DEFA1-6) appears in any WITH/FROM**,
so the cross-family hazard — alpha-defensins being a separate family with different
disulfide connectivity and different specificity — does not arise. Accessions resolved
against the UniProt REST API, not from memory.

**The mouse-paralog finding.** The seed for both chemotaxis rows is MGI:2675345 = mouse
Defb14 (Q7TNV9), in subfamily `PTHR20515:SF0` (BETA-DEFENSIN 103) — the counterpart of human
hBD-**3**, not hBD-2 — joining DEFB4A only at PTN001838861
[source: file:human/DEFB4A/DEFB4A-phylo.yaml "a duplication node after Theria before Eutheria, at tree distance 2.564; 42% identity"]
(from the `GO:0042056` summary). So chemoattractant activity is
asserted of all 128 leaves of the family on one mouse measurement, from outside the clade
the target sits in. No row was overruled on this: DEFB4A has direct human evidence for
chemoattraction, and a short seed list is not weak support by itself. But the *breadth* of
the placement is a real question and is filed as one for PAINT. The deep-research file
reaches the same reading independently
[source: file:human/DEFB4A/DEFB4A-deep-research-claude-code.md "**Chemoattractant activity** rests on a single paralogous mouse seed (MGI:2675345) [11]."].

## 5. Localisation — transit versus residence

There is **no ER row in the GOA set**, and none was added: the project rule forbids adding a
topology-forced ER or ER-membrane row for a protein that only passes through, and nothing
shows hBD-2 is retained anywhere. The same restraint was applied to the Golgi, to vesicle
terms, and to the lamellar bodies that immunogold work reports in keratinocytes but which no
GOA row claims.

Three `GO:0005796 Golgi lumen` rows (one ARBA IEA, two Reactome TAS) are all
MARK_AS_OVER_ANNOTATED. No assay places endogenous hBD-2 in the Golgi of a cell that makes it;
UniProt curates only `Secreted`; the deep-research file agrees
[source: file:human/DEFB4A/DEFB4A-deep-research-claude-code.md "Golgi lumen | Reactome statement and electronic annotation only | Secretory transit, not a site of function"]. For
R-HSA-1471322 the Golgi lumen is literally the *input* compartment of a secretion reaction,
which is transit by definition.

**Source defect found (Reactome).** R-HSA-1462023's summary says "Pre-pro-defensins are
cleaved in the golgi by undefined proteases which remove the signal peptide (Yang et al.
2004, Pazgier et al. 2006)." Signal peptides are removed co-translationally by signal
peptidase at the ER translocon — which is what Reactome's own downstream event says
[source: Reactome:R-HSA-1471322 "The signal sequence is cleaved off by a signal peptidase in the endoplasmic reticulum (Ganz 2003)."] and what UniProt's `SIGNAL 1..23` means. The two
Reactome events contradict each other, and the contradiction is what gives DEFB4A a Golgi
lumen CC annotation. Recorded as `WRONG_STATEMENT` / `CHECK` / PROBABLE — probable rather
than confirmed because the Golgi step may be right for the alpha-defensin propiece, which
the same summary goes on to describe; what is wrong is applying it to the signal peptide and
through it to a beta-defensin.

**Extracellular region is at the only available altitude.** `GO:0005615 extracellular space`
was obsoleted on 2026-03-06 with the comment "This term was obsoleted because it represents
the same concept as extracellular region; GO:0005576." and `replacements: [{id: GO:0005576,
type: replaced_by}]`, checked live against QuickGO. The offline `cache/go/terms.csv` still
carries it as `GO:0005615,extracellular space` with no `obsolete ` prefix, so
`obsolete_authored_term` could not have fired on it; it was never authored here, and the
cache file was left untouched (checksum verified unchanged after validation). All seven
`GO:0005576` rows are ACCEPT: neither MODIFY (no descendant exists) nor TOO_GENERAL (nothing
more specific is or could be asserted).

## 6. Which entity performs the step

- **Being induced by IL-17A, TNF or TLR2 is not participation in those pathways.** No row in
  the GOA set makes that mistake, so nothing had to be removed on this ground, and no such
  row was proposed. The project page's rule 7 was the thing being checked.
- **`GO:0007186` GPCR signaling pathway** is the one row where the question bites. The
  transduction is CCR6's and its G protein's, in the migrating leukocyte. But GO's definition
  begins the pathway at receptor-ligand interaction, and the comparator check confirms GO
  applies it to ligands (CCL2 by TAS, CCL19 by IDA; 10,809 human annotations to the term, so
  the query returns positives). Kept as **non-core**, not accepted: the peptide's own
  contribution is said better by the binding and chemoattractant terms. Not MODIFY, because
  the obvious descendant `GO:0070098 chemokine-mediated signaling pathway` is defined as
  "initiated by a chemokine binding to its receptor" and hBD-2 is a defensin acting on a
  chemokine receptor, not a chemokine.
- **No cytokine-production or NF-kappaB row exists** in the set, and none was proposed.

## 7. Bare `GO:0005515` — the policy applied exactly

Four rows, two destinations, because the WITH/FROM partners differ.

- `PMID:20068036` + `UniProtKB:O54689` (mouse Ccr6) and + `UniProtKB:P51684` (human CCR6)
  → **MODIFY** to `GO:0031731 CCR6 chemokine receptor binding`. The row's own evidence
  reaches it: the cited paper measured exactly that binding. Live QuickGO puts `GO:0031731`
  under `GO:0042379` → `GO:0005102` → `GO:0005515`, so it is a strict descendant and an
  ordinary refinement, and the gene already carries it.
- `PMID:28514442` and `PMID:33961781` + `UniProtKB:O75844` (ZMPSTE24) → **REMOVE** as
  uninformative. Removal does not dispute the interaction. Both are BioPlex AP-MS with
  overexpressed tagged baits in HEK293T; neither cached full text names DEFB4A or ZMPSTE24
  (the pairs live in supplementary tables and IntAct); UniProt records `NbExp=2` and no
  function; the deep-research survey found no functional follow-up. A secreted 41-residue
  peptide paired with an integral ER/inner-nuclear-membrane protease is also hard to place,
  but that is a reason to leave it unannotated rather than to call it false.

## 8. The two `NEW` rows, and what was rejected

**`GO:0140912 membrane destabilizing activity`, IDA, PMID:30050988.** Definition: "Binding
to a membrane and increasing its permeability. This may lead to cell membrane lysis and cell
content release." That is the measurement. *Participation*: the peptide itself binds and
permeabilises, with no partner — an activity it has, not a process it is merely needed for.
*Comparator, positive control confirmed first*: the QuickGO query
`...annotation/search?goId=GO%3A0140912&taxonId=9606&limit=100` returns **19** annotations
(so it can return positives), six of them beta-defensins — DEFB115, DEFB118, DEFB121,
DEFB123, DEFB125, DEFB135 — by IBA from PANTHER node PTN008557513 seeded by DEFB118
(Q96PH6, IDA), alongside LTF by IMP and NINJ1/NINJ2 by IDA. So GO already applies the term
to beta-defensins, and the gap sits on the member with by far the best evidence. Not an
ancestor or descendant of anything the gene carries: live ontology places `GO:0140912` as a
direct child of `molecular_function`, disjoint from `GO:0005546` (which sits under lipid
binding) — the two are complementary, one naming what is recognised and the other what the
recognition does. CAMP's review uses the same term as a core function for LL-37.

**`GO:0031727 CCR2 chemokine receptor binding`, IDA, PMID:20483750.** *Participation*: the
peptide binds the receptor. *Comparator, positive control confirmed first*: the query for
`GO:0031727` in human returns 6 annotations — CCL2, CCL7, CCR2 itself, MSMP and
**DEFB106A (Q8N104) by IDA** — so a beta-defensin already carries it and the query returns
positives. Live check: `GO:0031727` is current and a sibling of `GO:0031731` under
`GO:0042379`, so neither entails the other. Reactome already asserts the interaction for
DEFB4A in an event title that GOA ingests for a different term, which makes the gap visible
without any new literature. Reservations stated on the row: Ig fusion rather than native
peptide (true of the CCR6 IDA row too), and transfected HEK293 cells, so sufficiency rather
than physiological receptor.

**Rejected `NEW` candidates, and why.**
- `GO:0048018 receptor ligand activity` — an **ancestor** of `GO:0042056`, which the gene
  already carries. Redundancy, not coverage. (PGLYRP1 legitimately carries `GO:0048018`
  because no deeper ligand term fits TREM-1 agonism; here a deeper one does.)
- `GO:0030595 leukocyte chemotaxis`, `GO:0002407 dendritic cell chemotaxis`,
  `GO:0002548 monocyte chemotaxis`, `GO:0048247 lymphocyte chemotaxis` — all **descendants**
  of `GO:0060326`, which the gene already carries. The comparator points the same way: CCL20,
  the canonical CCR6 ligand in precisely the same ligand role, carries `GO:0060326` by IDA
  and no leukocyte-specific chemotaxis term at all (`GO:0002407` has 38 human annotations and
  no beta-defensin among them).
- `GO:0140911 pore-forming activity` — contradicted by the octamer electrostatics; no pore
  shown.
- `GO:0019731 antibacterial humoral response` — a sibling of `GO:0061844` under
  `GO:0019730`, so not redundant, and DEFB1 carries it by IDA. Not proposed all the same:
  the bacterial specificity is already carried by `GO:0050829`/`GO:0050830`, and the
  marginal gain over `GO:0061844` did not clear the conservatism bar. Noted here so the
  decision is on the record.
- A cytokine-production or IL-17-pathway term — fails the participation test outright.

## 9. The deep-research file

Read in full. Unusually careful for a provider file: it flags which references it read in
full, reads the PANTHER extract correctly on all three claims it makes about node placement,
maps the mutant residue numbering correctly at all six positions, and independently reaches
this review's conclusions on the Golgi lumen rows and on ZMPSTE24. **No substantive claim in
it was found to be wrong.** Three citation-hygiene defects are recorded in its
`reference_review` rather than as `source_defects`, because they are not false statements
about the gene:
1. Reference 15 (hBD-3 killing *S. aureus* 4–8× more efficiently than hBD-2) is given with
   neither authors nor title
   [source: file:human/DEFB4A/DEFB4A-deep-research-claude-code.md "Article comparing HBD3 and HBD2 killing; authors and title not shown in the search result"]
   — and could not be identified. Quoted in this review only
   as the provider's own summary, never as a literature claim.
2. Reference 25 is likewise marked
   [source: file:human/DEFB4A/DEFB4A-deep-research-claude-code.md "Exact citation not confirmed from the search result."]
3. The numbered URL list under "Citations" is **offset by one** against the "References"
   list from item 11 onward (References 11 is the PANTHER extract, Citations 11 is the RCSB
   page for 1FD3), so following a citation number into that list reaches the wrong source.

## 10. Checks run

- `just paint-losses human DEFB4A` → no IRD/IKR on the lineage.
- `uv run python -m ai_gene_review.validation.quote_check genes/human/DEFB4A/DEFB4A-ai-review.yaml`
  → 126 verified, 0 not found, 0 missing source, 0 unchecked. (`just validate-quotes` with no
  arguments does **not** scan `*-ai-review.yaml`; the file must be named explicitly.)
- `just validate human DEFB4A` → `✓ All validations passed`.
- `just backfill-record-sections genes/human/DEFB4A` → 0 fixed, 0 mismatched.
- Every GO term authored here (`GO:0140912`, `GO:0031727`, `GO:0060326`, `GO:0050918`,
  `GO:0031731`, plus every ancestry relation the altitude calls rest on) checked against live
  QuickGO, not the offline cache. `GO:0005615` checked live and confirmed obsolete; never
  authored.
- PMIDs fetched with `just fetch-pmid`: 9202117, 20483750, 17705135, 10906336. All 13 PMIDs
  cited in the review now have a `publications/` entry.
- No `consistency_exception` was written. The rules table in
  `src/ai_gene_review/schema/action_consistency.yaml` covers only ACCEPT, KEEP_AS_NON_CORE,
  REMOVE, TOO_GENERAL and NEW pairings, so an exception on a MODIFY,
  MARK_AS_OVER_ANNOTATED or UNDECIDED row would validate as stale. The per-context evidence
  is folded into each row's `reason` instead. None was needed in any case: the only
  parent/child pairs here are TOO_GENERAL over ACCEPT or KEEP_AS_NON_CORE, which the table
  marks OK.

## 11. Open questions carried into the review

1. Which receptor carries native, untagged hBD-2's chemotactic activity at tissue
   concentrations. Every binding measurement used an Ig fusion.
2. How the peptide reaches inner-leaflet PIP2 past the fungal wall.
3. What the lethal target is in a Gram-negative organism — PIP2 cannot be it.
4. How much direct killing happens in vivo at physiological ionic strength.
5. Whether DEFB4A and DEFB4B differ in regulation; message varies ~50-fold between
   individuals at the same cluster copy number.
6. (For PAINT) whether the chemoattractant/cell-chemotaxis IBD should move down from the
   PTHR20515 root, or IRDs be requested on the subfamilies with no chemotactic evidence.
7. (For Reactome) whether R-HSA-1462023 should be split into ER signal-peptide cleavage and
   Golgi propeptide removal, with only alpha-defensins taking the second.

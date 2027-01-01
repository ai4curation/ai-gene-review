# gcd (PP_1444) - Pseudomonas putida KT2440 - Research Notes

## Gene Identity
- **UniProt:** Q88MX4 (TrEMBL, unreviewed)
- **Gene:** gcd (PP_1444)
- **Product:** Quinoprotein glucose dehydrogenase (mGDH)
- **EC:** 1.1.5.2
- **Organism:** Pseudomonas putida KT2440

## Protein Structure and Localization
- 803 amino acids, 86.6 kDa
- Membrane-bound with 5 predicted transmembrane helices (aa 12-142)
- Large periplasmic PQQ beta-propeller domain (aa 171-778) [source: PMID:12534463 "Complete genome sequence"]
- Belongs to bacterial PQQ dehydrogenase family (PTHR32303:SF4 = Quinoprotein Glucose Dehydrogenase)
- Domain architecture: N-terminal membrane anchor + C-terminal catalytic PQQ domain facing periplasm
- CDD: cd10280 (PQQ_mGDH) confirms membrane-bound glucose dehydrogenase classification
- InterPro: IPR017511 (PQQ_mDH), IPR018391 (PQQ_b-propeller repeat), IPR002372 (PQQ repeat domain)

## Core Enzymatic Function
- Catalyzes oxidation of D-glucose to D-glucono-1,5-lactone (spontaneously converts to gluconate) in the periplasm
- Uses PQQ (pyrroloquinoline quinone) as a tightly-bound redox cofactor (Km for PQQ <0.1 uM) [PMID:27287323]
- Electrons are transferred to ubiquinone in the membrane (connects to respiratory chain)
- Kinetics: Km for glucose = 4.91 mM, Vmax = 67.64 uM/min [PMID:27287323; quoted from the paper, not in our copy: apparent Km for glucose of 4.91]

## Role in Glucose Catabolism
P. putida uses three convergent peripheral pathways for glucose catabolism, all converging at 6-phosphogluconate [PMID:17483213]:
1. **Glucokinase pathway**: glucose -> G6P -> 6PG (cytoplasmic, via Glk + Zwf)
2. **Direct gluconate pathway**: glucose -> gluconate (via Gcd, periplasmic) -> transport -> 6PG (via GnuK)
3. **2-ketogluconate loop**: glucose -> gluconate -> 2KG (via Gad, periplasmic) -> transport -> 6PG (via KguK + KguD)

Gcd initiates pathways 2 and 3. About 50% of glucose flux goes through the 2-ketogluconate loop [source: PMID:20581202 "about 50% of glucose taken up by the cells is channeled through the 2-ketogluconate peripheral pathway."].

All pathways converge at 6-phosphogluconate which feeds into the Entner-Doudoroff pathway via Edd/Eda.

## Regulation
- gcd expression is highest when glucose is the sole carbon source [PMID:27287323]
- Low phosphate conditions increase both GDH activity and PQQ levels [source: PMID:27287323 "highest levels of both occurring when glucose is used as the sole carbon source and under conditions of low soluble phosphate"]
- PQQ availability (not enzyme abundance) limits activity under optimal conditions [PMID:27287323]
- PtxS repressor controls compartmentalized glucose metabolism [PMID:20581202]
- GnuR represses gluconate/glucose catabolism genes

## Biological Roles
- **Phosphate solubilization**: Gluconic acid produced by Gcd chelates mineral-bound phosphates (Ca3(PO4)2, hydroxyapatite), making P available for plant uptake [source: PMID:27287323 "solubilize mineral phosphates by secreting gluconic acid"]
- **Rhizosphere competence**: Key for P. putida's role as rhizosphere bacterium
- **gcd mutant phenotype**: Loss of periplasmic glucose oxidation, no gluconate/2-KG accumulation, significant growth defect on glucose
- **Pyoverdine regulation**: gcd mutants show increased pyoverdine production (siderophore) due to loss of gluconic acid-mediated pH drop [PMID:23392768]

## Biotechnology Applications
- gcd deletion used to redirect glucose flux (avoid gluconate accumulation) for metabolic engineering
- Overexpression of Gcd improves bioelectrochemical system performance [PMID:28921555]
- gcd deletion used for muconic acid production engineering

## Additional Findings from Deep Research (Falcon)

- **Substrate breadth**: Gcd can oxidize mannose (from fructose isomerization) in addition to glucose, indicating broad aldose C-1 oxidation activity [Nguyen et al. 2021, DOI:10.1111/1751-7915.13862]
- **Flux dominance**: Under aerobic growth, ~90% of glucose entering the periplasm is oxidized to gluconate by Gcd [Chen et al. 2024, DOI:10.1111/1751-7915.70059]
- **GnuR regulation**: GnuR (PP_2321) is a newly characterized repressor of peripheral glucose/gluconate catabolism genes; Δgcd mutant used to distinguish glucose vs gluconate transcriptional responses [Chen et al. 2024]
- **BES applications**: Overexpression of gcd increased electron transfer rate by >4x and 2-KG production by 644% in bioelectrochemical systems [Yu et al. 2018, PMID:28921555]
- **Systems engineering**: Weimer et al. 2024 achieved 96% glucose-to-2-KG conversion (mol/mol) using metabolic engineering approaches [DOI:10.1186/s12934-024-02509-8]
- **gcd deletion phenotype**: Complete loss of gluconate/2-KG formation confirmed by Chen et al. 2024; significant growth defect on glucose

## Key References
- PMID:27287323 - An & Moe 2016 - Regulation of PQQ-dependent GDH in P. putida KT2440
- PMID:17483213 - del Castillo et al. 2007 - Convergent peripheral pathways for glucose catabolism
- PMID:20581202 - Compartmentalized glucose metabolism controlled by PtxS
- PMID:12534463 - Nelson et al. 2002 - P. putida KT2440 genome sequence
- PMID:23392768 - Ponraj et al. 2013 - Periplasmic glucose oxidation and pyoverdine synthesis
- PMID:28921555 - Yu et al. 2018 - Bioelectrochemical system with gcd overexpression

## Re-review, 2026-12-25

Second pass as part of the PTHR32303 family re-review. Two substantive corrections and
two additions.

### 1. The quinone-binding row was wrongly "refined" to PQQ binding

The previous review marked `GO:0048038` quinone binding MODIFY → `GO:0070968`
pyrroloquinoline quinone binding. That is wrong twice over:

- **Structurally.** Checked in **two independently obtained copies of the ontology,
  which agree**: the GO sqlite snapshot `/root/.data/oaklib/go.db` (fetched 2026-12-25)
  and `go-basic.obo` `data-version: releases/2026-07-26`, fetched directly from
  `purl.obolibrary.org` by this session and parsed with a control. `GO:0070968` has
  exactly two named parents, `GO:0031406` carboxylic acid binding and `GO:1901363`
  heterocyclic compound binding, and is **not** under `GO:0048038`, whose `RO:0004009`
  participant is CHEBI:132124 (1,4-benzoquinones). **The control passes**: the same
  parse returns `GO:0048038` for `GO:0048039` ubiquinone binding, so the negative is
  not a malformed query. The placement is deliberate rather than an ontology gap — PQQ
  carries three carboxylates, which is why UniProt cites it as CHEBI:58442
  "pyrroloquinoline quinone(3-)", so GO classifies it by those and by its heterocyclic
  core rather than by its quinone moiety. The change would have been a lateral
  substitution presented as a refinement.
- **Biologically.** Gcd binds two chemically distinct quinones at two different sites.
  PQQ is the prosthetic group; **ubiquinone is the electron acceptor it reduces**, and
  ubiquinone is a 1,4-benzoquinone. The acceptor is explicit in the GO definition of the
  core term: `GO:0008876` = "D-glucose + ubiquinone = D-glucono-1,5-lactone + ubiquinol"
  (EC 1.1.5.2). Losing the quinone-binding row would have deleted the only annotation
  that records the acceptor.

So `GO:0048038` is now ACCEPT, and `GO:0070968` is added as a separate NEW row (IC). The
same two-quinone point is now recorded as a family-wide term assessment in the PTHR32303
review and in the quiA review.

### 2. Periplasm row: GO:0030288, not GO:0042597, and IC not ISS

The NEW periplasm row carried `evidence_type: ISS` with no WITH/FROM, and used the
general `GO:0042597`. *P. putida* is a diderm bacterium, so the specific term is
`GO:0030288` outer membrane-bounded periplasmic space — the granularity used by every
other periplasmic member of this family in the corpus (pedE, pedH, mxaF, xoxF1, quiA).
Re-recorded as `GO:0030288` / `is_active_in` / **IC**, which is what it actually is: a
curator inference from the topology (five TM helices at 12–142, catalytic PQQ propeller
at 171–778 on the far side) plus the strain literature calling the activity periplasmic.
`core_functions.locations` updated to match. The `located_in plasma membrane` +
`is_active_in GO:0030288` pair is not a contradiction: GO treats the two as spatially
disjoint, which is exactly the distinction the two qualifiers draw.

### 3. GO:0016614 is ACCEPT, not over-annotated

Its row comes from InterPro IPR017511, which establishes CH-OH donor oxidation without
naming the sugar. Per the 2026-11-14 maintainer ruling, a row whose own evidence stops at
the general term is neither MODIFY nor TOO_GENERAL — keep it, ACCEPT if core. Marking it
over-annotated also suggested the CH-OH claim was doubtful, which it is not.
`GO:0005887` *is* obsolete, so the membrane → `GO:0005886` MODIFY reason was correct and
is retained, now grounded explicitly in IPR017511 + TIGR03074 + the Phobius segments.

### 4. GO:0019595 survives the comparator check

QuickGO returns **357** annotations to `GO:0019595` non-phosphorylated glucose catabolic
process, and the dominant gene symbol among them is **gdh** — quinoprotein glucose
dehydrogenases of other organisms. The query was confirmed able to return positives
before the result was trusted. So this is a curation gap for KT2440, not a convention
that excludes enzymes of this kind, and the NEW row stands. Gcd performs the oxidation
step itself, so the participation test passes rather than being a substrate/necessity
argument.

### 5. Substrate evidence is strain-level, not label-level

Worth stating plainly: the EC 1.1.5.2 on Q88MX4 is `ECO:0000313|EMBL:AAN67066.1`, a
submitter assertion on an unreviewed entry, and the `CC COFACTOR: PQQ` line is ARBA-only.
Neither can be cited as support. What carries the glucose claim is An & Moe's measurement
of GDH activity in KT2440 tracking *gcd* expression [source: PMID:27287323 "GDH specific activity data correlate well with gcd gene expression data"], plus the flux work. This matters
because the sibling paralogue QuiA (PP_3569) has the same architecture, the same family
and subfamily, and no biochemistry at all — the two reviews deliberately diverge on how
firmly their substrates are asserted.

### No IBA rows

All four GOA rows are IEA (combined-IEA with EC:1.1.5.2|PANTHER:PTN002427004, and three
InterPro2GO). `just phylo` has nothing to extract here.

### 6. Why the quinone row stops at `GO:0048038` and is not refined to `GO:0048039`

Raised in review of PR #9820: `GO:0048039` ubiquinone binding is a live, direct child of
`GO:0048038` (confirmed in the GO snapshot), so the silence needed answering either way.
One comparator the review offered does not hold up: `genes/PSEPK/nuoM` does carry a
`GO:0048039` row, but its review marks it **MARK_AS_OVER_ANNOTATED**
(`nuoM-notes.md:33`), so it is not corpus endorsement of the term. The real precedent is
the external one `genes/GLUOX/gdh` cites - *E. coli* Gcd P15877 carrying `GO:0048039` by
IDA in QuickGO - which is a direct measurement, exactly the kind of evidence this row
lacks. The
refinement is declined, for two reasons now stated in the row's own `reason`:

- **This row's evidence cannot pick the site.** The IEA comes from InterPro2GO via
  `IPR017511` "PQQ-dependent membrane bound dehydrogenase" — verified in
  `rules/arba/_interpro2go.txt:18224`, the same signature that produced this entry's
  `GO:0016614` (18223) and `GO:0016020` (18225) rows. A signature named for its PQQ
  dependence names no electron acceptor, and Gcd has two quinone sites, so the mapping
  cannot be read as asserting the ubiquinone one. Under the 2026-11-14 ruling MODIFY
  needs this row's own evidence for the deeper term, and this row has none.
- **It would be redundant, not additive.** The parent is retained here for the PQQ
  prosthetic group. Asserting a descendant of a term the gene already carries adds no
  coverage — the same redundancy bar CLAUDE.md sets for `NEW`. That is why `GO:0070968`
  was added as a separate row and `GO:0048039` was not: `GO:0070968` is *not* under
  `GO:0048038`, so it is a genuinely new claim, whereas `GO:0048039` is not.

**No primary record carries the ubiquinone acceptor for this entry**, which is why
provider research is cited for it. Checked: `gcd-uniprot.txt` has no ubiquinone statement
at all — its only `CC` lines are a COFACTOR naming PQQ and a SIMILARITY line, both
`{ECO:0000256|ARBA:...}` and so unvetted by policy, and its sole ubiquinone mention is a
`DR GO` cross-reference, which policy excludes outright. None of the four cached
publications (PMID:27287323, PMID:20581202, PMID:23392768, PMID:17483213) states the
acceptor either; all are abstract-only on this point. The falcon report is therefore the
best available source, not a shortcut past a better one.

Ubiquinone binding is nevertheless true of this protein, and the acceptor is now cited on
the row [source: file:PSEPK/gcd/gcd-deep-research-falcon.md "The physiological acceptor is **ubiquinone** (Q/UQ), a lipid-soluble redox carrier in the inner membrane"]. If GO or a
curator wants the acceptor site machine-readable, the place for it is an IDA/IC row on a
direct measurement of quinone reduction, not a refinement of this signature-derived row.

### Follow-up, out of this PR's slice: `genes/GLUOX/gdh`

`genes/GLUOX/gdh/gdh-ai-review.yaml` (around lines 285-293) describes `GO:0070968` as
"The specific descendant ... of GO:0048038" and closes "The ortholog review
genes/PSEPK/gcd makes the same refinement". Both halves are falsified by this review: the
subsumption does not hold (checked above), and gcd no longer makes that refinement. That
file is owned by another slice and is deliberately **not** edited here. Recorded for a
follow-up pass; no issue opened.

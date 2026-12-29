# BGLAP notes

## 2026-12-06

### Fetch and deep-research receipt

- Seeded the human BGLAP review with `just fetch-gene human BGLAP`, regenerated the
  PANTHER phylo extract after caching the PTHR14235 PAINT slice, and confirmed
  `just paint-losses human BGLAP` reports no IRD or IKR loss on the human lineage.
- Automated deep research did not produce a local report. Falcon failed because
  `templates/gene_research_go_focused.md` was missing from the sparse checkout,
  and the `perplexity-lite` fallback failed because the provider was unavailable
  in this runtime. I therefore limited the review to the fetched UniProt,
  QuickGO, PANTHER/PAINT, Reactome, GO-CAM, and cached publication records.
- Human BGLAP is the only reviewed Homo sapiens member in PTHR14235; the PANTHER
  family has one official subfamily, `PTHR14235:SF0` OSTEOCALCIN.

### Curation decisions

- The directly supported core is the carboxylated, secreted bone-matrix form of
  osteocalcin. Poser et al. isolated the human gamma-carboxyglutamate-containing
  protein from demineralized bone [PMID:6967872, "The gamma-carboxyglutamate-containing
  protein from human bone has been isolated from proteins released upon
  demineralization of bone"], and UniProt curates the mature protein as secreted
  and apatite/calcium-binding.
- The mouse endocrine functions of undercarboxylated osteocalcin are plausible
  by similarity but were kept non-core. Oury et al. show mouse osteocalcin
  crosses the blood-brain barrier and influences monoamine and GABA synthesis
  [PMID:24074871, "the osteoblast-derived hormone osteocalcin crosses the
  blood-brain barrier"], but that text supports synthesis/behavioral endpoints,
  not the GOA `GO:0001956` neurotransmitter secretion rows.
- The older Ensembl Compara response-to-stimulus rows were marked
  `MARK_AS_OVER_ANNOTATED`. They mostly read Bglap expression in rat osteoblast
  contexts as if the mature secreted osteocalcin protein executes a response to
  zinc, estrogen, glucocorticoid, M-CSF, and similar stimuli.
- The Reactome ER-lumen and Golgi-lumen rows were marked
  `MARK_AS_OVER_ANNOTATED` rather than kept as BGLAP locations: Reactome models
  pro-osteocalcin gamma-carboxylation by GGCX in the ER, transport to the Golgi,
  and Furin cleavage in the Golgi, all transient processing of a secreted
  precursor rather than a stable subcellular residence.
- Two production GO-CAMs mention BGLAP. `645d887900000758` is the human
  osteocalcin/GPR158 brain-development model and uses the same mouse-by-similarity
  endocrine evidence kept here as non-core. `693b3c0900005183` is a broader
  SMAD6/SMURF1/RUNX2 osteoblast-differentiation model whose BGLAP activity rests
  on the GO:0001649 IBA row that this review marks over-annotated; no new
  module or full GO-CAM review was added because both models are pathway-wide
  models outside the one-member PTHR14235 family.

### QuickGO donor receipts

- GO:0009410 response to xenobiotic stimulus: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19609736, RGD, 2010-01-28; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0009612 response to mechanical stimulus: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19472893, RGD, 2010-01-28; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0009629 response to gravity: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19774112, RGD, 2010-01-27; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0010043 response to zinc ion: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19506366, RGD, 2010-01-28; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0014823 response to activity: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:20029737, RGD, 2010-01-27; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0031667 response to nutrient levels: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19668107, RGD, 2010-01-28; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0032868 response to insulin: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:20818503, RGD, 2022-04-07; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0033574 response to testosterone: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19501680, RGD, 2010-01-28; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0033594 response to hydroxyisoflavone: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19695348, RGD, 2010-01-27; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0034224 cellular response to zinc ion starvation: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:21893222, RGD, 2022-04-07; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0036005 response to macrophage colony-stimulating factor: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:7669437, RGD, 2022-04-04; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0043627 response to estrogen: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19577454, RGD, 2010-01-28; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0045471 response to ethanol: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19330277, RGD, 2010-01-28; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0048863 stem cell differentiation: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19840645, RGD, 2010-01-27; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0051384 response to glucocorticoid: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19966384, RGD, 2010-01-27; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0071305 cellular response to vitamin D: QuickGO shows two rat Bglap source rows as UniProtKB:P04640, IEP, PMID:3257212, RGD, 2012-05-25, and UniProtKB:P04640, IEP, PMID:6607920, RGD, 2010-01-28; Ensembl Compara transfers those rat rows to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0071363 cellular response to growth factor stimulus: QuickGO shows the rat Bglap source row as UniProtKB:P04640, IEP, PMID:19903460, RGD, 2010-01-27; Ensembl Compara transfers that rat row to human BGLAP through UniProtKB:P04640 and ENSRNOP00000026530.
- GO:0001649 osteoblast differentiation: QuickGO shows rat Bglap source rows as UniProtKB:P04640 GO:0001649 TAS PMID:15456860 from RGD, UniProtKB:P04640 GO:0001649 IEP PMID:20022632 from RGD, and a PAINT IBA seeded by RGD:2206 and human UniProtKB:P02818.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

BGLAP carried 37 substantive negatives — 36 `MARK_AS_OVER_ANNOTATED` and 1 `REMOVE` — which is the most
one-sided profile in the human corpus. The audit changed 25 of them, and the reason it could is that the
decisive evidence was not cited anywhere in the file.

### The evidence the review was missing

Two laboratories independently made new CRISPR *Bglap/Bglap2* double knockouts and published them
back-to-back in *PLoS Genetics* in May 2020, with two commentary pieces in June:

- **Moriishi et al.** [PMID:32463816], *"Osteocalcin is necessary for the alignment of apatite crystallites,
  but not glucose metabolism, testosterone synthesis, or muscle mass"* — *"revealed that Ocn is not involved
  in the regulation of bone quantity, glucose metabolism, testosterone synthesis, or muscle mass"*, concluding
  *"Ocn is required for bone quality and strength by adjusting the alignment of BAp crystallites parallel to
  collagen fibrils; but it does not function as a hormone"*.
- **Diegel et al.** [PMID:32463812], whose mice *"do not express full-length Bglap or Bglap2 mRNA and have no
  immunodetectable OCN in their serum"*, found *"serum glucose levels and male fertility ... did not have
  significant differences from wild-type littermates"*, and say plainly *"We cannot explain the absence of
  endocrine effects in mice with this new knockout allele."*
- The commentary [PMID:32589663] gives the scale of the negative tests — GTT in 58 wild-type and 62 null mice,
  ITT in 27 and 24, on normal and high-fat diets from 11 weeks to 18 months — and lands on the formulation
  this review now uses: *"Uncarboxylated osteocalcin is a biologically active protein, which exerts a
  hormone-like effect when administered."* Pharmacology, not physiology.

None of these four papers was in the reference list. **This both vindicates and relocates the negatives**: the
endocrine marks were right, but for reasons the file did not give, and four rows sitting at `UNDECIDED` were
in fact settled.

### What actually changed: the stimulus-response block

Nineteen rows were marked with one shared reason — *"transfers an induction-style stimulus-response
annotation"*. That rejects the evidence type the term is designed to take. GO's `IEP` code (`ECO:0000270`,
expression pattern evidence used in manual assertion) exists for exactly this, and osteocalcin is *the*
canonical osteoblast marker gene. All nineteen → `KEEP_AS_NON_CORE`.

I checked every donor rather than assume them. Each row traces to **its own rat `IEP` annotation on a
distinct primary paper**, and all nineteen papers are real rat experiments matching their term:

| term | rat donor |
|---|---|
| response to xenobiotic stimulus | zoledronic acid ± exercise [PMID:19609736] |
| response to mechanical stimulus | rat bone marrow osteoblastic differentiation [PMID:19472893] |
| response to gravity | simulated microgravity [PMID:19774112] |
| response to zinc ion / to zinc starvation | zinc deficiency [PMID:19506366, PMID:21893222] |
| response to activity | daily vs triweekly exercise [PMID:20029737] |
| response to nutrient levels | dietary protein supplementation [PMID:19668107] |
| response to vitamin K | vitamin K and bone material properties [PMID:21944271] |
| response to insulin | streptozotocin diabetes, serum osteocalcin lower [PMID:20818503] |
| response to testosterone | orchiectomy in aged rats [PMID:19501680] |
| response to hydroxyisoflavone | formononetin in fracture healing [PMID:19695348] |
| response to M-CSF | CSF-1 given to toothless osteopetrotic rats [PMID:7669437] |
| response to estrogen | a SERM in a rat osteoporosis model [PMID:19577454] |
| response to ethanol | binge alcohol and bone gene expression [PMID:19330277] |
| response to glucocorticoid | dexamethasone in dental follicle cells [PMID:19966384] |
| cellular response to growth factor | FGF-2-induced osteogenic differentiation [PMID:19903460] |

**One looked wrong and was not.** `response to gravity` cited a paper titled *"Synergistic role of hydroxyapatite
nanoparticles and pulsed electromagnetic field therapy..."*, which reads like a mismatch; the truncated title was
the problem — the full one ends *"...to prevent bone loss in rats following exposure to simulated microgravity."*
Worth recording as a near-miss: a wrong-term accusation from a truncated title would have been wrong.

**The line this draws.** Expression evidence supports a *response-to* term; it does not show the gene product
does any of the work of a *differentiation process*. So the osteoblast-differentiation rows (#2–4) and
`stem cell differentiation` (#55) keep their marks — osteocalcin's appearance is the **readout** of osteogenic
differentiation, and the knockouts confirm bone formation is normal without it.

### Two rows raised on their own direct evidence

- **`dendrite` and `perikaryon` (#34, #47) → `KEEP_AS_NON_CORE`.** The existing reason argued from the mouse
  blood-brain-barrier work and missed the row's actual source: the Ensembl projection carries `WITH/FROM
  UniProtKB:P04640`, whose annotation is a rat `IDA` from [PMID:22552891] — *"OC- and OPN-immunoreactivity (-ir)
  were detected in neuronal cell bodies, including perikarya and proximal dendrites and the neuropil"*. Those are
  the two terms in the paper's own words. Oury et al. agree independently: labelled osteocalcin *"binds to
  neurons of the brainstem, midbrain, and hippocampus"*. Caveats kept on the record: antibody staining for a
  protein whose bone pool is orders of magnitude larger, and the brain claims were **not** among those the 2020
  knockouts retested.
- **`vesicle` (#37) → `MODIFY` → `GO:1903561` extracellular vesicle.** The rat `IDA` [PMID:18758911] is
  osteocalcin detected by Western blot in matrix vesicles — *"MVs were isolated from collagenase-digested
  rachitic rat tibial and femoral growth plates"*. Matrix vesicles are vesicles of the mineralising
  extracellular matrix, so the GO definition *"Any vesicle that is part of the extracellular region"* fits
  exactly, and GO has no matrix-vesicle term, so this is as deep as the ontology goes. Non-core because the
  vesicles were freed by digesting the matrix in which osteocalcin is the most abundant non-collagenous protein.

### The ER and Golgi rows: maturation, not transit

Four Reactome rows were marked uniformly as secretory transit. Reading the three reactions splits them:

- `R-HSA-6807214` — *"GGCX (gamma glutamyl carboxylase) in the endoplasmic reticulum gamma-carboxylates three
  glutamate residues on BGLAP(24-100) (pro-osteocalcin)"*. **The three Gla residues on which the accepted core
  function depends are created in the ER lumen**, and Reactome cites seven primary papers on osteocalcin itself.
- `R-HSA-6807224` — *"Furin, associated with the Golgi membrane, cleaves pro-BGLAP to form mature,
  gamma-carboxylated BGLAP (osteocalcin)"*. The other maturation step.
- `R-HSA-6807229` — *"Gamma-carboxylated pro-BGLAP is transported from the endoplasmic reticulum to the Golgi
  apparatus"*. This one **is** transit, and its only citation is a general review of coated vesicles, with no
  osteocalcin-specific evidence at all.

`projects/ORGANELLES.md` draws the line by what the source shows: a biosynthetic pool *"stays KEEP_AS_NON_CORE
when there is direct evidence on the gene itself"* and is marked down when the source *"shows only transit"*.
Both compartment claims are carried by a curated covalent modification of this gene product, so all four rows →
`KEEP_AS_NON_CORE`. The two that cite only the transport reaction add nothing of their own, but a review judges
the claim and not the citation, and same-term rows must agree.

### The two removals

- **`GO:1900076 regulation of cellular response to insulin stimulus` (#63) → `REMOVE`.** This was already a
  mark; it is the clearest removal in the file. The row is `GO_REF:0000002` with `WITH/FROM InterPro:IPR039176`,
  and the current interpro2go release does carry `InterPro:IPR039176 Osteocalcin > GO:regulation of cellular
  response to insulin stimulus ; GO:1900076` — **the endocrine hypothesis written into a family-level rule** and
  propagated to every osteocalcin whose signature matches, with no gene-specific evidence anywhere in the chain.
  The entry's other three mappings (calcium ion binding, extracellular region, bone development) are sound.
  Because the term is wrong for *every* member rather than some, the fix belongs in the mapping, not a curated
  rule — recorded as an `INTERPRO` source defect with `requested_change: DELETE_VALUE`.
- **`GO:1903011 negative regulation of bone development` (#64) → `REMOVE`**, from `UNDECIDED`. This records the
  1996 phenotype in which losing osteocalcin *increased* bone mass. It has failed to reproduce three times: the
  original mice showed *"Cortical thickness reached to 150% of wild-type mice"*, while bone volume and formation
  were normal in both new strains and in a third study of bone morphology. It also contradicts what this review
  retains — a **quality** defect with normal **quantity** is the opposite of negative regulation of development.

### Rows resolved from UNDECIDED, and one lowered for coherence

`glucose homeostasis` (#46), `type B pancreatic cell proliferation` (#49) and `regulation of testosterone
biosynthetic process` (#65) sat at `UNDECIDED`, which the enum reserves for annotations the reviewer cannot
adjudicate. They are adjudicable now → `MARK_AS_OVER_ANNOTATED`, not `REMOVE`: administered osteocalcin does
have receptor-mediated effects, so the claim is pharmacology promoted to physiology.

`GO:0005179 hormone activity` (#7) was `KEEP_AS_NON_CORE` while every process row depending on it was marked
down. That is not coherent, and the knockouts test this exact claim: Moriishi's conclusion is *"it does not
function as a hormone"*. Lowered to `MARK_AS_OVER_ANNOTATED` — not `REMOVE`, because GPRC6A and GPR158 do mediate
effects of administered osteocalcin and this review cites one such study [PMID:28851741].

### Two marks sharpened, same verdict

- **`positive regulation of neurotransmitter secretion` (#5, #6).** The sole source is Oury et al., and the word
  *"secretion"* **does not occur once in its 105,000 characters of full text**. What it measured was synthesis
  and content: *"enhances the synthesis of monoamine neurotransmitters, inhibits GABA synthesis"*, by HPLC. So
  the term misdescribes the finding twice — biosynthesis not secretion, and the direction splits (positive for
  monoamines, **negative** for GABA), which one positive-regulation term cannot carry. **No replacement proposed
  on purpose**: the right term would assert an unreplicated claim, since this is the same allele whose other
  phenotypes failed replication. Recorded as a `PROBABLE` / `CHECK` source defect against UniProt.
- **`regulation of bone resorption` (#50) and `regulation of osteoclast differentiation` (#52).**
  [PMID:10486212] is a genetic- and physical-mapping paper, and its only relevant sentence is one the authors
  hedge and attribute elsewhere: *"A role for osteocalcin in bone resorption has been suggested because of its
  ability to influence recruitment and differentiation of osteoclasts at the bone surface."* A NAS may rest on an
  author statement, but *"has been suggested"* is a report of someone else's hypothesis. Both rows date from
  January 2003. Recorded as a `SPECULATION_AS_ASSERTION` query.

### Outcome

25 `KEEP_AS_NON_CORE`, 14 `MARK_AS_OVER_ANNOTATED`, 2 `REMOVE`, 1 `MODIFY` across the 42 rows touched (37
negatives plus 5 for coherence). 24 new references, 4 source defects, 165 quotes verifying, `just validate`
unchanged at ✓ Valid with 2 warnings.

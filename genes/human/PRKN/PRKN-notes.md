# PRKN notes

Deep research was not run: falcon times out in this environment and perplexity-lite is not installed. These notes are based on the 96 cached publications and the UniProt record.

## Core biology
- A RING-type (RBR) E3 that binds UbcH7/UbcH8 [PMID:10973942 "Here, we show that Parkin is a RING-type E3 ubiquitin-protein ligase which binds to E2 ubiquitin-conjugating enzymes, including UbcH7 and UbcH8, through its RING-IBR-RING motif."]
- C431 is the catalytic cysteine and is needed for mitophagy [PMID:23770887].
- Activated by PINK1 through phospho-Ser65 ubiquitin [PMID:24660806, PMID:24751536] and phosphorylation of Ser65 in its Ubl [PMID:23754282].
- Recruited to depolarized mitochondria, where it drives mitophagy [PMID:19029340 "Here, we show that Parkin is selectively recruited to dysfunctional mitochondria with low membrane potential in mammalian cells."]
- Builds K6, K11 and K63 chains on mitochondria, which USP30 opposes [PMID:25621951].
- Many non-mitochondrial substrates: Pael-R [PMID:11439185], PARIS [PMID:21376232], Fbw7beta [PMID:23858059], RIPK3 [PMID:31358971], NEMO via LUBAC [PMID:23453807]. These were kept as non-core.

## Curation decisions
- Neuronal and synaptic IEA locations and neuroprotection processes were kept as non-core. Stress-response IEAs transferred from rodent studies were marked as over-annotated.
- Protein deubiquitination (Reactome TAS) was removed, because Parkin is a substrate of DUBs and does not carry out deubiquitination.
- The midnolin paper (PMID:24187134) reports only an overexpression effect on insulin secretion and glucokinase, so these annotations were marked as over-annotated.
- Host-mediated suppression of viral genome replication (PMID:25244949, abstract only) was left UNDECIDED. The abstract implies Parkin supports HCV propagation.
- All 77 protein binding rows were removed.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

36 `MARK_AS_OVER_ANNOTATED` plus 2 substantive `REMOVE`s (the other 77 removals are bare `GO:0005515`, routine
policy). PRKN's reasons were the best-argued of this sweep so far — several apply the participation test
correctly and needed no repair — but one formula ran through ten rows and rested on an unchecked guess.

**The formula:** *"Ortholog-transferred (Ensembl Compara) annotation, most likely from a rodent phenotype or
expression study. Parkin loss causes broad neuronal and mitochondrial dysfunction, so many readouts change
secondarily."* The **"most likely"** is the tell. I looked up all 15 rows that have an experimental rodent
donor. The guess about the *kind* of study was right — they are rodent IEP, IDA and IMP rows — and the
inference drawn from it is the error: an `IEP` is precisely the evidence a *response-to* term is designed to
take, so marking a row down for resting on one rejects the evidence code the term asks for.

Each donor turned out to be a study of **parkin itself**, often with the annotation in its title:

| Row | Donor | Title |
|---|---|---|
| response to xenobiotic | rat IEP [PMID:12618056] | *Effect of the neurotoxic dose of methamphetamine on gene expression of parkin...* |
| response to corticosterone | rat IEP [PMID:14663185] | *Regulation of hippocampal parkin protein by corticosteroids* |
| cellular response to manganese | rat IEP [PMID:19781568] | *Expression changes of dopaminergic system-related genes in PC12 cells induced by manganese...* |
| cellular response to L-glutamate | rat IDA [PMID:25478815] | *Glutamate excitotoxicity in neurons triggers mitochondrial and ER accumulation of Parkin* |
| insulin secretion, mito. fission, ATP synthesis | rat IMP [PMID:24096089] | *The PARK2 gene is involved in the maintenance of pancreatic β-cell functions...* |
| dopamine metabolic process | mouse IMP [PMID:12915482] | *Parkin gene inactivation alters behaviour and dopamine neurotransmission in the mouse* |

The manganese objection also named the wrong paper: *"The cited study concerns LRRK2"* is true of
[PMID:23628791], but the **rodent donor** is the manganese-nanoparticle expression study.

### A chemical mix-up: glutamate read as glutamine

**`GO:1904845 cellular response to L-glutamine` → `MODIFY` → `GO:1905232 cellular response to L-glutamate`.**
The rat donor is [PMID:28761318], *"Parkin overexpression protects retinal ganglion cells against **glutamate**
excitotoxicity"*, whose full text is cached: **"glutamine" appears zero times and "glutamate" over 150**. GO
carries both terms, and this gene **already holds** `GO:1905232` from a different rat IDA — so once repointed
this is a duplicate upstream, the cleanest kind of fix. `CONFIRMED`, since the discrepancy is one unambiguous
chemical name read off a cached full text.

### A new removal: an intramolecular interaction read as a homodimer

**`GO:0042802 identical protein binding` → `REMOVE`.** The term requires **two molecules** of the same protein.
[PMID:21694720] is *"Autoregulation of Parkin activity through its ubiquitin-like domain"*, and its cached full
text says **"intramolecular" thirteen times**, concluding that *"WT Parkin exists in a closed conformation
mediated through an intramolecular interaction between the Ubl domain and the C-terminal 388 residues of
Parkin"*. The paper's single use of *"dimer"* is **"the UbcH13/Uev1a E2 heterodimer"** — not Parkin. One
objection deserves answering rather than ignoring: the authors ran HSQC NMR on separate UblD and ΔUblD
constructs, so an in-*trans* reconstitution may underlie the row. It would not rescue the term — two different
fragments reconstituting one molecule's closed conformation are not identical proteins. `PROBABLE` for that
reason.

### Two TAS rows that the review does support, with a mechanism

`regulation of lipid transport` and `regulation of glucose metabolic process` were both dismissed as
*"Speculative and indirect"*. [PMID:23626584] is a review with full text cached, and it is specific: Parkin
effects *"the regulation of lipid uptake through ubiquitin-mediated stabilization of the **CD36 lipid
transporter**"*, with *"Parkin null mice ... acutely resistant to weight gain when fed on a high fat diet due
to reduced lipid uptake"*; and *"Parkin was also shown to be a p53-target gene that mediates the well-known
role of p53 in regulating glucose metabolism"*. An E3 stabilising a transporter is the most ordinary way for a
ligase to regulate transport. `cellular response to dopamine` is better supported still, and chemically:
*"dopamine-derived quinones were recently shown to covalently modify Cys106"* — Parkin is directly adducted
and inactivated by a dopamine oxidation product.

### The marks and removals that stand (11 + 2), several needing no repair at all

- **The participation test, correctly applied twice already.** `protein deubiquitination` (`REMOVE`): Parkin
  *adds* ubiquitin; appearing in a DUB pathway is being a substrate, not performing the process — the asserted
  activity is the opposite of the gene's own. `amyloid fibril formation` (`MARK`): it ubiquitinates
  aggregation-prone substrates; acting on a process's participants is not performing it.
- **Degeneration is not development.** `central nervous system development` traces to [PMID:9560156], the
  original cloning paper. AR-JP patients develop normally and then lose nigrostriatal neurons.
- **A screen that says so in its title.** `enzyme binding` and `phospholipase binding` come from
  [PMID:19725078], *"Proteomic analysis of increased Parkin expression and its **interactants**..."* — generic
  binding terms from unvalidated interactants, naming no partner and supporting no function.
- **Unfollowed pull-down hits.** `actin binding`, `tubulin binding` ×2 and `histone deacetylase binding` come
  from [PMID:21753002], which is *not* a screen but a focused AMBRA1 study — AMBRA1 is what it validated, and
  actin and tubulin are the archetypal affinity-purification background. The HDAC row gets a caveat the others
  do not: **HDAC6 is a genuine Parkin-pathway partner**, so the claim may be true; it is marked because *this
  row's* evidence does not establish it. Full-text request attached for the interactor list.
- **A comparator experiment in someone else's paper.** `negative regulation of glucokinase activity` and
  `negative regulation of insulin secretion` come from [PMID:24187134], a study of **midnolin**, in which
  Parkin's Ubl domain is the comparator. Both carry `acts_upstream_of_or_within`. The second also points the
  **opposite way** to the positive-regulation row this review now keeps on a dedicated β-cell study — where two
  rows disagree about direction, doubt the one resting on a comparator.
- **ARBA with nothing behind it.** `regulation of anatomical structure morphogenesis`: `GO_REF:0000117` only,
  no rodent row of any kind, and a term general enough to fit much of the proteome.
- **An obsolete term whose content is covered** (`REMOVE`, unchanged).

### Also fixed: eight ACCEPTed cytoplasm rows

`just validate` was flagging all eight `GO:0005737` rows as `ACCEPT`ed on a eukaryotic protein, which
`projects/CYTOPLASM.md` forbids outright. The policy's `TOO_GENERAL` test is **met** rather than assumed here:
the review asserts `GO:0005829` cytosol with an entailing qualifier on both sides — `located_in` cytosol on ten
rows for the seven `located_in` cytoplasm rows, and `is_active_in` cytosol on the IBA row for the `is_active_in`
one — plus mitochondrion and the rest of Parkin's resolved locations. Not `MODIFY`: a diffuse cytoplasmic stain
is not a cytosol determination. **Parkin is the textbook case for why the policy exists** — cytosolic at rest,
translocating to depolarised mitochondria, and a cytoplasm row cannot tell those states apart. This took
validation from **10 warnings to 2**.

### Outcome

23 `KEEP_AS_NON_CORE`, 11 `MARK_AS_OVER_ANNOTATED`, 3 `REMOVE` (2 unchanged, 1 new), 1 `MODIFY`, plus 8
cytoplasm rows to `TOO_GENERAL`; 10 new references, 2 source defects, 1 full-text request, 514 quotes
verifying, `just validate` improved from ✓ 10 warnings to ✓ 2.

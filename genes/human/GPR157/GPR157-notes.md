# GPR157 (human, UniProtKB:Q5UAW9) — research notes

## What the entry is

GPR157 is a 335-residue, seven-transmembrane orphan receptor encoded on human chromosome 1p36.
UniProt records `SEQUENCE   335 AA;  36623 MW;` and seven predicted helices
(`TRANSMEM        259..279` is the last), with the N-terminus extracellular and a disordered
cytoplasmic tail from residue 300. UniProt places it in the secretin-like class:
`Belongs to the G protein-coupled receptor 2 family.` InterPro assigns it the secretin-like
7TM signatures plus `InterPro; IPR022343; GCR1-cAMP_receptor.`, the signature that names
the fungal/amoebal cyclic-AMP-receptor relatives — a point that matters for the IBA rows
below. `PE   1: Evidence at protein level` and the `Proteomics identification` keyword rest on
mass-spectrometry detection, which establishes that the human protein exists but says nothing
about where it is or what it does.

## The literature is one paper, and it is a mouse paper

[PMID:27142930 "The G protein-coupled receptor GPR157 regulates neuronal differentiation of
radial glial progenitors through the Gq-IP3 pathway"] (Takeo, Kurabayashi, Nguyen & Sanada,
Sci Rep 2016) is the only functional characterisation of this receptor in any species. The
cached entry carries `full_text_available: true` (PMC4855140), so the Results and Methods were
read directly rather than the abstract alone.

What it shows, in mouse:

- Ciliary localisation. Affinity-purified anti-GPR157 stains the ventricular surface of E13
  mouse neocortex and overlaps acetylated tubulin in the primary cilia of radial glial
  progenitors; the signal is lost on shRNA electroporation. "Together, these results indicate
  that GPR157 localizes to the primary cilia of RGPs in the developing neocortex."
- Loss of function impairs neuronal differentiation. In utero electroporation of either of two
  Gpr157 shRNAs at E13 leaves "a larger population of GFP-positive cells remained PAX6-positive
  RGPs when compared with the population found in control shRNA-expressing neocortices" and
  "We found a significant reduction in the fraction of TBR2-positive intermediate progenitors in
  GPR157 shRNA-introduced neocortices when compared to control shRNA-expressing neocortices".
  A silent-mutant rescue construct reverses both. BrdU pulse labelling shows proliferation is
  unchanged, so the phenotype is differentiation, not cell cycle.
- Gq coupling and an IP3/Ca2+ arm. Overexpression raises cytosolic Ca2+ in U-2 OS cells; a
  Gαq C-terminal peptide partially blocks it ("When Gαq-CT was co-expressed with GPR157,
  GPR157-induced augmentation in [Ca2+]i was partially prevented") and an IP3 sponge blocks it
  almost completely. "Altogether, these results suggest that GPR157 couples with Gq and
  activates PLC-IP3 pathway, thereby causing increase in [Ca2+]i."
- Gain of function promotes neurons. "GPR157 overexpression gave rise to more than 30% of
  TUJ1-positive neurons", partially reversed by Gαq-CT and IP3 sponge, giving "These results
  indicate that GPR157-Gq-IP3 signaling contributes to neuronal differentiation of RGPs."
- An unidentified CSF ligand. An alkaline-phosphatase/TGFα shedding assay shows embryonic CSF
  activates the receptor, more at E13 than E10: "These results suggest that putative ligand(s)
  of GPR157 exist in the CSF and that ability of the CSF to activate GPR157 is higher at E13
  than at E10."

**The protein assayed is mouse, not human.** The Methods state plainly: "The full-length open
reading frame of mouse Gpr157 was cloned into the pCAGEN plasmid." The cell-based experiments
(calcium imaging, shedding assay) use human U-2 OS cells as a *host*, but the receptor they
express is the mouse protein. There is therefore no experimental observation of the human
GPR157 protein's activity or location anywhere in the literature, which is exactly why its GOA
file has no experimental row. Every claim on the human entry is orthology-based or
signature-based.

## Other literature

A Europe PMC title/abstract search for `GPR157`/`Gpr157` returns 12 records; a full-text search
returns 214, almost all transcriptomic gene lists. Nothing adds experimental data on the human
protein.

- [PMID:39982690 "Is GCR1 the GPR157 of plants?"] (Plant Physiol 2025, full text cached). A
  commentary from the Assmann lab arguing that *Arabidopsis* GCR1 — which is one of the PAINT
  seeds for the plasma-membrane row — is the plant counterpart of GPR157. It summarises the
  2016 work accurately ("Peptides corresponding to the C-terminal region of Gαq were used as
  competitive blockers to determine that GPR157 couples to the Gαq class of G proteins") and
  confirms the receptor's status: "hence GPR157 remains an orphan GPCR". It also records the
  family's long-noted resemblance to the slime-mould cAMP receptors: "GPR157 is reported to
  have sequence similarities to Class A, Class B, and slime mold cyclic AMP receptors". Its
  pairwise figure quantifies how distant the plant seed is: AtGCR1 versus human GPR157 is
  "considerably less than for human GPR157, with 24.0%/39.1% identity/similarity".
- [PMID:42790320 "GPCR signaling from a primary cilium perspective"] (Pharmacol Rev 2026, full
  text cached). Places GPR157 in the ciliary GPCR repertoire: "The cilium is also devoid of ER,
  yet its membrane contains several GPCRs that canonically couple to Gαq, including GPR157 and
  GPR54/KISS1R." The same passage raises a mechanistic problem this review takes seriously:
  "However, given the absence of PI(4,5)P2 and ER in the cilium, it is unlikely that ciliary
  KISS1R signals through the canonical Gαq-PLC pathway." The cilium is poor in PI(4,5)P2
  (INPP5E keeps it so) and contains no ER, so a PLC/IP3/store-release cascade is hard to run
  there. GPR157's PLC-IP3 evidence came from overexpression on the bulk plasma membrane of
  U-2 OS cells, not from a cilium.
- [PMID:42990850 "Plasma-membrane proteins in human skeletal muscle for targeted drug delivery"]
  (Mol Ther Nucleic Acids 2026, full text cached). Mining of the Human Protein Atlas, GTEx and
  CellxGene for skeletal-muscle-enriched surface proteins puts GPR157 among the 76
  high-confidence candidates: "Ligand-gated and G protein-coupled receptors featured prominently
  among the top candidates, including CHRNA1, CHRND, CHRNA10, P2RX6, and GPR157." This is
  transcript-level enrichment, not protein localisation, so it supports no annotation — but it
  is consistent with UniProt's HPA cross-reference (`Tissue enhanced (skeletal)`) and is a real
  discrepancy with the fetal-neocortex story. Adult human expression is not where the one
  functional study looked.
- Everything else found is expression-level: glioblastoma and endometrial-carcinoma GPCR
  signatures, immune-cell GPCR transcript atlases, livestock copy-number and selection scans, a
  high-myopia family exome report (no PMID in Europe PMC; not assessable), and a 2005 negative
  positional-candidate screen for Schnyder corneal dystrophy (PMID:16163269). No functional
  follow-up on GPR157 has been published in ten years.

## The GOA file, row by row

17 rows (`tail -n +2 GPR157-goa.tsv | wc -l` = 17; QuickGO reports the same 17 for
UniProtKB:Q5UAW9), over 12 distinct GO terms, with no experimental evidence code: 10 IEA,
4 ISS, 3 IBA. By reference: `grep -c` gives GO_REF:0000002 (InterPro2GO) 4, GO_REF:0000024
(UniProt ISS) 4, GO_REF:0000033 (PAINT IBA) 3, GO_REF:0000107 (Ensembl Compara) 3,
GO_REF:0000117 (ARBA) 1, GO_REF:0000120 (combined IEA) 2 — 4+4+3+3+1+2 = 17. There are no
byte-identical duplicate rows (`sort | uniq -d` is empty) and no NOT rows, so no
DUPLICATE_ASSERTION defect and no action_consistency negation case arises.

### The mouse donor

All four ISS rows and all three Ensembl Compara rows derive from mouse Gpr157, UniProtKB:Q8C206.
QuickGO returns 15 rows for that accession, of which five are experimental and all five cite
PMID:27142930, all assigned by UniProt:

| mouse term | code | date |
|---|---|---|
| GO:0004930 G protein-coupled receptor activity | IMP | 20170209 |
| GO:0007200 phospholipase C-activating GPCR signaling pathway | IMP | 20170209 |
| GO:0060019 radial glial cell differentiation | IMP | 20170209 |
| GO:0060170 ciliary membrane | IDA | 20170210 |
| GO:0048512 circadian behavior | IMP | 20170210 |

Because this is the complete set of 15, two negative statements can be made safely: the donor
carries **no** neuron-differentiation term (nor any descendant of one), and it carries no row for
adenylate-cyclase signalling other than the inherited IBA. The donor **does** carry each of the
four terms its ISS rows transfer, so ISO (ECO:0000266) would fit those rows as well as ISS
(ECO:0000250); per settled repo convention they stay ISS, and each reason says so.

Side observation, not filed as a defect: GO:0004930 on the donor is coded IMP although the
evidence behind it (CSF-dependent activation in the shedding assay, Gαq-CT blockade) is closer
to IDA/IGI than to a mutant-phenotype inference. That is UniProt's call on its own row and does
not change the claim.

### Defect 1 — circadian behavior has no basis in its own reference

`GO:0048512 circadian behavior`, involved_in, IEA, GO_REF:0000107, from UniProtKB:Q8C206. The
mouse row it projects is an IMP citing PMID:27142930. The cached full text of that paper —
abstract, Results, Discussion and Methods — contains **zero** occurrences of "circadian",
"clock", "rhythm", "diurnal" or "suprachiasmatic"
(`grep -c -i -E "circadian|clock|rhythm|diurnal|suprachiasmatic"` returns 0). No behaviour of any
kind was scored: the readouts are immunostaining, electroporation, cell counts, calcium imaging
and an alkaline-phosphatase shedding assay. Nor is there any other GPR157 publication reporting a
circadian phenotype; GPR157 appears in circadian contexts only as a transcriptomic hit
(for example rat choroid plexus in PMID:43048019) or as a member of a gene set built from this
very GO term. The row is REMOVEd here and filed as a WRONG_REFERENCE defect against UniProt's
mouse row, requesting deletion rather than repointing, since no candidate paper exists.

### Defect 2 — radial glial cell differentiation runs the wrong way

`GO:0060019 radial glial cell differentiation` appears twice on the human entry (IEA via Ensembl
Compara and ISS via GO_REF:0000024), and once on the mouse entry as an IMP from PMID:27142930.
QuickGO gives the definition as "The process in which neuroepithelial cells of the neural tube
give rise to radial glial cells, specialized bipotential progenitors cells of the brain.
Differentiation includes the processes involved in commitment of a cell to a specific fate." Its
ancestors are GO:0010001 glial cell differentiation and GO:0042063 gliogenesis. The term
therefore means *becoming* a radial glial cell.

GPR157 does the opposite. Knockdown **retains** cells as PAX6-positive radial glial progenitors
and reduces TBR2-positive intermediate progenitors and TUJ1-positive neurons; overexpression
increases neurons. UniProt's own FUNCTION text says "Orphan receptor that promotes neuronal
differentiation of radial glial progenitors (RGPs)" — the words "radial glial" and
"differentiation" both appear, which is almost certainly how the term was chosen, but the
process GPR157 promotes is neuronal differentiation *of* radial glia, not glial differentiation
*into* radial glia. This is the `LABEL_WITHOUT_DEFINITION` pattern.

Both human rows are MODIFYed to `GO:0045666 positive regulation of neuron differentiation`
(verified live in OLS; definition "Any process that activates or increases the frequency, rate
or extent of neuron differentiation"), which matches "promotes". This is a lateral/sign
correction, not a refinement, so the replacement is deliberately not a descendant of the
replaced term, and no `decomposed_into` applies. A curator might reasonably prefer a
region-specific term — GO:0021879 forebrain neuron differentiation or GO:0021895 cerebral cortex
neuron differentiation, both live — and that choice is raised in `suggested_questions`.
GO:0045666 is not an ancestor or descendant of GO:0060019 nor of any other term on the entry.

### Defect 3 — the adenylate-cyclase IBA is a eukaryote-root over-propagation

`GO:0007189 adenylate cyclase-activating G protein-coupled receptor signaling pathway`,
involved_in, IBA, GO_REF:0000033, WITH/FROM `PANTHER:PTN000560943|PomBase:SPCC1753.02c|dictyBase:DDB_G0273397|dictyBase:DDB_G0277829`,
dated 20210905.

PANTHER itself is unreachable here, so `just phylo` could not be run and no `GPR157-phylo.yaml`
exists; the `missing_tree_evidence` warning on this row is expected. What *is* available is the
committed PAINT extract `interpro/panther/PTHR23112/PTHR23112-paint.tsv`, the real seed export.
It holds exactly three IBD rows, all at node PTN000560943 and all at `taxon:2759` (Eukaryota):

```
PTHR23112	PTN000560943	GO:0005886	C	IBD	false	AGI_LocusCode:AT1G48270|CGD:CAL0000183307|MGI:MGI:2442046|SGD:S000002193|dictyBase:DDB_G0273397	taxon:2759	20220924
PTHR23112	PTN000560943	GO:0004930	F	IBD	false	MGI:MGI:2442046|PomBase:SPCC1753.02c|SGD:S000002193|dictyBase:DDB_G0273397|dictyBase:DDB_G0277829	taxon:2759	20250903
PTHR23112	PTN000560943	GO:0007189	P	IBD	false	PomBase:SPCC1753.02c|dictyBase:DDB_G0273397|dictyBase:DDB_G0277829	taxon:2759	20210905
```

Compared item by item against the three GOA IBA rows, each extract seed list is identical to its
row's WITH/FROM minus the node id itself, and each extract date equals its row's DATE
(20220924, 20250903, 20210905). The extract neither adds nor drops a seed and does not post-date
any of the three rows.

The decisive asymmetry: **mouse Gpr157 (MGI:MGI:2442046) is a seed for GO:0004930 and GO:0005886
but not for GO:0007189.** The adenylate-cyclase node rests only on *Schizosaccharomyces pombe*
and *Dictyostelium* genes. Each seed id was resolved against the EBI proteins API rather than
guessed: `PomBase:SPCC1753.02c` is git3 (O94744), the fission-yeast glucose receptor;
`dictyBase:DDB_G0273397` is carA-1 (P13773, cyclic AMP receptor 1); `dictyBase:DDB_G0277829` is
carC (P35352, cyclic AMP receptor 3). Tracing what those three carry in QuickGO: git3 has five
experimental IMP rows, all to
`GO:0010619 adenylate cyclase-activating glucose-activated GPCR signaling pathway`; carA-1 has
IDA, IMP and IGI rows and carC an IGI row, all to
`GO:0140582 adenylate cyclase-activating G protein-coupled cAMP receptor signaling pathway`.
Both of those are descendants of GO:0007189, so the IBD is internally coherent: the
curator generalised two cAMP-pathway ligand specificities to their shared parent and placed it at
the family root.

What it does not survive is the metazoan branch. The family's representative-entry subset
`PTHR23112-entries.csv` (a subset, not the PAINT extract) shows the composition: *Dictyostelium*
carA–carD and crlA–crlG, *S. pombe* git3, *S. cerevisiae* GPR1, *Arabidopsis* GCR1, five
*Arthrobotrys* GPCRs across two species (gprB, gprC, gprD of *A. flagrans* and the ascaroside
receptors GPR2, GPR3 of *A. oligospora*), and then only the vertebrate GPR157/TMEM116 proteins, with human Q5UAW9,
mouse Q8C206 and rat Q5FVG1 together in subfamily PTHR23112:SF47. The two remaining seeds of the
other IBD nodes resolve the same way: `SGD:S000002193` is *S. cerevisiae* GPR1 (Q12361, YDL035C),
the glucose-sensing receptor, and `AGI_LocusCode:AT1G48270` is *Arabidopsis* GCR1 (O04714);
`CGD:CAL0000183307` could not be resolved to an accession in this environment and is left
unnamed. Human Q5UAW9 (335 aa) and mouse Q8C206 (330 aa, 36344 Da, MGI:MGI:2442046) are
one-to-one orthologues in the same subfamily, which is what makes the ISS and Compara transfers
sound. The one direct measurement
anywhere in that vertebrate branch says Gq-PLC-IP3, not cAMP; neither glucose nor cAMP is a
candidate ligand for GPR157, whose ligand is an unidentified CSF constituent; and no
GPR157 study in any species has reported a cAMP readout. The node is 24% identical to its own
plant seed over the whole protein, i.e. the inference spans the eukaryotic root.

The row is marked over-annotated rather than removed: nothing excludes a second, untested
G-protein arm, and the cited paper never measured cAMP. The ask upstream is to re-examine the
node, which is GO_CENTRAL's PAINT curation, not PANTHER's family definition — hence
`resource: GO_CENTRAL`, `cause: OVER_PROPAGATION`, `requested_change: CHECK`,
`confidence: PROBABLE`.

### Defect 4 — Affinage

The Affinage record (`affinage_run_date: 2026-06-10`, `n_discoveries: 1`, `citation_count: 1`) is
as thin as a record can be: one finding, one citation, no complexes. Its narrative is a fair
précis of PMID:27142930 and it is honest about the limits — "Beyond this single characterization
[PMID:27142930], no further mechanistic detail, ligand identity, or structural model has been
characterized in the available corpus." Two defects are filed against it and one weakness is
recorded without filing:

1. **Species unstated.** "GPR157 is an orphan G-protein-coupled receptor that drives neuronal
   differentiation during cortical neurogenesis [PMID:27142930]." The record is titled "Affinage
   mechanistic annotation for GPR157 (human)" and nothing in the narrative or in the dated
   finding says that every experiment was done in mouse embryos with a mouse open reading frame.
   A reader importing this into a human entry would take it for human data. Filed as
   WRONG_STATEMENT / CHECK.
2. **`**partners:** GNAQ`.** No physical interaction between GPR157 and GNAQ was assayed. The
   coupling was inferred pharmacologically, from a Gαq C-terminal competitive peptide and from
   constitutively active Gαq Q209L phenocopying the receptor, in a heterologous cell line and
   with the mouse receptor. Listing GNAQ as a partner of human GPR157 asserts more than the
   corpus shows. Filed as WRONG_STATEMENT / CHECK, PROBABLE.
3. **Not filed: the grounding is true but uninformatively broad.** `molecular_activity` is
   `GO:0060089 molecular transducer activity`, three steps above `GO:0004930` which the gene
   already carries; `localization` is `GO:0005929 cilium`, the parent of the `GO:0060170 ciliary
   membrane` rows; and the Reactome grounding is `R-HSA-162582 Signal Transduction` and
   `R-HSA-1266738 Developmental Biology`, both top-level Reactome pathways. The two cached
   Reactome records (`reactome/R-HSA-162582.md`, `reactome/R-HSA-1266738.md`) are summary-only,
   with no participant list, and neither names GPR157; reactome.org is unreachable here, so
   whether GPR157 is a declared participant of either could not be checked. None of these are
   wrong, so none is recorded as a defect — they are simply too coarse to import, and no term
   was taken from the record.

## Why there are no NEW rows

There is no human experimental evidence of any kind, so nothing can be added on human grounds.
Everything the mouse paper shows is already represented on the entry by a transferred row —
ciliary membrane, GPCR activity, PLC-activating GPCR signalling — except the neuronal
differentiation role, and that is handled as the MODIFY replacement on the two GO:0060019 rows
rather than as a duplicate NEW row (batch policy: NEW only for terms absent from GOA).

Two tempting additions were rejected on the flat ancestor/descendant rule in CLAUDE.md:
`GO:0005929 cilium` is an ancestor of the asserted `GO:0060170 ciliary membrane`, and
`GO:0007186`/`GO:0007165` are already present as ancestors of `GO:0007200`.

## Ancestry checks actually run (QuickGO `/ancestors`, `/descendants`)

- `GO:0060170 ciliary membrane` is part_of both `GO:0005886 plasma membrane` and
  `GO:0005929 cilium`, and under `GO:0016020 membrane`. So both membrane rows on this entry are
  ancestors of the ciliary-membrane rows.
- `GO:0007200` is a descendant of `GO:0007186` and `GO:0007165`.
- `GO:0004930` is a descendant of `GO:0004888` and `GO:0060089`.
- **`GO:0007186 G protein-coupled receptor signaling pathway` is NOT a descendant of
  `GO:0007166 cell surface receptor signaling pathway`.** Checked both ways: GO:0007186's
  ancestor set does not contain GO:0007166, and GO:0007186 and GO:0007200 are both absent from
  the 404 descendants GO:0007166 returns. They are siblings under GO:0007165. GO:0007166 therefore
  cannot be TOO_GENERAL on this entry, because no asserted descendant of it exists — it is
  KEEP_AS_NON_CORE instead.
- `GO:0045666` (the proposed replacement) is unrelated to every term on the entry.
- Obsoletion: every term named in this review was checked live against QuickGO and, for the four
  ids this review authors (GO:0045666, GO:0004930, GO:0060170, GO:0007200), against OLS. None is
  obsolete. `cache/go/terms.csv` was not used; it is stale in this checkout.

## Verdict summary

| GO term | code(s) | action |
|---|---|---|
| GO:0004888 transmembrane signaling receptor activity | IEA | TOO_GENERAL (parent of GO:0004930) |
| GO:0004930 G protein-coupled receptor activity | IBA, IEA, ISS | ACCEPT ×3 |
| GO:0005886 plasma membrane | IBA (is_active_in) | TOO_GENERAL |
| GO:0007165 signal transduction | IEA (ARBA) | TOO_GENERAL |
| GO:0007166 cell surface receptor signaling pathway | IEA | KEEP_AS_NON_CORE |
| GO:0007186 G protein-coupled receptor signaling pathway | IEA | TOO_GENERAL |
| GO:0007189 adenylate cyclase-activating GPCR signaling pathway | IBA | MARK_AS_OVER_ANNOTATED |
| GO:0007200 phospholipase C-activating GPCR signaling pathway | IEA, ISS | ACCEPT ×2 |
| GO:0016020 membrane | IEA | TOO_GENERAL |
| GO:0048512 circadian behavior | IEA | REMOVE |
| GO:0060019 radial glial cell differentiation | IEA, ISS | MODIFY → GO:0045666 ×2 |
| GO:0060170 ciliary membrane | IEA, ISS | ACCEPT ×2 |

On `GO:0005886`: the row is the only one carrying `is_active_in`, which is a stronger claim than
the `located_in` on the two ciliary-membrane rows, so strictly the ciliary rows do not entail it.
It is still marked TOO_GENERAL rather than accepted, because the ciliary membrane is by
definition "The portion of the plasma membrane surrounding a cilium", the only direct
localisation evidence in existence places the receptor in the cilium and nowhere else on the cell
surface. `action_consistency.yaml` does not settle the choice either way: it makes
TOO_GENERAL-over-ACCEPT explicitly OK, but its ANCESTOR_OF warning for ACCEPT and
KEEP_AS_NON_CORE is scoped to `negated_1` NOT rows, so it attaches no warning to keeping a
positive ancestor of an accepted term. (An earlier draft of this note read that rule as covering
positive rows; it does not.) The `too_general_without_descendant` precondition is satisfied by
term ancestry alone — `iter_unjustified_too_general` does not look at qualifiers — so the action
passes validation, and the decision rests on the biology above rather than on the table. It is a
weaker TOO_GENERAL than one whose entailing descendant carries the row's own qualifier, which is
said in the row's `reason`. The right upstream fix is to carry `is_active_in` on GO:0060170,
which is raised as a
question rather than asserted here. `GO:0016020 membrane` shares the same supporting quotes but
is a cleaner case: it is `located_in`, the same qualifier the ciliary rows carry, so it is
entailed outright.

## Open questions and gaps

Genuine biological unknowns (candidates for `knowledge_gaps`/`suggested_experiments`):

1. **The ligand.** Unidentified after ten years; present in embryonic CSF, more active at E13
   than E10. Without it the receptor cannot be pharmacologically interrogated.
2. **How a Gq-PLC-IP3 cascade runs in a cilium.** The cilium lacks ER and is depleted of
   PI(4,5)P2. The PLC-IP3 evidence came from an overexpressed receptor on the bulk plasma
   membrane of U-2 OS cells; the ciliary pool may use a different transducer, as has been shown
   for 5HT6 and GABBR1 in cilia.
3. **Whether the human protein behaves like the mouse one at all.** No human construct has ever
   been assayed, and human adult expression is skeletal-muscle-enhanced rather than neural.
4. **What GPR157 does in skeletal muscle**, where the human transcript is actually enriched.

Curation gaps (notes, not knowledge gaps):

- The human entry has no experimental row at all; a single calcium or shedding assay on the
  human construct would convert four transferred rows into direct evidence.
- The mouse entry's GO:0048512 row should be withdrawn; the mouse GO:0060019 row should be
  repointed. Both are UniProt's to fix, and the human rows follow automatically.
- No `GPR157-phylo.yaml` could be generated (PANTHER host blocked), so the IBD node placement at
  PTN000560943 has not been inspected in the tree itself, only through the committed PAINT
  extract and the seeds' own annotations.

## Sources consulted

Europe PMC REST (title/abstract and full-text searches for GPR157/Gpr157, and GPR157 combined
with cilium, coupling, shedding assay, orphan, G protein coupling); QuickGO annotation search for
UniProtKB:Q5UAW9 and UniProtKB:Q8C206 and for the PAINT seeds by UniProt accession; QuickGO
ontology term, ancestor and descendant endpoints; the OLS MCP for the four authored ids; the
committed `interpro/panther/PTHR23112/` extract and entry subset; `reactome/R-HSA-162582.md` and
`reactome/R-HSA-1266738.md`; `GPR157-uniprot.txt`; `GPR157-deep-research-affinage.md`.
rest.uniprot.org, current.geneontology.org, data.pantherdb.org, reactome.org and
semanticsql.berkeleybop.io are blocked in this environment and were not queried.

## Validation

`ai-gene-review validate --verbose genes/human/GPR157/GPR157-ai-review.yaml` (without `--terms`,
since the GO sqlite host is blocked) reports **valid with one real warning**:

- `missing_tree_evidence` on `existing_annotations[8]`, the `GO:0007189` IBA row. Expected and
  unavoidable here: overruling an IBA is supposed to quote the row's entry in
  `GPR157-phylo.yaml`, and that file cannot be generated because `data.pantherdb.org` is blocked,
  so `just phylo human GPR157` cannot run. The committed PAINT extract was quoted in its place
  and the reason says what could and could not be checked.

The second "warning" the CLI counts is the `UV_NATIVE_TLS` deprecation notice relayed from the
reference validator subprocess, i.e. environment noise, not a finding about the file.

`python -m ai_gene_review.validation.quote_check` on the file: 75 quotes verified, none
unverified, none unchecked, none baselined. `ai-gene-review backfill-record-sections` placed all
16 UniProt `record_section` values and reports no mismatches on a second run.

Not done, because the brief limits edits to `genes/human/GPR157/`: the append-only history record
under `history/genes/human/GPR157/` that `CLAUDE.md` requires for a PR touching curated content.
It should be scaffolded with `just new-history` by whoever opens the PR, and its `details` should
record the four source defects, the two MODIFY rows, the one REMOVE, the one
MARK_AS_OVER_ANNOTATED and the absence of any NEW row.

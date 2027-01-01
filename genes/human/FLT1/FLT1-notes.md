# FLT1 (VEGFR-1) curation notes

Human FLT1, UniProt P17948. New review, 2026-12-03 (LIGANDS_IN_SIGNALING batch; receptor side
of GO:0036323 vascular endothelial growth factor receptor-1 signaling pathway).

## Literature search (manual; no deep-research provider available)

No provider deep-research file was generated for this gene. Literature was searched manually
through the PubMed MCP on 2026-12-03 with these queries, and the hits were cached with
`just fetch-pmid`:

- `Maynard sFlt1 preeclampsia endothelial dysfunction 2003` -> PMID:12618519
- `Waltenberger 1994 different signal transduction properties KDR Flt1` -> PMID:7929439
- `Hiratsuka Flt-1 tyrosine kinase domain deficient mice 1998` -> PMID:9689083
- `Fong role of Flt-1 receptor tyrosine kinase regulating assembly vascular endothelium` -> PMID:7596436
- `Olofsson vascular endothelial growth factor B binds VEGFR-1 urokinase plasminogen activator 1998` -> PMID:9751730
- `Park placenta growth factor potentiation VEGF bioactivity Flt-1 1994` -> PMID:7929268

All 39 GOA-cited publications were also read (most are abstract-only in the cache; full text
was available for PMID:12771128, PMID:16893970, PMID:18273061, PMID:21423176, PMID:22955733,
PMID:23382219, PMID:23397142 and PMID:33961781). An attempt to retrieve full text for
PMID:28637396 (PMC5544167) from Europe PMC and the NCBI BioC service failed (server error / no
open-access record), so that paper stays abstract-only.

## Findings

### Ligands and binding

- FLT1 is a high-affinity VEGF receptor: "Expression of flt complementary DNA in COS cells
  conferred specific, high-affinity binding of vascular endothelial growth factor"
  [PMID:1312256].
- Affinity is ~50-fold higher than KDR: "Binding analyses using 125I-VEGF revealed Kd values of
  16 pM for Flt1 and 760 pM for KDR" [PMID:7929439].
- PlGF binds FLT1 but not KDR: "While the PIGF proteins bound with high affinity to Flt-1, they
  failed to bind to Flk-1/KDR" [PMID:7929268].
- VEGF-B is selective for FLT1: "we demonstrate that VEGF-B binds selectively to VEGF
  receptor-1/Flt-1" [PMID:9751730].
- Ig domain 2 is the main binding site; "the second and third domains of Flt-1 are necessary and
  sufficient for binding VEGF with near-native affinity" [PMID:9393862]; PlGF and VEGF "bind to
  the same binding interface of VEGFR1 in a very similar fashion" [PMID:14684734].

### Weak kinase, ligand-binding role

- "the signal transduction of Flt-1 is poorly understood due to its very weak tyrosine kinase
  activity" [PMID:9299537]; nevertheless Tyr-1169 and Tyr-1213 are autophosphorylated and
  Tyr-1169 recruits PLCgamma [PMID:9299537]; pTyr1213 binds PI3-kinase [PMID:11513746,
  PMID:7657594].
- In PAE cells "both Flt1 and KDR were phosphorylated in vitro in response to VEGF, however, KDR
  much more efficiently than Flt1", and Flt1 cells lacked chemotactic and mitogenic responses
  [PMID:7929439].
- FLT1 homodimers transduce PI3K activation and Ca2+ fluxes but poor PLCgamma signalling
  [PMID:11312102].
- PlGF-activated FLT1 transphosphorylates KDR: "Activation of Flt1 by PGF resulted in
  intermolecular transphosphorylation of Flk1" [PMID:12796773].
- Ligand-dependent mitogenic signalling: in cells expressing Flt1 alone, "VEGF had essentially no
  effect on Flt 1 expressing cells", whereas "PIGF on the other hand induced DNA synthesis but not
  migration of the Flt 1 cells" [PMID:9467961].

### Decoy / sink role, soluble FLT1 (sFlt1)

- The sFlt1 splice form (isoform 2, P17948-2) "encodes the six N-terminal immunoglobulin-like
  extracellular ligand-binding domains but does not encode the last such domain,
  transmembrane-spanning region, and intracellular tyrosine kinase domains"; it "binds vascular
  endothelial cell growth factor with high affinity and inhibits its mitogenic activity for
  vascular endothelial cells" [PMID:8248162].
- Placental sFlt1 excess in preeclampsia lowers free VEGF and PlGF: "increased circulating sFlt1
  in patients with preeclampsia is associated with decreased circulating levels of free VEGF and
  PlGF, resulting in endothelial dysfunction in vitro that can be rescued by exogenous VEGF and
  PlGF" [PMID:12618519].
- In human endothelial cells (HUVEC), miR-10 titrates FLT1/sFLT1 protein, and elevated FLT1
  antagonises KDR-dependent proliferation [PMID:22955733, full text]. This is the basis of the
  IGI row for negative regulation of vascular endothelial cell proliferation.

### Mouse genetics (do not over-transfer)

- Flt1-null mice die in utero with disorganised vascular channels [PMID:7596436]; endothelial
  cells still differentiate.
- Kinase-deleted Flt1 (flt-1 TK-/-) mice develop normal vessels and survive, but VEGF-induced
  macrophage migration is strongly suppressed: "Flt-1 without tyrosine kinase domain is
  sufficient to allow embryonic development with normal angiogenesis" [PMID:9689083].
- Interpretation: in the embryo the essential function is ligand binding (sink), while the kinase
  is needed for monocyte/macrophage migration. Human evidence for the monocyte role is direct
  (below); human evidence for the embryonic vascular role is not, so the ISS developmental rows
  are kept as non-core or flagged.

### Monocytes and other non-endothelial cells

- Human monocytes express only flt-1; "monocyte chemotaxis in response to VEGF and most likely to
  PlGF152 is mediated by flt-1" [PMID:8605350].
- In primary human monocytes VEGF-A and PlGF-1 trigger VEGFR-1 autophosphorylation and
  PI3K/Akt/p38/ERK-dependent chemotaxis [PMID:18079407].
- Pancreatic carcinoma cells: VEGFR-1 stimulation promotes migration and invasion, not
  proliferation [PMID:15952180].

## Curation decisions (summary)

- MF core: GO:0005021 VEGF receptor activity (no VEGFR-1-specific child exists in GO; checked
  children of GO:0005021 in the GO sqlite snapshot and OLS: none) plus GO:0036332 placental
  growth factor receptor activity (a TM-RTK child part_of GO:0036323). Ligand-binding IPI rows
  for VEGFA/VEGFB/PGF -> MODIFY to GO:0038085 vascular endothelial growth factor binding.
- BP core: GO:0036323 VEGFR-1 signaling pathway. Experimental GO:0048010 rows on FLT1 itself are
  MODIFY to GO:0036323; IBA/IEA rows stop at GO:0048010 and are accepted.
- NEW GO:0030948 negative regulation of VEGFR signaling pathway on isoform P17948-2 (sFlt1 decoy).
  Comparator check (QuickGO, term id, human, descendants): 17 hits, including MMRN2 (IDA), an
  extracellular VEGFA-sequestering protein in the same "ligand sink" role. Participation test:
  sFlt1 itself performs the regulatory step (sequestering VEGF/PlGF), it is not a substrate.
- Proliferation: the IBA/TAS positive regulation of cell population proliferation rows are
  KEEP_AS_NON_CORE (revised from an earlier over-annotation call). Proliferation through FLT1 is
  ligand-dependent: PlGF induces DNA synthesis in Flt1 cells while VEGF does not [PMID:9467961],
  and VEGF-activated FLT1 is poorly mitogenic [PMID:7929439, PMID:15952180]. `just phylo` places
  FLT1 inside the clade of PAINT node PTN008404985, whose seeds include rat Flt1 as a one-to-one
  ortholog, so the IBA is not a transfer from unrelated mitogenic RTKs [source: file:human/FLT1/FLT1-phylo.yaml "FLT1 is inside that clade. By the tree the seeds are 1 one-to-one ortholog and 15 paralogs of FLT1."].
- Bare protein binding: VEGFA/PGF partners -> MODIFY to GO:0038085; p85 (PIK3R1) Y2H ->
  MODIFY to GO:0036312; PTPRJ, CBL, CRKL, high-throughput rows -> REMOVE (uninformative).
- UNDECIDED: PMID:28637396 (miR29a/ADAM12; abstract never mentions FLT1, full text not
  retrievable) and PMID:23382219 (PX-FERM cargo structure paper; cached text does not mention
  FLT1).

## Module note (proposal only; module not edited)

FLT1 is already a receptor participant (`flt1_flt1_vegfr1_receptor`) in
`modules/vegfr_signaling.yaml`. Suggested follow-ups for the module owner: record GO:0036323 as
the FLT1-specific branch, add PGF and VEGFB as FLT1-selective ligands in the ligand step, and
represent sFlt1 as a negative regulator (decoy) rather than as a signalling receptor.

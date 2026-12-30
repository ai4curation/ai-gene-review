# FGF22 (human, UniProtKB:Q9HCT0) — review notes

Reviewer: automated curation pass, December 2026. Branch `human-no-exp-go-batch5`.
Selected because GOA carries no positive experimental evidence code for this entry:
94 rows, of which 73 are Reactome `TAS`, 11 `IEA`, 8 `IBA` and 2 `NAS`.

## 1. What the protein is

- 170-residue precursor, cleavable signal peptide 1–22 (`ECO:0000255`), mature chain 23–170,
  no transmembrane segment, no reported PTMs. UniProt `SUBCELLULAR LOCATION: Secreted`
  (`ECO:0000305`), keyword `Secreted`, `PE 1: Evidence at protein level`.
- Cloned from human placenta [source: PMID:11342227 "We isolated cDNA encoding a novel fibroblast growth factor (FGF-22) (170 amino acids) from human placenta"]; closest relatives FGF-10 (~46% identity)
  and FGF-7 (~40%).
- Member of PANTHER family PTHR11486 (FIBROBLAST GROWTH FACTOR), InterPro IPR002209
  (Fibroblast_GF_fam), Pfam PF00167, i.e. the heparin-binding growth-factor fold.
- Within the FGF family it belongs to the **FGF7 (FGF3/7/10/22) paracrine subfamily**, not to the
  endocrine FGF19/21/23 subfamily [source: PMID:30809251 "The FGF7 subfamily is the sole subfamily expressed exclusively in the mesenchyme, and interacts primarily with the b isoforms of FGFR2 (FGFR2b) and, to a lesser extent, FGFR1 (FGFR1b)"]. This placement is the single most load-bearing fact in
  this review: it fixes the receptor specificity, the heparan-sulfate dependence, and the fact that
  FGF22 is *not* a Klotho-dependent metabolic hormone.
- Tissue distribution: human skin, brain and ovary [PMID:40139106]; HPA "Tissue enhanced (brain,
  skin)". In mouse, skin (inner root sheath of the hair follicle), brain, retina, spinal cord and
  cochlea.
- A 2025 review states that human and mouse FGF22 each produce **two splice isoforms**
  [source: PMID:40139106 "in humans and mice, FGF22 is produced as two isoforms by alternative splicing"].
  UniProt Q9HCT0 records no alternative products and only one MANE transcript (NM_020637.2). Not
  filed as a `MISSING_ISOFORM` defect because no second accession or transcript could be identified
  from here to put in `corrected_value`; raised as a `suggested_questions` entry instead.

## 2. Evidence specifically on the HUMAN protein

This is thin, and all of it is in vitro.

| PMID | What it shows about human FGF22 | Strength |
|---|---|---|
| 11342227 | cDNA cloned from human placenta; the protein "appears to be a secreted protein"; mouse orthologue mRNA in the inner root sheath, hence the authors' expectation of a hair role | Sequence + expression + an explicit *expectation* |
| 16597617 | BaF3 mitogenesis panel across the seven principal FGFRs, extended to FGFs 10–23; the source of UniProt's "Interacts with FGFR1 and FGFR2" and "Can stimulate cell proliferation (in vitro)" | Cached record is abstract-only; the abstract names no individual ligand–receptor pair |
| 15806171 | FGFBP1 (FGF-BP) interacts with FGF-22 and "enhances the activity of low concentrations of ligand" | Abstract-only; species of the FGF-22 constructs not stated |
| 29627393 | Recombinant **human** FGF22 expressed in *E. coli*, refolded, and "purified in one step via heparin affinity chromatography"; the purified protein is biologically active (attenuates H2O2-induced death of human L02 hepatocytes) | Direct: heparin binding by the human protein, plus a cell activity |
| 25854632 | Human FGF22 is among the intrinsically unstable FGFs; heparin stabilises unstable FGFs | Abstract-only |
| 30809251 | Structure-based alignment of human FGF10/FGF3/FGF7/FGF22; Asp-76 conserved in FGF7 and FGF22 contacts Ser-315 of the FGFR2b βC′-βE loop; FGF7-subfamily HS affinities differ | Review; **no FGF22–FGFR structure exists** ("the FGF10-FGFR2b structure – the only FGF7 subfamily FGF–FGFR complex whose atomic structure is currently known") |
| 40664117 | *FGF22* heterozygous plus *FGFR2* mosaic variants in a Munro acne nevus case report | Case report, no abstract in the index; not used as evidence |

Everything else is orthologue work (see §3). No human knockout, patient cohort or endogenous
localisation study was found.

## 3. Orthologue evidence — rodent and zebrafish, kept separate

**Mouse Fgf22 (UniProtKB:Q9ESS2), presynaptic organiser.** This is the body of work that defines
FGF22 in the literature, and none of it is human.
- [PMID:15260994] Umemori et al., *Cell* 2004: FGF22 and its relatives are target-derived
  presynaptic organising molecules in the mammalian brain, acting through FGFR2 on mossy-fibre axons.
- [PMID:20505669] Terauchi et al., *Nature* 2010: FGF22 and FGF7 organise **excitatory** and
  **inhibitory** presynaptic terminals respectively, in mouse CA3. Key results, read from the cached
  full text: "GABAergic synaptic vesicle clustering, monitored by vesicular GABA transporter (VGAT)
  staining, is significantly decreased in FGF7KO mice, but not in FGF22KO mice"; ">85% of FGF22-EGFP
  is co-localized with PSD95 (Fig. 3e), but not with gephyrin (<6%)"; and on cell fate, "Their
  hippocampus looks anatomically normal and the fate of cells appears to be unchanged".
- [PMID:25431136] KIF3A/KIF17/SAP102-dependent dendritic transport to excitatory postsynaptic sites.
- [PMID:27627962] Postsynaptic SDC2 binds FGF22 through its ectodomain and presents it to
  presynaptic FGFR; cached full text: "In Neuro2A cells, immunoprecipitation using SDC2 antibody
  that recognizes the ectodomain of SDC2 readily precipitated SDC2 as well as FGF22".
- [PMID:27083047] Retrograde FGF22→FGFR2→IGF2 loop stabilising dentate granule-cell terminals.
- [PMID:29311892] CA3-specific deletion reduces excitatory synapses and produces a depression-like
  phenotype. [PMID:35966010] Inner-hair-cell ribbon-synapse maintenance. [PMID:36601738] Viral FGF22
  delivery promotes rewiring after spinal cord injury.
- [PMID:22737238] *Fgf22*-null mice are "viable, fertile and did not display any obvious
  abnormalities"; "no differences in either skin or pelage were observed"; wounds heal normally;
  only a reduced papilloma count on two-step carcinogenesis. **This is the direct test of the
  hair-development expectation that the NAS rows rest on, and it failed.**
- Caution: [PMID:23616746] (FGF22-deficient mice and epileptogenesis) has been **retracted**
  [PMID:37711510]. It is not cited by GOA on this entry and is not used here.

**Zebrafish fgf22.** [PMID:23789101] fgf22 knockdown "caused decreased cell proliferation in the
midbrain, expanded expression of roof plate and tegmental marker genes, and decreased expression of
tectal marker genes"; [PMID:37783119] fgf22/fgfr2b required for forebrain neurogenesis and
gliogenesis. This, not the mammalian work, is what makes a *neurogenesis* claim defensible at all.

**Other species.** [PMID:41301478] (FGF22 from dermal papilla cells regulating hair-follicle stem
cell proliferation and differentiation) is in **fine-wool sheep**, not mouse — the Affinage record
does not say so. [PMID:34117747] FGFBP1/FGF22/FGFR2 axis in pancreatic cancer invasion
(abstract-only here). [PMID:30366151] bovine corpus luteum.

## 4. The Reactome TAS block (73 rows, all `located_in GO:0005576`)

All 73 cached `reactome/R-HSA-*.md` files were read. Findings:

- Every one of the 73 rows asserts the *same* claim, `located_in extracellular region`. The
  multiplicity is Reactome's export granularity — one GO row per event in which the entity
  participates — not 73 independent observations. Repo policy forbids using `REMOVE` to deduplicate
  a true term, and the rows are not byte-identical (each carries a distinct `Reactome:` reference),
  so this is **not** a `DUPLICATE_ASSERTION` defect either. Every row is therefore `ACCEPT`ed, with
  the redundancy stated in each `reason` and raised as a question for Reactome.
- **Only two of the 73 event summaries name FGF22 at all**: R-HSA-5656070 ("FGFBP1 has been shown to
  bind to FGF1, 2, 7, 10 and 22 by co-immunoprecipitation and/or competition assay") and
  R-HSA-5654511 ("FGFRL1 forms constitutive dimers and has been shown to bind to a wide range of FGF
  ligands, including FGF3,4,8,10, 22"). The cached files carry no participant list, and reactome.org
  is unreachable from here, so FGF22's membership in the other 71 events could not be checked
  directly. Per CLAUDE.md this is a query, not a demonstrated mis-citation; no defect is filed. The
  entry's own `DR Reactome` cross-references (FGFR1b/FGFR2b ligand binding and activation and the
  downstream FGFR1/FGFR2 cascades) corroborate that FGF22 sits in Reactome's FGFR1b/FGFR2b ligand
  sets, which is how it reaches the downstream events.
- Judged individually, the 73 events fall into three kinds, and each row's `reason` says which:
  1. **Ligand events (6)** — R-HSA-190245, R-HSA-190260, R-HSA-2033474, R-HSA-5654511,
     R-HSA-5656070, R-HSA-2077421. FGF22 is a substantive participant and the extracellular location
     is what the event is about.
  2. **Receptor-complex events at the plasma membrane (~33)** — autophosphorylation, FRS2/FRS3/SHC1
     /PLCG1/PTPN11 recruitment and phosphorylation, GRB2:SOS1 and GRB2:GAB1:PIK3R1 assembly, CBL
     ubiquitination, ERK feedback, FLRT1-3 and kinase-inhibitor binding. The ligand is present as a
     component of the activated receptor complex, on the extracellular face.
  3. **Cytosolic downstream events (~34)** — PIP2→PIP3 phosphorylation, RAS nucleotide exchange,
     PLCG1 dissociation, PI3K-inhibitor action. FGF22 does none of the work; it is carried through
     as a persistent complex component. The location claim is still true, but these rows are not
     evidence that FGF22 participates in those steps.
- Several events are disease/pharmacology models (FGFR2 Apert-syndrome mutants, FP-1039 ligand trap,
  PI3K inhibitors). Their presence inflates the row count further without adding any claim.

## 5. The Ensembl Compara IEA block (rows 11–19) and a curation conflict

All nine `GO_REF:0000107` rows are 1:1 orthology projections from mouse Fgf22 (UniProtKB:Q9ESS2,
87% identity to the human protein [PMID:11342227]). Reading the mouse record (QuickGO) is what makes
these rows interpretable:

- `GO:0005730` nucleolus, `GO:0005794` Golgi apparatus and `GO:0009986` cell surface are projected
  from three MGI **IDA** rows, all from **PMID:12837279**, in which *tagged mouse FGF-22 was
  transiently overexpressed in COS-1 and MCF-7 cells*: "the protein was present within the cell and
  at the cell surface but was not apparently released from the cell".
- From the *same* experiment MGI also made `NOT|located_in GO:0005576 extracellular region` on mouse
  Fgf22. **Ensembl projected the three positive rows and (correctly, for a negated row) not the
  negation.** The human entry therefore now asserts nucleolus, Golgi and cell surface from a
  heterologous-overexpression experiment whose own conclusion was that the protein is not released,
  alongside 75 rows asserting extracellular region. That internal inconsistency is the most
  interesting defect on this entry and is filed against ENSEMBL.
- Verdicts: nucleolus `REMOVE` (a nucleolar pool is not a credible claim for a signal-peptide
  paracrine ligand, is not mentioned in the only accessible account of the experiment, and has no
  human support); Golgi `KEEP_AS_NON_CORE` (transit through the secretory pathway is independently
  expected, and `projects/ORGANELLES.md` forbids refining or faulting a root organelle term on
  granularity alone); cell surface `KEEP_AS_NON_CORE` (retention at the cell surface on heparan
  sulfate is exactly what an HS-binding FGF does, and the SDC2 work in rodent neurons shows the same
  thing in a native context).

- **`GO:0098982` GABA-ergic synapse is wrong and is removed.** SynGO annotated mouse Fgf22
  `is_active_in` GABA-ergic synapse from PMID:20505669, and Ensembl projected it here. The paper
  concludes the opposite for FGF22: VGAT clustering is reduced in FGF7KO and *not* in FGF22KO mice,
  and FGF22-EGFP colocalises with PSD95 (>85%) and not with gephyrin (<6%). The comparator check
  settles it: querying QuickGO by reference, PMID:20505669 produced 36 rows; mouse Fgf7 carries
  `GO:0098982` (2 IMP + 4 IDA) and **not** `GO:0098978`, while mouse Fgf22 carries both terms, its
  GABA-ergic set matching Fgf7's row-for-row. So SynGO did distinguish the two genes elsewhere; the
  GABA-ergic set on Fgf22 is the FGF7 half of the paper attached to the wrong gene. Filed as a
  `WRONG_GENE_PRODUCT` defect against SYNGO, `CONFIRMED` (full text read plus the reference-level
  check), with the human IEA row removed.
- `GO:0090128` regulation of synapse maturation, `GO:0099537` trans-synaptic signalling,
  `GO:0098794` postsynapse and `GO:0098978` glutamatergic synapse are all sound on the rodent
  evidence and are accepted; `GO:0099147` extrinsic component of postsynaptic density membrane rests
  on the single SDC2 study and is kept as non-core (it is also a descendant of `GO:0098794`, so only
  the postsynapse term goes in `core_functions.locations`).

## 6. The IBA block (8 rows) and the PANTHER cytoplasm problem

`just phylo` could not be run: data.pantherdb.org is blocked in this environment, so there is no
`FGF22-phylo.yaml` and no node placement was inspected. The committed
`interpro/panther/PTHR11486/PTHR11486-paint.tsv` was read instead, as a lead:

- All eight IBA rows come from one node, **PANTHER:PTN000160075** (the family root), which carries
  IBDs for GO:0005576, GO:0005737, GO:0005104, GO:0008083, GO:0008284, GO:0008543, GO:0022008,
  GO:0030334 and GO:0043410.
- PAINT has explicitly pruned the secreted-ligand terms from a descendant node, **PTN000160077**,
  with `IRD` (negated) rows for GO:0005576, GO:0005104, GO:0008083, GO:0008284, GO:0008543,
  GO:0030334 and GO:0043410, and has given that node `GO:0005634` nucleus and `GO:0017080` sodium
  channel regulator activity instead. That node is evidently the intracellular FGF (FGF11–14 / FHF)
  clade.
- **`GO:0005737` cytoplasm is the one term the root IBD carries that PTN000160077 does not prune.**
  Its seeds are dominated by FGFs with intracellular pools: UniProtKB:P05230 (human FGF1),
  UniProtKB:Q92913 (human FGF13), UniProtKB:P48800 (chicken FGF2), plus MGI, RGD, WB and ZFIN ids
  that could not be resolved to symbols from this environment (no symbol is asserted for them
  anywhere in this review). FGF22 has a cleaved signal peptide and no intracellular form has ever
  been reported, so `is_active_in cytoplasm` does not hold for it. The row is
  `MARK_AS_OVER_ANNOTATED` (`projects/CYTOPLASM.md` rule 6 names "a default prediction for a protein
  that is … secreted" as exactly this case), with a `propagation_review` and a `GO_CENTRAL` defect
  asking whether the GO:0005737 IBD should move down to PTN000160077 as its siblings' IRDs already
  imply. The PANTHER node id is recorded as `UNRESOLVED` because the tree could not be fetched.
- The other seven IBA rows are kept. `GO:0005104` and `GO:0008083` are the core molecular functions;
  `GO:0008543` is the core process; `GO:0008284`, `GO:0043410`, `GO:0030334` and `GO:0022008` are
  true at family level and supported for FGF22 by orthologue or in vitro work but are not its core
  role, so they are `KEEP_AS_NON_CORE`.

## 7. UniProt `CC FUNCTION` is wrong

> `CC   -!- FUNCTION: Plays a role in the fasting response, glucose homeostasis, lipolysis and`
> `CC       lipogenesis. Can stimulate cell proliferation (in vitro). May be involved in hair`
> `CC       development. {ECO:0000269|PubMed:16597617}.`

The first sentence describes the **endocrine FGF19/21/23 subfamily** (FGF21 in particular), not a
paracrine FGF7-subfamily ligand. The only evidence tag on the block, `ECO:0000269|PubMed:16597617`,
points at the BaF3 receptor-specificity study, which supports the second sentence ("Can stimulate
cell proliferation (in vitro)") and contains no metabolic experiment whatever. A Europe PMC search
for FGF22 with fasting, lipolysis, lipogenesis or glucose homeostasis returned only general FGF and
FGF21 reviews — no primary study attaching any of these to FGF22. FGF22 also lacks the architecture
the endocrine FGFs need: it binds heparin tightly (which is why it can be purified on a heparin
column) rather than having the low-HS-affinity, Klotho-dependent mode. The sibling entries FGF7
(P21781) and FGF10 (O15520) carry the subfamily-appropriate sentence ("Plays an important role in
the regulation of embryonic development, cell proliferation and cell differentiation") against the
same PMID, which is what this entry's first sentence has displaced. Filed as a `WRONG_STATEMENT`
defect against UNIPROT, `slot: CC:FUNCTION`, `requested_change: CHECK`, `cause: OTHER` (a
paralogue's described function attached to this entry), confidence `PROBABLE` because the cited
paper is cached abstract-only.

The third sentence, "May be involved in hair development", traces to PMID:11342227's expectation and
is contradicted by the *Fgf22*-null skin phenotype [PMID:22737238]; it is hedged, so it is noted
rather than filed.

## 8. NAS rows

Both NAS rows come from PMID:11342227 and both rest on hedged author statements.
- `GO:0005576` extracellular region, from "FGF-22, which appears to be a secreted protein".
  Hedged, but independently correct (signal peptide; recombinant protein is secretion-competent and
  active; the protein works as a paracrine ligand). `ACCEPT`.
- `GO:0030154` cell differentiation, from "FGF-22 is expected to be a unique FGF that plays a role
  in hair development". The paper contains no differentiation assay — it is an expression study —
  and the chosen term does not even match the sentence. The term is nonetheless entailed by the
  retained `GO:0022008` neurogenesis row (QuickGO ancestry confirms GO:0030154 is an ancestor of
  GO:0022008), so the action is `TOO_GENERAL`, not a removal, with a `SPECULATION_AS_ASSERTION`
  defect recorded against UniProt for the basis.

## 9. New annotation proposed

One: **`GO:0008201` heparin binding**, `IDA`, PMID:29627393. Recombinant human FGF22 was "refolded
and then purified in one step via heparin affinity chromatography" — binding of the human protein to
immobilised heparin, measured on the human protein itself, which is the one piece of direct human
biochemistry on this entry. Corroborated by the HS-dependence of the whole FGF7 subfamily
[PMID:30809251] and by the heparin-rescue of unstable FGFs including FGF22 [PMID:25854632]. The term
is absent from GOA for this entry under every evidence code, and is in neither the ancestry nor the
descendants of any term already asserted here (it sits under glycosaminoglycan binding).

Deliberately **not** proposed: `GO:0007416` synapse assembly. SynGO curators who read the mouse
synaptic papers chose `GO:0090128` regulation of synapse maturation and `GO:0099537` trans-synaptic
signalling, both of which are already on this entry by projection; adding synapse assembly would be
adding what curators declined, on orthologue evidence only.

## 10. Open questions

1. Does human FGF22 have a second splice isoform, as [PMID:40139106] states, and which accession
   carries it? UniProt lists none.
2. Should Reactome collapse the 73 per-event `extracellular region` rows for a ligand that is a set
   member, or at least omit them for events in which the ligand is a passive complex component?
3. Which FGFR1b/FGFR2b affinities did [PMID:16597617] actually measure for FGF22? The cached record
   is abstract-only and names no pair; a full-text request is attached to the receptor-binding rows.
4. Does any endogenous human tissue show FGF22 protein at the cell surface or in the Golgi, or is
   that signal entirely an artefact of the COS-1/MCF-7 overexpression in [PMID:12837279]?
5. Is there any human loss-of-function evidence beyond the single Munro acne nevus case report
   [PMID:40664117]?

## 11. Outcome and validation

95 rows in the finished review: the 94 GOA rows plus one `NEW`. Actions — `ACCEPT` 83 (the 75
extracellular-region rows, both growth-factor-activity rows, FGF receptor binding, FGF receptor
signaling, and the four sound SynGO projections), `KEEP_AS_NON_CORE` 7 (proliferation, MAPK cascade,
cell migration, neurogenesis, Golgi, cell surface, extrinsic component of postsynaptic density
membrane), `REMOVE` 2 (nucleolus, GABA-ergic synapse), `MARK_AS_OVER_ANNOTATED` 1 (cytoplasm),
`TOO_GENERAL` 1 (cell differentiation), `NEW` 1 (heparin binding). No term carries mixed actions
across its rows. Three core functions: growth factor activity in the FGF receptor signaling pathway,
FGF receptor binding (carrying the rodent presynaptic-organiser role and the postsynapse location),
and heparin binding.

Six source defects: UniProt `CC:FUNCTION` (`WRONG_STATEMENT`, PROBABLE) and the GO:0030154 NAS row
(`WRONG_TERM`/`SPECULATION_AS_ASSERTION`, PROBABLE); Ensembl's projection of the overexpression
localisations without the companion negation (`OTHER`/`CONTEXT_NOT_ASSAYED`, PROBABLE); SynGO's
GABA-ergic rows on mouse Fgf22 (`WRONG_GENE_PRODUCT`, CONFIRMED); GO Central's cytoplasm IBD at the
PTHR11486 root (`OTHER`/`OVER_PROPAGATION`, PROBABLE); and the Affinage record's GO:0060089 grounding
(`WRONG_STATEMENT`/`LABEL_WITHOUT_DEFINITION`, CONFIRMED).

`ai-gene-review validate --verbose` reports **Valid** with two warnings. One is the environment's
`UV_NATIVE_TLS` deprecation notice, which is noise. The other is `missing_tree_evidence` on the
GO:0005737 row: overruling an IBA is supposed to quote `FGF22-phylo.yaml`, and that file cannot be
generated here because data.pantherdb.org is blocked, so the argument cites the committed
`PTHR11486-paint.tsv` as a lead instead and says so in the row's `reason`. This warning is expected
and is not resolvable in this environment. `just validate-quotes` verifies every quote in this
review (0 blocking failures; the 14 baselined failures in the report belong to other files).
`backfill-record-sections` added 90 `record_section` values with 0 mismatches.

No history record was written: `history/` is outside the paths this pass was allowed to edit, and
scaffolding one needs `just new-history`. It still needs to be added before the PR, and its
`details` should name the two removals, the one over-annotation, the one too-general relabel, the
six source defects and the single `NEW` row (GO:0008201 heparin binding, IDA, PMID:29627393).

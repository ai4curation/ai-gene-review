# BRCA1 Gene Review Notes

## 2025-01-14 - Term Label Update

**Issue**: Validation failure due to 1 GO term having an outdated label.

**Root Cause**: GO:0006301 had the label "DNA damage tolerance" but the current ontology uses "postreplication repair".

**Action Taken**: Updated the term label from "DNA damage tolerance" to "postreplication repair" to match the current GO ontology.

**Validation Status**: After fixing the term label, the gene now passes validation with only warnings about PENDING annotations.

**Note**: This represents a routine ontology term label update. BRCA1 is a critical DNA repair protein associated with hereditary breast and ovarian cancer, and the term "postreplication repair" more accurately describes one of its DNA repair functions.

## 2026-07-22 - QA re-review pass

Conservative QA pass over the complete review (275 existing annotations). Changes made:

1. **GO:0045944 (positive regulation of transcription by RNA polymerase II) — action consistency.**
   The four annotations to this term disagreed: IBA, IEA, IDA were `KEEP_AS_NON_CORE` but
   the IMP annotation (PMID:20820192) was `ACCEPT`. Set the IMP annotation to
   `KEEP_AS_NON_CORE` so all four agree. The whole review consistently treats BRCA1
   transcriptional coactivation as peripheral to its core DNA-repair / E3-ligase roles, so
   non-core is the biologically correct choice. This IMP entry also had an **erroneous
   copy-paste summary/reason** ("BRCA1 nucleoplasm localization from Reactome pathway" /
   "Nucleoplasm localization is essential") that described a nucleoplasm CC annotation, not a
   transcription BP term — rewrote both to describe the actual transcriptional-coactivator
   function. supporting_text left unchanged.

2. **GO:0005737 (cytoplasm) — action consistency.**
   The IEA annotation was `ACCEPT` while the IDA annotation (PMID:20160719) was
   `KEEP_AS_NON_CORE`. BRCA1 is predominantly nuclear; cytoplasm is a minor, non-core pool
   (the IEA entry's own reason describes it as splice-variant / context-specific). Set the
   IEA annotation to `KEEP_AS_NON_CORE` to match.

Checked but deliberately left unchanged:
- All 70 `protein binding` (GO:0005515) annotations are already `REMOVE` — none were
  `ACCEPT`/`MODIFY`, so nothing to fix for the "avoid protein binding" guideline. (The
  aggressive blanket-REMOVE of experimental IPI annotations is the prior reviewer's
  consistent choice; not second-guessed here per the "don't overrule curators" guideline.)
- core_functions ids (GO:0004842, GO:0003684, GO:0002039) are all correctly in the
  molecular_function branch.
- No remaining terms have inconsistent actions across evidence types.

Validation after edits: `✓ Valid` (no warnings/errors).
## 2026-10-03 — source-specific reassessment

This assessment supersedes the 2026-07-22 endorsement of blanket protein-binding removal and the earlier core interpretation. All 275 machine-sourced annotation objects remain unchanged, including their term labels, evidence codes and original reference identifiers. The older file contains no structured product, isoform or NOT fields; this reassessment does not invent those fields or reinterpret their absence as proof that every experiment used the same protein product. The preserved UniProt record names eight alternative products. The current decisions are 148 ACCEPT, 88 KEEP_AS_NON_CORE, 12 MODIFY, one MARK_AS_OVER_ANNOTATED and 26 UNDECIDED, with no NEW rows. COMPLETE means every source assertion has been assessed; it does not resolve the 26 stated evidence gaps.

### Three distinct molecular mechanisms

The revised synthesis separates E3 ubiquitin ligase activity, BRCT phosphoprotein recognition and central-region DNA binding. They cooperate in repair but are not interchangeable evidence. BRCA1 engages E2 enzymes through its RING in the BRCA1–BARD1 heterodimer. [PMID:12890688](https://pubmed.ncbi.nlm.nih.gov/12890688/) reports preferential K6-linked autoubiquitination under its purified-protein conditions; [PMID:17873885](https://pubmed.ncbi.nlm.nih.gov/17873885/) explicitly shows different products with different E2 partners. K6 is therefore not asserted as a universal product, nor as the only molecular explanation of hereditary cancer predisposition.

The previous inline citation PMID:23007347 was erroneous: its protected cache and independently checked [official PubMed identity](https://pubmed.ncbi.nlm.nih.gov/23007347/) identify Erlend Hem's 2012 editorial, *Medicine is debate*. It is not the BRCA1 separation-of-function paper described in the old rationale. This was a reviewer-supplied inline error, not the machine GOA reference, and was removed without rewriting a source identifier. The appropriate modern paper is [PMID:37797621](https://pubmed.ncbi.nlm.nih.gov/37797621/) (Wang and colleagues, DOI 10.1016/j.molcel.2023.09.015). ROOT read its official indexed abstract and selected primary Results: previously used ligase-defective variants retain appreciable activity, and more stringent full-length separation-of-function variants support roles in homology-directed repair. Direct full-paper access was unsuccessful, and the one normal three-paper fetch failed DNS. That contextual reading does not create a normal cached reference or justify an unconditional claim about every tumor-suppressive mechanism.

[PMID:15125843](https://pubmed.ncbi.nlm.nih.gov/15125843/) is a BRCT–BACH1 phosphopeptide structure, not a direct DNA-binding experiment. Together with the CtIP phosphopeptide structure ([PMID:16101277](https://pubmed.ncbi.nlm.nih.gov/16101277/)) and Abraxas source evidence, it supports phosphoprotein recognition. Several original generic rows can specifically refine to phosphoserine-residue binding; the broad core describes the shared recognition mechanism without adding a redundant NEW assertion. Binding to these proteins does not confer their helicase or nuclease activity on BRCA1.

Direct DNA binding has separate support from the central BRCA1 fragments in [PMID:15571721](https://pubmed.ncbi.nlm.nih.gov/15571721/) and the already cached primary [PMID:39261729](https://pubmed.ncbi.nlm.nih.gov/39261729/) (Salunkhe and colleagues, DOI 10.1038/s41586-024-07910-2). The latter's unique main Introduction, Results and Discussion and selected purification, resection and binding Methods were read. Its reconstituted and single-molecule assays distinguish BRCA1 and BARD1 DNA-binding modules, stimulation of EXO1 and BLM–DNA2/WRN–DNA2 pathways, and BARD1-mutant cellular experiments. BRCA1 is not the helicase or nuclease. The BRCA1 fragment and intact-complex concentration responses differ; these assays are not represented as identical constructs or as proof of equivalent activity of all isoforms. Figure images and every supplementary experiment were not reanalyzed. Earlier direct-DNA and companion 2024 papers were identified by ROOT, but failed normal retrieval of those missing caches did not block use of this existing source.

### Partner identity and assay scope

The 70 original protein-binding rows were reassessed individually using exact GOA partner records: 47 remain non-core, seven are refined and 16 remain unresolved. The [published project curation instruction](../../../projects/CLINGEN_MENDELIAN.md#curation-instructions) retains supported, biologically correct generic binding when no evidence-backed specific replacement is established. This intentionally differs from the annotation-reviewer informational-exclusion recommendation; a generic term is not evidence that an interaction is false. The standing instruction does not establish unread target-pair experiments. Neither a paper title foregrounding a partner nor an absent target in an abstract is a basis for alleging curator misattribution.

Source partners matter. The generic-binding row from PMID:17873885 names BARD1, whereas the separately seeded enzyme-binding row names P61086/UBE2K. The latter supports E2 binding (GO:0031624), not E3-ligase binding. The PMID:19261748 row names Abraxas, not MERIT40. PMID:8944023 is the BARD1 discovery paper, not a BAP1 study. Nonhuman Q61188/Ezh2 and the Q96RL1-1 partner designation are preserved. Coimmunoprecipitation, proximity labeling, recruitment and purified direct binding remain distinct evidential categories.

The three self-binding removals were withdrawn to UNDECIDED. A dominant BRCA1–BARD1 heterodimer does not refute self-association. The PMID:29656893 and PMID:34591612 caches omit the target Results/tables despite their full-text flags; PMID:8944023's accessible abstract does not expose the separately curated self-assay. Within the collapsed PMID:34591612 generic row, the source explicitly reports spinophilin association, supporting non-core binding while leaving five other partner measurements unverified. This does not validate the self-binding row or certify every screen edge.

The binding consultation was authored by `/root/bloc_followup`, with a disclosed child consultation for its later 20 rows; the final author read and integrated every recommendation. Source-specific access statements are retained in reference assessments. No new quotation words came from the consultation.

### Histone reading, regulation and localization

[PMID:34321665](https://pubmed.ncbi.nlm.nih.gov/34321665/) places recognition of ubiquitin-modified histone surfaces in BARD1, while the BRCA1 RING contacts the nucleosome acidic patch and E2. Its unique main Results and Discussion were read. The unqualified BRCA1 `enables` histone-reader assertion is marked over-annotated, preserving the real reader/writer-complex biology and asking whether a qualified contribution is appropriate. This does not deny BRCA1 nucleosome contact or its catalytic role. The official [author correction](https://www.nature.com/articles/s41586-021-03881-w) adds an omitted Witus citation; its text does not retract the structural result. This correction was read as indexed official text after the direct page failed.

Non-core regulation is not automatically over-annotation. The ACCA source directly connects phosphorylated inactive ACCA binding to reduced fatty-acid synthesis ([PMID:16326698](https://pubmed.ncbi.nlm.nih.gov/16326698/)); broad electronic metabolic terms are refined to the already represented negative regulation. The endothelial paper ([PMID:23415688](https://pubmed.ncbi.nlm.nih.gov/23415688/)) supports angiogenic and ROS-related regulatory outcomes in its experimental context, while the specific TNF and death-domain-receptor assays remain uninspected. Cell-count/DNA-synthesis evidence is distinguished from individual-cell growth in PMID:10518542. Response to indole-3-methanol, stalled-fork resection and gamma-tubulin-ring-complex membership retain explicit source-specific uncertainty.

The complete primary localization passages in [PMID:21282464](https://pubmed.ncbi.nlm.nih.gov/21282464/) distinguish endogenous full-length plasma-membrane observations from EGFP-BRCT constructs, supporting a contextual membrane pool despite BRCA1's predominant nuclear role. All 55 cited Reactome summaries were read; their nucleoplasmic location assertions do not transfer another reaction participant's catalytic activity or mutant-specific defect to wild-type BRCA1. Broad inherited functions were not downgraded because of donor count, self-donation or incomplete reconstruction of a PAINT tree.

The [PMID:34552057 correction](https://www.nature.com/articles/s41420-022-01248-2) was read as indexed official publisher/PMC text. It replaces a Figure 5B flow-cytometry histogram for an irradiated knockout condition. It does not report a change to the Figure 1 coimmunoprecipitation evidence used for the ZGRF1 association. No retraction is inferred, and the corrected image was not independently reanalyzed.

### Evidence and verification limits

The audit read the cached abstracts across all 110 pre-existing PMID references, with targeted main-text reading where available; it does not claim to have read 110 complete papers. Several caches marked full text contain only Introduction/Discussion or incomplete Results. The historical Falcon document remains preserved as provenance and is not used as primary quotation evidence. All 176 existing reference identities are retained; the already available PMID:39261729 and the preserved UniProt record are added as directly used sources. No normal cache is overwritten, and the failed supplementary three-source request is not represented as a successful retrieval.

Eight short supporting quotations are exact substrings of preserved normal caches, totaling no more than 14 words from any one source. Other support is reference-only with source-specific reasons, rather than old title-only or unverifiable quotations. Normal focused schema, ontology-term, GOA and reference validation of the candidate passed with 47 generic-binding policy warnings and no errors. These warnings are the expected result of the documented task instruction. Application, rendering, append-only history and publication are separate steps and are not claimed by this scientific assessment.

## 2026-10-03 — current review clarification

This section supersedes the earlier statement that schema status COMPLETE merely means every assertion was assessed. All 275 source assertions have reviewed decisions, with 26 remaining UNDECIDED, but the schema requires COMPLETE to have no validation warnings. DRAFT is the appropriate status while the 47 supported generic-binding policy warnings and the optional unused-provider warning remain. This does not reverse the published project instruction to retain supported, biologically correct generic binding, and it does not claim that the unresolved assays have been examined.

The description now ends with the biological cancer-predisposition summary. The alternative-product and fragment transfer caution remains in the earlier notes, the UniProt reference assessment and the existing expert question; it is not a standalone biological property to append to the description.

The three core terms are unchanged. Ubiquitin protein ligase activity (GO:0061630) summarizes the BRCA1–BARD1 activity across histone and non-histone substrates, including autoubiquitination, while the accepted H2AK127-specific source annotation retains that narrower substrate result. Phosphoprotein binding (GO:0051219) covers the shared BRCT recognition chemistry, including phosphorylated ACCA whose bound residue is not resolved by the inspected abstract. The individual phosphoserine-supported source rows keep their GO:0050815 refinements. These broad core labels do not replace or withdraw the more specific source evidence, and no redundant parent/child core pair is added.

The resection-stimulation experiments in [PMID:39261729](https://pubmed.ncbi.nlm.nih.gov/39261729/) show work performed by the BRCA1 module, beyond perturbation-based necessity. The cached Results describe BRCA1 467–696 binding BLM/WRN and enhancing their resection systems; it also stimulates EXO1 at lower tested concentrations but inhibits at higher concentrations. The isolated fragments require higher concentrations than the intact heterodimer. A new expert question asks how to represent that stimulatory activity without assigning the partner enzymes' helicase or nuclease catalysis to BRCA1. No NEW term is asserted without resolving the appropriate term and comparator scope. This follow-up reread the relevant cached Results paragraphs, not figure images or every supplemental experiment.

The earlier description of [PMID:37797621](https://pubmed.ncbi.nlm.nih.gov/37797621/) as the appropriate replacement for the erroneous inline PMID:23007347 should be read more cautiously: it is a candidate corrected citation for the modern ligase separation-of-function claim. Its official identity, abstract and selected indexed Results were read, but its complete paper was not verified and no normal canonical cache was obtained. It is not added to YAML references or quoted support. The verified wrong-identifier finding for PMID:23007347 remains independent of whether this candidate replacement ultimately supports every detail of the old claim.

All annotation actions, 275 machine source objects, 178 reference identities, eight existing short quotations and three core term identities remain unchanged. No new source retrieval, interaction claim or isoform equivalence was introduced. Validation and application outcomes are recorded separately when completed; prior journal entries are preserved.

## 2026-12-19 — audit against a conjectured anuran BRCA1 loss (no annotation change)

**Outcome: no change to `BRCA1-ai-review.yaml` is warranted.** The review YAML was not edited. This
entry records the audit and its reasoning, which is the deliverable.

### The lead

A lead from the Claude Conjectures catalog (conjecture 229) proposes that three anuran lineages —
American spadefoots (Scaphiopodidae), European spadefoots (Pelobatidae) and mustache toads and kin
(Megophryidae) — have lost *BRCA1*, on the basis that frog *BRCA1* mRNA was absent from 84 sequencing
runs from those lineages while other repair-gene transcripts were present and *BRCA1* appeared in all
nine comparable runs from outgroup frogs; that genome searches found an intact gene in the parsley frog
(Pelodytidae) but not in the three lineages; and that European spadefoots still transcribe *BARD1* with
an intact RING domain. A supporting remark notes that zebrafish retain only *BARD1* and that its
annotated protein lacks the RING domain.

**A conjecture page is not literature.** It is AI-generated and not peer reviewed. Nothing from it is
quoted anywhere in the review, and no `supporting_text`, `source_defects` or reference entry derives
from it. Everything below rests on the PANTHER 19.0 release tree, `BRCA1-goa.tsv`, `BRCA1-phylo.yaml`
and NCBI queries run for this audit.

### Does the review, or the annotation set, assert a conservation the lead disputes?

No. `just phylo human BRCA1` was run for this audit (new file `BRCA1-phylo.yaml`, PANTHER 19.0,
`panther_source_last_modified` 2026-03-25). It resolves all seven IBA rows:

| term | IBD node | node taxon | leaves / species |
|---|---|---|---|
| GO:0007095 mitotic G2 DNA damage checkpoint signaling | PTN000349142 | Chordata | 25 / 20 |
| GO:0043009 chordate embryonic development | PTN000349142 | Chordata | 25 / 20 |
| GO:0000724 DSB repair via homologous recombination | PTN000349139 | Eukaryota | 155 / 73 |
| GO:0004842 ubiquitin-protein transferase activity | PTN000349139 | Eukaryota | 155 / 73 |
| GO:0031436 BRCA1-BARD1 complex | PTN000349139 | Eukaryota | 155 / 73 |
| GO:0045944 positive regulation of transcription by RNA Pol II | PTN000349139 | Eukaryota | 155 / 73 |
| GO:0070531 BRCA1-A complex | PTN000349139 | Eukaryota | 155 / 73 |

The decisive observation is about the tree's membership, not about node depth. The leaves of PTHR13763
were read directly out of the PANTHER 19.0 release bundle
(`.cache/panther_release/PANTHER19.0.sqlite`, `family.tree` for `PTHR13763`, 158 leaves). **Its only
amphibian leaves are *Xenopus laevis* (Q90X96) and *Xenopus tropicalis* (A0A6I8PS34).** There is no
Scaphiopodidae, Pelobatidae, Megophryidae or Pelodytidae leaf — no pelobatoid of any kind, and indeed
no anuran outside Pipidae.

Two consequences follow, and the second is sharper than the audit brief anticipated:

1. **No IBA row on human BRCA1 is affected.** An IBA propagates a node's assertion to the descendant
   *leaves of that tree*. A clade whose copy is gone outright contributes no leaf, so a clean
   lineage-specific loss produces no spurious IBA in this family. That is narrower than saying a loss
   can never produce one: a retained pseudogene, or a diverged paralog that still matches the family
   HMM, does contribute a leaf and can go on inheriting an assertion the organism no longer supports.
   That is precisely why PAINT carries IRD/IKR and why this repo has a `kept_under_paint_loss` check,
   and the case is conceded in "What would change the verdict" below. The claim made here is only the
   narrow one: PTHR13763 has no leaf from any of the affected clades. The human rows are reached by
   the path Eukaryota → Unikonts → Metazoa-Choanoflagellida → Eumetazoa → Bilateria → Deuterostomia →
   Chordata → Euteleostomi → Tetrapoda → Amniota → Mammalia → …, which never enters Amphibia at all.
   `paint_losses_on_path: []` is therefore correct and complete for every row: there is no missing loss
   on the human path, and none could be expected.
2. **This is not even a PAINT change request.** PAINT records a loss (IRD/IKR) *on a node of the tree*.
   Where a clade contributes no leaves there is no node to carry the annotation, so there is nothing in
   PAINT for the lead to correct. The usual honest finding — "the human annotation is unaffected; what
   this bears on is whether PAINT has recorded the loss" — does not apply here. It would only begin to
   apply if PANTHER added a pelobatoid proteome in a future release, and even then only if that
   proteome contributed a residual or pseudogenised BRCA1 sequence that the family HMM still matched.

No family-level node assessment is therefore proposed in `interpro/panther/PTHR13763/`, and no such
file is created.

### Orthology transfers (ISO / ISS / IEA)

Checked, and none spans a disputed clade. In `BRCA1-goa.tsv` the only ISS row (`GO:0005694` chromosome,
GO_REF:0000024) and the entire GO_REF:0000107 Ensembl-Compara IEA block (14 rows, including
`GO:0043009`, `GO:0001741` XY body, `GO:0060816`) transfer from a single donor, mouse
UniProtKB:P48754 / ENSMUSP00000017290. The donor set is *Mus musculus* alone. The remaining IEA rows
are InterPro2GO (IPR011364, IPR031099, IPR018957), UniProt keyword and ARBA mappings, and a
UniPathway/EC mapping, none of which is an orthology transfer with a donor clade.

### The review's own handling

All seven IBA rows carry `ACCEPT` or `KEEP_AS_NON_CORE`, so the tree-evidence requirement
(`missing_tree_evidence`, which fires on `REMOVE` and `MARK_AS_OVER_ANNOTATED`) does not apply, and no
`file:human/BRCA1/BRCA1-phylo.yaml` quotation is owed. The two conservation phrasings in the review —
"this conserved core function" and "the conserved and central function" on the `GO:0000724` IBA row —
are not disputed by the lead. A derived loss in three anuran lineages is entirely compatible with
ancestral conservation; the IBD node for that row is seeded by human BRCA1 itself together with
Arabidopsis AtBRCA1 (TAIR:locus:2133109, Q8RXD4, 17% identity over 815 aligned columns), and the lead
says nothing against a eukaryote-wide HR function. The review's existing caveats that the PAINT
ancestral-node placement "[was] not independently reconstructed" are now partly discharged by
`BRCA1-phylo.yaml` for the purposes of this audit, but no row's action turned on that, so no `reason`
text was rewritten.

### One observation noticed and deliberately not acted on

PTHR13763 is a single family containing **both** BRCA1 (`PTHR13763:SF0`, 91 leaves) and BARD1
(`PTHR13763:SF9` 44 leaves plus `PTHR13763:SF7` 4 leaves), with the root PTN008551204 a duplication
before Eukaryota. Five of the seven IBA rows, including `GO:0070531` BRCA1-A complex and `GO:0031436`
BRCA1-BARD1 complex, are asserted at PTN000349139, a Eukaryota speciation node covering 155 leaves in
73 species and 5 subfamilies — i.e. a node ancestral to both paralogues and spanning Unikonts and
Bikonts. For `GO:0031436` that is coherent (BARD1 is the other half of the complex). For `GO:0070531`
the BRCA1-A complex (ABRAXAS1–UIMC1/RAP80–BRCC3–BABAM1/2) is characterised in vertebrates, so a
Eukaryota-level placement is worth a look. That is a node-depth question about PAINT, wholly
independent of this lead, and settling it would need `just phylo-family PTHR13763` plus a judgement
across all 155 leaves. It is recorded here as a lead, not as a finding, and nothing was changed on
its account. The row is correct for human BRCA1 either way.

### Independent check of the lineage claim: consistent with, not confirmation of

NCBI Gene and Assembly were queried directly (E-utilities, 2026-12-19). Positive controls confirm the
queries return hits, which matters because a malformed query returns a confident false absence:

- `BRCA1[gene] AND Anura[orgn]` → **30** records, one each across 30 species including *Ascaphus truei*
  (sister lineage to all other frogs), *Bombina bombina*, both *Xenopus*, and many neobatrachians.
  BRCA1 was therefore present in the anuran ancestor, so any pelobatoid absence is a derived loss —
  the direction the lead claims.
- *Spea bombifrons* (Scaphiopodidae): 42,959 annotated genes, **0** BRCA1 records.
- *Pelobates fuscus* (Pelobatidae): ~50,000 annotated genes and ~35,000 proteins, **0** BRCA1 records
  but a BARD1 record (GeneID 134571577, "BRCA1 associated RING domain 1"). This matches the lead's
  BARD1-without-BRCA1 pattern for European spadefoots.
- *Danio rerio*: **2** bard1 records, **0** brca1 — matching the lead's zebrafish remark. Consistent
  with this, PTHR13763 contains **no zebrafish leaf at all**, neither brca1 nor bard1; a bard1 whose
  annotated protein lacks the RING domain would plausibly fall below the family HMM threshold, though
  this audit cannot show that is the reason.

**But the check cannot carry the claim.** NCBI Gene symbol presence measures annotation and
nomenclature coverage, not gene presence. *Spea bombifrons* also has 0 *bard1* records despite having
43,000 annotated genes, and *Pelodytes punctatus* — the parsley frog, which the lead says retains an
intact gene — has no NCBI Gene records whatever, so the query cannot even test the lead's own internal
control. A fast-evolving gene missed by an annotation pipeline is a well-known failure mode and would
look identical. Verdict: **directionally consistent, unverified.** Confirming it would need direct
tblastn of the human and *Xenopus* BRCA1 proteins against the pelobatoid assemblies (30 are available
for Pelobatoidea) plus synteny around the expected locus, which this audit did not do and which no
annotation in this review depends on.

### What would change the verdict

Only two things. (a) PANTHER adding a pelobatoid proteome in a future release *and* that proteome
contributing a BRCA1-family leaf — then a PAINT IRD/IKR request would become the right mechanism, in
`interpro/panther/PTHR13763/PTHR13763-review.yaml` with `proposed_action: ADD_IRD` or `ADD_IKR`. (b) A
peer-reviewed genome paper establishing the loss, which would belong in this gene's references only if
it bore on human BRCA1 function, which a frog gene loss does not. Neither is the case today.

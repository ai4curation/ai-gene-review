# Casp1 (mouse, UniProt P29452) — review notes

Curation journal for `Casp1-ai-review.yaml`. Status DRAFT. All 166 GOA rows reviewed, covering 74
distinct GO terms; every row carries its own review block, and rows sharing a term share a verdict.

## What the gene is

Caspase-1, the 402-residue inflammatory cysteine protease of peptidase family C14A (originally
interleukin-1 beta converting enzyme), is the enzymatic core of the inflammasome. The zymogen is an
N-terminal CARD (1-91) followed by the p20 and p10 catalytic subunits; the active enzyme is a
heterotetramer of two p20-p10 heterodimers [source: file:mouse/Casp1/Casp1-uniprot.txt "Heterotetramer that consists of two anti-parallel arranged heterodimers, each one formed by a 20 kDa (Caspase-1 subunit p20) and a 10 kDa (Caspase-1 subunit p10) subunit"]. Cytosolic sensors — NLRP1b, NLRP3, NAIP-NLRC4,
AIM2 and pyrin — assemble with the adaptor ASC (Pycard) into specks that recruit the zymogen through
CARD-CARD contacts and trigger proximity-induced self-cleavage [source: PMID:21147462 "Synthesized as a proprotein, Caspase-1 undergoes autoproteolysis within multiprotein complexes called inflammasomes."].
NLRP1 needs no ASC, carrying its own C-terminal CARD [source: PMID:28263976 "NLRP1 contains a C-terminal CARD domain that facilitates direct caspase-1 activation via CARD-CARD interaction"].

The enzyme requires Asp at P1 with a preferred Tyr-Val-Ala-Asp site
[source: file:mouse/Casp1/Casp1-uniprot.txt "Strict requirement for an Asp residue at position P1 and has a preferred cleavage sequence of Tyr-Val-Ala-Asp-|-."] and has two principal substrate classes: the
precursors of interleukin-1 beta and interleukin-18, and gasdermin-D, whose cleavage releases the
pore-forming N-terminal fragment that executes pyroptosis [source: PMID:26611636 "GSDMD is a substrate of caspase-1 and we showed its cleavage at the predicted site during inflammasome activation and that this cleavage was required for pyroptosis and IL-1β secretion."]. Secondary substrates recorded here:
caspase-7 (which activates acid sphingomyelinase and helps reseal gasdermin pores in extruding
intestinal epithelium), the intracellular decoy receptor IL-1R2 (whose degradation licenses
pro-IL-1 alpha [source: PMID:23395675 "activated caspase-1 before necrosis, which degraded and dissociated IL-1R2 from pro-IL-1α"]) and CGAS during DNA virus infection.

## Sources read

- `Casp1-uniprot.txt` (P29452): FUNCTION, CATALYTIC ACTIVITY, ACTIVITY REGULATION, SUBUNIT,
  INTERACTION, SUBCELLULAR LOCATION, TISSUE SPECIFICITY, DOMAIN, PTM (autocatalytic processing),
  DISRUPTION PHENOTYPE, SIMILARITY and the CARD, active-site and chain features. DE, keyword and
  `DR GO` lines are not cited as support anywhere in the review.
- `publications/PMID_*.md` for all 41 PMIDs cited by GOA rows, restored from git for validation
  (`git cat-file -e HEAD:publications/PMID_<n>.md`, then `git show`, since the sparse checkout hides
  the directory). Each `reference_review` states whether the cached entry is abstract-only; where a
  curator read a full text we could not, the row is deferred to rather than overruled.
- `Casp1-goa.tsv`, the 166 rows under review, as the inventory this review must cover.
- Every `TOO_GENERAL` call names, in its `reason`, the more specific term asserted elsewhere in this
  review that subsumes it, and every propagated row's `reason` names the donor evidence it was traced
  to. This file is a journal written at the end of the review; the earlier pass that wrote the row
  verdicts did not record which queries it ran, so the ancestry and donor-set claims in the reasons
  should be read as that pass's, re-checked here only against the review's own internal consistency
  (all rows sharing a term share a verdict; no `TOO_GENERAL` term lacks an asserted descendant).
- The human ortholog reviews at HEAD (`genes/human/CASP1`, `CASP4`, `CASP5`, `GSDMD`, `GSDME`,
  `PYCARD`, `NLRP3`) were consulted for consistency of verdicts on shared terms across this batch.

## Limits of this review

- **No provider deep research.** There is no `Casp1-deep-research-*.md` and none was generated;
  everything here comes from the cached publications, the UniProt record and QuickGO.
- **No PANTHER tree.** `data.pantherdb.org` is blocked, so `just phylo mouse Casp1` was not run and no
  `Casp1-phylo.yaml` exists. All seven IBA rows are ACCEPTed or kept, so no tree evidence was required;
  but the PAINT node placements behind GO_REF:0000033 were not inspected and no node placement is
  asserted here.
- **reactome.org is blocked and no cached entry exists** for `Reactome:R-MMU-877388`, the event behind
  the TAS cytosol row, so its `TODO: Fetch title` stub could not be filled and its `reference_review`
  is `UNVERIFIED`. The cytosolic localisation it asserts is independently supported by direct mouse
  assay, so nothing turns on it.
- **MGI's website is blocked**, so MGI allele pages behind WITH/FROM identifiers were not read.
- **The 129-strain caveat.** The originally published `Casp1`-null line was made in 129 cells and also
  lacks functional caspase-11, so early mouse phenotypes attributed to caspase-1 may belong to either
  enzyme. Reasons that rest on such papers say so rather than treating the phenotype as settled.
- Mouse `Nlrp3` and the `Aim2` genes are being reviewed in parallel by another worker; those folders
  were not touched.

## Action summary

| Action | Rows | Terms |
|---|---|---|
| ACCEPT | 78 | 25 |
| KEEP_AS_NON_CORE | 34 | 25 |
| TOO_GENERAL | 20 | 6 |
| REMOVE | 15 | 2 |
| MARK_AS_OVER_ANNOTATED | 10 | 10 |
| MODIFY | 8 | 5 |
| UNDECIDED | 1 | 1 |

Evidence codes across the 166 rows: ISO 61, IDA 29, NAS 19, IMP 14, IPI 14, IEA 13, IBA 7, ISS 7,
TAS 2. The ISO majority is MGI and automated mouse-rat orthology; each such row's reason names the
donor evidence it was traced to.

### The calls worth explaining

- **REMOVE (15 rows, 2 terms).** Fourteen are bare `GO:0005515` protein binding, removed under the
  sanctioned protein-binding policy, each naming its partner and what the interaction is: the adaptor
  ASC/Pycard (five rows), NLRC4 (two), NLRP3, the three leukocyte elastase inhibitors Serpinb1a,
  Serpinb1b and Serpinb1c, Cebpb, and the bacterial translocon proteins Salmonella SipB and Shigella
  IpaB. No interaction is called into question by the removal; the CARD-CARD contacts that matter are
  carried by `GO:0050700` CARD domain binding, which is a core function here.
  The fifteenth is `GO:0070212`, an obsolete protein poly-ADP-ribosylation term reaching mouse by MGI
  orthology from a donor annotation the human set no longer carries.
- **MODIFY (8 rows, 5 terms).** Four `GO:0002221` pattern recognition receptor signaling pathway rows
  (NAS) are refined to the specific inflammasome pathway terms the same statements support;
  `GO:0008233` peptidase activity (IDA), `GO:0008234` cysteine-type peptidase activity (IEA) and
  `GO:0004175` endopeptidase activity (ISO) are refined to `GO:0004197` cysteine-type endopeptidase
  activity, the activity this review accepts and makes a core function; and `GO:0097300` programmed
  necrotic cell death (IDA) is moved laterally to `GO:0141201` pyroptotic cell death, which is what
  the assay actually shows. That last one is a sibling move, not a refinement — see the question
  raised below about migrating pre-pyroptosis necrotic-death rows on inflammatory caspases
  systematically.
- **MARK_AS_OVER_ANNOTATED (10 rows, 10 terms).** The pattern is consistent: making a ligand is not
  participating in the receptor's pathway, and a downstream consequence of pyroptosis is not an
  activity of the protease.
  - *Ligand production conflated with receptor signalling.* `GO:0070498` interleukin-1-mediated
    signaling pathway and `GO:0035655` interleukin-18-mediated signaling pathway (both ISO): caspase-1
    makes the ligands; the pathway terms belong to the receptors and their adaptors. The positive
    regulation of cytokine production terms carry the real claim and are accepted.
  - *Downstream of the chemistry.* `GO:0046513` ceramide biosynthetic process and `GO:0030163` protein
    catabolic process (ISO): the ceramide is made by acid sphingomyelinase, two steps downstream
    through caspase-7, and bulk protein catabolism is not what a site-specific Asp-directed protease
    does.
  - *Consequences of pore formation, not protease activity.* `GO:0051882` mitochondrial depolarization
    and `GO:0060081` membrane hyperpolarization (both IMP, both from the anthrax-lethal-toxin paper
    PMID:23028046, whose abstract reports hyperpolarization only).
  - *Localisation that the row's own evidence does not establish.* `GO:0005739` mitochondrion (IEA) and
    `GO:0005874` microtubule (NAS).
  - *Upstream regulation read as participation.* `GO:0000122` negative regulation of transcription by
    RNA polymerase II (ISO) and `GO:0007231` osmosensory signaling pathway (NAS).
- **UNDECIDED (1 row).** `GO:1903265` positive regulation of tumor necrosis factor-mediated signaling
  pathway (ISO): the donor evidence could not be read and nothing in the cached material settles
  whether caspase-1 regulates TNF receptor signalling or merely co-occurs with it.
- **IBA rows.** PANTHER data is unreachable, so no IBA row is overruled. The seven IBA rows are
  accepted or kept as non-core, and no PAINT node placement is asserted anywhere in this review.
- **Cytoplasm.** Cytoplasm rows are handled under `projects/CYTOPLASM.md`: the review asserts
  `GO:0005829` cytosol on direct mouse evidence, so the propagated cytoplasm rows are `TOO_GENERAL`
  rather than MODIFY (a propagated row stops at cytoplasm by construction). Cytosol, not cytoplasm,
  is what `core_functions.locations` names.
- **No source defects filed.** Several rows raise queries about donor annotations that the human set
  has since retired, but none met the depth bar for a confident wrong-gene or wrong-reference claim,
  so they are recorded as `suggested_questions` instead.

## Core functions

Three, all located in the cytosol:

1. `GO:0004197` cysteine-type endopeptidase activity — proteolytic maturation of the interleukin-1
   family cytokines, `in_complex` `GO:0061702` canonical inflammasome complex, feeding `GO:0140447`,
   `GO:0140448`, `GO:0032731`, `GO:0032741` and `GO:0032730`.
2. `GO:0004197` cysteine-type endopeptidase activity — cleavage of gasdermin-D, feeding `GO:0070269`,
   `GO:0141201`, `GO:0042742` and `GO:0050729`. Separated from the first because an
   autoproteolysis-defective caspase-1 still kills rapidly while processing cytokines poorly.
3. `GO:0050700` CARD domain binding — entry into inflammasomes and proximity-induced autoprocessing,
   `in_complex` `GO:0061702`, feeding `GO:0016540` protein autoprocessing. This is the step at which
   every upstream sensor converges on the same protease.

## Validation

`just validate mouse Casp1` passes (`✓ Valid`, the only two warnings being the environment's
`UV_NATIVE_TLS` deprecation notices from the two sub-validators), and
`python -m ai_gene_review.validation.quote_check genes/mouse/Casp1/Casp1-ai-review.yaml` reports
**422 quotes verified, 0 not found**. `just backfill-record-sections genes/mouse/Casp1` reports
nothing to add (all 103 UniProt quote items already carry `record_section`; 0 mismatched, 0
unplaceable, 3 matching text in more than one section).

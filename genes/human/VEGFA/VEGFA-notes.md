# VEGFA Notes - ISOFORMS Project

## Key Isoform Biology

VEGFA has **17 named isoforms** from alternative splicing, representing extreme diversity in isoform function.

### Major Isoforms by Length

| Isoform | UniProt ID | Length | Heparin Binding | Matrix Bound | Key Feature |
|---------|------------|--------|-----------------|--------------|-------------|
| VEGF206 | P15692-1 | 206 AA | Strong | Yes | Longest, matrix-bound |
| VEGF189 | P15692-2 | 189 AA | Strong | Yes | Matrix-bound |
| VEGF165 | P15692-4 | 165 AA | Moderate | Intermediate | Canonical "VEGF" |
| VEGF121 | P15692-9 | 121 AA | None | No | Freely diffusible |
| **VEGF165B** | P15692-8 | 165 AA | ? | ? | **ANTI-ANGIOGENIC** |

### Critical Isoform Difference: VEGF165 vs VEGF165B

UniProt explicitly states for VEGF165B:
> "Binds to the KDR receptor but does not activate downstream signaling pathways, does not activate angiogenesis and inhibits tumor growth" [PMID:15520188]

This means:
- **VEGF165**: Pro-angiogenic, promotes tumor growth
- **VEGF165B**: Anti-angiogenic, inhibits tumor growth

Same length (165 AA), same receptor binding, but **opposite biological effects**!

### Heparin Binding and Matrix Association

The longer isoforms (VEGF189, VEGF206) contain heparin-binding domains and remain matrix-bound, creating:
- **Steep gradients** - important for vessel sprouting
- **Localized signaling** - concentrated at source

The shorter isoform (VEGF121) lacks heparin binding:
- **Freely diffusible** - spreads through tissue
- **Broad signaling** - less directional

## GOA Annotation Status

- **267 total annotations**
- **NO isoform-specific annotations** (no P15692-X identifiers)
- Likely conflates pro-angiogenic (most isoforms) with anti-angiogenic (VEGF165B) functions

## Expected Annotation Issues

1. **Angiogenesis annotations** - should specify which isoforms
2. **"Positive regulation of angiogenesis"** - NOT true for VEGF165B
3. **VEGFR binding** - all isoforms bind, but different downstream effects

## Key References

- PMID:15520188 - VEGF165B anti-angiogenic properties
- Original VEGF papers describing isoform differences

## 2026-11-06 ORGANELLES ER batch 4 (endoplasmic reticulum rows)

- Row: GO:0005783 IEA (GO_REF:0000044, SL-0095). Kept KEEP_AS_NON_CORE; summary and reason rewritten, quotes added.
- Source: UniProt "[Isoform L-VEGF189]: Endoplasmic reticulum {ECO:0000269|PubMed:11731620}" (with Golgi). The other isoform lines (VEGF121, VEGF165, VEGF189) say Secreted. The displayed sequence (P15692-13) is L-VEGF189, so the row is not on the wrong isoform, and no source_defects entry was made.
- PMID:11731620 (Huez et al. 2001) was fetched and is abstract-only. In transfected COS-7 cells: [source: PMID:11731620 "The AUG-initiated form and the COOH cleavage product of the L-VEGF are both secreted. In contrast, the large isoform and its NH2 fragment present an intracellular localization."] The abstract does not name the ER.
- Decision: KEEP_AS_NON_CORE on curator deference (curated line from an unread full text). MARK_AS_OVER_ANNOTATED is the close alternative: overexpression data, and the classical isoforms only transit the ER. No lumen row: VEGFA is a secreted protein with no retention signal.

## 2026-11-19 ORGANELLES Golgi batch 4 (Golgi apparatus rows)

- Row: GO:0005794 IEA (GO_REF:0000044, SL-0132), located_in. Stays KEEP_AS_NON_CORE; reason rewritten. No sub-compartment row. Not is_active_in.
- Source of the mapping: UniProt "[Isoform L-VEGF189]: Endoplasmic reticulum {ECO:0000269|PubMed:11731620}. Golgi apparatus {ECO:0000269|PubMed:11731620}". Huez et al. 2001 (PMID:11731620) is abstract-only and does not name the Golgi [source: PMID:11731620 "In contrast, the large isoform and its NH2 fragment present an intracellular localization."]; kept on curator deference, matching the ER row (2026-11-06). L-VEGF189 is the displayed isoform, so no isoform source defect.
- Second, readable line: Guzman-Hernandez et al. 2014 (PMID:24501421, PMC3967971, DOI 10.1091/mbc.E13-07-0418), fetched into the cache with full text. Tagged VEGF165 at low expression in COS-7 cells and HUVECs shows Golgi localization beside a punctate outer-surface signal [source: PMID:24501421 "Cells expressing low levels of VEGF165-GFP showed a strong signal associated with the plasma membrane but also showed clear Golgi localization."]; Sar1/Arf1 mutants and brefeldin A block secretion and retain it in the ER. No Golgi marker is named in the text, so this is biosynthetic transit of an overexpressed tagged protein, not residence.
- Transit is not residence: non-core; MARK_AS_OVER_ANNOTATED is the close alternative. Soluble signal-peptide protein with no Golgi retention, so no Golgi lumen row.

## 2026-12-05 LIGANDS_IN_SIGNALING decision 4 (VEGF-family reconciliation)

Receptor-specific binding rows (VEGF receptor binding GO:0005172 and its VEGFR-1/2/3 children, and IPI protein-binding rows recording a VEGFR partner) are MODIFY to receptor ligand activity (GO:0048018), per decision 4 of projects/LIGANDS_IN_SIGNALING.md: binding evidence supports the ligand activity, while the more specific growth factor activity (GO:0008083) keeps its own rows. The GO:0048018 rows previously marked TOO_GENERAL are ACCEPT: it is the decision-4 ligand term and is informative on its own (maintainer ruling 2026-11-14). IBA MODIFY rows carry a propagation_review: the VEGF-family PAINT node places receptor engagement correctly; only the term is wrong.

The VEGF-receptor-binding core function is merged into the growth factor activity core function, which now carries VEGFR signaling and positive regulation of angiogenesis too. The protein-binding IPI rows (neuropilin and VEGFR2 studies) keep their earlier MARK_AS_OVER_ANNOTATED verdict; whether those recording a VEGFR partner should also become receptor ligand activity is left for a later pass.

VEGFR-1 identity (raised in review of the batch-4 PR). Turning the VEGFR-1 binding rows into receptor ligand activity drops the receptor's name from VEGFA's MF rows, and VEGFA has no VEGFR-1 signaling row (GO:0036323) to keep it. That is deliberate. PGF and VEGFB got a NEW GO:0036323 row because a cached paper shows each ligand activating VEGFR-1 signaling (PMID:9467961, PMID:9751730). For VEGFA, the cached VEGFR-1 papers show binding (PMID:1312256, PMID:9393862) or a constitutively phosphorylated overexpressed receptor (PMID:11513746), not VEGF-A-induced VEGFR-1 signaling. VEGFR-1 is also mainly a decoy and regulatory receptor for VEGF-A. The monocyte and macrophage rows that say "via VEGFR1" rest on review-level statements. So a VEGFA GO:0036323 row waits for a primary paper on ligand-induced VEGFR-1 signaling in monocytes or endothelial cells. Meanwhile the VEGFA–VEGFR-1 pairing is still recorded in the vegfr_signaling module (the FLT1 receptor annoton in the ligand-engagement step). The Reactome event R-HSA-194311 (VEGF ligands binding VEGFR-1) keeps it only as provenance: the GO term on that row is extracellular region, not a receptor claim.

## 2026-12-06 LIGANDS_IN_SIGNALING batch 5: protein-binding rows

Batch 4 left the protein-binding (GO:0005515) IPI rows for later. Each now carries its GOA partners in supporting_entities.

- Rows whose partner is a VEGF receptor are MODIFY to receptor ligand activity (GO:0048018), as for PGF and VEGFC in batch 4. The receptor is FLT1 (VEGFR-1), KDR (VEGFR-2) or neuropilin-1 (NRP1). These are PMID:9393862, PMID:10543948, PMID:16763549, PMID:17222790, PMID:20660291, PMID:21653826, PMID:23374253, PMID:23583373, PMID:25825981 and PMID:33961781. Neuropilin-1 counts as a receptor here because VEGF-A initiates neuropilin signaling (the VEGF-activated neuropilin signaling pathway row is accepted). Each row quotes the UniProt CC INTERACTION line for its receptor. One row (PMID:25825981) also names basigin isoform 2, a VEGFR-2 co-receptor; that interaction is not covered by the ligand term and stays in the partner list.
- The two rows whose partner is neither a receptor nor a co-receptor are REMOVE under the protein-binding policy, which removes bare protein binding as uninformative. They are DEspR/DEAR (UniProtKB:B0L3A2, reviewed as FBXW7-AS1; PMID:17446437, whose title names ATP1A1, not the partner) and multimerin-2 (PMID:22020326). DEspR is reported to bind the VEGF-A signal peptide but not mature VEGF-A, and its receptor role is disputed, so it is not a decision-4 partner. Before, they were MARK_AS_OVER_ANNOTATED, an action the policy excludes for GO:0005515.
- The ten receptor rows land on GO:0048018, the parent of the accepted core MF GO:0008083 growth factor activity. This is intended: each row's own evidence is binding to a receptor, which supports receptor ligand activity but not the growth factor child.

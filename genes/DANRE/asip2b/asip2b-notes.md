# Curation Notes for Zebrafish `asip2b` / `agrp2` (`UniProtKB:J3JQX9`)

## 1. Provider, Nomenclature & MOD Policy Note
- Per `AGENTS.md` and `projects/MOD_DESCRIPTIONS.md`, `mod_description_deep_research` is skipped for `DANRE` (ZFIN has no hand-written narrative gene descriptions), and Affinage deep research is run for human genes only.
- **Nomenclature**: Official UniProt (`J3JQX9`) and current ZFIN (`ZDB-GENE-150212-1`) symbol is **`asip2b`**, with primary literature aliases **`agrp2` / `AgRP2`** (`PMID:20980662`, `PMID:31178320`) and clone alias `si:dkey-222f8.3`. Phylogenetically in PANTHER 19.0, `J3JQX9` (`PTN002703184`) defines **`PTHR16551:SF5`** (*AGOUTI-RELATED PEPTIDE 2*, clade `PTN002703183`), arising via the neopterygian duplication node `PTN002703182` sister to teleost `agrpa` (`SF4`).

## 2. Sequence Architecture & Evolutionary Subfunctionalization (`PANTHER:PTHR16551:SF5`)
- **Precursor & C-Terminal ICK Scaffold**: 136 aa (`J3JQX9`, sequence version 1); predicted signal peptide `1-22`, conserving all ten cysteines of the five-disulfide `ICK` knot (`Cys93-Cys132`) and displaying a conservative **`Arg117-Leu118-Phe119` (`RLF`)** active-loop tripeptide within `Cys116-Cys123` (`Phe->Leu` at the middle position relative to `RFF` in `SF1`/`SF4`) that binds and competitively antagonizes zebrafish `Mc1r` and `Mc4r` (`PMID:20980662`, `PMID:31178320`).
- **CRISPR Resolution of Morpholino Artifacts & Subfunctionalization (`PMID:31178320` vs `PMID:20980662`)**:
  - Pioneer morpholino knockdown experiments (`PMID:20980662`) reported impaired white-background melanosome contraction (`GO:0043473` x2 `IMP` on `ZDB-MRPHLNO-150212-5` and `-6`).
  - Shainer et al. (`PMID:31178320`) generated germline `agrp2` (`asip2b`) CRISPR knockouts (`ZFIN:ZDB-GENO-200602-2`) and targeted pineal `AgRP2`-cell ablations, proving:
    1. **`asip2b` is NOT required for white-background melanosome aggregation** (normal white-background aggregation in `agrp2` KOs and intact background adaptation after `AgRP2` cell ablation, though `agrp2` KOs show a modestly larger pigment coverage area after prolonged black-background exposure) -> both morpholino `GO:0043473` rows are marked `MARK_AS_OVER_ANNOTATED` with `SUSPECTED`/`CHECK` `ZFIN` `source_defects` (`PMID:20980662` white-background requirement marked `OVERTURNED` while in vitro `Mc1r`/`Mc4r` pharmacology stands).
    2. **`asip2b` is NOT required for feeding behavior** (`NOT | GO:0007631` `IMP` -> `ACCEPT`, whereas paralogous `agrpa` knockout reduces food intake) -> directly refutes unpruned PAINT feeding `IBA`s `GO:0008343` and `GO:2000253` propagated across `PTN002703182` (`REMOVE` with `asip2b-phylo.yaml` and `PTHR16551-tree-nodes.yaml` evidence; recommend `ADD_IRD` at `PTN002703183`).
    3. **Pre-optic `asip2b` neurons project to the pituitary vasculature and act via the circulation on `mc1r`/`mc4r`-expressing interrenal tissue to suppress basal and stress-evoked cortisol secretion** (`GO:0051463` `IMP` -> `ACCEPT`).

## 3. Reconciled Annotation Action Summary (`asip2b-ai-review.yaml`)
- **Total reviewed entries**: `16` (`14` existing GOA rows + `2` `NEW` rows):
  - `ACCEPT`: `7` (`GO:0005576` x2, `GO:0007218` x1, `NOT | GO:0007631` x1, `GO:0051463` x1, `GO:0070996` x2)
  - `KEEP_AS_NON_CORE`: `2` (`GO:0005184` IBA, `GO:0009755` IEA)
  - `TOO_GENERAL`: `1` (`GO:0005102` IEA)
  - `MARK_AS_OVER_ANNOTATED`: `2` (`GO:0043473` x2 morpholino IMPs whose white-background aggregation defect was not reproduced in germline CRISPR knockouts)
  - `REMOVE`: `2` (`GO:0008343` PAINT IBA; `GO:2000253` PAINT IBA)
  - `NEW`: `2` (`GO:0048019` `receptor antagonist activity` `IDA`; `GO:0031782` `type 4 melanocortin receptor binding` `IDA` from `PMID:20980662` / ref `[36]` in `PMID:31178320`)

## Re-review of REMOVE / MARK_AS_OVER_ANNOTATED calls (2026-12-26)

Part of a sweep over the DANRE reviews with the most REMOVE and MARK_AS_OVER_ANNOTATED actions, re-checking each call against the primary sources.

All four calls upheld; two reasons made more precise and the description corrected.

- The two feeding REMOVE rows (GO:0008343 adult feeding behavior, GO:2000253 positive regulation of feeding behavior) rest on PMID:31178320, whose food-consumption assays were all done on **8 dpf larvae** (paramecia counts, Figure 1J; the AgRP1-neuron ablation comparison is likewise at 8 dpf). The paper mentions adults only for transgenic lines and skull imaging. The review's `description` claimed the knockout shows asip2b is dispensable for "larval and adult feeding behavior"; corrected to larval.
- The removals still stand, but for the reasons now written: ZFIN's own experimental NOT row on the parent term (GO:0007631, IMP, PMID:31178320) plus the tree, where the GO:0008343 seeds are two rodent genes at 25% identity sitting in a Murinae clade seven steps below the PAINT node with asip2b outside it, and the GO:2000253 seed nearest asip2b is agrpa, the paralog that kept the orexigenic function. A null result in larvae is weak evidence on its own, so it is not what carries the call.
- Both CONFIRMED/DELETE_ROW source defects keep their confidence, which rests on the PAINT tree structure and the resource's own negative row rather than on the null result, but their explanations now state the age at which feeding was measured.
- The two GO:0043473 pigmentation MARK rows are upheld as written: germline knockouts aggregate melanosomes normally on a white background and AgRP2-cell ablation leaves background adaptation intact, while knockouts do show larger pigment coverage after prolonged black-background exposure, so the term survives but the morphant white-background claim does not.

## PR review response (2026-12-29)

- The `GO:0008343` source defect kept `confidence: CONFIRMED` while this review had just established that the feeding measurements were made at 8 dpf. ZFIN's NOT row for the parent term rests on that same larval measurement, so it is not an independent leg: the two cited supports were one. Downgraded to `PROBABLE` for the adult stage, with the request now resting on the seed scope of the PAINT node. The `GO:2000253` request keeps `CONFIRMED`, since that term carries no stage qualifier and the larval measurement speaks to it directly.

### Follow-up (same day)

- The `GO:0008343` reason still described the removal as resting on "ZFIN's own negative row and the tree", the two-legged framing that the defect explanation had just retired. Rewritten so both say the same thing: the negative row rests on the same 8 dpf measurement, so the tree carries the adult-term removal alone.
- `publications/PMID_8396929.md` (cloning of a novel human melanocortin receptor) was read while checking the melanocortin-receptor claims in this review's description. It is cached but not cited: the receptor pharmacology it reports is human MC1R, not the zebrafish Mc1r/Mc4r antagonism at issue here.

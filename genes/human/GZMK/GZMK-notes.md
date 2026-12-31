# GZMK (human, UniProt P49863) — review notes

Curation journal for `GZMK-ai-review.yaml`. Status DRAFT. Reviewed 2026-12-22. All 37 GOA rows reviewed;
rows sharing a term share a verdict. No NEW rows.

## What the gene is

- Granzyme K, tryptase-like granzyme, constitutively secreted by CD8+ T cells [source: PMID:39914456 "Strikingly, unstimulated CD8+ T cells constitutively secreted GZMK"].
- Initiates the GZMK complement pathway [source: PMID:39914456 "Here, we show that GZMK can activate the complement cascade by cleaving the C2 and C4 proteins."] [source: PMID:39814882 "We find that GZMK cleaves many complement components, including C2, C3, C4 and C5, that collectively contribute to the activation of the complement cascade."], bound
  to host membranes by heparan sulfate [source: PMID:39914456 "GZMK binds plasma membranes via interactions with heparan sulfate glycosaminoglycans (HSGAGs), where it cleaves C4 and C2 to generate C4b and C2b."].
- PAR1/PAR2 cleavage [PMID:35881628], LPS binding [source: PMID:24711407 "Here, we show that granzyme K (GrK) binds to Gram-negative bacteria and their cell-wall component lipopolysaccharide (LPS)."], BID cleavage [PMID:17308307].

## Sources read

- `GZMK-uniprot.txt`: FUNCTION, ACTIVITY REGULATION, SUBCELLULAR LOCATION, TISSUE SPECIFICITY, CAUTION (C3/C5
  cleavage probably indirect).
- All 11 GOA PMIDs, in the working tree. Full text cached for 24711407, 32296183, 35881628, 39614076, 39814882 and
  39914456. PMID:39914456 full text searched for microbes/pathogens and heparan sulfate: all binding experiments use
  host cells (HUVECs, lymphocytes, monocytes); no microbial surface is studied.
- QuickGO: GO:0038187 definition (combining with a PAMP); GO:0031638 is_a proteolysis.

## PubMed searches (MCP)

- `granzyme K heparan sulfate binding` → 5 hits (18772390, 16280358, 8419181, 15528317, 15914196); none cached,
  none quoted.

## Decisions

- Serine-type endopeptidase activity (IBA, 5 IDA, IEA): ACCEPT, core. Serine-type peptidase activity (TAS):
  MODIFY → GO:0004252 (described as a tryptase).
- Complement activation, GZMK pathway (2 IDA, IEA) and zymogen activation (2 IDA, C2 activation): ACCEPT, core.
- Glycosaminoglycan binding (IDA): ACCEPT, core (heparan sulfate tethering).
- Extracellular region (4 rows) and cell surface (2 EXP, IEA): ACCEPT.
- Proteolysis (IEA) and protein maturation (IBA, 2 IDA): TOO_GENERAL (zymogen activation accepted).
- Positive regulation of inflammatory response (4 IDA, IEA), opsonization, cytochrome c release, granzyme death
  pathway (IBA), symbiont cell surface (2 IDA): KEEP_AS_NON_CORE.
- Pattern recognition receptor activity (IDA, PMID:39914456): MARK_AS_OVER_ANNOTATED, PROBABLE WRONG_TERM query
  to UniProt: heparan sulfate on host cells is not a PAMP.
- Symbiont cell surface (IDA, PMID:39914456): kept non-core (claim true from PMID:24711407) but queried as
  WRONG_TERM (paper shows host cell surface). UniProt's FUNCTION text says "pathogen surface"; flagged in the
  explanation and as a suggested question.
- Protein binding (IPI, TMBIM6, HuRI): REMOVE.

## Limits

- No provider deep research; PANTHER data unreachable, so `just phylo` not run and no IBA overruled.
- Extended data figures of PMID:39914456 not visible in the cache.

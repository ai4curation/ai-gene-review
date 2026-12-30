# FCN1 (human, UniProt O00602) — review notes

Curation journal for `FCN1-ai-review.yaml`. Status DRAFT. Reviewed 2026-12-22. All 45 GOA rows reviewed;
rows sharing a term share a verdict. No NEW rows.

## What the gene is

- Ficolin-1 (M-ficolin) is a granule-stored, secreted lectin of monocytes and neutrophils that forms MASP
  complexes and activates the lectin pathway [source: PMID:16116205 "M-ficolin-MASP complexes activated complement on N-acetylglucosamine (GlcNAc)-coated microplates in a C4 deposition assay."] [source: PMID:16116205 "M-ficolin was localized in secretory granules in the cytoplasm of neutrophils, monocytes, and type II alveolar epithelial cells in lung."].
- Carbohydrate specificity: sialic acids [source: PMID:20032467 "M-ficolin bound preferentially to 9-O-acetylated 2-6-linked sialic acid derivatives and to various glycans containing sialic acid engaged in a 2-3 linkage."].
- Tethered to leukocyte surfaces by sialic acid [source: PMID:20400674 "Ficolin-1 is tethered to the cell surface of these cells through its fibrinogen-like domain, and the ligand involved in the binding of Ficolin-1 is shown to be sialic acid."] and docked on FFAR2/GPR43, signalling to IL-8 [source: PMID:21037097 "On encountering microbial invaders, the M-ficolin-GPCR43 complex activates the NF-κB cascade to upregulate IL-8 production."].

## Sources read

- `FCN1-uniprot.txt`: FUNCTION, SUBUNIT, SUBCELLULAR LOCATION (secreted; cell surface of monocytes,
  granulocytes and pathogens), DOMAIN, TISSUE SPECIFICITY.
- All 9 GOA PMIDs, in the working tree. Full text cached for PMID:19632990 and PMID:22851708 only.
  PMID:22851708 (an H-ficolin paper) was searched in full text: it reports that "M-ficolin had a similar effect
  (figure 8C)" with PTX3 against influenza A, which supports the FCN1 symbiont-invasion row as a minor finding.
- Reactome cached R-HSA-166726, 166753, 166792, 6798748, 6800434 (titles from `display_name`); R-HSA-2855125
  not cached and reactome.org blocked, title left as placeholder.
- QuickGO: definitions of GO:0038187, GO:0046597, GO:0003823, GO:0002752, GO:0034394, GO:1905370, GO:1903028;
  ancestors of GO:0033691 (is_a GO:0097367 carbohydrate derivative binding, hence TOO_GENERAL on that term).

## PubMed searches (MCP)

- `ficolin-1 apoptotic cells binding` → 2 hits: 21988562 (PTX3 review; read abstract, irrelevant to apoptotic
  binding) and 41168241 (not read). No evidence found that ficolin-1 binds apoptotic cells.

## Decisions

- Lectin pathway (IBA, IDA): ACCEPT. Pattern recognition receptor activity (IDA, IMP): ACCEPT, core.
- Sialic acid binding (2 IDA, IEA): ACCEPT, core. Carbohydrate derivative binding (IBA, IEA): TOO_GENERAL.
- Serine-type endopeptidase complex (ComplexPortal IDA): ACCEPT; symbiont cell surface (IDA): ACCEPT.
- Extracellular region (9 rows): ACCEPT.
- FFAR2 axis (GPCR binding, signaling receptor binding IBA, PRR signalling IMP/NAS, GPCR signalling, IL-8):
  KEEP_AS_NON_CORE (single study).
- Antigen binding (IBA): KEEP_AS_NON_CORE (vague term for a lectin; IBA not overruled).
- Cell surface (3 EXP, IEA), external side of PM (NAS), ECM (HDA, IBA), granule lumens (Reactome),
  opsonization, anti-influenza (IDA): KEEP_AS_NON_CORE.
- Plasma membrane (IDA): MODIFY → external side of plasma membrane (docked on FFAR2 from outside).
- Proteolysis (ComplexPortal): MARK_AS_OVER_ANNOTATED (the MASPs cleave; ficolin-1 has no catalytic domain).
- Protein localization to cell surface: MARK_AS_OVER_ANNOTATED (ficolin-1 is the cargo).
- Bare protein binding (3 IPI): REMOVE; partners horseshoe crab CRP-1 (xeno), PTX3, CRP.
- Recognition of apoptotic cell (IDA, PMID:15804047): UNDECIDED with a SUSPECTED WRONG_GENE_PRODUCT/CHECK
  query to UniProt: the abstract covers MBL, L- and H-ficolin only; full text unavailable; same-day rows on
  FCN2 and FCN3 from the same paper are well supported.

## Limits

- No provider deep research; PANTHER data unreachable, so `just phylo` not run and no IBA overruled.
- Most papers abstract-only.

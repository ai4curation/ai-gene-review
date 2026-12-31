# ABO review notes

Reviewed as the experimentally characterized PTHR10462 seed for the GT6
alpha-1,3-glycosyltransferase family.

- `just fetch-gene human ABO` seeded 24 GOA rows: ABO A-transferase, ABO
  B-transferase, Golgi/Golgi-membrane locations, the soluble extracellular
  form, a generic InterPro2GO hexosyltransferase/process block, vesicle IBA,
  and three structure-derived binding rows.
- Deep research via the configured Falcon/Perplexity providers was unavailable
  in this checkout; all claims were reviewed directly against the cached
  UniProt, Reactome and PMID records.
- PANTHER/PAINT confines the exact A-transferase IBD to the ABO clade at
  `PTN000049007`, below the GBGT1 duplication, so the ABO IBA is sound.
- The CAFA `GO:0003823` antigen-binding row traces to a structure of H-antigen
  acceptor substrate recognition. It conflates a glycan named "H antigen" with
  immunological antigen binding and is removed with a CAFA source defect.
- The `GO:0000166` nucleotide-binding row records UDP donor binding in the
  catalytic pocket and is treated as over-annotated rather than as a separate
  binding function.
- The PTHR10462 vesicle IBA at `PTN000049004` overpropagates a single rat
  A3galt2 seed at `PTN000049140` to the family root; Golgi and soluble forms
  are clear, but the rat vesicle assertion is not a safe human ABO annotation.

No production GO-CAM in `gocams/index.tsv` names `P16442`, and the family itself
does not form a multi-part module.

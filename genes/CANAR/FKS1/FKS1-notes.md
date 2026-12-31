# CANAR FKS1 notes

## Scope

The review was seeded with `just fetch-gene CANAR FKS1 --uniprot-id A0A3G2LW13`.
GOA has seven automated rows for this protein: InterPro/ARBA/UniProt combined
annotation for the beta-1,3-glucan synthase reaction and generic membrane terms, and
TreeGrafter/PANTHER calls for plasma membrane, the glucosyltransferase parent, and
fungal-type cell wall polysaccharide biosynthesis.

Candida auris is absent from the current PAINT leaf-GAF inventory, so there are no
GO_REF:0000033 IBA rows to review for this gene. `just paint-losses CANAR FKS1`
also reports that UniProt A0A3G2LW13 is not a leaf of the cached PTHR12741 tree, so
IRD/IKR losses cannot be assessed on this lineage.

## Automated research

`just deep-research CANAR FKS1 --provider falcon` failed because the installed
provider list only exposed `claude_code`. The fallback `perplexity-lite` provider
also mapped to unavailable `perplexity`. No provider-authored deep-research file was
created; the review below is based on cached primary papers and the local UniProt
record.

## Literature

- Chowdhary et al. surveyed 350 Indian C. auris isolates and found echinocandin
  resistance associated with an `FKS1` hotspot I S639F mutation [source: PMID:29325167 "mutation S639F in FKS1 hot spot region I"].
- Lara-Aguilar et al. characterized caspofungin adaptation and concluded that the
  main beta-1,3-glucan synthase activity in C. auris is encoded by `FKS1`, with
  `FKS2` showing lower expression and an F635Y substitution in its HS1 region
  [source: PMID:34180774 "for C. auris, the main β-1,3-glucan synthase activity is encoded by FKS1"].
- Asadzadeh et al. sequenced FKS1 hotspots in 49 Kuwait isolates; twelve isolates
  showed reduced echinocandin susceptibility, seven carried hotspot-1 mutations, and
  three carried the hotspot-2 R1354H change [source: PMID:34953089 "R1354H mutation in hotspot-2 of FKS1"].
- Kordalewska et al. identified a W691L FKS1 allele in three resistant Brazilian
  isolates and showed by CRISPR/Cas9 that inserting W691L into two susceptible C.
  auris backgrounds increased MIC values for anidulafungin, caspofungin, and
  micafungin [source: PMID:37222585 "Fks1 W691L induced elevated MIC values to all echinocandins"].
- A later EPIC editing study introduced an S639F-encoding `FKS1` variant into an
  echinocandin-susceptible clade III isolate, corrected S639F back to the wild-type
  codon in a resistant clade I isolate, and showed reciprocal changes in
  echinocandin sensitivity [source: PMID:40569759 "Introduction of the Fks1S639F allele increased echinocandin resistance"].
- Kuwait and Shenyang clinical isolate series independently found patient-level
  emergence of echinocandin resistance with new `FKS1` substitutions after
  echinocandin exposure [source: PMID:37712885 "unique FKS1 substitutions including a novel FKS1M690V substitution"] [source: PMID:38989545 "Genomic data revealed that the echinocandin-resistant strains had FKS1 mutations"].
- A 2026 population preprint aggregated micafungin susceptibility and genome data;
  burden GWAS found `FKS1` as the major resistance driver and a 22,000-genome FKS1/FKS2
  survey found recurrent hotspot mutations in FKS1 but not FKS2 [source: PMID:42922472 "mutations in the β-1,3-glucan synthase gene FKS1 as the most significant driver"].
- Two S. cerevisiae cryo-EM studies provide conserved structural context for fungal
  FKS enzymes: the active site sits at the membrane-cytoplasm interface with a
  transmembrane glucan path, and Rho1 binds FKS1 as the regulatory GTPase subunit of
  the synthase holoenzyme [source: PMID:36949198 "glucan translocation path spanning the membrane bilayer"] [source: PMID:40021629 "GS holoenzyme comprises the glycosyltransferase FKS1"].

## Review decisions

- Keep the exact beta-1,3-glucan synthase molecular function, the plasma membrane
  location, and the beta-1,3-glucan synthase complex component row.
- Mark generic `membrane` as too general because plasma membrane is retained.
- Modify generic `glucosyltransferase activity` to the exact beta-1,3-glucan
  synthase term.
- Modify the broad `(1->3)-beta-D-glucan biosynthetic process` and fungal-type
  cell-wall polysaccharide biosynthesis rows to `GO:0071970`, the fungal cell-wall
  beta-1,3-glucan branch used by the existing
  `modules/fungal_beta_1_3_glucan_synthesis.yaml` module for this PANTHER
  subfamily.
- Do not add a GO drug-resistance annotation. `FKS1` hotspot alleles explain
  echinocandin MIC elevation, but the wild-type gene's evolved function is cell-wall
  glucan synthesis; the drug phenotype is evidence that the assayed enzyme is the
  echinocandin target.

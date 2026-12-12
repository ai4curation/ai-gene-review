# CMP1 manual notes

## Target resolution

- The project page listed Cryptococcus `CLMP1`, but the virulence
  mannoprotein in the C. neoformans H99 literature and FungiDB is `CMP1`,
  locus `CNAG_06000`, UniProtKB `J9VVE4`.
- `just fetch-gene CRYN9 J9VVE4 --uniprot-id J9VVE4 --alias CMP1` produced a
  header-only GOA file: there are no existing GO annotations for this entry,
  and no PAINT IBA rows.
- The PANTHER assignment for J9VVE4 is `PTHR13361`, a WW-domain-binding family
  dominated by animals and plants. Its fetch was only a scaffold side effect,
  and the family is not used as evidence for Cmp1.

## Primary species-specific evidence

- Han, Wu and Liu identify `CNAG_06000` as `CMP1` and a predicted mannoprotein:
  `Analysis of the CNAG_06000 amino acid sequence showed that it contains one
  Ser-rich domain (Ser_RICH), one transmembrane domain (TR), five N-linked
  glycosylation sites (NGS), and one glycosyl-phosphatidylinositol (GPI)-anchor
  site` [PMID:33114434].
- The same paper showed a cytoplasmic GFP-Cmp1 signal in rich or capsule
  inducing YNB/DME conditions and vacuolar signal after minimal-medium
  starvation. This was an H3-promoter GFP-CMP1 fusion in a null background, so
  it is enough to contradict UniProt's ARBA nucleus comment but not enough to
  add a native core cellular component.
- H99 `cmp1Δ` and GFP-CMP1 overexpression strains had smaller capsules in DME,
  MM and RPMI, but Cmp1's molecular mechanism was unresolved: `Disruption or
  overexpression of CMP1 affects capsule formation in C. neoformans, but
  whether this directly affects Cryptococcus virulence is still unknown`
  [PMID:33114434].
- The H99 mutant was attenuated in an intranasal C57BL/6 infection, while a
  genomic `CMP1` complement restored the wild-type survival curve. Yu et al.
  independently found that a KN99alpha `cmp1Δ` mutant had reduced burden
  compared with a reconstituted strain in CD-1 mouse lung and in rabbit CSF
  [PMID:33114434; PMID:34724829].

## Curation decisions

- I proposed a conservative `NEW` IMP row to the live host-interaction term,
  `GO:0051701`, rather than the obsolete `GO:0009405` pathogenesis term or the
  merged `GO:0044117` growth of symbiont in host term. The mouse/rabbit
  experiments support the host-fitness output; they do not identify a molecular
  function.
- I did not add capsule organization or capsule polysaccharide biosynthesis.
  The phenotype is reproducible, but Cmp1 is intracellular and the 2020 paper
  explicitly leaves the link between Cmp1 and capsule formation unresolved.
- I did not add a cytoplasm row because eukaryotic cytoplasm is intentionally
  never proposed as a `NEW` GO annotation in this repository. I also left the
  minimal-medium vacuolar GFP signal unannotated because the fusion was
  overexpressed and may represent starvation turnover.

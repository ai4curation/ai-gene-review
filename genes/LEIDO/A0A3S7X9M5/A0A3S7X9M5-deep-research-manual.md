# Manual deep research for LEIDO A0A3S7X9M5

Automated deep research could not run in this sparse worktree because the
Falcon template was absent and the Perplexity provider was unavailable. I
therefore reviewed the fetched UniProt record, seeded GOA rows, the cached
primary publication, the completed `PTHR10093` family review, and the
EUKARYOTIC_PATHOGENS zero-IBA diagnosis directly.

## Gene identity

- UniProt A0A3S7X9M5 is a 161 aa *Leishmania donovani* protein with ORF name
  `LdCL_350041700`, TriTrypDB locus `LdBPK_353670.1`, and a putative
  iron-sulfur cluster assembly name.
- UniProt places A0A3S7X9M5 in InterPro `IPR002871`, Pfam `PF01592`, and
  PANTHER `PTHR10093`, matching the single NifU_N domain from residues 20-143.
- The protein is almost entirely the soluble NifU_N domain; the UniProt feature
  set has no transmembrane helix or non-NifU domain.

## Direct literature

- `fetch-gene-pmids` seeded one paper, PMID:26032732. The cached record is
  abstract-only, but its abstract directly names Ld-IscU as a scaffold protein
  of the L. donovani mitochondrial ISC system.
- The abstract reports recombinant Ld-frataxin/Ld-IscU co-purification and
  pull-down, so the existing IPI row captures a real interaction but should be
  removed under the generic `GO:0005515` policy.
- The abstract reports that Ld-frataxin and Ld-IscU together stimulate purified
  Ld-IscS cysteine-desulfurase activity in the presence of iron. It does not
  report isolated Ld-IscU free-iron binding or direct cluster reconstitution on
  Ld-IscU.

## Family and PAINT context

- `interpro/panther/PTHR10093/PTHR10093-review.yaml` describes PTHR10093 as a
  mostly coherent U-type scaffold and SufU sulfur-transfer family.
- The review treats `GO:0016226` iron-sulfur cluster assembly as family-wide,
  judges the ancestral PAINT `GO:0051537` [2Fe-2S] cluster-binding node
  `PTN000009661` to be sound, and judges the eukaryotic `GO:0005759`
  mitochondrial-matrix node `PTN000009663` to be sound.
- The PTHR10093 `GO:0008198` ferrous-iron-binding PAINT node remains unresolved
  because biochemical evidence supports some direct iron interaction in E. coli
  IscU, but the family review did not settle the full ancestral node extent.
  That leaves the A0A3S7X9M5 `GO:0005506` iron-ion-binding InterPro row
  plausible but too weak to accept.
- *L. donovani* has no PAINT IBA rows in the seeded GOA snapshot, even though
  A0A3S7X9M5 has a PTHR10093 family classification. The zero-IBA diagnosis
  found taxon 5661 absent from the PAINT reference-taxon set and GO exports,
  with *L. major* Friedlin as the closest included PAINT reference in
  TriTrypDB.

## Curation implications

- Accept `GO:0016226` iron-sulfur cluster assembly from the InterPro row
  because both the direct L. donovani abstract and the completed PANTHER family
  review support the conserved ISC-scaffold role.
- Remove `GO:0005515` protein binding because the frataxin interaction is real
  but the term is uninformative.
- Treat `GO:0005506` iron ion binding as over-annotated: U-type scaffolds bind
  Fe-S clusters, but the reviewed PANTHER family left free Fe(II) binding
  unresolved and the L. donovani paper does not assay free iron binding by
  Ld-IscU.
- Refine `GO:0051536` iron-sulfur cluster binding to the more specific
  `GO:0051537` 2 iron, 2 sulfur cluster binding that PTHR10093 supports.
- Mark ARBA `GO:0005737` cytoplasm too general because A0A3S7X9M5 is inferred
  to act in the mitochondrial matrix from the L. donovani ISC context and the
  sound eukaryotic PTHR10093 matrix PAINT node.

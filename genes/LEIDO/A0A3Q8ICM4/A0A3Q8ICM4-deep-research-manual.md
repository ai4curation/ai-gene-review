# Manual deep research for LEIDO A0A3Q8ICM4

Deep-research providers were not available in this runtime on 2026-12-10, so
the review used a manual evidence pass over the seeded UniProt, GOA, cached
publication and PTHR11601 family-review files.

## Gene identity

- UniProt A0A3Q8ICM4 is a 440 aa *Leishmania donovani* protein with ORF name
  `LdCL_270015900`.
- UniProt names the protein as a cysteine desulfurase and assigns EC 2.8.1.7 by
  ARBA.
- UniProt places the protein in `PTHR11601:SF34`, the cysteine desulfurase
  subfamily that contains IscS/NifS/NFS1-like group I cysteine desulfurases.

## Direct literature

- PMID:26032732 is the only PMID seeded by `fetch-gene-pmids` for
  A0A3Q8ICM4. The cached record is abstract-only.
- The abstract explicitly describes the mitochondrial iron-sulfur cluster
  machinery and names Ld-IscS as its catalytic cysteine desulfurase together
  with Ld-IscU, Ld-IscA and Ld-frataxin.
- The abstract also reports a biochemical assay in which purified Ld-IscS had
  cysteine desulfurase activity that was stimulated by Ld-frataxin and Ld-IscU,
  especially with iron present.

## Family and annotation context

- `interpro/panther/PTHR11601/PTHR11601-review.yaml` reviews PTHR11601 and
  specifically distinguishes the group I IscS/NifS/NFS1 clade from the divergent
  selenocysteine lyase clade.
- The family review assesses the eukaryotic NFS1 PAINT branch as sound for
  cysteine desulfurase activity, iron-sulfur cluster assembly, mitochondrion and
  cytosol.
- The family review marks PTHR11601-wide iron-sulfur cluster assembly as
  unresolved because some bacterial SF34 proteins donate sulfur to other
  acceptors, but the *L. donovani* gene is a eukaryotic NFS1-like protein with
  direct ISC context in PMID:26032732.
- *L. donovani* has no PAINT IBA rows in GOA, so A0A3Q8ICM4 currently receives
  TreeGrafter/ARBA/InterPro electronic annotations rather than the PAINT IBA
  annotations that the sound eukaryotic PTHR11601 node would otherwise support.

## Curation implications

- The direct Ld-IscS desulfurase assay supports keeping the experimental
  `GO:0031071` row and independently confirms that the electronic cysteine
  desulfurase call is correct.
- The mitochondrial ISC context in the abstract and the eukaryotic NFS1 family
  node support the broad `GO:0016226` iron-sulfur cluster assembly row.
- The same ISC context supports the InterPro row for the first de novo scaffold
  step, `GO:0044571` [2Fe-2S] cluster assembly.
- The PANTHER eukaryotic node supports mitochondrial localization and also
  projects a cytosol row. The mitochondrial row is part of the core ISC picture;
  the cytosol row was kept as a non-core family inference because no direct
  *L. donovani* cytosolic isoform or extramitochondrial desulfurase pool was
  found.
- The PLP-binding and L-cysteine desulfurase complex rows are consistent with
  this protein's NifS/IscS-family catalytic mechanism.

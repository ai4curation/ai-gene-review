# ASPFU AFUA_6G12400 notes

`AFUA_6G12400` is UniProt `Q4WLT4`, the *A. fumigatus* Af293 ortholog of the
FKS beta-1,3-glucan synthase catalytic subunit. The literature calls this gene
`fks1` or `fksA`, but UniProt carries only the AFUA ORF name, so this review uses
the fetchable locus tag.

`just fetch-gene ASPFU AFUA_6G12400` seeded nine rows: exact FKS
beta-1,3-glucan synthase activity from IBA and IEA sources, IBA plasma membrane,
an IMP hyphal-tip row from Beauvais et al., two beta-1,3-glucan biosynthesis
rows, an InterPro FKS-complex row, the generic fungal wall polysaccharide parent,
and a broad membrane row.

## Evidence notes

- Beauvais et al. cloned the A. fumigatus FKS catalytic-subunit gene and
  purified a glucan synthase complex enriched for Fks1p and Rho1p
  [PMID:11244067, "Purification of the glucan synthase complex by product
  entrapment led to the enrichment of four proteins: Fks1p, Rho1p"].
- The same study localized AfFks1p to the apex of the germ tube together with
  newly synthesized beta-1,3-glucan [PMID:11244067, "AfFks1p colocalized with
  the newly synthesized beta(1-3) glucans"].
- The S. cerevisiae cryo-EM structures provide conserved support that fungal FKS
  proteins are the multipass membrane catalytic subunits of Rho1-regulated
  beta-1,3-glucan synthase complexes [PMID:36949198, "active site of the enzyme
  at the membrane-cytoplasm interface"; PMID:40021629, "GS holoenzyme comprises
  the glycosyltransferase FKS1 and its regulatory factor Rho1"].

## Curation decisions

- Keep the exact `GO:0003843` beta-1,3-glucan synthase activity,
  `GO:0000148` complex, `GO:0005886` plasma-membrane, and `GO:0001411`
  hyphal-tip rows.
- Retain both `GO:0006075` rows for beta-1,3-glucan synthesis. For the PAINT
  wall-polysaccharide row, node `PTN001272353` identifies both the polymer and
  the fungal wall context. Refine that row to `GO:0071970` in Aspergillus.
- Mark the broad `GO:0016020` membrane row as too general because the review
  already accepts the more informative plasma-membrane IBA row for this
  multipass synthase.

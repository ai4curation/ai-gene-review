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
  [source: PMID:11244067 "Purification of the glucan synthase complex by product entrapment led to the enrichment of four proteins: Fks1p, Rho1p"].
- The same study localized AfFks1p to the apex of the germ tube together with
  newly synthesized beta-1,3-glucan [source: PMID:11244067 "AfFks1p colocalized with the newly synthesized beta(1-3) glucans"].
- The S. cerevisiae cryo-EM structures provide conserved support that fungal FKS
  proteins are the multipass membrane catalytic subunits of Rho1-regulated
  beta-1,3-glucan synthase complexes [source: PMID:36949198 "active site of the enzyme at the membrane-cytoplasm interface"] [source: PMID:40021629 "GS holoenzyme comprises the glycosyltransferase FKS1 and its regulatory factor Rho1"].

## Curation decisions

- Keep the exact `GO:0003843` beta-1,3-glucan synthase activity,
  `GO:0000148` complex, `GO:0005886` plasma-membrane, and `GO:0001411`
  hyphal-tip rows.
- Refine both `GO:0006075` rows and the `GO:0051278` wall-polysaccharide row to
  `GO:0071970`. Node `PTN001272353` identifies both the polymer and its wall
  context. The InterPro entry independently describes the fungal synthase product
  as a wall constituent. [InterPro IPR003440](https://www.ebi.ac.uk/interpro/entry/InterPro/IPR003440/)
- Request that AspGD check the IMP code on the accepted hyphal-tip annotation.
  Figure 7A shows apical anti-Fks1p staining, with preimmune serum in panel B.
  Panels C and D show the glucan stain and its transmitted-light image.
  [Beauvais et al., Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC95134/#F7)
- Mark the broad `GO:0016020` membrane row as too general because the review
  already accepts the more informative plasma-membrane IBA row for this
  multipass synthase.

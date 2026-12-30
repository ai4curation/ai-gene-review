# GUF1 curation notes

## Setup

- `just fetch-gene IXOSC B7PJS6 --alias GUF1` created the GUF1 seed review,
  GOA and UniProt files.
- `just paint-losses IXOSC GUF1` reported no IRD or IKR loss on the B7PJS6
  lineage.
- `just phylo IXOSC GUF1` could not run directly because the fresh checkout did
  not contain `.cache/panther_release/PANTHER19.0.sqlite`; I generated
  `GUF1-phylo.yaml` by invoking `ai_gene_review.etl.gene_phylo` against the
  same PANTHER 19 database retained in another active VectorBase checkout.
- `just fetch-gene-pmids IXOSC GUF1` found no PMIDs in the seeded GOA rows.
- `just deep-research-openai IXOSC GUF1 --fallback perplexity-lite` failed
  because the OpenAI deep-research provider was unavailable and the Perplexity
  fallback provider was unavailable too. I therefore recorded the manual
  literature and database review here instead of creating a provider artifact.

## Literature and database triage

B7PJS6 is a reviewed *Ixodes scapularis* protein, GUF1_IXOSC, encoded by
`ISCW003920`/`ISCI003920`. UniProt places it in HAMAP `MF_00071`, InterPro
`IPR006297` and PANTHER subfamily `PTHR43512:SF7`, and the PANTHER subfamily
identifies this as a mitochondrial GUF1 branch. UniProt/HAMAP predicts a
translation-factor GTPase domain at residues 59-242, GTP binding at residues
68-75, 135-139 and 189-192, hydrolysis of GTP to GDP and phosphate, and
GTP-dependent binding to mitochondrial ribosomes from the matrix side of the
mitochondrial inner membrane.

The local PTHR43512 family review marks the broad family as heterogeneous:
bacterial LepA/EF-4, chloroplast GUF1 and mitochondrial GUF1 proteins share
translation-factor GTPase architecture, but specific location and translation
system differ by branch. B7PJS6 is in the mitochondrial `PTHR43512:SF7`
subfamily, so the review kept the matrix, inner-membrane and mitochondrial
ribosome-binding annotations on the tick protein rather than making any claim
about the whole PTHR43512 family.

The PANTHER 19 phylogeny places B7PJS6 as leaf `PTN001897066` in
`PTHR43512:SF7`. The `GO:0005739` mitochondrion and `GO:0097177` mitochondrial
ribosome binding IBDs are on Eukaryota node `PTN000563148`, cover only the
mitochondrial subfamily, and have no loss on the B7PJS6 path. The
`GO:0045727` positive regulation of translation IBD is broader, at the
PTHR43512 root, and is seeded solely by yeast GUF1/MRX8. That row is sound for
the tick mitochondrial GUF1 homolog, but the evidence points to
mitochondrial translation specifically, not cytosolic or general translation.

I did not find a tick-specific GUF1/B7PJS6 publication. The direct functional
anchor for this review is the yeast GUF1/MRX8 study by Bauerschmitt et al.,
while the tick conclusions rest on the reviewed UniProt/HAMAP mitochondrial
GUF1 prediction and the PTHR43512 PAINT placement of B7PJS6 in the
mitochondrial GUF1 subfamily.

## PAINT candidate

PAINT currently places `GO:0045727` positive regulation of translation at the
PTHR43512 root, above the bacterial and eukaryotic GUF1 split, and exports that
row to B7PJS6 as an IBA. The row is seeded only by yeast
`SGD:S000004280`, where the measured defect is mitochondrial protein synthesis.
The seed therefore supports `GO:0070131` positive regulation of mitochondrial
translation for mitochondrial GUF1 members such as B7PJS6. If bacterial or
chloroplast LepA/GUF1 proteins should also keep a positive translation role, the
more precise PAINT request is to move or split process IBDs below the current
root placement so the mitochondrial branch receives GO:0070131 and other
branches receive terms specific to their translation system.

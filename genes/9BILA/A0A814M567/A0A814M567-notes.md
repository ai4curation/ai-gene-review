# A0A814M567 — *Didymodactylos carnosus* pentafunctional AROM polypeptide

## Why this entry was reviewed

This is the species control for the *Adineta ricciae* shikimate-pathway locus
reviewed in `genes/ADIRI/`. There, the same protein exists in UniProt as two
entries (`A0A813S5F3`, the N-terminal half, and `A0A813RXU1`, the C-terminal
half) because the reference proteome's gene model splits it, and
`GO:0004765` shikimate kinase activity is absent from the whole seven-locus
cluster as a result. The question this entry answers is what the annotation
looks like when the same protein is modelled whole.

The answer: it carries all five AROM activities, `GO:0004765` included.

## What the record says

- 1533 residues, TrEMBL since 29-SEP-2021, entry version 18 (04-NOV-2026),
  active, in the reference proteome `UP000663829`
  (assembly `GCA_905250885.1`).
- Named "Pentafunctional AROM polypeptide" with five `Includes:` sub-names and
  five EC numbers — 4.2.3.4, 2.5.1.19, 2.7.1.71, 4.2.1.10, 1.1.1.25 — all
  carrying `{ECO:0000256|PIRNR:PIRNR000514}`.
- `DR   PIRSF; PIRSF000514; Pentafunct_AroM; 1.` and
  `DR   PANTHER; PTHR21090:SF5; PENTAFUNCTIONAL AROM POLYPEPTIDE; 1.`
- `DR   UniPathway; UPA00053; UER00085.` — the same enzyme-reaction identifier
  carried by the deleted single-ORF entry `A0A815HD89` for the *A. ricciae*
  locus.
- Five `CC -!- PATHWAY` lines placing it at steps 2, 3, 4, 5 and 6 of 7.
- `PE   3: Inferred from homology;` and a `CC -!- CAUTION` that the sequence
  "is derived from an EMBL/GenBank/DDBJ whole genome shotgun (WGS) entry which
  is preliminary data". Nothing in the record is experimental.

Pfam: `PF01761`, `PF24621` (DHQ synthase), `PF01487` (type-I DHQase),
`PF08501`, `PF18317` (shikimate dehydrogenase), `PF01202` (shikimate kinase),
`PF00275` (EPSP synthase). `PF01488` is **not** detected — the same absence as
on the *A. ricciae* fragment, which makes a lineage feature more likely than a
per-entry threshold effect but does not establish one.

## The two ORF names are duplication, not a joined model

The entry carries two ORF names, `GPM918_LOCUS17456` and `GPM918_LOCUS17457`,
and two `DR EMBL` lines (`CAF1074690.1`, `CAF1074707.1`) on the **same** contig
`CAJNOQ010004805`.

This was checked rather than assumed, because "two ORFs on one entry" could
have meant UniProt had joined two half-models — which would have made this a
mirror image of the *A. ricciae* case rather than a control for it. It does
not. UniParc `UPI001A70E63F`, the 1533-residue sequence, is cross-referenced by
six **active** EMBL WGS protein predictions (`CAF3841356`, `CAF3841372`,
`CAF3844838`, `CAF1074690`, `CAF1074707`, `CAF1082035`) and six inactive ones
from an earlier assembly. Every one of them is the full-length protein;
UniProt merges identical sequences into one entry. So at least two distinct loci
on one contig encode a byte-identical 1533-residue AROM, which is sequence
duplication in the assembly, consistent with the degenerate-tetraploid genome
structure of bdelloids and with this assembly's BUSCO duplication figures.

## Annotation routes, read from the GOA file

The WITH/FROM column of `A0A814M567-goa.tsv` gives the support for each term:

| GO term | Supported by |
|---|---|
| `GO:0003855` DHQ dehydratase | `InterPro:IPR001381`, `InterPro:IPR008289`, `EC:4.2.1.10` |
| `GO:0003856` DHQ synthase | `InterPro:IPR008289`, `InterPro:IPR016037`, `EC:4.2.3.4` |
| `GO:0003866` EPSP synthase | `InterPro:IPR006264`, `InterPro:IPR008289`, `EC:2.5.1.19`, `PANTHER:PTN008574457` |
| `GO:0004764` shikimate 3-dehydrogenase | `InterPro:IPR008289`, `InterPro:IPR013708`, `EC:1.1.1.25` |
| `GO:0004765` **shikimate kinase** | `InterPro:IPR008289`, `EC:2.7.1.71` |

This is the direct confirmation of the mechanism argued in section 3 of
`genes/ADIRI/A0A813S5F3/A0A813S5F3-bioinformatics/RESULTS.md`. Every other
activity has a single-domain InterPro signature behind it, which a fragment
inherits along with the domain. Shikimate kinase has none: `IPR008289` is the
full-length AROM signature and the EC number follows from the full-length
family assignment, so both routes require the whole polypeptide. That is why
`GO:0004765` is the activity that disappears when the model is split, and it is
read here off UniProt's own annotation of an intact ortholog rather than
inferred from the InterPro entry list.

## Review decisions

Actions were matched to the sibling *A. ricciae* reviews for the same general
terms, so that the two cases differ only where the evidence differs:

- `ACCEPT` for the five activities (`GO:0003855`, `GO:0003856`, `GO:0003866`,
  `GO:0004764`, `GO:0004765`) and for both processes (`GO:0009073`,
  `GO:0009423`). All five activities are core.
- `TOO_GENERAL` for `GO:0003824` catalytic activity and `GO:0016765`
  transferase activity, transferring alkyl or aryl groups. The `GO:0016765`
  parentage was checked against the ontology (OLS) rather than assumed:
  `GO:0003866` → `GO:0016765` → `GO:0016740` → `GO:0003824`, so both are
  ancestors of a term this review accepts.
- `KEEP_AS_NON_CORE` for `GO:0005737` cytoplasm, per `projects/CYTOPLASM.md`:
  never core in a eukaryote, not `TOO_GENERAL` because no sub-compartment is
  asserted anywhere in this review, and not `MODIFY` because the evidence is
  propagated rather than resolving a location.

No `gene_model_issues` entry: unlike the *A. ricciae* fragments, this model is
not defective. No `source_defects`: nothing in the record is wrong.

## What is not established

No bdelloid AROM has ever been assayed. Everything above is sequence homology
and curated family assignment. Whether the protein is expressed, whether any of
the five domains is catalytically competent, and whether *D. carnosus* makes
chorismate are all open, and are recorded as `knowledge_gaps`.

Nothing here addresses whether this DNA is in the rotifer's own genome. The
reviewed material is the protein sequence and its annotation; the contamination
and horizontal-transfer questions are untouched by it and the review is
agnostic to them.

## Background on the genus (not evidence on these proteins)

Bdelloid rotifers survive desiccation and extreme ionizing radiation, and
*Adineta vaga* transcriptomes show the two stresses triggering a shared
overexpression programme in DNA repair, antioxidant and protein-modification
genes [source: PMID:38273318 "Most genes being OE 2.5 h post-radiation belong to BER (21/53) and NHEJ (12/23) pathways"]. The same study reports a large complement of
genes of non-metazoan ancestry [source: PMID:38273318 "Based on the 8.3% genes of non-metazoan origin (Horizontal Gene Transfer: HGTs) detected in the genome of A. vaga"], while cautioning that the method is inferential [source: PMID:38273318 "This approach only identifies putative horizontal gene transfers (HGTs) from non-metazoans (e.g., bacteria, plants or fungi)"]. This is background on why a non-metazoan biosynthetic pathway in a
bdelloid genome is not a priori implausible. It is not evidence about this
protein: the paper does not mention shikimate, chorismate or prephenate, and
concerns a different species.

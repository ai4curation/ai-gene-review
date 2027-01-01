# HLA-DQB2 (P05538) — research notes

Reviewer working notes for the GO annotation review. Provenance is given inline as
`[PMID:nnnn "<verbatim quote>"]`. Everything quoted here was read from
`publications/PMID_*.md`, `reactome/R-*.md`, the entry's own
`HLA-DQB2-uniprot.txt`, `interpro/panther/PTHR19944/`, QuickGO or the EBI
Proteins/NCBI eutils APIs. `rest.uniprot.org`, `current.geneontology.org`,
`data.pantherdb.org` and `reactome.org` are unreachable in this environment, so
no `GENE-phylo.yaml` could be generated (`just phylo` needs the PANTHER release).

## 1. What the gene is

- UniProt P05538 (`DQB2_HUMAN`), **268 aa, 30387 MW**, read off the entry's own
  `SQ   SEQUENCE   268 AA;  30387 MW;` line — not from any paper's abstract.
- Precursor with `SIGNAL 1..32`, mature `CHAIN 33..268`, `TOPO_DOM 33..229`
  extracellular, `TRANSMEM 230..250` helical, `TOPO_DOM 251..268` cytoplasmic:
  a single-pass type I membrane protein. `REGION 33..126` = Beta-1 (the
  groove-forming half), `REGION 127..229` = Beta-2, `DOMAIN 128..216` Ig-like
  C1-type, one N-glycosylation site (Asn51), two canonical disulfides (47-110,
  148-204).
- PANTHER family **PTHR19944** ("MHC CLASS II-RELATED" in the family review;
  InterPro's name for PTHR19944/IPR050160 is "Major Histocompatibility
  Complex/Immunoglobulin"), subfamily **PTHR19944:SF68**
  ("HLA CLASS II HISTOCOMPATIBILITY ANTIGEN, DQ BETA 2 CHAIN"), read from
  `interpro/panther/PTHR19944/PTHR19944-entries.csv` (`P05538,...,HLA-DQB2,268,PTHR19944:SF68`).
- Two UniProt isoforms. Isoform 2 (P05538-2) is `VSP_045914` (1..4 missing) plus
  `VSP_045915` (221..257 missing). **Checked against the entry's own feature
  coordinates:** 221..257 wholly contains `TRANSMEM 230..250`, so isoform 2 has
  no transmembrane segment and is predicted soluble. That matches the transcript
  biology reported for the locus
  [source: PMID:35083872 "HLA-DQB2 is a gene of limited polymorphism, with unknown function that presents at least two transcript variants: v1, which encodes the full-length beta-chain, and v2, which lacks exon 4 and could give rise to a soluble protein."].
  Isoform 2's `VAR_SEQ` evidence is `ECO:0000303|PubMed:15489334` (the MGC
  full-length cDNA project). Note that P05538-2 is the isoform carried by the
  entry's CCDS and RefSeq cross-references, not the displayed sequence.

## 2. The paralogy problem, stated up front

HLA-DQB2 sits in a family where almost every functional paper is about a
*different* chain. Three classes of neighbour have to be kept apart:

1. **HLA-DQB1** (P01920) — the classical, highly polymorphic DQ beta chain.
   Nearly all "HLA-DQ" disease and peptide-presentation literature is DQB1.
2. **The other classical class II chains** — HLA-DRA (P01903), HLA-DRB1
   (P01911), HLA-DRB3/4/5 (P79483, P13762, Q30154), HLA-DPA1 (P20036),
   HLA-DPB1 (P04440). These, not DQB2, carry the experimental peptide-binding,
   MIIC-localisation and surface rows in GOA.
3. **The non-classical chaperone chains** — HLA-DMA/DMB (P28067, P28068) and
   HLA-DOA/DOB (P06340, P13765). These act *in trans on* class II complexes;
   DQB2 is a *constituent of* one. Conflating the two inverts the relationship
   and is exactly what the `GO:0023026` row on this gene does (section 6).

Every donor accession in this gene's GOA `WITH/FROM` columns was resolved at
source rather than from memory: the UniProt accessions through the EBI Proteins
API (`https://www.ebi.ac.uk/proteins/api/proteins/<ACC>`), the MGI ids through
NCBI eutils (`esearch`/`esummary` on `db=gene` for `MGI:MGI:nnnnn`). Results:

| accession | gene | organism |
|---|---|---|
| UniProtKB:P01903 | HLA-DRA | Homo sapiens |
| UniProtKB:P01911 | HLA-DRB1 | Homo sapiens |
| UniProtKB:P13762 | HLA-DRB4 | Homo sapiens |
| UniProtKB:P79483 | HLA-DRB3 | Homo sapiens |
| UniProtKB:Q30154 | HLA-DRB5 | Homo sapiens |
| UniProtKB:P01920 | HLA-DQB1 | Homo sapiens |
| UniProtKB:P20036 | HLA-DPA1 | Homo sapiens |
| UniProtKB:P04440 | HLA-DPB1 | Homo sapiens |
| UniProtKB:P28067 | HLA-DMA | Homo sapiens |
| UniProtKB:P28068 | HLA-DMB | Homo sapiens |
| UniProtKB:P06340 | HLA-DOA | Homo sapiens |
| UniProtKB:P13765 | HLA-DOB | Homo sapiens |
| UniProtKB:P61769 | B2M | Homo sapiens |
| MGI:MGI:95895 | H2-Aa | Mus musculus |
| MGI:MGI:103070 | H2-Ab1 | Mus musculus |
| MGI:MGI:95900 | H2-Ea | Mus musculus |
| MGI:MGI:95901 | H2-Eb1 | Mus musculus |
| MGI:MGI:95921 | H2-DMa | Mus musculus |
| MGI:MGI:95922 | H2-DMb1 | Mus musculus |
| MGI:MGI:95923 | H2-DMb2 | Mus musculus |
| MGI:MGI:95924 | H2-Oa | Mus musculus |
| MGI:MGI:88127 | B2m | Mus musculus |

No seed is **HLA-DQB2 itself**: the gene is not among the descendant evidences
for any of its nine IBA rows. Every seed is a mouse or human paralogue, so each
IBA is a pure inheritance claim with no experimental grounding on this gene.
Note also that `B2M`/`B2m` appear as seeds for `GO:0050778` — beta-2-microglobulin
is the MHC class **I**/FcRn light chain, and the family review puts it in a
subfamily it calls `diverged_from_family: true`.

## 3. Expression: a locus that was "silent" for 25 years

The historical record is unambiguous that DQB2 protein was not found:

- 1989: "the detailed structure of these two genes is entirely compatible with
  expression, yet their expression has never been demonstrated in any tissue.
  Consequently, there exists no known corresponding protein product."
  [PMID:2564844]
- 1992: "the nonpolymorphic and transcriptionally \"silent\" DQB2 locus is highly
  homologous to the polymorphic expressed DQB1 locus" [PMID:1730881]
- 1993: "DRA promoters containing the X box from the DQA2 gene and Z boxes from
  DQA2, DQB2, and DOB genes were neither expressed constitutively in B cells nor
  inducible by gamma interferon in fibroblastic cells" [PMID:8475089]
- 1997: "In keeping with others' findings, no evidence for an expressed DQB2
  beta-chain was found" [PMID:9036956] — this paper also reports the negative
  pairing result: "In neither case was DQA2 found to dimerize with an MHC class
  II beta-chain." That negative is about **DQA2's** partners in B-lymphoblastoid
  cells, not about DQB2's capacity to dimerise.
- 2001: "the promoters of the DQ2 pseudogenes displayed an unoccupied phenotype"
  and "Only recently a low expression of the DQA2 gene has been observed whereas
  the DQB2 transcript was never found." [PMID:11334674]

Against that, conservation was the standing argument that a product must exist:
"contrary to the adjacent DQ1 genes, DQ2 genes exhibit little and possibly no
polymorphism" [PMID:2564844], and across primates "the DQB2 sequences from the
gibbon, gorilla, and one of the two chimpanzee sequences, although containing
some silent nucleotide changes, encode a predicted DQB2 protein with 100%
homology to the human DQB2 sequence" [PMID:1730881]. The 1989 authors were
explicit that this was an inference about a hypothetical product: "This suggests
that either these genes correspond to an unusually invariant region of the MHC or
they are under a strong selective pressure for the conservation of the amino acid
sequence of a putative DQ2 gene product." [PMID:2564844]

**This matters for the three NAS rows**, which all cite PMID:2564844 (section 6).

## 4. The one functional paper on the protein: Lenormand et al. 2012

PMID:22407913 is the only study of the HLA-DQβ2 **protein**. The cached entry is
abstract-only (`full_text_available: false`; checked by grep, not assumed), so
every quote below is from the abstract and is marked as such in the review.

- Transcript: "We confirmed by RT-PCR that the HLA-DQA2 and -DQB2 genes are both
  expressed in LCs, but not in monocyte-derived dendritic cells, or in blood
  CD1c(+) or plasmacytoid dendritic cells."
- Protein and location: "The presence of the HLA-DQβ2 chain in LCs could be
  demonstrated by Western blotting, whereas immunofluorescence revealed its
  localization in early endosomes."
- Assembly: "the HLA-DQα2 and -DQβ2 chains formed heterodimers that had to
  associate with the invariant chain to reach endosomal compartments"
- Surface and function: "HLA-DQα2/β2 heterodimers were expressed at the cell
  surface, where they could mediate staphylococcal superantigen stimulation of
  T cells."
- The authors' own framing of what remains unknown: "The HLA-DQα2/β2 molecules
  could influence the complexity of the repertoire of Ags presented by LCs."

**The decisive caveat for this review.** The only functional readout is
*superantigen* presentation. Staphylococcal superantigens bind MHC class II
outside the peptide-binding groove and cross-link it to T-cell receptor Vbeta
chains; a positive superantigen response therefore demonstrates a folded,
surface-exposed class II heterodimer that can engage T cells, but it says nothing
about whether the DQα2/β2 groove binds and presents conventional peptide antigen.
No peptide has ever been shown to bind a DQ2 molecule, and no DQ2-restricted
conventional antigen presentation has been reported. So:

- surface expression and T-cell stimulation: **shown for this gene product**;
- peptide binding, peptide loading and exogenous-peptide presentation:
  **inherited from the family, never demonstrated for this gene**.

The abstract does not say in which cell system the heterodimer, invariant-chain
and surface experiments were done (LCs, transfectants or both), so the review does
not assert one.

## 5. Later expression work (all consistent, none functional)

- Langerhans cell histiocytosis: "HLA-DQB2 antigen was identified on LCH lesion
  CD1a+CD207- DCs and CD1a+CD207+ DCs as well as on CD1c+(CD1a+CD207-) mDCs, but
  it was not identified in any other lesion myeloid subpopulations."
  [PMID:31899802]
- Lung B cells (bioRxiv preprint, not peer-reviewed): "B cells were the cell type
  with the highest expression of HLA-DQA2 and HLA-DQB2 which increased with
  anti-IgM/IgG treatment and the HLA-DQB2 protein was identified in lung B cells
  from a donor with asthma." [PMID:39386483]
- Kidney transplantation: donor-biopsy HLA-DQB2 expression and serum soluble
  DQB2 associate with graft function [PMID:29800590, PMID:35083872]. These are
  biomarker associations, not function, and the 2022 paper itself still calls the
  function unknown [source: PMID:35083872 "with unknown function"].

So the protein's expression is real but narrow (UniProt: "Restricted to skin
Langerhans cells (at protein level)."), and it widens, on weaker evidence, to
CD1c+ myeloid DCs, LCH lesion DCs and possibly lung B cells.

## 6. Annotation inventory and the verdicts

`HLA-DQB2-goa.tsv` holds **70 rows over 24 distinct GO terms**: 9 IBA, 9 IEA,
3 NAS and 49 Reactome TAS (counted with
`awk -F'\t' 'NR>1{print $9}' HLA-DQB2-goa.tsv | sort | uniq -c`). The 49 TAS rows
carry 49 distinct Reactome event ids, so none is a byte-identical duplicate of
another and no `DUPLICATE_ASSERTION` defect is warranted. Per-term counts:
`GO:0005886` 21 (1 IEA + 20 TAS), `GO:0005765` 10 (1 IBA + 1 IEA + 8 TAS),
`GO:0032588` 6, `GO:0098553` 5, `GO:0042613` 3 (IBA + IEA + NAS),
`GO:0006955` 2 (IEA + NAS), `GO:0000139`/`GO:0012507`/`GO:0030658`/`GO:0030666`/
`GO:0030669` 2 each, and one row each for the remaining 13 terms.

### 6.1 The NAS trio (PMID:2564844)

`GO:0006955` immune response, `GO:0032395` MHC class II receptor activity and
`GO:0042613` MHC class II protein complex are all NAS on the 1989
conservation paper. That paper states there is **no known protein product**
(section 3) and offers a functional product only as a conditional inference about
"a putative DQ2 gene product". NAS is the code for an untraceable author
statement, and the authors did make such a statement, so the rows are not
fabricated — but the claims they assert were not shown until 2012. The review
therefore keeps the two true claims and cites PMID:22407913 on them (per the
batch policy: cite new human experimental evidence on the existing row, do not
add a duplicate NEW row), and records a `WRONG_REFERENCE` defect of
confidence `SUSPECTED` (requested change `CHECK`) asking UniProt to check those
references and, for the rows whose claims stand, repoint them to the paper that
actually demonstrates the product.

`GO:0032395` is removed outright. The term's own GO comment, fetched verbatim
from QuickGO, scopes it to the other side of the interaction: "Note that this
term is intended for annotation of gene products that act as receptors for MHC
class II protein complexes, not for components of the MHC class II protein
complexes themselves." HLA-DQB2 is a constituent beta chain. The receptors for
class II are CD4 and LAG3 — Reactome's own LAG3 event says "LAG3 is a natural
ligand for MHC II and binds MHC II with a much higher avidity than CD4."
[Reactome:R-HSA-8856157]. The same call was made on HLA-DPA1 in this repository.
QuickGO gives `GO:0032395` no `is_a`/`part_of` descendants and it is not an
ancestor of `GO:0042605` or `GO:0023026` (their closures are
`GO:0003823`/`GO:0042277` and `GO:0023023`/`GO:0044877` respectively), so the
REMOVE creates no ancestor/descendant conflict with anything kept.

### 6.2 The nine IBA rows (all at PANTHER node PTN000460629)

`interpro/panther/PTHR19944/PTHR19944-paint.tsv` is the real PAINT export and it
covers **all nine** IBA rows at node PTN000460629. Seed lists were compared item
by item against each GOA row's own `WITH/FROM` column, and the extract's date
against each row's `DATE` column:

| term | GOA date | PAINT date | seeds |
|---|---|---|---|
| GO:0005765 | 20260529 | 20260529 | identical (9) |
| GO:0002503 | 20230330 | 20230330 | identical (4) |
| GO:0023026 | 20230330 | 20230330 | identical (4) |
| GO:0031902 | 20230330 | 20230330 | identical (7) |
| GO:0042605 | 20230330 | 20230330 | identical (7) |
| GO:0042613 | 20230330 | 20230330 | identical (10) |
| GO:0019886 | 20251219 | **20260828** | extract **drops** MGI:MGI:95900 (H2-Ea); 14 vs 15 |
| GO:0050778 | 20251219 | **20260828** | extract **drops** MGI:MGI:103070 (H2-Ab1) and MGI:MGI:95900 (H2-Ea); 9 vs 11 |
| GO:0050870 | 20250903 | **20260828** | extract **drops** MGI:MGI:103070 (H2-Ab1); 8 vs 9 |

For the last three the extract **post-dates** the GOA row, so the differences are
PAINT re-curation since the row was written, not a mismatch. Six of the nine match
exactly. (GOA additionally lists `PANTHER:PTN000460629`, the node itself, in every
`WITH/FROM`; the PAINT `seeds` column does not.)

The family review `interpro/panther/PTHR19944/PTHR19944-review.yaml` assesses this
node for two of the nine terms and finds both **SOUND**: for `GO:0042613`
("Sound placement at the MHC class II clade node (PTN000460629), which excludes
the beta-2-microglobulin subfamily (PANTHER:PTHR19944:SF62).") and for
`GO:0042605` ("Sound placement at the MHC class II clade node (PTN000460629),
excluding beta-2-microglobulin (SF62)."). Both of those rows are ACCEPTed here, so
there is nothing to answer on either.

**The one scope disagreement with the family review, now resolved in this branch.**
As this review was first written, `uv run python -m
ai_gene_review.validation.family_gene_crosscheck
interpro/panther/PTHR19944/PTHR19944-review.yaml` reported **1 conflict**:

    [CONFLICT] SCOPE_VIOLATION PANTHER:PTHR19944 HLA-DQB2 (PANTHER:PTHR19944:SF68)
    GO:0042605: family scopes this term SUBFAMILY_ONLY (safe only for
    ['PANTHER:PTHR19944:SF101', 'PANTHER:PTHR19944:SF46', 'PANTHER:PTHR19944:SF59',
    'PANTHER:PTHR19944:SF64', 'PANTHER:PTHR19944:SF86', 'PANTHER:PTHR19944:SF99'])
    but the gene review keeps it

(The conflict was created by this review's ACCEPT on `GO:0042605`.) The verdict was
kept and the disagreement reported, for two reasons. The family review's own
`scope_reason` for that term is written for the whole clade -
"Classical MHC class II alpha and beta chains (PTN000460629) jointly form the
open-ended alpha1-beta1 peptide-binding groove that binds 10-30 residue antigenic
peptides" - rather than for the six enumerated subfamilies; and the enumeration also
left out the HLA-DRB3/4 (SF84), HLA-DRB5 (SF97) and HLA-DQA2 (SF94) subfamilies.
Decisively, `UniProtKB:P79483` (HLA-DRB3, SF84) is itself one of the seven seeds of
this node's own `GO:0042605` IBD row, so the enumeration could not have been a
restriction: it was an incomplete list rather than a decision to exclude DQB2.
`interpro/panther/PTHR19944/PTHR19944-review.yaml` has since been corrected in this
branch, SF68, SF84, SF97 and SF94 being added to the `applicable_subfamilies` of its
`GO:0042605` `term_assessment`, and the same command now reports **0 conflicts**.

Separately, nothing in the family review is scoped `FAMILY_WIDE`, so this review's one
REMOVE (`GO:0032395`, which the family review does not mention at all) raises no
`FAMILY_GENE_DISAGREEMENT`.

`just phylo human HLA-DQB2` could not be run (`data.pantherdb.org` blocked), so no
`HLA-DQB2-phylo.yaml` exists and the `missing_tree_evidence` warning on the
`GO:0023026` MARK_AS_OVER_ANNOTATED row is expected. The PAINT export and the
family review are cited instead; they are evidence about the node, not a
substitute for the tree.

**`GO:0023026` MHC class II protein complex binding** is the one IBA this review
overrules. Its four seeds are exactly the trans-acting chaperone chains
(`UniProtKB:P06340` HLA-DOA, `UniProtKB:P13765` HLA-DOB, `UniProtKB:P28067`
HLA-DMA, `UniProtKB:P28068` HLA-DMB), verified against the row's own `WITH/FROM`
and against the PAINT line. DM and DO *bind* class II complexes; DQB2 *is* one.
`MARK_AS_OVER_ANNOTATED` rather than REMOVE, because the node placement is a
defensible family-level call (PTHR19944 mixes class II constituents with class II
binders) and a constituent does contact the other class II molecules within the
CD74 heterononamer, so the claim is not flatly false, only misdirected. This
matches the HLA-DPA1 call on the identical row.

### 6.3 Compartments

UniProt curates five subcellular locations for P05538, every one of them tagged
`ECO:0000269|PubMed:22407913`: Cell membrane, Endoplasmic reticulum membrane,
Golgi apparatus/trans-Golgi network membrane, Endosome membrane and Lysosome
membrane, with the untagged note "The MHC class II complex transits through a
number of intracellular compartments in the endocytic pathway until it reaches the
cell membrane for antigen presentation." The readable abstract of that paper
reports only early endosomes and the cell surface. The curators read the full
text and this reviewer could not, so **no source defect is filed against those
items** (CLAUDE.md: do not overrule curators from incomplete evidence); the
discrepancy is recorded as a suggested question instead.

Consequences for the location rows:

- **`GO:0005886` plasma membrane (21 rows)** — ACCEPT. This is where the molecule
  does its work, and it is the one location with gene-specific experimental
  support ("HLA-DQα2/β2 heterodimers were expressed at the cell surface").
  Of the 20 TAS rows, 4 come from MHC class II pathway events (R-HSA-2130500,
  R-HSA-2130640, R-HSA-2130725, R-HSA-2213248), 11 from TCR proximal signalling
  (R-HSA-202165, -202168, -202174, -202214, -202216, -202233, -202245, -202248,
  -202291, -202307, -202344), 4 from checkpoint/phosphatase events (R-HSA-389758,
  R-HSA-8852200, R-HSA-8855381, R-HSA-8856157) and 1 from IFN-gamma signalling
  (R-HSA-1031716); 4+11+4+1 = 20. Every one of them states a correct location for
  a class II molecule, and the batch dating (20100629 for all 20) shows Reactome
  made them as deliberate pathway practice, not per-gene assertions.
- **`GO:0009986` cell surface** — the one NEW row (section 7).
- **`GO:0005765` lysosomal membrane (10 rows), `GO:0031902` late endosome
  membrane (1 IBA), `GO:0010008` endosome membrane (1 IEA)** — all
  KEEP_AS_NON_CORE. The compartments are right for a class II molecule and the
  lysosome and endosome items are curated in UniProt from this gene's own paper,
  but they are not core: peptide loading, the activity that would make the MIIC a
  site of action, has never been demonstrated for a DQα2/β2 molecule, and the only
  published localisation of the DQβ2 protein is to *early* endosomes.
  `GO:0031902` and `GO:0010008` are stage/compartment relatives
  (QuickGO: `GO:0031902` is_a/part_of closure contains `GO:0010008` and
  `GO:0005768`), whereas `GO:0005765` is **not** under `GO:0010008` — its closure
  runs through `GO:0005764` lysosome and `GO:0005773` vacuole, so the lysosome and
  endosome rows are separate branches, not a redundant pair.
  Both IBA rows carry `is_active_in`; since no activity of this protein has been
  localised to either compartment, each gets a `WRONG_QUALIFIER` / `CHECK` defect
  asking GO Central whether `located_in` is the better qualifier for this gene
  (the ORGANELLES rule-10 precedent for an IBA `is_active_in` on a recruited or
  transiting pool).
  `GO:0031902` was weighed for `MARK_AS_OVER_ANNOTATED` under ORGANELLES rule 11
  (an unresolved stage, with an endosome claim kept elsewhere) and **not** taken,
  because keeping ten lysosomal-membrane rows — a compartment reached *through*
  the late endosome, and one UniProt curates for this protein from its own paper —
  while calling the late endosome an over-annotation would be incoherent. The
  adverse evidence is strong. In QuickGO (exact term, `goUsage=exact`), four of
  this row's seeds carry `GO:0031902` experimentally: HLA-DRA by IDA from
  PMID:9075930, PMID:18305173 and PMID:19117940; HLA-DRB1 by IDA from PMID:9075930
  and PMID:18305173; HLA-DMA and HLA-DMB each by IDA from PMID:9075930 alone. And
  checking descendants and neighbouring stages as well as the exact term, HLA-DRA
  additionally carries `GO:0031901` *early* endosome membrane by EXP from
  PMID:19117940 — so classical class II molecules demonstrably occupy both stages,
  and the early-endosome observation on DQβ2 does not exclude the late one.
- **ER rows** — `GO:0005789` endoplasmic reticulum membrane (1 IEA from
  `UniProtKB-SubCell:SL-0097`) and `GO:0098553` lumenal side of ER membrane
  (5 Reactome TAS) are both KEEP_AS_NON_CORE. `GO:0098553` *is* an
  `is_a`/`part_of` descendant of `GO:0005789` in QuickGO, but the IEA row may not
  be MODIFYed to it: a SubCell keyword mapping supports only the membrane, and the
  2026-11-14 maintainer ruling requires the row's own evidence to support the
  replacement. `GO:0005789` is not "genuinely vague" in the `membrane` sense
  either, so TOO_GENERAL does not fit; KEEP_AS_NON_CORE is what is left, and it is
  what HLA-DPA1 did with the identical pair. The ER is a biogenesis compartment
  here, and UniProt records that "Dimer formation with HLA-DQA2, but not with
  HLA-DQA1, is required for efficient exit from the endoplasmic reticulum (ER)" —
  a DQB2-specific ER fact.
- **Golgi rows** — `GO:0005794` Golgi apparatus (IEA) is a root organelle term
  under the CLAUDE.md policy, so it is kept, never MODIFYed to the TGN and never
  TOO_GENERAL; it is KEEP_AS_NON_CORE because the Golgi is transit. `GO:0000139`
  Golgi membrane (2 TAS) and `GO:0032588` trans-Golgi network membrane (6 TAS)
  likewise.
- **Vesicle rows** — `GO:0012507`, `GO:0030658`, `GO:0030666`, `GO:0030669`
  (2 TAS each) are transit carriers: KEEP_AS_NON_CORE.
- **`GO:0016020` membrane (IEA, InterPro2GO)** — TOO_GENERAL. CLAUDE.md names
  `membrane` as the archetype ("which membrane?"), and the gene asserts
  `GO:0005886` plasma membrane, which QuickGO confirms is an `is_a` descendant of
  `GO:0016020`, so the action's precondition (a more specific descendant actually
  asserted on the gene) is met.

### 6.4 Process rows

- `GO:0019886` (IBA) ACCEPT and core; `GO:0002503` (IBA) ACCEPT and core;
  `GO:0050870` (IBA) ACCEPT and core, now with gene-specific support from the
  superantigen result.
- `GO:0019882` antigen processing and presentation (IEA, InterPro2GO) ACCEPT: the
  signatures correctly identify a class II beta chain and the parent process is
  unambiguously true. It is not listed separately in `core_functions` because
  `GO:0019886`, its `is_a` descendant in QuickGO, carries the core statement and
  the file must not list a parent beside its own descendant.
- `GO:0050778` positive regulation of immune response (IBA) KEEP_AS_NON_CORE: a
  high-level regulatory grouping whose seed set mixes class II chains with B2M
  from the class I pathway.
- **`GO:0006955` immune response (IEA + NAS) KEEP_AS_NON_CORE, not TOO_GENERAL.**
  This needed checking rather than assuming. QuickGO's `is_a`/`part_of` ancestor
  closure for `GO:0019886` is `{GO:0002376, GO:0002478, GO:0002495, GO:0002504,
  GO:0008150, GO:0019882, GO:0019884, GO:0048002}` — `GO:0006955` is **not** in it.
  Nor is it an ancestor of `GO:0019882` (closure `{GO:0002376, GO:0008150}`) or of
  `GO:0002503`. `GO:0006955` and the antigen-presentation branch are siblings under
  `GO:0002376` immune system process. So no asserted `is_a`/`part_of` descendant of
  `GO:0006955` exists on this gene and TOO_GENERAL's precondition fails;
  a true but unspecific term with no asserted descendant is KEEP_AS_NON_CORE.
  (Likewise `GO:0050870` is not a descendant of `GO:0050778`: its closure runs
  through `GO:0002694`/`GO:0002696`, not `GO:0050776`/`GO:0050778`. Both sit under
  `GO:0002684`.) HLA-DPA1's review MODIFYed `GO:0006955` to `GO:0019886`; that
  replacement is lateral rather than a refinement, and is not followed here.

## 7. The one NEW row: GO:0009986 cell surface (IDA, PMID:22407913)

- Evidence: "HLA-DQα2/β2 heterodimers were expressed at the cell surface, where
  they could mediate staphylococcal superantigen stimulation of T cells."
  [PMID:22407913] — a direct surface-detection result, functionally corroborated.
- Not redundant: QuickGO gives `GO:0009986` the `is_a`/`part_of` ancestor closure
  `{GO:0005575, GO:0009986, GO:0110165}` and `GO:0005886` the closure
  `{GO:0005575, GO:0005886, GO:0016020, GO:0071944, GO:0110165}`. Neither term is
  an `is_a`/`part_of` ancestor or descendant of the other, as
  `projects/SURFACEOME.md` also states ("Note that cell surface is *not* an
  is_a/part_of descendant of PM"). No descendant of `GO:0009986` is on the gene.
- Comparator check (QuickGO, exact term, `goUsage=exact`, so an exact-term count,
  not descendant-inclusive): of the other classical human class II chains,
  HLA-DRA and HLA-DRB1 carry `GO:0009986` by IDA (PMID:21502329, assigned by
  UniProt) and HLA-DPA1 and HLA-DPB1 by IMP (PMID:20356827, UniProt). HLA-DQB1
  does not. The query returned 4 hits, i.e. it can return positives, so the single
  negative is informative rather than an artefact of a malformed query.
- `projects/SURFACEOME.md` is explicit that the term is used "On its own
  evidence, where the gene genuinely sits on / is bound at the surface — not as a
  blanket surface call", and warns that "assigning `cell surface` to every TM
  receptor would be manufacturing annotations the curators declined to make".
  The bar is met here on the paper's own surface result, not on the `TRANSMEM
  230..250` helix: the heterodimer was detected at the surface and then shown to
  engage T cells there. This is the same kind of evidence that produced the
  HLA-DRA/HLA-DRB1 IDA rows.
- The abstract does not state the cell system for this experiment, so the review
  does not name one.

Deliberately **not** proposed:

- `GO:0005769` early endosome / `GO:0031901` early endosome membrane. The
  immunofluorescence line is the only one, the abstract names no stage marker and
  the full text is not readable here, so ORGANELLES rule 11's requirement of two
  independent unperturbed lines, each with a stage marker, is not met. Recorded as
  a suggested question and a curation gap instead.
- `GO:0005615` extracellular space for soluble DQB2. The sDQB2 work is a serum
  ELISA in a transplant cohort, and the transcript basis is hedged by its own
  authors ("could give rise to a soluble protein") [PMID:35083872].
- `GO:0046982` protein heterodimerization activity. The family review scopes it
  `SUBFAMILY_ONLY` to SF62, SF64, SF86 and SF50, none of which is DQB2's SF68, and
  a dimerisation term adds no more than `part_of GO:0042613` already does.
- `GO:0042608` T cell receptor binding. The superantigen result shows T-cell
  engagement but superantigens cross-link class II to TCR Vbeta outside the
  groove; no direct DQ2-TCR interaction has been measured.

## 8. Assessment of the Affinage record

`HLA-DQB2-deep-research-affinage.md` (run 2026-06-10) is broadly accurate: its
dated findings for PMID:2564844, PMID:1730881, PMID:22407913, PMID:31899802 and
PMID:35083872 were each checked against the cached abstracts and restate them
faithfully, including the hedges. Two defects:

1. **`molecular_activity: GO:0005198 structural molecule activity`** in its
   "Affinage mechanism profile" is the wrong activity for a class II beta chain.
   The groove-forming chain's informative molecular function is `GO:0042605`
   peptide antigen binding, which is what the family review assesses as SOUND at
   this gene's node; within PTHR19944 the family review scopes `GO:0005198`
   `SUBFAMILY_ONLY` to `PANTHER:PTHR19944:SF62` beta-2-microglobulin, the one
   subfamily it marks `diverged_from_family: true`. Filed as a WRONG_STATEMENT /
   CHECK defect against AFFINAGE.
2. **"preserved as an expressible gene across primates"** overstates its two
   cited sources, which describe the human locus as transcriptionally silent
   [PMID:1730881] and with no known protein product [PMID:2564844]; the one
   transcription observation is in owl monkey. Filed as a WRONG_STATEMENT /
   CHECK defect against AFFINAGE.

It also omits the whole 1989-2001 "silent locus" literature
(PMID:9036956, PMID:11334674, PMID:8475089) that frames why the 2012 result
mattered, and it does not flag that the only functional assay is a superantigen
assay. Because every claim of Affinage's that this review relies on is also in a
primary abstract that the review cites directly, the Affinage file is **not cited
in any `supported_by`** — citing it beside the paper it restates would add no
evidence. That is recorded in its `reference_review` as the deliberate outcome.

## 9. Open questions carried into the review file

1. Does a DQα2/β2 molecule bind and present conventional peptide antigen at all,
   or is the surface pool functionally restricted to superantigen-type
   engagement? This is the gene's central biological unknown.
2. Which of UniProt's five `ECO:0000269|PubMed:22407913` subcellular-location
   items does the full text of that paper actually support for DQβ2, given that
   the abstract reports only early endosomes and the cell surface?
3. Is the DQβ2 pool genuinely restricted to the *early* endosome, unlike
   classical class II molecules which load in the late endosomal/lysosomal MIIC,
   and if so what retains it there?
4. How is the locus transcribed in Langerhans cells at all, given the mapped
   cis-acting defect in its Z box [PMID:8475089] (only the Z box was tested for
   DQB2 itself in that study; its X-box result is for DQA2) and the unoccupied
   X/Y boxes found in vivo [PMID:11334674]?
5. Does the exon-4-deleted, transmembrane-less isoform 2 (P05538-2, VSP_045915
   removing 221..257 and with it TRANSMEM 230..250) account for the serum sDQB2
   measured by ELISA, and does it have a function of its own?

## 10. Curation gaps (not knowledge gaps)

- No experimental GO row of any kind exists on HLA-DQB2, although PMID:22407913
  supports at least `GO:0009986` cell surface and corroborates `GO:0005886`,
  `GO:0042613` and `GO:0050870`. Those citations are added to the existing rows
  here, and the one genuinely missing term is proposed as NEW.
- HLA-DQB1 (P01920) lacks a `GO:0009986` cell surface row that its DR, DP and
  (now) DQB2 counterparts carry; worth a curator's eye, but out of scope here.
- `just phylo` could not be run, so this gene has no `GENE-phylo.yaml`. It should
  be generated when `data.pantherdb.org` is reachable, and the `GO:0023026`
  verdict re-checked against the tree.
- `interpro/panther/PTHR19944/PTHR19944-review.yaml` has been corrected in this
  branch: `PANTHER:PTHR19944:SF68` and, on the same reasoning, `SF84` (HLA-DRB3 and
  HLA-DRB4), `SF97` (HLA-DRB5) and `SF94` (HLA-DQA2) were added to the
  `applicable_subfamilies` of its `GO:0042605` `term_assessment`, whose
  `scope_reason` already covers the whole PTN000460629 clade.
  `family_gene_crosscheck` now reports 0 conflicts.

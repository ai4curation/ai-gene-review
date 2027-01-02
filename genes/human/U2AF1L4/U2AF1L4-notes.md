# U2AF1L4 (Q8WU68) — research notes

Gene: U2AF1L4 (HGNC:23020), aka U2AF26, U2AF1-RS3, U2AF1L3. UniProt Q8WU68 / U2AF4_HUMAN,
entry version 195 (04-NOV-2026), sequence version 2. Reviewed. Chromosome 19, head-to-head
with PSENEN.

Protein size read off this entry's own SQ line, not from any paper's abstract:
`SQ   SEQUENCE   220 AA;  25744 MW;` — 220 residues, 25,744 Da. The protein name
("26 kDa subunit") is the historical mouse designation; the computed mass of the human
displayed isoform is 25.7 kDa.

Features (from the entry's own FT block):

- `ZN_FING 12..40` C3H1-type 1 (PROSITE-ProRule:PRU00723)
- `DOMAIN 65..147` RRM (PROSITE-ProRule:PRU00176)
- `ZN_FING 149..176` C3H1-type 2 (PROSITE-ProRule:PRU00723)
- `REGION 185..220` Disordered; `COMPBIAS 189..208` basic; `COMPBIAS 209..220` basic and acidic
- `INIT_MET 1` removed, `MOD_RES 2` N-acetylalanine, both `ECO:0000269|Ref.4`
- No signal peptide, no transmembrane segment, no EC number.

InterPro/family signatures on the entry: IPR009145 (U2AF_small), IPR000504 (RRM_dom),
IPR003954 (RRM_euk-type), IPR035979 (RBD_domain_sf), IPR012677, IPR000571 (Znf_CCCH);
PANTHER PTHR12620 "U2 SNRNP AUXILIARY FACTOR, SMALL SUBUNIT"; Pfam PF00076 (RRM_1) and
PF00642 (zf-CCCH, ×2); PROSITE PS50102 (RRM) and PS50103 (ZF_C3H1, ×2).

## The one fact that governs this whole review: the species of the evidence

Q8WU68 has **no experimental GO annotation of any kind** — not one IDA, IMP, IPI, IGI, HDA or
EXP row. QuickGO (geneProductId=UniProtKB:Q8WU68, read 2026-12-28) returns 35 annotations,
byte-for-byte the same set as this folder's `U2AF1L4-goa.tsv`: 22 Reactome TAS, 5 InterPro IEA,
4 PANTHER IBA, 3 UniProt subcellular-location IEA and 1 ARBA IEA. That is not an accident of
GOA lag. Every functional experiment ever published on "U2AF26" was done on the **mouse**
protein, and UniProt's human entry says so in its evidence tags: every sentence of
`CC FUNCTION`, `CC SUBUNIT` and `CC SUBCELLULAR LOCATION` carries
`{ECO:0000250|UniProtKB:Q8BGJ9}`, i.e. inferred by similarity from mouse U2af1l4.

The mouse orthologue Q8BGJ9 (U2AF4_MOUSE, U2af1l4, MGI:2678374, also 220 aa) has 19
annotations in QuickGO (read 2026-12-28), of which the experimental ones are only
localisation: `GO:0005634` nucleus EXP from PMID:11739736 and PMID:18460468, `GO:0016607`
nuclear speck EXP from PMID:11739736, `GO:0005737` cytoplasm EXP from PMID:18460468, and three
`GO:0005515` IPI rows from PMID:16819553 (with P26369 = mouse U2af2) and PMID:16819553 /
PMID:18460468 (with P70338 = mouse Gfi1 and O35658 = mouse C1qbp, both IntAct). Those
interactor accessions are themselves useful: they show that UniProt and IntAct read the Heyd
papers as mouse work, which the abstracts alone do not state. **The mouse orthologue has no
experimental BP or MF annotation either** — `GO:0000398` and `GO:0030628` are IBA/IEA on the
mouse entry too. So the splicing function of this paralogue, demonstrated three times over in
vitro and in cells, has never been captured as an experimental annotation in any species. That
is the single largest curation gap this gene presents, and it is a curation gap, not a
knowledge gap.

## Key papers

### PMID:11739736 — Shepard J, Reick M, Olson S, Graveley BR, Mol Cell Biol 2002
"Characterization of U2AF(26), a splicing factor related to U2AF(35)." Full text cached
(`full_text_available: true`, PMC134218), read in full. **Mouse protein throughout**: the cDNA
was assembled from "an adult mouse brain Uni-ZAP XR cDNA library", the expression constructs
encode "murine U2AF 26 (mU2AF 26 )", and the gene was cloned "from a mouse genomic DNA
library". The partners are human: hU2AF35, hU2AF65 and HeLa nuclear extract.

What the Results show:

- Sequence: "U2AF 35 and U2AF 26 share 89% primary amino acid sequence identity within the
  N-terminal 187 residues of the proteins", with the two zinc fingers identical and RNP-1 of
  the non-canonical RRM identical; the C-terminus "completely lacks a glycine tract, is fairly
  rich in proline, and contains only three RS, one RE, and no RD dipeptides".
- Localisation (Fig. 3, V5-tagged mouse protein transfected into HeLa cells): "U2AF 26 was
  observed to be localized exclusively to the nucleus and associated with nuclear speckles",
  the controls being "diffusely localized throughout the entire nucleus but were excluded from
  the nucleolus and were concentrated in a number of subnuclear speckles".
- Heterodimer (Fig. 4, baculovirus co-expression in Sf9): "U2AF 65 and U2AF 26 also copurified
  over these two columns in a stoichiometry of approximately 1:1" and "Gel filtration analysis
  of the purified recombinant proteins indicated that U2AF 26 and U2AF 65 are present in a
  complex".
- Splicing (Fig. 5, U2AF-depleted HeLa extract): "both U2AF 65 -U2AF 35 and U2AF 65 -U2AF 26
  were approximately twofold more effective in restoring splicing of this substrate than U2AF
  65 alone"; for the enhancer-dependent dsx-ASLV substrate "five- to sixfold more effective".
- 3' splice site (Fig. 6, gel shift): "the affinity of the U2AF 65 -U2AF 26 heterodimer for the
  dsx 3′ splice site ( K d = 60 nM) was nearly identical to that of the U2AF 65 -U2AF 35
  heterodimer"; with the AG deleted the enhancement falls from 15-20-fold to 4-fold.
- **Important limit on `GO:0030628`.** Direct AG contact by U2AF26 was *not* demonstrated. The
  authors infer it: "Given the similarity in the sequence of the RRM of U2AF 35 and U2AF 26 ,
  the well-documented interaction between U2AF 35 and the 3′ splice site AG ( 21 , 40 , 47 ),
  and the nearly identical behavior of the two proteins in our assays, we believe that U2AF 26
  , like U2AF 35 , can directly interact with the AG dinucleotide at the 3′ splice site."

### PMID:32116123 — Herdt O et al., RNA Biol 2020
"The zinc finger domains in U2AF26 and U2AF35 have diverse functionalities including a role in
controlling translation." Full text cached (`full_text_available: true`, PMC7549681), read in
full. Species is stated explicitly in Results: "The sequences correspond to the mouse ortholog,
which is basically identical to human U2AF35 at amino acid level"; the constructs are expressed
in human HEK293T and HeLa cells and in the mouse EL4 T-cell line.

- Splicing rescue (Fig. 3C): "U2AF35 knock-down is also rescued through the full-length paralog
  U2AF26 but not by U2AF26 lacking either the first or the second zinc finger ( Fig. 3C )." The
  knockdown is of *human* U2AF35 in HEK293T; the rescuing protein is mouse U2AF26.
- U2AF65 interaction (Fig. 2C, 4E): the ZnF2 deletion loses the interaction under high salt;
  "Again we observe the same pattern for the paralog U2AF26 ( Fig. 2C )".
- Contradicts a +1 preference: "in our knockdown and complementation assay U2AF26 rescues
  splicing of all eight U2AF35-dependent exons independent of the base at the +1 position".
  This bears directly on UniProt's "Shows a preference for AGC or AGA (By similarity)", which
  comes from a SELEX study the paper cites as its reference 31; the cached record carries no
  reference list, so that study's PMID is not named here rather than guessed.
- Cytoplasmic variant: "exclusion of U2AF26 exon 7 (U2AF26ΔE7) leads to the removal of three of
  the four zinc complexing residues of ZnF2 and 20 additional downstream amino acids, including
  α6"; it is induced on primary mouse T-cell activation and raises translation of a reporter
  when MS2-tethered to its 5'UTR in HEK293T and HeLa cells, partly through ZnF1 and RNP2.

### PMID:16819553 — Heyd F, ten Dam G, Möröy T, Nat Immunol 2006
"Auxiliary splice factor U2AF26 and transcription factor Gfi1 cooperate directly in regulating
CD45 alternative splicing." Abstract only in the cache (`full_text_available: false`); nothing is
quoted here from its figures. "U2AF26 promoted formation of the less-active CD45RO by
facilitating exon exclusion. Gfi1 antagonized that process by directly interacting with
U2AF26". The abstract does not name a species; the curated record does: UniProt's `GO:0005515`
IPI row on mouse Q8BGJ9 from this paper uses mouse U2af2 (P26369), and IntAct's uses mouse Gfi1
(P70338).

### PMID:18460468 — Heyd F, Carmo-Fonseca M, Möröy T, J Biol Chem 2008
Abstract only in the cache. "In contrast to the nuclear U2AF26, which displays active
nucleo-cytoplasmic shuttling, U2AF26DeltaE7 is localized in the cytoplasm. Our studies reveal a
nuclear localization sequence in the C-terminal exons 7 and 8 of U2AF26 that differs from the
known nuclear localization sequence in U2AF35. In addition, we could identify P32 as a protein
that is able to interact with U2AF26 through this domain". This is the source of UniProt's
`CC SUBCELLULAR LOCATION` note and of the `DOMAIN 162-220` statement, both by similarity.
IntAct curated the P32 interaction on the mouse entry with mouse C1qbp (O35658).

### PMID:24837677 — Preußner M et al., Mol Cell 2014
Abstract only in the cache. Mouse, and the title says so: "Rhythmic U2af26 alternative splicing
controls PERIOD1 stability and the circadian clock in mice." A light-inducible frame shift
generates a TIMELESS-homology C terminus that destabilises PERIOD1; "U2AF26-deficient mice show
nearly arrhythmic PERIOD1 protein levels". UniProt's own `CC CAUTION` warns against carrying
this to human: "Existence of circadian and light-inducible alternative splicing of U2AF1L4
similar to the mouse in human and rat is not yet proven."

### PMID:30200840 — Goldammer G et al., RNA Biol 2018
Abstract only in the cache. Mouse minigene dissection of the cis-elements driving the rhythmic
U2af26 splicing switch; SRSF2 and SRSF7 are the trans factors. This is about *regulation of*
U2af26, not a function of the U2AF26 protein, so it supports no row on this gene.

### PMID:17312947 — Chen F et al., DNA Seq 2006
Abstract only in the cache. The only primary paper on the *human* gene product: cloning of a
767 bp splice variant with a 181-codon ORF, and RT-PCR showing "this isoform has different
expression pattern with U2AF1L3 and is highly expressed in heart, brain and lung". It
establishes transcript existence and tissue distribution, not function. It is reference [1] of
the UniProt entry and the source of the `TISSUE SPECIFICITY` block (`ECO:0000269`, the only
experimental evidence tag on any CC line of this entry).

### Searched and found nothing further on the human protein
Europe PMC searches for "U2AF1L4" (138 hits) and "U2AF26" (66 hits) on 2026-12-28 return, for
the human gene, only: PMID:22022969 (an enhancer in intron 2 of the human gene, HeLa reporter
assays — a *cis* element, not the protein), PMID:23246698 (the PSENEN/U2AF1L4 bidirectional
promoter), PMID:24466755 / PMID:26085358 / PMID:27143377 (U2afll4 and Gfi1 mRNA levels in T
cells), and transcriptomic/prognostic screens in which the gene appears as one of many. The
candidate that looked most promising, PMID:25779042 "Identification of U2AF(35)-dependent exons
by RNA-Seq", is about U2AF1 isoforms U2AF35a/b and about PUF60 and CAPERα; its abstract names
no work on U2AF26. No human loss-of-function, interaction or activity study was found. The
entry's PE 1 ("Evidence at protein level") rests on the N-terminal protein sequencing of
residues 2-13 in Ref.4, an unpublished submission from a colon-carcinoma sample.

## Isoform structure — coordinates checked against this entry's own FT block

Three isoforms. Comparing the `VAR_SEQ` coordinates with the feature coordinates, rather than
assuming:

- `VSP_029264` removes residues **45..83** in isoforms 2 and 3. The RRM is annotated at
  **65..147**, so this deletion removes residues 65-83, the first 19 residues of the 83-residue
  RRM. It does not touch either zinc finger (12-40 and 149-176).
- `VSP_029265`, in isoform 2 only, replaces residues **143..220** with an unrelated 103-residue
  sequence. That removes `ZN_FING 149..176` (ZnF2) in its entirety and the whole of the
  `REGION 162-220` that UniProt calls "essential for the nuclear import of the protein". Isoform
  2 is therefore the human protein form that structurally resembles the mouse U2AF26ΔE7 /
  ΔE6-7 variants, whose C-terminal frame shift and cytoplasmic localisation are what
  PMID:18460468, PMID:24837677 and PMID:32116123 are about. Whether human isoform 2 is actually
  the orthologous variant is not established here and is left as a question, not asserted.
- Isoform 3 keeps 143-220, so it keeps ZnF2 and the import region, and differs from the
  displayed isoform only by the 45-83 deletion.

A further point a reader should know: the **displayed** isoform Q8WU68-1 is the 220-residue form,
the same length as mouse Q8BGJ9, and it is the form the orthology inferences implicitly describe.
But the entry's `DR` lines give CCDS and RefSeq only for the two shorter forms — `CCDS12473.1`
[Q8WU68-2], `CCDS42551.1` [Q8WU68-3], `NP_659424.2` [Q8WU68-2], `NP_001035515.1` [Q8WU68-3] —
and `MANE-Select` is `ENST00000378975.8 / NP_001035515.1`, i.e. **isoform 3**. Isoform 1 is not
unsupported (it has `ENST00000412391.6`, `uc002obe.5` and `ProteomicsDB 74637`), but the
reference transcript for this human gene encodes a protein missing part of its RRM. This is
recorded as an observation about the entry, not as a gene-model defect.

## The IBA rows: what the node is and who seeded it

Four IBA rows, all on PAINT node `PANTHER:PTN000289700`, family PTHR12620. `data.pantherdb.org`
is blocked in this environment, so `just phylo` cannot run, there is no `U2AF1L4-phylo.yaml`,
and there is **no** `interpro/panther/PTHR12620/` directory in this checkout — so neither a
family review nor a `-paint.tsv` seed export nor an `-entries.csv` subset exists to compare
against. `python -m ai_gene_review.validation.family_gene_crosscheck` has nothing to check,
because there is no family review for PTHR12620; no FAMILY_GENE_DISAGREEMENT is possible.
No IBA row is overruled in this review, so no tree citation is required by
`missing_tree_evidence`.

Every seed id was resolved at its source rather than guessed:

| WITH/FROM id | what it is | how resolved |
|---|---|---|
| `UniProtKB:Q01081` | human U2AF1, "Splicing factor U2AF 35 kDa subunit", 240 aa | EBI proteins API |
| `UniProtKB:Q15696` | human ZRSR2, "U2AF 35 kDa subunit-related protein 2", 482 aa | EBI proteins API |
| `MGI:MGI:98885` | mouse **Zrsr2-ps1** (historically U2af1-rs1), UniProt Q64707 / U2AFL_MOUSE | EBI proteins API, MGI cross-reference |
| `RGD:1559763` | rat **Zrsr2** (NCBI Gene 302670, synonym RGD1559763) | NCBI eutils esearch + efetch |
| `FB:FBgn0017457` | *Drosophila* U2af38, Q94535 / U2AF1_DROME | EBI proteins API FlyBase cross-reference |
| `WB:WBGene00006698` | *C. elegans* uaf-2, Q9U2U0, "Splicing factor U2AF 35 kDa subunit" | EBI proteins API WormBase cross-reference (gene ID WBGene00006698, designation uaf-2) |
| `PomBase:SPAP8A3.06` | *S. pombe* U2AF23, Q09176 / U2AF1_SCHPO | EBI proteins API PomBase cross-reference |
| `PANTHER:PTN000289700` | the PAINT node itself | not resolvable, host blocked |

Two observations follow, and neither is a reason to overrule anything.

1. **Neither mammalian U2AF1L4 is a seed.** Not the human gene (which has no experimental row,
   so could not be), and not mouse U2af1l4 / MGI:2678374 either, because the mouse entry's
   experimental rows are localisation and protein binding only. The node's descendant evidence
   comes from U2AF1 orthologues, ZRSR2 orthologues and the invertebrate and fission-yeast small
   subunits. The IBA is therefore doing real work here: it is the only route by which the
   splicing function reaches this gene at all.
2. **One seed is a rodent retrogene.** `MGI:MGI:98885` is now called Zrsr2-ps1 by MGI and
   UniProt, i.e. a ZRSR2-related, intronless rodent locus, not a U2AF1 orthologue. Per
   CLAUDE.md a short or odd donor list is not weak support and donor composition does not refute
   a PAINT curator's node placement, so this is recorded as colour and not used as an argument.

UniProt's own `CC CAUTION` is relevant to the IBA at the same time: "Orthologs of U2AF1L4 do not
appear to exist in lower eukaryotes, Drosophila, C.elegans, plants, or vertebrates such as
Xenopus or zebrafish." That is a statement about *U2AF1L4* specifically, not about PTHR12620:
the fly, worm and yeast seeds are the single small U2AF subunit of those organisms, which is the
U2AF1 orthologue. The node is ancestral to both paralogues, which is exactly why it transfers.
There is no contradiction between the caution and the IBA, and I say so on the rows rather than
treating the caution as evidence against them.

## The 22 Reactome TAS rows

All 22 cite `GO:0005654` nucleoplasm, all dated 20160519, and every one has a cached entry under
`reactome/`. Read in full, they are: the three mRNA-export events (R-HSA-159101, R-HSA-75096,
R-HSA-8849157), the five spliceosome-assembly events (R-HSA-9770119 E complex, R-HSA-9770129 A
complex, R-HSA-9770132 pre-B, R-HSA-9770142 B, R-HSA-9770145 Bact), one Dengue NS5 event
(R-HSA-9921507), and thirteen cleavage-and-polyadenylation events (R-HSA-9970141, -9970179,
-9970189, -9970190, -9970191, -9970193, -9970282, -9970294, -9970318, -9970320, -9970428,
-9970429, -9970431). 3 + 5 + 1 + 13 = 22, which is the row count in `U2AF1L4-goa.tsv`
(`grep -c 'Reactome:R-HSA'` = 22, of 35 data rows).

Only three of the 22 summaries mention U2AF at all, counted by a case-insensitive search over
all 22 cached files. R-HSA-9770119 names it as the complex it is: "U2AF1:U2AF2 heterodimer (also
called the U2AF35:U2AF65 heterodimer or the U2AF complex) binds the polypyrimidine tract of the
intron and the 3' splice site". R-HSA-9770129 says "U2AF bound to the intron polypyrimidine tract
and the 3' splice site are present in Spliceosomal E complexes" and describes its release. And
R-HSA-75096's participant recital lists both a "U2AF 65 kDa subunit" and a "U2AF 35 kDa subunit"
molecule. **None of the 22 names U2AF1L4 or U2AF26**, and none of the fourteen events the defect
below queries, the thirteen cleavage-and-polyadenylation events and the Dengue event, mentions
U2AF at all. The gene reaches these events as
a member of Reactome's set for the small U2AF subunit, which is also why the identical 22 rows
sit on human U2AF1 (Q01081) — verified in QuickGO on 2026-12-28.

The GO claim those rows make — that this protein is in the nucleoplasm — is right, so none of
them is removed. What is worth a query to Reactome is whether U2AF1L4 is intended as a
participant in the thirteen 3'-end-processing events and the Dengue event, where no U2AF subunit
is a described participant; that is filed as one `SUSPECTED` / `CHECK` source defect, not as a
removal, because CLAUDE.md puts "a Reactome event summary does not name the gene" squarely in
the "could be overturned by the participant list" class.

## Comparator check for the term I decided *not* to propose

The obvious candidate `NEW` row is `GO:0000381` regulation of alternative mRNA splicing, via
spliceosome: UniProt states "Also participates in the regulation of alternative pre-mRNA
splicing. Activates exon 5 skipping of PTPRC during T-cell activation", PMID:16819553 is exactly
that experiment and PMID:32116123 shows rescue of alternative-exon splicing. Ancestry first, from
QuickGO `ancestors?relations=is_a,part_of` (2026-12-28): `GO:0000398` is **not** in
`GO:0000381`'s closure and `GO:0000381` is not in `GO:0000398`'s, so neither is an is_a/part_of
ancestor or descendant of the other; the regulates-inclusive closure does connect them (through
`GO:0048024` regulation of mRNA splicing, via spliceosome), but the redundancy rule uses the
is_a/part_of one. The term is not on any obsoletion drop list in `projects/`.

So the flat redundancy bar does not block it, and the comparator check decides it instead. Run
by term id, as CLAUDE.md requires after the GZMB failure, and **paginated** over all three
pages: `goId=GO:0000381&taxonId=9606,10090` returns 519 exact-term annotations (exact term, not
descendant-inclusive) over 157 distinct symbols. They are the sequence-specific regulators —
SRSF1, SRSF2, SRSF3, SRSF5, SRSF6, SRSF7, SRSF9, SRSF10, SRSF12, NOVA1, NOVA2, RBFOX1/2/3,
CELF1-6, PTBP1, TIA1, TIAL1, KHDRBS1/2/3, MBNL1/2, HNRNPA1, HNRNPL, HNRNPU, RBM4/5/7/11/14/15/
15B/20/24/25/47, TRA2B, DDX5, DDX17, FMR1, WTAP, YTHDC1 and the rest — and they include
**PUF60**, a U2AF65-related protein. They do not include U2AF1, U2AF2, ZRSR2 or U2AF1L4, in
either species, under any evidence code. PUF60 being in and U2AF2 being out is the sharp form of
the result: this is a convention about what the term is for, not a twenty-year oversight across
the U2AF core. The query demonstrably returns positives, so the negative is not a malformed-query
artefact. No `NEW` row is proposed; the question goes to `suggested_questions` instead.

`GO:0030628` has 5,677 exact-term annotations overall and 35 in human and mouse (exact term),
covering U2AF1, U2AF2, ZRSR2, ZRSR2P1, U2AF1L4, SLU7, HNRNPK and their mouse counterparts;
`GO:0089701` has 9,129 overall and 79 in human and mouse (exact term), adding SF1, PDCD7 and
Zrsr1. Both are therefore live, in-use terms for exactly this cohort.

## Verdict summary

35 rows, 11 distinct terms.

| term | rows | action |
|---|---|---|
| `GO:0030628` pre-mRNA 3'-splice site binding | 1 IBA | ACCEPT (core MF) |
| `GO:0003723` RNA binding | 1 IEA | TOO_GENERAL |
| `GO:0003676` nucleic acid binding | 1 IEA | TOO_GENERAL |
| `GO:0046872` metal ion binding | 1 IEA | MODIFY → `GO:0008270` zinc ion binding |
| `GO:0000398` mRNA splicing, via spliceosome | 1 IBA + 1 IEA | ACCEPT both |
| `GO:0089701` U2AF complex | 1 IBA + 1 IEA | ACCEPT both |
| `GO:0005681` spliceosomal complex | 1 IBA | ACCEPT |
| `GO:0005634` nucleus | 1 IEA | ACCEPT |
| `GO:0005654` nucleoplasm | 1 IEA + 22 TAS | ACCEPT (all 23, one action) |
| `GO:0016607` nuclear speck | 1 IEA | KEEP_AS_NON_CORE |
| `GO:0005737` cytoplasm | 1 IEA | KEEP_AS_NON_CORE |

No `NEW` rows. No `REMOVE`. The GOA set for this gene is, unusually, broadly correct: what is
wrong with it is granularity in two MF rows and one metal-ion row, and the fact that nothing in
it is experimental when experiments exist on the orthologue.

Notes on three of these:

- `GO:0089701` U2AF complex is **not** an is_a/part_of descendant of `GO:0005681` spliceosomal
  complex, checked both ways in QuickGO: `GO:0089701`'s closure is GO:0005575, GO:0005622,
  GO:0005634, GO:0032991, GO:0043226/7/9, GO:0043231, GO:0110165, GO:0140513; `GO:0005681`'s
  adds GO:1990904 and does not contain GO:0089701. So keeping both is not a parent/child
  redundancy, and both can be kept.
- `GO:0016607` nuclear speck **is** an is_a/part_of descendant of `GO:0005654` nucleoplasm,
  which is a descendant of `GO:0005634` nucleus (QuickGO, 2026-12-28). The nuclear series is
  nonetheless kept rather than collapsed, following the corpus convention: of the 10,508
  annotation blocks under `genes/` whose `term.id` is exactly `GO:0005634`, 7,384 are ACCEPT,
  2,211 KEEP_AS_NON_CORE and 163 TOO_GENERAL (counted 2026-12-29 with a YAML parser over
  `genes/*/*/*-ai-review.yaml`); the speck row is
  non-core because speckles are the storage compartment and the splicing activity happens in the
  nucleoplasm. Whether `projects/ORGANELLES.md` should be extended to the nucleus is in
  `suggested_questions`. The rationale that would carry over is the one CLAUDE.md states for the
  six organelles the policy does cover - "The organelle term is informative" and "Knowing a
  protein is in the mitochondrion is a real claim even when its membrane or lumen is also known"
  - and those words are CLAUDE.md's rather than the project page's;
  no carve-out is claimed here: the page scopes its policy to mitochondrion, ER, Golgi,
  peroxisome, lysosome and endosome and says "the nucleus, the other series organelles and
  plastids come later", while its rule 5 calls the nucleus "a special case" whose useful
  refinement is internal structure (it names chromatin, nucleolus, speckles and the nuclear
  pore) and files that case among the questions that "should get their own sections later". Read
  on its own, rule 5 would favour the speckle over the root, which is the opposite of what the
  six-organelle rationale implies; the phrase "not covered yet" is CLAUDE.md's, not the page's.
- `GO:0046872` is MODIFYed rather than kept because this row's own evidence names the metal:
  `IPR000571` is the CCCH-type zinc-finger signature, and the entry carries two `ZN_FING`
  C3H1-type features with PROSITE-ProRule evidence. That distinguishes it from the generic-
  signature case the 2026-11-14 maintainer ruling bars, and matches the dominant corpus
  treatment of this row (237 MODIFY against 133 KEEP_AS_NON_CORE, 120 ACCEPT and 61
  TOO_GENERAL).
  `TOO_GENERAL` is unavailable because no descendant of `GO:0046872` is asserted on this gene.
  (Those are counts of annotation blocks under `genes/` whose `term.id` is exactly `GO:0046872`,
  634 in all, counted 2026-12-29 with a YAML parser over `genes/*/*/*-ai-review.yaml`.)

## Defects recorded

- **AFFINAGE, confirmed.** The record's front matter says `uniprot_accession: Q9H665`. Q9H665 is
  IGFLR1, "IGF-like family receptor 1", 355 aa (EBI proteins API, 2026-12-28) — not this gene,
  not a splicing factor, not even nuclear. The correct accession is Q8WU68. The field is right
  in every other Affinage record checked (MEIKIN A0A087WXM9, AGAP3 Q96P47, NETO1 Q8TDF5, PANX3
  Q96QZ0, TDRD1 Q9BXT4 all match their reviews' `id`), so this is a one-off, not a convention.
- **AFFINAGE, probable.** Its `molecular_activity` grounding lists `GO:0140098` catalytic
  activity, acting on RNA and `GO:0140110` transcription regulator activity. Neither is a
  function of this protein: it has no catalytic domain and no EC number, and nothing in the
  cited literature has it regulating transcription — the Gfi1 connection runs the other way, a
  transcription factor binding a splicing factor. `GO:0045182` translation regulator activity is
  at least traceable to the mouse ΔE7 tethering assay and is treated as a lead, not a defect.
  Its `localization` list gives `GO:0005829` cytosol where the evidence supports only
  `GO:0005737` cytoplasm; that is a granularity stretch rather than a clear error, so it is not
  filed, and is recorded here instead.
- **AFFINAGE, narrative.** The "current model" paragraph states mouse results as properties of
  the human gene without qualification in four of its seven findings (only the 2014 circadian
  row says "in mice"). This is noted in `reference_review` rather than filed as a separate
  defect, because it is a property of the genre rather than a discrete wrong value.
- **UNIPROT, probable.** `CC FUNCTION` ends "Shows a preference for AGC or AGA (By similarity)",
  which PMID:32116123 contradicts for splicing rescue. Filed as `OUTDATED_STATEMENT` /
  `CHECK`.
- **UNIPROT, confirmed, minor.** The `CC DOMAIN` line "The second zinc finger in necessary for
  interaction with GFI1 and for alternative pre-mRNA splicing events. {ECO:0000250}." carries a
  bare `ECO:0000250` with no source accession, unlike every other by-similarity statement in the
  entry, which names `UniProtKB:Q8BGJ9`. (It also reads "in necessary" for "is necessary".)
- **REACTOME, suspected.** Whether U2AF1L4 belongs in the participant sets of the thirteen
  cleavage-and-polyadenylation events and the Dengue NS5 event, as discussed above.

## Open questions and gaps

- Nothing whatever is known about the *human* protein's activity. The whole annotation set,
  experimental or not, is an inference from a mouse protein of the same length. A single
  co-immunoprecipitation of endogenous human U2AF1L4 with U2AF2 from a human cell line would
  convert the complex and splicing annotations from inference into evidence.
- Which human isoform is the functional one, given that MANE-Select encodes isoform 3, which
  lacks 19 residues of the RRM, and that the mouse-equivalent full-length form has neither CCDS
  nor RefSeq.
- Whether human isoform 2 is the counterpart of the mouse cytoplasmic ΔE7 variant, and whether
  the human protein has the translation-activating activity reported for that variant. If it
  does, `GO:0045182` or `GO:0008494` would become candidates; at present the evidence is mouse,
  overexpression and tethering, so no row is proposed.
- A genuine biological unknown, as opposed to a curation gap: what, if anything, U2AF1L4 does
  that U2AF1 does not. Both substitute for each other in every assay tried so far, and the
  +1-position specificity difference reported from SELEX was not reproduced in the cell-based
  rescue. The paralogue has been retained in mammals, which implies a function not yet assayed.
- 18 BioGRID and 10 IntAct records exist for Q8WU68, yet the gene carries no `GO:0005515` row in
  either GOA or QuickGO. That is a curation gap at the interaction databases, not a knowledge
  gap, and it is not proposed as a row here because bare protein binding is uninformative under
  the repository's protein-binding policy.

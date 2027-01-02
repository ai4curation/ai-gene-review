# DYNLRB2 (Q8TF09) — research notes

Gene: DYNLRB2, dynein light chain roadblock-type 2 (HGNC:15467, UniProtKB Q8TF09).
Synonyms in the literature and in UniProt: DNCL2B, DNLC2B, ROBLD2, Robl2, roadblock-2,
km23-2. The UniProt flat file in this folder gives the sequence as `SEQUENCE 96 AA;
10855 MW;`, i.e. a 96-residue, ~10.9 kDa protein with a single Roadblock/LC7 domain
(Pfam PF03259, InterPro IPR004942; family-level signature IPR016561 DYNLRB1/2;
PANTHER PTHR10779, whose official name in `interpro/panther/panther.obo` is
`DYNEIN LIGHT CHAIN ROADBLOCK`). There is no transmembrane segment, no catalytic
domain and no nucleotide-binding site.

Name collision to keep in mind: a long non-coding RNA called `DYNLRB2-2` /
`DYNLRB2-AS1` has its own small literature on macrophage cholesterol efflux and
on nasopharyngeal-carcinoma drug resistance. That RNA is not this protein, and
Europe PMC searches on the bare symbol return mostly those papers plus
GWAS/expression tables. None of the GOA rows reviewed here comes from that work.

## Starting point: the GOA file

`DYNLRB2-goa.tsv` holds **27 rows** (counted with a CSV parser over the file; the
per-class counts below were re-checked with `grep -c`):

- by evidence code: IBA 5, IEA 4, NAS 9, TAS 8, ISS 1;
- by assigning group: Reactome 8, UniProt 7, ComplexPortal 6, GO_Central 5, InterPro 1;
- 14 distinct terms, four of them on more than one row: GO:0005868 cytoplasmic dynein
  complex (4 rows: IBA, IEA GO_REF:0000120, ISS GO_REF:0000024, NAS PMID:11750132),
  GO:0005929 cilium (5 rows: NAS PMID:30065109 plus four Reactome TAS),
  GO:0097542 ciliary tip (5 rows: IEA GO_REF:0000117 plus four Reactome TAS) and
  GO:0007018 microtubule-based movement (3 rows: IBA, IEA GO_REF:0000002, NAS
  PMID:11750132).

There is **no positive experimental row** on the human entry — that is why the gene
was selected for this batch. No two rows are byte-identical once the DATE column is
ignored, so there is no duplicate-assertion defect to file.

## What the protein actually is

DYNLRB2 is one of the two mammalian Roadblock/LC7-class dynein light chains. The
light chains sit on the intermediate chains at the base of the motor
[source: PMID:14752807 "The Roadblock/LC7 class of light chains associate with the intermediate chains at the base of the soluble dynein particle."].
Both paralogues bind the intermediate chains directly
[source: PMID:12077152 "We find that both members of the roadblock family bind directly to all of the intermediate chain isoforms of mammalian cytoplasmic dynein."].
UniProt's own curated function statement is explicit that the protein is
non-catalytic
[source: file:human/DYNLRB2/DYNLRB2-uniprot.txt "Acts as one of several non-catalytic accessory components of the cytoplasmic dynein 1 complex"].

Three different motors use it, and the review turns on keeping them apart.

1. **Cytoplasmic dynein-1.** Mouse testis DYNC1I1/2 immunoprecipitates pull DYNLRB2
   down, and yeast two-hybrid confirms the light chain binds the intermediate chains
   directly
   [source: PMID:36973253 "successfully co-immunoprecipitated DYNLRB2 as well as other dynein subunits (Fig. 1f). The reciprocal DYNLRB2 IP co-immunoprecipitated dynein subunits (Supplementary Fig. 2a), and yeast two-hybrid analyses also confirmed the direct interactions between DYNLRB2 and the ICs"].
   For the **human** protein the same paper is decisive: FLAG-tagged human DYNLRB2
   expressed in HeLa cells purifies active GFP-dynein complexes
   [source: PMID:36973253 "we transfected either FLAG-hDYNLRB1 or FLAG-hDYNLRB2 into HeLa cells stably expressing GFP-labeled dynein HC and purified the active GFP–dynein complexes by FLAG-IP (Fig. 8b)"],
   and those complexes are processive on microtubules
   [source: PMID:36973253 "The following single-molecular analyses demonstrated that both dynein complexes moved processively along the in vitro-polymerized MTs with comparable velocities"].

2. **Cytoplasmic dynein-2 (the IFT retrograde motor).** The composition of the human
   dynein-2 complex was defined by GFP-nanotrap proteomics of WDR34 in human RPE1
   cells, and roadblock-2 was among the light chains recovered
   [source: PMID:25205765 "all known dynein-1 light chain isoforms (LC8-1 and LC8-2, Tctex-1 and Tctex-3, and roadblock-1 and roadblock-2) were identified in association with mGFP–WDR34"],
   which the paper states as a conclusion
   [source: PMID:25205765 "We define several subunits common to both dynein-1 and dynein-2, including TCTEX-1 (also known as DYNLT1) and TCTEX-3 (also known as DYNLT3), roadblock-1 (also known as DYNLRB1) and roadblock-2 (also known as DYNLRB2), and LC8-1 and LC8-2 light chains (DYNLL1 and DYNLL2, respectively)."].
   Visible-immunoprecipitation mapping in HEK293T cells places the roadblock pair on
   the WDR34 intermediate chain
   [source: PMID:29742051 "The intermediate-chain WDR34 interacted with a limited set of light chains, namely DYNLL1/DYNLL2 and DYNLRB1/DYNLRB2."],
   and removing that interaction breaks retrograde ciliary traffic
   [source: PMID:30649997 "These observations together indicate that interactions of WDR34 with both DYNLL1/DYNLL2 and DYNLRB1/DYNLRB2 are essential for dynein-2–mediated retrograde trafficking of ciliary proteins."].
   (Caveat worth recording: the deletion mapping in that paper was done against
   DYNLRB1, and the two paralogues are treated as interchangeable throughout
   [source: PMID:30649997 "DYNLL1 and DYNLL2, DYNLRB1 and DYNLRB2, and DYNLT1 and DYNLT3, play interchangeable roles"].)
   Reconstitution of human dynein-2 in insect cells also included the roadblock pair
   [source: PMID:31451806 "incorporating three types of light chain (LC) shared with other dyneins2,33,34 (DYNLRB, DYNLL, DYNLT; referred to here as RB, LC8, and TCTEX)"],
   and a review states the same
   [source: PMID:30065109 "Proteomic studies suggest that human dynein-2 additionally associates with all of the Roadblock, LC8, and TCTEX isoforms found in dynein-1 [72]."].

3. **Axonemal dynein — the finding that is not in GOA at all.** UniProt's own entry
   cross-references PDB 8J07 for residues 1-96 of Q8TF09 (`DR PDB; 8J07; EM; 4.10 A;
   k5/m5/o5/q5=1-96.`). PDBe's entry summary for 8J07 gives the title as
   (not quoted from a cached file) 96nm repeat of human respiratory doublet microtubule
   and associated axonemal complexes, released 2023-07-26, with the primary citation
   "Axonemal structures reveal mechanoregulatory and disease mechanisms." (PMID:37258679).
   PDBe's molecule list for 8J07 assigns entity 90 (Dynein light chain roadblock-type 2)
   to chains k5/m5/o5/q5 and entity 89 (Dynein light chain roadblock-type 1) to
   k4/m4/o4/q4, beside entities 86-88 (dynein axonemal intermediate chains 3, 4 and 7),
   entity 91 (an AAA+ ATPase domain protein) and entity 92 (dynein axonemal heavy
   chain 2) — i.e. the two-headed inner dynein arm of the 96-nm repeat
   [source: PMID:37258679 "In a 96-nm repeat, there are six different single-headed inner dynein arms (IDAa–IDAe and IDAg), one double-headed inner dynein arm (IDAf) and four identical multi-headed outer dynein arms (ODAs)."].
   The structure is of human material
   [source: PMID:37258679 "We used single-particle cryo-electron microscopy (cryo-EM) and integrative modelling to build atomic models of the 96-nm modular repeats of axonemes from Chlamydomonas reinhardtii flagella and human respiratory cilia."].
   Caveat: the map is at 4.10 Å and the two roadblock paralogues are ~75% identical
   [source: PMID:36973253 "DYNLRB1 and DYNLRB2 share 75% amino acid identity (Supplementary Fig. 7a)"],
   so which paralogue sits in which of the two adjacent sites rests on the depositors'
   own modelling rather than on side-chain density; the cached full text of
   PMID:37258679 in `publications/` contains no occurrence of "light chain" or
   "roadblock" (checked by grep), so the chain assignment is read from the deposition,
   not from the paper's text.
   Two older observations line up with an axonemal pool: the roadblock antibody of
   PMID:14752807 stains sperm flagella
   [source: PMID:14752807 "In testis, Robl is found in Leydig cells, spermatocytes, and sperm flagella."]
   (that antibody recognises both paralogues with a stated 5-10 fold preference for
   Robl2, so it is supportive rather than paralogue-specific), and the Dynlrb2-null
   mice develop hydrocephalus, which the authors read as a possible axonemal role
   [source: PMID:36973253 "which, together with our observation, suggests that DYNLRB2 might play temporal roles in cilia development in the juvenile brain as a subunit of axonemal dynein"].
   Human tissue distribution fits: the UniProt entry's HPA cross-reference reads
   `Group enriched (choroid plexus, fallopian tube, testis)` — two multiciliated
   epithelia and the testis.

## The paralogue split: DYNLRB1 is mitotic, DYNLRB2 is meiotic (mouse)

PMID:36973253 (He et al. 2023, Nat Commun) is the one paper whose subject is this
gene. In **mouse**:

- protein is testis-restricted in the adult
  [source: PMID:36973253 "Western blotting showed the expression of the DYNLRB2 protein exclusively in testes and not in any somatic tissues, suggesting that DYNLRB2 is testis-specific at the protein level in adult mice (Fig. 1c)."];
- it is at spindle poles and kinetochores of dividing spermatocytes, and is
  undetectable in prophase I
  [source: PMID:36973253 "we could not detect any specific signals in prophase I spermatocytes, there were strong focal signals at the spindle poles in metaphase I and II spermatocytes (Fig. 1h) and these signals co-localized with another dynein subunit, DYNC1LI2 (Fig. 1i)."];
- it is not at meiotic telomeres, where dynein-dynactin does act in prophase I
  [source: PMID:36973253 "the telomeric localization of dynein–dynactin and the completion of homologous recombination were completely intact in Dynlrb2−⁄− spermatocytes (Supplementary Fig. 4a–c, e), indicating that DYNLRB2 is dispensable for prophase I-specific dynein function but plays specific roles in metaphase I."];
- knockout spermatocytes build multipolar meiosis I spindles
  [source: PMID:36973253 "had more than two spindle poles thus forming multipolar spindles (Fig. 3a, b)."];
- the mechanism is loss of NuMA from the poles, not loss of the motor
  [source: PMID:36973253 "reduction in NuMA intensity in Dynlrb2−⁄− spermatocytes compared to the WT controls (Fig. 6k)."]
  [source: PMID:36973253 "at spindle poles were not affected in Dynlrb2−⁄− spermatocytes, suggesting that dynein complex formation and its retrograde motor activity are not affected by the loss of the DYNLRB2 subunit (Fig. 6f–h)."];
- mitosis is untouched by the knockout
  [source: PMID:36973253 "Both embryonic fibroblasts and ear fibroblasts derived from Dynlrb2−⁄− mice showed normal mitosis progression with the formation of normal bipolar spindles (Fig. 4a, b)."].

All of that is rodent in vivo work. The human-protein results in the same paper are
the HeLa/HEK293 rescue and single-molecule experiments cited above, which show that
human DYNLRB2 assembles into a processive dynein and can substitute for DYNLRB1 in
mitosis when expressed — not that it does so in any human cell natively.

## TGF-beta/Smad3 signalling (the km23-2 literature)

Two papers from one laboratory, both with experiments in **human HaCaT** keratinocytes:

- PMID:19711352: ligand-dependent association with endogenous TGF-beta receptor II
  [source: PMID:19711352 "TGFβ induced a rapid interaction of km23-2 with endogenous TβRII at 5 min after TGFβ addition (lane 3)."],
  and siRNA knockdown selectively costs a Smad3-dependent response
  [source: PMID:19711352 "Our results demonstrate that blockade of km23-2 specifically decreased TGFβ induction of PAI-1 gene transcription, whereas km23-1 was not required for this TGFβ/Smad3-specific response."]
  [source: PMID:19711352 "However, in contrast to km23-1, siRNA blockade of km23-2 decreased the ability of TGFβ to induce both PAI-1 gene expression and p21 protein expression, two major TGFβ/Smad3-specific responses."].
  The paper states the identity of km23-2 explicitly
  [source: PMID:19711352 "Here we describe km23-2 (DYNLRB2), another mammalian ortholog of Chlamydomonas LC7 and Drosophila robl"].
- PMID:23781147: the same blockade costs Smad7 promoter activation, and the authors
  propose a cargo-receptor role
  [source: PMID:23781147 "we demonstrate that blockade of km23-2 decreased TGFß activation of the human Smad7 promoter Smad7-Luc, an endogenous Smad3-target promoter."]
  [source: PMID:23781147 "Thus, our data demonstrate a novel function for km23-2 as a motor receptor to recruit Smad3 to the dynein complex for intracellular transport, thereby mediating Smad3-dependent TGFß signaling."].
  Other experiments in that paper used rat IEC4-1 cells and mink Mv1Lu cells; the
  Smad7-Luc reporter and the receptor/DIC immunoprecipitations were in HaCaT.

Caveats recorded with the NEW row: the work is from a single group (Mulder), is
seventeen years old without independent replication, and GOA carries no TGF-beta
term on either roadblock paralogue. The early-endosome localisation reported in
PMID:23781147 is ligand-stimulated and from one line, which does not meet the
two-independent-lines bar that `projects/ORGANELLES.md` rule 11 sets for an endosome
stage row, so no endosome term is proposed.

## Murine leukaemia virus and neurodevelopment (not annotated here)

- PMID:28250122 and PMID:33980598 (Arriagada laboratory) show that DYNLRB2 knockdown
  reduces MLV infection and slows retrograde transport of the MLV preintegration
  complex, with no effect on HIV-1. This is a virus co-opting the host motor; the
  host protein's own activity is already captured by the microtubule-based movement
  rows, so no viral term is proposed.
- PMID:41491239 is a genome-wide CRISPR screen in mouse embryonic stem cells;
  `Dynlrb2` is one of eight genes for which mouse models were made, and the abstract
  reports "microcephaly in half of the cases" across those eight — it does **not**
  say that the Dynlrb2 model was one of the microcephalic ones. The Affinage record
  asserts that it was (see the reference review). This is phenotype/necessity
  evidence at best and supports no annotation.
- PMID:41651028 is a toxicology paper (lithium manganate, Mid1-directed degradation,
  hippocampal retrograde transport) in mice; again necessity, not participation.

## Verdicts, row by row

ACCEPT: GO:0045505 dynein intermediate chain binding (IBA); GO:0005868 cytoplasmic
dynein complex (all four rows); GO:0007018 microtubule-based movement (all three
rows); GO:0035721 intraciliary retrograde transport (NAS); GO:0005929 cilium (all
five rows); GO:0030286 dynein complex (NAS).

KEEP_AS_NON_CORE: GO:0005737 cytoplasm (IBA); GO:0005856 cytoskeleton (IEA);
GO:0005813 centrosome (IBA); GO:0097542 ciliary tip (all five rows).

MARK_AS_OVER_ANNOTATED: GO:0032388 positive regulation of intracellular transport
(NAS); GO:0090267 positive regulation of the mitotic spindle assembly checkpoint (NAS).

REMOVE: GO:0003777 microtubule motor activity (NAS); GO:0001673 male germ cell
nucleus (NAS).

NEW: GO:0007179 transforming growth factor beta receptor signaling pathway (IMP,
PMID:19711352); GO:0000212 meiotic spindle organization (ISS from mouse
UniProtKB:Q9DAJ5, PMID:36973253).

### Why GO:0030286 dynein complex is accepted and not called too general

QuickGO's is_a/part_of ancestor closure for GO:0005868 (read 2027-01-01) contains
GO:0030286, so the generic term is a strict ancestor of a term this review accepts.
It would be TOO_GENERAL if cytoplasmic dynein were the whole story. It is not: the
PDB 8J07 assignment puts the protein in an axonemal dynein complex (GO:0005858),
which is a *sibling* branch — QuickGO's ancestor closure for GO:0005858 contains
GO:0030286 but not GO:0005868 — so the parent term carries content the accepted
child does not. The sibling review `genes/human/DYNLL1/DYNLL1-ai-review.yaml` also
accepts GO:0030286, for the same structural reason.

### Why GO:0007018 is accepted rather than called too general

GO:0035721 intraciliary retrograde transport is a descendant of GO:0007018 in
QuickGO's is_a/part_of closure (read 2027-01-01), so the test for TOO_GENERAL is
formally met. It is still refused here, because the protein takes part in
microtubule-based movement in two settings that GO:0035721 does not cover: the
dynein-1 retrograde transport demonstrated for the human protein at the
single-molecule level, and the axonemal arm. A term is TOO_GENERAL when the
narrower one already entails everything the row claims; here it does not.

## Terms considered and deliberately not proposed

- **GO:0005858 axonemal dynein complex.** This is the single best-supported claim
  that GOA is missing, and it is still not proposed, because CLAUDE.md's flat rule
  rejects a NEW term that is an ancestor or descendant of one the gene already
  carries, and QuickGO's ancestor closure for GO:0005858 contains GO:0030286 dynein
  complex, GO:0005929 cilium, GO:0005856 cytoskeleton and GO:0005737 cytoplasm, all
  four of which are on the entry. Raised in suggested_questions instead.
- **GO:0000922 spindle pole.** Same rule: GO:0005856 cytoskeleton, which the entry
  carries, is in its QuickGO ancestor closure. (It is not a descendant of GO:0005813
  centrosome, which is on the entry, nor centrosome of it — checked both closures.)
- **GO:0003341 cilium movement.** Its QuickGO ancestor closure contains GO:0007018,
  which the entry carries; and there is no functional test of DYNLRB2 in ciliary
  beating, only the structural assignment.
- **GO:0140312 cargo adaptor activity.** PMID:23781147 proposes exactly this role
  for the Smad3 cargo, but it is one laboratory's model, stated as a model, and a
  molecular-function term on that basis would outrun the evidence.
- **Spermatogenesis / male fertility terms.** The mouse knockout is sterile, but
  that is necessity; the participation evidence is specifically about organising the
  meiosis I spindle, which GO:0000212 states.
- **Viral-process terms for the MLV work.** The motor is co-opted; the protein's own
  activity is unchanged.

## Comparator checks run (QuickGO, 2027-01-01)

- GO:0000212 meiotic spindle organization, descendant-inclusive (goUsage=descendants,
  which also returns GO:0007056, GO:0007057, GO:0051232 and GO:0090306; the exact-term
  query returns 24 annotations over 17 symbols),
  taxonId=9606,10090, all evidence codes: 71 annotations, returned on a single page so
  the count is complete (IMP 23, IEA 21, IDA 8, ISS 6, IBA 6, ISO 5, IEP 1, IGI 1) over
  45 distinct symbol strings, in which the human and mouse forms of one gene count
  separately (AURKA and Aurka, NDC80 and Ndc80, and so on), including Aspm, Mos, Mei1, Tubg1, Tubg2, Ndc80, Ska1, Ska2, Ska3,
  Cenpe, Espl1, Golga2, Myh9, Katnal2, Wapl, Atrx, Pten, Ddb1, Dcaf13, Fbxo5, Ccnb2,
  Asb7, Septin1, Washc1, Washc5, Aurka and TUBB8. The query returns positives, so its
  result is readable in both directions. No dynein subunit is in the list: this would
  be the first, which is consistent with DYNLRB2 being the first dynein subunit
  reported to have a meiosis-restricted spindle phenotype (the paper's introduction
  states that meiosis-specific dynein subunits had not been identified), and is flagged
  as the weakest part of the case for that row.
- GO:0007179 transforming growth factor beta receptor signaling pathway, exact term
  (not descendant-inclusive), taxonId=9606, all evidence codes: 313 annotations, so the
  term is in wide use. Neither human DYNLRB1
  (Q9NP97, 43 annotations, listed in full) nor mouse Dynlrb2 (Q9DAJ5, 10 annotations)
  carries it or any TGF-beta term, although the km23-1 literature for DYNLRB1 is
  larger than the km23-2 literature. Read as a curation gap across the pair rather
  than as a convention against annotating receptor-proximal adaptors, since 313
  annotations include many such adaptors.
- Mouse Dynlrb2 (UniProtKB:Q9DAJ5) carries GO:0005868 by IDA from PMID:14752807 and
  GO:0005515 by IPI from the same paper, plus IBA and IEA rows; it carries **no**
  annotation from PMID:36973253 at all. MGI has not curated the Dynlrb2 knockout
  paper. That is a curation gap at MGI, recorded here and in suggested_questions, and
  it is why the NEW GO:0000212 row is ISS (an inference from the donor's experimental
  data) rather than ISO (which would need the donor to carry the term).

## Cohort checks on the ComplexPortal rows (QuickGO, 2027-01-01)

Six of the 27 rows come from ComplexPortal. They were judged one at a time, not as a
block: three are accepted, two are marked over-annotated and one is removed.

- `reference=PMID:36973253`: 23 annotations, all GO:0001673 male germ cell nucleus,
  all assigned by ComplexPortal, all taxon 9606, over 15 protein symbols (DYNC1H1,
  DYNC1I1, DYNC1I2, DYNC1LI1, DYNC1LI2, DYNC2H1, DYNC2I1, DYNC2I2, DYNC2LI1, DYNLL1,
  DYNLL2, DYNLRB2, DYNLT1, DYNLT2B, DYNLT3) and 8 complex records (dynein-1_human-5
  to -8 and dynein-2_human-5 to -8). DYNLRB1 is absent, which fits: the
  DYNLRB2-containing variants are numbered 5-8.
- `reference=PMID:33957056`: 27 annotations, all GO:0032388, all ComplexPortal, 11
  protein symbols and 16 dynein-1 complex records.
- `reference=PMID:19229290`: 28 annotations, of which ComplexPortal contributes 19: 18
  GO:0090267 rows (10 protein rows over 10 distinct subunits, plus 8 complex records) and
  one GO:0008017 row on a complex record (dynein-1_human-6). The other 9 are UniProt
  rows, and they are the informative ones: DYNC1LI1 (Q9Y6G9) carries GO:0090267 by
  **IMP** from this paper, plus GO:0000776, GO:0000922, GO:0005868 and GO:0005874.
  DYNC1I1, ZW10 and MAD2L1 carry GO:0000776 by IDA. In other words the experiment
  belongs to the light *intermediate* chain, and a GO curator has already recorded it
  there.

The pattern is a complex-level annotation emitted to the subunits of the complex
records it was made on. That is a
deliberate ComplexPortal practice, not a slip, so the defects filed below are
queries about scope rather than accusations of miscuration.

Note on the direction of GO:0090267: the cited paper reads as checkpoint *silencing*
[source: PMID:19229290 "We conclude that a Cdk1 phosphorylated form of LIC1 is required to remove Mad1/2 and Zw10 but not BubR1 from kinetochores during spindle assembly checkpoint silencing."],
which looks like negative rather than positive regulation. That argument is **not**
used in the review, because UniProt curated the same paper as GO:0090267 by IMP on
DYNC1LI1; a GO curator with the full text has already made that call, and
second-guessing it from an abstract would be exactly what CLAUDE.md's
"do not overrule curators from incomplete evidence" section forbids. The row is
marked over-annotated on gene-specific grounds instead: the experiment is on another
subunit, and the mouse knockout shows mitosis proceeding normally without DYNLRB2.

## Reactome rows

All eight TAS rows come from the Intraflagellar transport pathway (the entry's
`DR Reactome; R-HSA-5620924; Intraflagellar transport.` line). Six event ids are
cited; all six have cached entries under `reactome/`, and all six were read:

| Reactome id | event | rows it generates |
|---|---|---|
| R-HSA-5624949 | Assembly of the anterograde IFT train | cilium |
| R-HSA-5625416 | Anterograde IFT | cilium **and** ciliary tip |
| R-HSA-5625424 | The retrograde IFT train dissociates | cilium |
| R-HSA-5625426 | Retrograde IFT | cilium **and** ciliary tip |
| R-HSA-5624952 | Assembly of the retrograde IFT train | ciliary tip |
| R-HSA-5625421 | The anterograde IFT train dissociates | ciliary tip |

Two events therefore contribute to both terms, which is how 6 events give 4 + 4 = 8
rows. The retrograde events name the motor the gene belongs to
[source: Reactome:R-HSA-5624952 "Retrograde transport is driven by the multi-subunit dynein-2 motor in an ATP-dependent fashion"].
R-HSA-5620924, the parent pathway named in the UniProt DR line, has no cached file in
`reactome/` and is not cited by any row, so nothing is quoted from it.

## Source defects filed

1. **UNIPROT, GO:0003777 microtubule motor activity (NAS, PMID:11750132).** The term
   requires ATP-driven motor activity; DYNLRB2 has no ATPase and UniProt's own
   FUNCTION line calls it non-catalytic. The cited paper is a cDNA cloning and
   tumour-expression study that reports no activity assay
   [source: PMID:11750132 "Their open reading frames respectively encode 96 amino acids which are most closely homologous to roadblock/LC7, one member of an ancient dynein light chain protein family, conserved in nematode, fruit fly, mouse and rat."].
   The identical row sits on DYNLRB1 (Q9NP97), also NAS from PMID:11750132 and also
   assigned by UniProt, so the fix is for a cohort of two.
2. **COMPLEX_PORTAL, GO:0001673 male germ cell nucleus.** Scope query: the cited paper
   places this protein at spindle poles and kinetochores of metaphase I and II
   spermatocytes and reports no signal in prophase I, the stage at which the
   spermatocyte nucleus is intact.
3. **COMPLEX_PORTAL, GO:0090267.** Scope query: the experiment is on DYNC1LI1.
4. **COMPLEX_PORTAL, GO:0032388.** Scope query: the cited review contains no mention
   of the roadblock light chains (grep over the cached full text returns zero hits for
   both "roadblock" and "DYNLRB"), and a motor subunit performs transport rather than
   regulating it.
5. **AFFINAGE**, three defects in the provider record, filed on its reference review:
   the microcephaly attribution to the Dynlrb2 model, the WDR34-binding result attributed
   to DYNLRB2 when both papers mapped it against DYNLRB1, and GO:0060089 molecular
   transducer activity in its mechanism profile. Seven source defects in all across this
   review: one against UniProt, three against ComplexPortal and three against Affinage.

## Things that could not be checked

- `data.pantherdb.org` is blocked here, so `just phylo` cannot run and there is no
  `DYNLRB2-phylo.yaml`. There is no `interpro/panther/PTHR10779/` directory in this
  checkout either, so neither a family review nor a PAINT seed export was available,
  and the IBA rows could not be compared against the tree. No IBA row is overruled in
  this review, so no tree citation is required; the verdicts on them rest on
  independent evidence. Two distinct PAINT nodes appear in the WITH/FROM column:
  PTN000081506 (cytoplasm, cytoplasmic dynein complex, microtubule-based movement,
  dynein intermediate chain binding) and PTN000845699 (centrosome only).
  Every seed id in the WITH/FROM columns was resolved rather than left UNRESOLVED:
  FB:FBgn0024196 is Drosophila robl (NCBI Gene 36963), RGD:619910 is rat Dynlrb1
  (170714), MGI:MGI:1914318 and MGI:MGI:1922715 are mouse Dynlrb1 and Dynlrb2 (67068
  and 75465) and ZFIN:ZDB-GENE-040426-989 is zebrafish dynlrb1 (394163), all through
  NCBI eutils; UniProtKB:Q381D2, Q38D18, Q57YQ2 and Q580Q0 are Trypanosoma brucei
  roadblock or dynein light chain 2B entries and UniProtKB:Q9SWQ6 is the Chlamydomonas
  reinhardtii roadblock light chain, through the EBI proteins API and dbfetch; and
  UniProtKB:Q9NP97 is human DYNLRB1. Only WB:WBGene00012004 was left as a worm gene
  without a name check. The seeds therefore span fly, worm, zebrafish, rat, mouse,
  human, trypanosome and green alga.
- `reactome.org`, `rest.uniprot.org`, `current.geneontology.org` and
  `semanticsql.berkeleybop.io` are blocked; the cached Reactome entries and the
  cached UniProt flat file were used instead, and QuickGO and Europe PMC were used
  for everything ontology- and literature-related.
- `data.rcsb.org` is refused in this environment. The PDB 8J07 facts were read from
  PDBe (`www.ebi.ac.uk/pdbe/api`), which is reachable, and cross-checked against the
  `DR PDB` line of the entry's own cached UniProt file.
- No full text could be obtained for PMID:11750132, PMID:12077152, PMID:14752807,
  PMID:19229290, PMID:28250122 or PMID:41491239; each is abstract-only in
  `publications/` (`full_text_available: false` or no such field). Every quote from
  those six is from the abstract and is labelled ABSTRACT.

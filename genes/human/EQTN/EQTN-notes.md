# EQTN (human, UniProtKB:Q9NQ60) — research notes

Review of a reviewed human protein whose GOA rows carry **no positive experimental
evidence**: 15 rows, all IBA (6, `GO_REF:0000033`), IEA (7: 4 `GO_REF:0000002`
InterPro2GO + 3 `GO_REF:0000044` UniProt SubCell) and ISS (2, `GO_REF:0000024`).
Counts read off `EQTN-goa.tsv` (`cut -f9 | sort | uniq -c`,
`cut -f10 | sort | uniq -c`); QuickGO returns the same 15 rows for `UniProtKB:Q9NQ60`,
so the local file is complete. No byte-identical duplicate rows
(`tail -n +2 EQTN-goa.tsv | sort | uniq -c`).

## What the entry itself says

Read off `EQTN-uniprot.txt` (entry version 143, 04-NOV-2026):

- 294 AA, 32840 MW (`SQ` line), signal peptide 1..14 (`ECO:0000255`), chain 15..294.
- One transmembrane helix, 182..202; vesicular (lumenal) topological domain 15..181,
  cytoplasmic 203..294 — i.e. a single-pass **type I** membrane protein whose
  N-terminal, glycosylated half faces the acrosomal lumen.
- Two predicted N-glycosylation sites (Asn76, Asn143); disordered region 107..126.
- Three isoforms. Isoform 2 truncates at residue 127 (VSP_025109/VSP_025110) and so
  **loses the transmembrane helix entirely**; isoform 3 deletes 97..126.
- `FUNCTION`, `SUBUNIT` (interacts with SNAP25), `SUBCELLULAR LOCATION` and `PTM` are
  **all** `{ECO:0000250}` (by similarity, from mouse Q9D9V2). The only
  `ECO:0000269` statement on the human entry is tissue specificity from
  PMID:11118625.
- Family: PANTHER `PTHR36874` EQUATORIN (one subfamily, SF1), Pfam `PF15339` Afaf,
  InterPro `IPR029282` Eqtn/Afaf. HPA: "Tissue enriched (testis)".

`interpro/panther/PTHR36874/PTHR36874-entries.csv` lists three representative
members — human Q9NQ60, mouse Q9D9V2, rat Q2LCV6, all named Equatorin, all in
`PTHR36874:SF1`. That is a representative subset, not the family roster (the
metadata file records 181 proteins over 464 taxa, 1 subfamily), so it is a *lead*
that this family is a single one-to-one orthology group, not proof.
No `PTHR36874-paint.tsv` exists in this checkout, and `data.pantherdb.org` is
blocked, so `just phylo` could not be run and node `PTN002198975` was never
inspected.

## The donor record (mouse Eqtn, UniProtKB:Q9D9V2 / MGI:1915003)

Every propagated row on human EQTN traces to mouse. QuickGO
(`geneProductId=UniProtKB:Q9D9V2`, 28 rows) gives the experimental donor rows,
with assigners verified from the `assignedBy` field:

| term | code | qualifier | reference | assignedBy |
|---|---|---|---|---|
| GO:0002079 inner acrosomal membrane | IDA | located_in | PMID:19605790 | MGI |
| GO:0002079 inner acrosomal membrane | IDA | located_in | PMID:20032212 | MGI |
| GO:0002081 outer acrosomal membrane | IDA | located_in | PMID:19605790 | **UniProt** |
| GO:0002081 outer acrosomal membrane | IDA | located_in | PMID:20032212 | MGI |
| GO:0005886 plasma membrane | IDA | located_in | PMID:16831425 | MGI |
| GO:0005634 nucleus | IDA | located_in | PMID:16831425 | MGI |
| GO:0005737 cytoplasm | IDA | located_in | PMID:16831425 | MGI |
| GO:0005769 early endosome | IDA | located_in | PMID:16831425 | MGI |
| GO:0006897 endocytosis | IDA | acts_upstream_of_or_within | PMID:19285662 | MGI |
| GO:0007342 sperm–egg plasma membrane fusion | IMP | acts_upstream_of_or_within | PMID:9674989 | MGI |
| GO:0060478 acrosomal vesicle exocytosis | IMP | acts_upstream_of_or_within | PMID:19285662 | MGI |
| GO:0005515 protein binding | IPI (with PR:P60879) | enables | PMID:19285662 | MGI |
| GO:0001675 acrosome assembly | TAS | acts_upstream_of_or_within | PMID:18689890 | MGI |

Two things follow.

1. **The mouse process rows are all `acts_upstream_of_or_within`** — a
   "needed for" claim. The human IBA and InterPro2GO rows assert `involved_in`,
   a participation claim. The qualifier is strengthened in propagation. That is
   defensible for GO:0060478 and GO:0007342 (below) and not for GO:0006897.
2. **Four mouse localisation IDA rows (plasma membrane, nucleus, cytoplasm, early
   endosome) all come from one experiment in PMID:16831425 — transfected HeLa
   cells**, not sperm: "In the transfected Hela cells, Afaf protein was localized
   in the plasma membrane, EEA1-positive early endosomes (EEs) and occasionally in
   the nuclei." UniProt even records the nucleus/cytoplasm pair as the location of
   mouse **isoform 2**. Only plasma membrane was carried
   to human; nucleus, cytoplasm and early endosome were not.

Both ISS rows name `UniProtKB:Q9D9V2` in WITH/FROM, and the donor **does** carry
GO:0002079 and GO:0002081 itself (IDA, above), so ISO would also fit; ISS is kept
because `GO_REF:0000024` is by definition a curator's similarity inference and the
repo convention is not to recode such rows.

## Key papers

Nothing in `publications/` for this gene was cached before this review; all
fifteen entries below were fetched with `just fetch-pmid`, and **every one is
abstract-only** (`grep full_text_available: publications/PMID_*.md` → `false` for
all fifteen). Every quote used in the review therefore comes from an abstract, and
the review says so rather than implying Results-section reading.

### Mouse, in vivo / in sperm (the real evidence base)

- **PMID:9674989** (mouse, IVF with the mMN9 antibody). The founding functional
  result. "It was found that mMN9 did not affect sperm motility, zona binding, or
  zona penetration, but it significantly inhibited fertilization, reducing the
  rates of pronucleus and two-cell embryo formation in both the zona-intact and
  zona-free oocyte experiments." The **zona-free** arm used already
  acrosome-reacted sperm and zona-free oocytes, so the block is at the gamete
  membrane step, not upstream; "we confirmed by electron microscopy the presence
  of many unreleased cortical granules preserved beneath the oolemma, indicating
  no occurrence of sperm-oocyte fusion". Localisation: "equatorin was localized at
  the equatorial segment in both capacitated and perivitelline sperm
  (acrosome-reacted sperm)". This row is MGI's IMP seed for GO:0007342.
- **PMID:11570972** (mouse, in vivo). The same antibody injected into the oviductal
  ampulla: "The rates of fertilization and concomitant pregnancy were significantly
  lower than in the control side (P < 0.05)", with no histological damage. Rules
  out the IVF result being a culture artefact.
- **PMID:11673259** (mouse). Equatorin in the posterior acrosome "is detectable only
  after spontaneous or induced acrosome reactions following fixation and
  permeabilization, but not in intact spermatozoa". Important caveat for any
  plasma-membrane claim: even after the acrosome reaction the epitope needed
  permeabilisation, so outward-facing surface exposure was not demonstrated.
- **PMID:19605790** (mouse). Cloning and biochemistry. "Equatorin is a
  sperm-specific type 1 transmembrane protein, and glycosidase treatment and
  recombinant protein assays verified that it is an N,O-sialoglycoprotein."
  Immunogold EM "localized the equatorin N-terminus, where the MN9 epitope is
  present, on the acrosomal membrane facing the acrosomal lumen" — this is the
  topology statement that makes the inner/outer acrosomal membrane rows
  mechanistically coherent. The MN9 ("gamete interaction-related") domain is
  modified "near threonine 138" — **mouse numbering** (mouse Q9D9V2 is 337 aa);
  human residue 138 of Q9NQ60 is Leu, so the human equivalent position is not
  established. The abstract's framing sentence "During the acrosome reaction, some
  amount of equatorin translocates to the plasma membrane, covering the equatorial
  region" is background, not this paper's result, and is flagged as such wherever
  it is quoted.
- **PMID:20032212** (mouse). Four-stage model of the acrosome reaction traced with
  MN9: "Prior to the acrosome reaction, equatorin was present in both the anterior
  acrosome and the equatorial segment"; equatorin then spreads into the equatorial
  segment; "MN9-immunogold electron microscopy showed equatorin on the hybrid
  vesicles surrounded by amorphous substances at advanced stage of acrosome
  reaction"; "Equatorin decreased in molecular mass from 40-60 to 35 kDa".
- **PMID:23564009** (mouse, STED + immunogold, EQT-GFP transgenics). Integration
  during spermiogenesis: "EQT protein was first detected on the nascent acrosomal
  membrane in round spermatids at approximately step 3, was actively integrated
  into the acrosomal membranes of round spermatids in the following step and then
  participated in acrosome remodeling in elongating spermatids." "Immunogold
  electron microscopy revealed that mEQT was anchored to the acrosomal membrane,
  with the epitope region observed as lying 5-70 nm away from the membrane and was
  associated with the electron-dense acrosomal matrix."
- **PMID:25430742** (mouse). STED of the "complex of acrosomal membrane and
  associating matrices" using "equatorin-enhanced green fluorescent protein
  transgenic mice". Confirms the membrane-plus-matrix picture; methodological.
- **PMID:24480441** (mouse knockout #1). "We found that Eqtn(-/-) males were
  subfertile"; "Sperm and acrosomes from Eqtn(-/-) mice presented normal motility
  and morphology"; "However, the fertilization and induced acrosome exocytosis
  rates of Eqtn-deficient sperm were dramatically reduced"; "Further studies
  revealed that the Eqtn protein might interact with Syntaxin1a and SNAP25, but
  loss of Eqtn did not affect the protein levels of these genes"; conclusion
  "Eqtn is not essential for acrosome biogenesis but is required for the acrosome
  reaction", and "Eqtn is involved in the fusion of the outer acrosomal membrane
  and the sperm plasma membrane during the acrosome reaction, most likely via an
  interaction with the SNARE complex". Note *subfertile*, not sterile, and
  *reduced*, not abolished.
- **PMID:30328350** (mouse knockout #2, independent line). "Eqtn - / - males mated
  with WT females showed significant reduction in both fertility and the number of
  sperm attached to the zona-free oocyte" — the adhesion step. Knockout sperm
  "traveled to the oviduct ampulla and penetrated the egg zona pellucida of WT
  females", so the defect is downstream of zona penetration. "Another acrosomal
  protein, SPESP1, behaved aberrantly in Eqtn - / - sperm during the acrosome
  reaction", the double knockout is worse, and "Eqtn - / - -Tg (Eqtn) males, which
  were generated to rescue Eqtn - / - males, restored the reduced fertility".
- **PMID:23052838** (mouse, Galnt3 knockout). "Immunohistochemical and Western blot
  analyses showed a drastic reduction in the reactivity with MN9 antibody, which
  recognizes the O-glycosylated moiety of equatorin and inhibits sperm-egg
  interaction." Equatorin's gamete-interaction epitope is a Galnt3-dependent
  mucin-type O-glycan. Note that the acrosome defect in this mouse is Galnt3's,
  not equatorin's.

### Mouse, heterologous cells (the weak link)

- **PMID:16831425** (mouse testis + HeLa transfection). In testis: "we have cloned
  a novel membrane protein Afaf (Acr formation associated factor) that was
  expressed abundantly in the round spermatids, localized in the inner and outer
  membrane of forming Acrs, and declined in the maturing Acrs". In HeLa: plasma
  membrane, EEA1+ early endosomes and occasionally nuclei (quoted above). The
  HeLa half is the source of four mouse localisation IDA rows.
- **PMID:19285662** (mouse sperm + HeLa). "SUBJECTS: ICR mice." Sperm work:
  "The Afaf antibodies were capable of significantly inhibiting sperm penetration
  of the eggs, therefore reducing the rate of in vitro fertilization";
  "Acrosome formation-associated factor was involved in calcium-triggered AE by
  acting upstream of the calcium efflux from the acrosome inside". HeLa work:
  "Transferrin (Tf) uptake assay was performed to demonstrate the impact of Afaf on
  endosomal pathway" and "Acrosome formation-associated factor was also involved in
  the endocytic pathway by down-regulating Tf endocytosis in the HeLa cells, and
  the miRNA-mediated RNAi could rescue this alternation induced by Afaf."
  **This is the whole evidential basis of the endocytosis annotation**: ectopic
  expression of a sperm-specific protein in a cell type that never expresses it,
  with an *inhibitory* effect on transferrin uptake.

### Human

Thin, and none of it functional:

- **PMID:11118625** — the cloning paper, as *C9orf11*. "C9orf11 encodes for a
  protein of 294 amino acids with a predicted molecular mass of 32.8 kDa"
  (matches the `SQ` line: 294 AA, 32840 MW) and "Expression analysis demonstrates
  that C9orf11 is highly expressed in testis, although minor expression was seen in
  other tissues." The paper's "putative leucine zipper" at the C-terminus has never
  been followed up and is not used here. This is the only `ECO:0000269` source on
  the human UniProt entry.
- **PMID:37943980** — human sperm and seminal plasma O-glycoproteome. "We also
  found that three highly abundant, highly complex, and highly O-glycosylated
  proteins (semenogelin-1, semenogelin-2, and equatorin) may play important roles
  in sperm or seminal plasma composition and function." Establishes that the human
  protein exists in sperm and is heavily O-glycosylated, consistent with the mouse
  MN9 glycan, but assigns no subcellular location.
- **PMID:34256996** — human sperm cryopreservation. EQTN is used as one of four
  acrosome-related markers: "The expression ratios of arylsulfatase A (ARSA),
  serine protease 37 (PRSS37), serine protease inhibitor Kazal-type 2 (SPINK2) and
  equatorin (EQTN) significantly increased compared with the frozen control group."
  Treats human EQTN as an acrosome-integrity marker; no localisation, no function.

So: **no human localisation experiment and no human functional experiment exists**
for EQTN. Every location and process claim on the human entry is a transfer from
mouse. Because PTHR36874 is a single-subfamily, one-to-one orthology group and the
human protein has the identical predicted architecture (signal peptide, one TM,
lumenal glycosylated N-terminal half), that transfer is reasonable, and the review
accepts it where the mouse evidence is in sperm — while saying "rodent" every time.

## Verdicts, and why

- **GO:0002079 inner acrosomal membrane** (IBA, IEA/SubCell, ISS) — ACCEPT ×3.
  Two independent mouse IDA rows, immunogold topology, forming-acrosome
  localisation, a predicted TM helix in the human protein. Direct evidence is
  rodent.
- **GO:0002081 outer acrosomal membrane** (IBA, IEA/SubCell, ISS) — ACCEPT ×3.
  Same basis; also the membrane whose fusion with the plasma membrane the knockout
  impairs.
- **GO:0002080 acrosomal membrane** (IEA/SubCell) — TOO_GENERAL. Both of its
  asserted children (GO:0002079, GO:0002081) are on the gene; QuickGO ancestry
  confirms both are descendants of GO:0002080 by `is_a`/`part_of`. True, not
  informative. Not one of the five root-organelle terms that `projects/ORGANELLES.md`
  protects, so the ordinary refinement rule applies; the row is a SubCell mapping,
  so it is not MODIFY either.
- **GO:0005886 plasma membrane** (IBA, IEA/InterPro) — KEEP_AS_NON_CORE ×2. Real
  but peripheral. Supported by post-acrosome-reaction redistribution and the hybrid
  vesicles of the advanced-stage acrosome reaction; undercut by the fact that the
  mouse IDA seed is a HeLa transfection and that the epitope still needed
  permeabilisation in acrosome-reacted sperm (PMID:11673259). Deliberately not a
  core location.
- **GO:0006897 endocytosis** (IBA, IEA/InterPro) — MARK_AS_OVER_ANNOTATED ×2. The
  only evidence is the HeLa transferrin assay. Three problems compound: the cell
  type never expresses equatorin; the measured effect is *down-regulation* of
  uptake, so even taken at face value the term has the wrong sign and the wrong
  role; and the mouse row is `acts_upstream_of_or_within` while the human rows say
  `involved_in`. Not REMOVE, because the protein does traffic through early
  endosomes when expressed in somatic cells and a trafficking link to acrosome
  biogenesis remains an open proposal.
- **GO:0007342 fusion of sperm to egg plasma membrane involved in single
  fertilization** (IBA, IEA/InterPro) — ACCEPT ×2, core. Antibody block in
  zona-free IVF and in vivo, two independent knockouts, transgenic rescue, reduced
  adhesion to zona-free oocytes with normal zona penetration. The term's definition
  covers "the binding and fusion", so the adhesion phenotype is in scope.
- **GO:0060478 acrosomal vesicle exocytosis** (IBA, IEA/InterPro) — ACCEPT ×2,
  core. Knockout reduces induced acrosome exocytosis; the protein sits in the
  fusing membrane and co-immunoprecipitates with SNAP25 and Syntaxin1a.

### Terms deliberately not proposed

- **GO:0001675 acrosome assembly** — carried by the mouse orthologue as a TAS from
  PMID:18689890, a comparative study of rodent testis protein evolution whose
  abstract is about positive selection, not acrosome biogenesis. Directly
  contradicted for equatorin by PMID:24480441 ("not essential for acrosome
  biogenesis"). Not proposed for human, and the mouse row is worth re-checking
  upstream; not filed as a defect here because it is not on the human gene and the
  paper's full text could not be read.
- **GO:0007340 acrosome reaction**, **GO:0007338 single fertilization**,
  **GO:0001669 acrosomal vesicle** — each is an ancestor of a term already asserted
  on the gene (GO:0060478 / GO:0007342 / the acrosomal membrane terms). CLAUDE.md
  forbids proposing an ancestor or descendant of an asserted term.
- **GO:0043159 acrosomal matrix** — the lumenal domain lies 5–70 nm from the
  membrane and associates with the electron-dense matrix (PMID:23564009, mouse),
  but the protein is membrane-anchored, the evidence is an epitope-distance
  measurement in one species, and `located_in` the matrix would misstate where the
  polypeptide sits. Raised as a question instead.
- **A molecular function.** None is known. The Affinage record grounds EQTN to
  GO:0060090 molecular adaptor activity; nothing in the cited literature assays
  adaptor activity, and the SNAP25/STX1A co-immunoprecipitations (mouse) show
  binding, not that equatorin brings two molecules together. Recorded as a
  BIOLOGY knowledge gap (MF_DARK) and as an Affinage source defect.

### Ontology gap

GO has **no cellular-component term for the equatorial segment** of the sperm
acrosome/head. Searches of GO for "equatorial" (OLS) return only
mitosis/cytokinesis terms, and "equatorial segment sperm" returns nothing; GO has
inner and outer acrosomal membrane but no term for the posterior region in which
equatorin concentrates and does its work, and which gives SPESP1 (sperm equatorial
segment protein 1) its name. Proposed as a new term in the review.

### Curation gaps (not knowledge gaps)

- InterPro `IPR029282`'s own description reads "Equatorin (also known as Afaf) is
  an acrosomal membrane-anchored protein … In mice, it is localised in the inner
  and outer membrane of forming acrosomes", yet its GO mapping gives the CC term
  `GO:0005886 plasma membrane` and no acrosomal term (mapping read from the
  InterPro API: GO:0006897, GO:0007342, GO:0060478, GO:0005886; the entry's three
  cited papers are PMID:16831425, PMID:9674989, PMID:19285662 — all mouse). The
  family's defining location is missing from the mapping it generates. Filed as an
  INTERPRO defect.
- The mouse orthologue has no GO row for the sperm-egg *adhesion* result of
  PMID:30328350, which post-dates the 2011 MGI rows; a mouse curation gap, not a
  human one.
- Node `PTN002198975` could not be inspected (PANTHER host blocked, no PAINT export
  in this checkout), so every IBA verdict here rests on the biology of the one MOD
  seed — which is the gene's own one-to-one mouse orthologue — and not on any claim
  about where the node sits.

## Reactome

GOA carries **no Reactome TAS row** on EQTN (human or mouse): all 15 human rows are
IBA, IEA or ISS, and the mouse record adds only MGI experimental rows and one MGI
TAS. There is therefore no Reactome identifier on this gene to judge, and no
`reactome/R-*.md` entry was read for an annotation. The Affinage record grounds the
gene to two Reactome pathways of its own, `R-HSA-1474165` Reproduction and
`R-HSA-5653656` Vesicle-mediated transport; neither has a cached file in this
checkout (`reactome/R-HSA-1474165.md` and `reactome/R-HSA-5653656.md` are absent),
`reactome.org` is blocked, so nothing is quoted from either, and neither is used to
support anything in the review. Both are top-level umbrella pathways rather than
reactions with a participant list, so neither would have carried an annotation for
this protein in any case.

## Affinage record: assessment

Accurate on the papers it summarises; its twelve PMIDs all resolve to the papers
described, and its dated findings table matches the cached abstracts. The
mechanistic sentence relied on here — equatorin acting upstream of acrosomal
calcium efflux and interacting with SNAP25 and Syntaxin1a — is correct. Its alias
list also checks out: SPACA8 is a genuine alias of EQTN
(NCBI Gene 54586, otheraliases AFAF, C9orf11, SPACA8; "sperm acrosome associated 8"
among its other designations), even though UniProt's GN line omits it, and no separate
human SPACA8 locus exists (eutils gene search for SPACA8 in human returns only 54586).
Defects found:

1. **"extracellular gamete-interaction domain".** The same paper the record cites
   for the domain (PMID:19605790) places the MN9 epitope on the acrosomal membrane
   *facing the acrosomal lumen*, and PMID:11673259 shows the epitope is
   inaccessible on intact sperm. "Extracellular" is wrong for the resting protein.
2. **"near threonine 138" given without species.** That is mouse numbering;
   residue 138 of human Q9NQ60 is Leu. The record is labelled human.
3. **"essential for the acrosome reaction"** overstates two *subfertile*,
   partially penetrant knockouts with reduced-not-abolished exocytosis.
4. **`molecular_activity: GO:0060090 molecular adaptor activity`** is unsupported
   (above).
5. **`localization: GO:0031410 cytoplasmic vesicle, GO:0005886 plasma membrane,
   GO:0005768 endosome`** omits the acrosomal membrane — the one location the
   record's own narrative leads with — and promotes the HeLa endosome result to a
   localisation of the native protein.
6. The narrative does not mark which results are mouse. Everything mechanistic in
   it is mouse; the human work is PMID:11118625 and PMID:37943980 only.

## Open questions

Recorded in `suggested_questions` / `suggested_experiments` in the review: whether
human EQTN is at the acrosomal membrane at all (never shown); whether the
equatorial-segment pool is on the plasma membrane or on a hybrid membrane; what
equatorin's molecular activity is; whether the human T138-equivalent O-glycosite is
the same gamete-interaction epitope; and whether *EQTN* variants contribute to human
male subfertility (mouse heterozygotes and knockouts are fertile/subfertile rather
than sterile, so a human phenotype would be partial).

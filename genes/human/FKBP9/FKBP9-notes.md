# FKBP9 / FKBP60 / FKBP63 (O95302) research notes

## Summary

FKBP9 encodes the 570-residue precursor of an endoplasmic-reticulum peptidyl-prolyl
cis-trans isomerase (PPIase, rotamase; EC 5.2.1.8), read off the SQ line of
`FKBP9-uniprot.txt` [`SEQUENCE   570 AA;  63084 MW;`] — 63.08 kDa for the precursor, which
is where the alternative protein name "63 kDa FK506-binding protein / FKBP-63" comes from.
The mouse orthologue Q9Z247 is also 570 aa (62,995 Da; EBI proteins API, 2026-12-23), so
this is a one-to-one orthologue pair of identical length.

Domain layout from the UniProt feature table: cleavable signal peptide 1-24
(`ECO:0000255`), four FKBP-type PPIase domains (54-142, 166-254, 278-365, 389-477), two
EF-hands (488-523, 533-568) with ten annotated Ca2+-binding residues, and a C-terminal
`MOTIF 567..570` whose note is [`/note="Prevents secretion from ER"`] — the HDEL-type ER
retention tetrapeptide, matched by PROSITE [`PROSITE; PS00014; ER_TARGET; 1.`]. The four
PPIase domains each match the PROSITE profile [`PROSITE; PS50059; FKBP_PPIASE; 4.`] and the
two EF-hands [`PROSITE; PS50222; EF_HAND_2; 2.`]. **There is no transmembrane segment
anywhere in the sequence**: FKBP9 is a soluble, signal-peptide-bearing, retained lumenal
protein, not a membrane protein. Three N-glycosylation sites are experimentally mapped
(Asn174, Asn286, Asn397; `ECO:0000269|PubMed:12754519`).

Note the terminal residues of the SQ block are `...KHDEL`, i.e. the motif is **HDEL**, not
KDEL. Two primary papers nonetheless call it KDEL (PMID:32111229 [source: PMID:32111229 "an FKBP9 mutant in which the C-terminal ER resident motif (KDEL) was deleted"], PMID:41281450 [source: PMID:41281450 "FKBP9, distinguished by its conserved PPIase domain and an endoplasmic reticulum (ER) retention motif (KDEL)"]).
The Affinage record gets this right [source: file:human/FKBP9/FKBP9-deep-research-affinage.md "It is retained in the ER via a C-terminal HDEL motif"],
as does the 1999 cloning paper [source: PMID:10524204 "an endoplasmic reticulum retention motif (HDEL) at the C-terminus"]. The error is in the literature, not in our sources, and it does not change any
verdict.

FKBP9 is one of the small subfamily of EF-hand-containing ER FKBPs. PMID:24272907 states
[source: PMID:24272907 "Six members of this family localize to the mammalian endoplasmic reticulum (ER). Four of them, FKBP22 (encoded by the FKBP14 gene), FKBP23 (FKBP7), FKBP60 (FKBP9), and FKBP65 (FKBP10), are unique among all FKBPs as they contain the EF-hand motifs."] The 2025 collagen
IV review gives the same roster and the gene/protein name mapping
[`The gene names differ from the protein names and are shown in parentheses: FKBP13 (FKBP2),
FKBP19 (FKBP11), FKBP22 (FKBP14), FKBP23 (FKBP7), FKBP60 (FKBP9), and FKBP65 (FKBP10)`,
PMID:40618934]. Unlike its two closest relatives, FKBP9 has **no** Mendelian disease
association: [source: PMID:40618934 "In humans, genetic variants in FKBP14, FKBP10, and PPIB (encoding FKBP22, FKBP65 and CYPB, respectively) can lead to heritable connective tissue disorders"]
(PMID:40618934) — FKBP9 is absent from that list, and no collagen or other physiological
substrate has been reported for it.

Expression is broad: UniProt's HPA cross-reference reads [`HPA; ENSG00000122642; Low tissue
specificity.`], and the 1999 paper's Northern blot on the mouse gene gives [source: PMID:10524204 "Northern blot analysis shows that FKBP60 is predominantly expressed in heart, skeletal muscle, lung, liver and kidney"].

## GOA state (checked live 2026-12-23)

QuickGO for `O95302` returns exactly the ten rows in the local `FKBP9-goa.tsv`, with the same
terms, evidence codes, references and dates — **no experimental evidence code of any kind**:

| count | class |
|---|---|
| 3 | IBA, `GO_REF:0000033`, GO_Central (PANTHER node PTN000054108) |
| 3 | combined-IEA, `GO_REF:0000120`, UniProt |
| 1 | Ensembl Compara projection, `GO_REF:0000107`, Ensembl (`ECO:0000265`) |
| 3 | ISS, `GO_REF:0000024`, UniProt, all dated 2004-10-06, all from `UniProtKB:Q9Z247` |

Four distinct terms over ten rows: `GO:0003755` (2 rows), `GO:0005509` (2), `GO:0005783` (3),
`GO:0006457` (3). No byte-identical duplicate rows (`sort | uniq -d` on the data rows returns
nothing), so no `DUPLICATE_ASSERTION` defect is warranted. Assigned by: UniProt 6, GO_Central 3,
Ensembl 1.

### Where the propagations come from

The WITH/FROM accessions resolve as follows (EBI proteins API, 2026-12-23; never guessed):

- **MGI:104769 = mouse `Fkbp10`** (Q61576, FKBP65, 581 aa). It is a *paralogue* of FKBP9,
  not its orthologue (PANTHER subfamily SF3 vs SF2).
- **MGI:1350921 = mouse `Fkbp9`** (Q9Z247). The one-to-one orthologue of the reviewed gene.
- **UniProtKB:Q96AY3 = human FKBP10.** Also a paralogue.
- **ensembl:ENSMUSP00000031795** is the mouse Fkbp9 protein, i.e. the same donor as Q9Z247.

QuickGO on the donors (exact terms *and* descendants checked, 2026-12-23):

- `Q9Z247` (mouse Fkbp9) carries **three UniProt IDA rows, all from PMID:10524204**:
  `GO:0005509` calcium ion binding, `GO:0006457` protein folding and `GO:0005783` endoplasmic
  reticulum. Its assigner for all three is **UniProt**, not MGI. It also carries
  `GO:0005788` endoplasmic reticulum lumen by IEA (`GO_REF:0000044`,
  `UniProtKB-SubCell:SL-0096`) — a sub-compartment the human entry does not have.
- `Q61576` (mouse Fkbp10) carries `GO:0003755` **IDA from PMID:7493967** (assigner MGI),
  plus `GO:0005783` IDA (PMID:24777781, MGI), `GO:0005788` EXP (PMID:11071917, UniProt) and
  `GO:0005528` FK506 binding IDA (PMID:7493967, MGI).
- `Q96AY3` (human FKBP10) carries `GO:0005783` IDA from PMID:28774593 (assigner MGI).

So **every seed on every IBA row carries the propagated term experimentally**, and on two of
the three rows the gene's own one-to-one orthologue is a seed. The donor of all three ISS
rows carries each transferred term by IDA, which means ISO would also fit those rows; see the
per-row reasons for why ISS is kept (settled repo convention: ISS records the curator's own
inference from the similar protein's experimental data; recoding it is not this review's job).

### PANTHER / PAINT: what could and could not be checked

`FKBP9-phylo.yaml` does not exist and could not be generated: `data.pantherdb.org` is blocked
in this environment, so `just phylo` cannot run. **No `PTHR46046-paint.tsv` exists in this
checkout** either — `interpro/panther/PTHR46046/` holds only `PTHR46046-entries.csv` and
`PTHR46046-metadata.yaml`. The entries CSV is a **representative subset** (13 proteins against
the metadata's `proteins: 3247`), not a PAINT extract, and is used below only as a lead.

Two things the subset does show, as leads only:

1. FKBP9 sits in **PTHR46046:SF2** with mouse, rat and bovine Fkbp9 and the human pseudogene
   product FKBP9P1; FKBP10 sits in **SF3**. The three MOD/UniProt seeds therefore bracket the
   SF2/SF3 split, consistent with a node at or above the FKBP9/FKBP10 ancestor.
2. The family is heterogeneous: **PTHR46046:SF5 is bacterial trigger factor** (Campylobacter
   `tig`). A family-root IBD on this family would be propagating a eukaryotic ER claim into
   bacteria, which is the kind of thing to check — but no row here is being overruled, so this
   is recorded as context rather than an argument.

The ER IBA row is dated 2026-05-30 and the other two IBA rows 2023-04-07; the ER row carries
one seed the others do not (`UniProtKB:Q96AY3`). With no PAINT extract I cannot say whether the
node's current seed list matches any of the three WITH/FROM columns, and I make no claim that
it does.

### Reactome

UniProt cross-references one Reactome event: [`Reactome; R-HSA-390471; Association of TriC/CCT
with target proteins during biosynthesis.`] (FKBP9 was among the TRiC/CCT substrates of Yam et
al. 2008). **This is not a GOA row** — there is no Reactome TAS annotation on O95302 — so there
is nothing to review against it. The cached `reactome/R-HSA-390471.md` summary does not name
FKBP9 at all: [not found word for word in our copies: TRiC has broad recognition specificities, but in the cell it interacts with only a defined set of substrates (Yam et al. 2008).] It is recorded in `references:` with that
assessment and supports no verdict. R-HSA-390471 is the only Reactome id on the gene and it
does have a cached file.

## Key primary literature

### PMID:10524204 — Shadidy et al. 1999, BBA (the foundational paper; **abstract only**, `full_text_available: false`)

This is the paper behind every ISS row and behind the mouse orthologue's three IDA rows.
It cloned both species: [source: PMID:10524204 "We have identified mouse and human FKBP60, a new member of the FKBP gene family."] UniProt's reference 4 for O95302 is this paper, for "NUCLEOTIDE SEQUENCE [MRNA]
OF 54-570 (ISOFORM 1)", i.e. the human cDNA came from here too.

What it reports:

- **Architecture** [source: PMID:10524204 "FKBP60 contains a hydrophobic signal peptide at the N-terminus, 4 peptidyl-prolyl cis/trans isomerase (PPIase) domains and an endoplasmic reticulum retention motif (HDEL) at the C-terminus"].
- **Localization** [source: PMID:10524204 "Immunodetection of HA-tagged FKBP60 in NIH-3T3 cells suggests that FKBP60 is segregated to the endoplasmic reticulum"] — a tagged construct in mouse fibroblasts. The
  abstract does not state the construct's species; the title says "mouse FKBP60" and UniProt
  tags the mouse record's lumen statement `ECO:0000269|PubMed:10524204`, so the GO/UniProt
  reading is that the localization result is the mouse protein's.
- **Catalysis** [source: PMID:10524204 "recombinant GST-FKBP60 is shown to accelerate effectively the isomerization of the peptidyl-prolyl bond. This isomerization activity is inhibited by FK506"] — a
  synthetic tetrapeptide (N-succinyl-Ala-Ala-Pro-Phe-p-nitroanilide). **The abstract does not
  say which species' FKBP60 the GST fusion was**, and I do not assume one.
- **Ca2+** [source: PMID:10524204 "mFKBP60 binds Ca2+ in vitro, presumably by its C-terminal EF-hand Ca2+ binding motif, and is phosphorylated in vivo"] — note "presumably": the EF-hand attribution is the
  authors' inference, not a mapped result.

**Curation gap worth reporting.** This paper demonstrates FK506-inhibitable PPIase activity,
yet *neither* O95302 *nor* Q9Z247 carries an experimental `GO:0003755` row; on both species
the PPIase term is IBA + IEA only (QuickGO, 2026-12-23), while UniProt did curate three other
IDA rows from the same paper onto the mouse record. That is a curation gap, not a knowledge
gap, so it is recorded here and in `suggested_questions` rather than in `knowledge_gaps`.

### PMID:32111229 — Xu et al. 2020, J Exp Clin Cancer Res (**full text cached**)

The only paper with direct experimental data on the **human** protein in human cells, and the
source of the human evidence cited on the existing ER and protein-folding rows.

- **Endogenous human FKBP9 is in the ER** [source: PMID:32111229 "endogenous FKBP9 predominantly colocalized with the ER marker Calnexin in LN-229, SF-539, T98G and U-87 MG cells"] — endogenous protein, four
  independent human GBM lines, calnexin as the marker. This is as close to an IDA for
  `GO:0005783` on the human gene as the literature gets, and it is uncurated.
- **The retention motif does the retaining** [source: PMID:32111229 "most of the ectopic V5-tagged FKBP9 resided in the ER in T98G and U-87 MG cells, while an FKBP9 mutant in which the C-terminal ER resident motif (KDEL) was deleted localized to much lower extent to the ER than did wild type FKBP9"].
  (The paper writes KDEL; the sequence says HDEL.) Together with the signal peptide and the
  absence of any TM segment, this is the retained-soluble-protein line that ORGANELLES rule 7
  asks for before a `GO:0005788` row.
- **Loss of FKBP9 causes protein misfolding** [source: PMID:32111229 "depletion of FKBP9 led to aggresome formation in both SF-539 and T98G cells as indicated by cellular aggresome visualization using an Aggresome Detection kit, but not in control cells"] and UPR activation [source: PMID:32111229 "stable knockdown of FKBP9 in SF-539 and T98G GBM cells led to the activation of IRE1α and XBP1 splicing, which was partially rescued by Ad-FKBP9"]. Knockdown + rescue in two lines: an IMP-grade line of
  evidence for `GO:0006457` on the human gene.
- **FKBP9 is itself an ER-stress substrate** [source: PMID:32111229 "endogenous FKBP9 protein levels in both SF-539 and T98G cells were downregulated upon Tg treatment"], blocked by MG132 but not by lysosomal
  inhibitors, with ubiquitination mapped to Lys265. For a lumenal protein that implies
  retrotranslocation/ERAD. Exactly the same behaviour is reported for its paralogue FKBP65
  (PMID:21761186: [source: PMID:21761186 "we describe the rapid proteolysis of FKBP65 in response to ER stress signals that activate the release of ER Ca(2+) stores"]), which is a family trait rather
  than a GBM peculiarity.
- **p38/ASK1** [source: PMID:32111229 "stable FKBP9 knockdown led to a remarkable decrease in the phosphorylation levels of p38MAPK"], attenuated by ASK1 knockdown. See the topology caveat below.

One internal inconsistency in the paper, for the record: its results section is headed "FKBP9
activates the IRE1α-XBP1 pathway" while its own Fig. 6 legend reads "Knockdown FKBP9 activates
the IRE1α-XBP1 pathway" and the data show activation **on depletion**. The Affinage record
reads the data correctly ("knockdown of FKBP9 activates the IRE1α-XBP1 ER stress pathway");
the slip is the paper's heading.

### PMID:39281835 — Li et al., Genes & Diseases (the BiP paper; **full text cached**)

- **FKBP9 binds BiP/GRP78 (HSPA5) directly.** Endogenous-to-endogenous co-IP in two human
  glioma lines [source: PMID:39281835 "co-immunoprecipitation also confirmed the interaction between endogenous FKBP9 and endogenous BiP in T98G and U251 glioma cells"], plus purified-protein SPR
  [source: PMID:39281835 "These results demonstrate that FKBP9 directly binds to BiP with high affinity"] with
  [source: PMID:39281835 "the Kd value is 2.71E-07 M"] and β-actin as a negative control. BiP is the canonical
  ER-lumen Hsp70 chaperone, so this is both the basis of the proposed `GO:0051087` row and a
  third, independent line placing FKBP9 in the ER lumen.
- **Direction of the relationship:** BiP stabilises FKBP9, not the other way round — BiP
  prolongs FKBP9's half-life and BiP knockdown increases FKBP9 ubiquitination. FKBP9 is the
  client here, which is why the binding term is proposed as an annotation but **not** as a core
  function.
- The discussion restates the folding role [source: PMID:39281835 "the down-regulation of FKBP9 leads to an accumulation of misfolded proteins, thereby inducing ER stress and subsequently triggering apoptosis mediated by CHOP"].
- `Fkbp9` knockout in genetically engineered **mice** reduced intracranial GBM formation. That
  is rodent in vivo data and is not presented here as human evidence.

Minor: the Affinage table dates this paper 2023 (the DOI and e-pub are 2023); PubMed's journal
citation is *Genes Dis.* 2024;11(6):101123. Not filed as a defect.

### PMID:41281450 — Yang et al. 2025, JHEP Reports (IGF2BP1; **full text cached**) and PMID:42909909 — Zhang et al. 2026, Int J Biol Sci (SEPT6; **full text cached**, not in the Affinage record)

Both report FKBP9 binding a **cytosolic** partner. PMID:41281450: [source: PMID:41281450 "The GST pull-down assay further verified a direct binding between FKBP9 and IGF2BP1"] and [source: PMID:41281450 "Immunofluorescence staining and fluorescence intensity profile analysis revealed cytoplasmic colocalization of the two proteins"]; the PPIase-domain/KH3-4 interface was **predicted** with AlphaFold 3 and
PyMOL docking and then probed with truncation co-IPs, so the Affinage statement that FKBP9
[source: file:human/FKBP9/FKBP9-deep-research-affinage.md "interacts with the KH3-4 domains of IGF2BP1 through its peptidyl-prolyl isomerase (PPIase) domain"] rests on a model plus deletion mapping, not on a structure. PMID:42909909 reports that
FKBP9 [source: PMID:42909909 "directly bound to SEPT6 protein to increase its stability"] — SEPT6 is a cytosolic
septin.

**This is a genuine, unresolved problem and the main reason to be conservative about new
process terms.** A protein with a cleavable signal peptide, no TM segment and an HDEL
retention motif sits in the ER lumen, where it cannot contact IGF2BP1, SEPT6 or ASK1. Either
(a) a cytosolic pool exists that nobody has demonstrated, (b) the interactions are artefacts
of overexpression/lysis, or (c) they occur after retrotranslocation. Both papers work largely
with tagged, overexpressed FKBP9 in 293T or hepatoma cells. None of these cytosolic-partner
or MAPK results is annotated here, and the question is recorded as a knowledge gap.

### Background and family context (cited but not load-bearing)

- **PMID:7493967** (Coss et al. 1995) — the seed behind the `GO:0003755` IBA row. Mouse FKBP65
  [source: PMID:7493967 "FKBP65 contains four predicted peptidylprolyl cistrans-isomerase (PPIase) signature domains"] and [source: PMID:7493967 "recombinant FKBP65 is shown to accelerate the isomerization of the prolyl peptide bond with a catalytic efficiency similar to other family members. This isomerization activity is inhibited by FK506 and rapamycin, but is not sensitive to Cyclosporin A"].
  Abstract only.
- **PMID:11710534** (Jo et al. 2001) — mouse Fkbp9 cloning and genetic mapping; confirms four
  PPIase signatures and two EF-hands. Uses pre-2003 nomenclature, calling FKBP65 "FKBP6/65";
  under current nomenclature that protein is FKBP10 (mouse MGI:104769), and mouse `Fkbp6`
  is a different gene (MGI:2137612, Q91XW8). See the Affinage defect below.
- **PMID:24272907** (Boudko et al. 2014) — crystal structure of the *paralogue* FKBP22/FKBP14,
  offered as a prototype for the EF-hand ER FKBPs; [source: PMID:24272907 "Little is known about the biological roles of these proteins"]. Nothing in it is FKBP9 structural data.
- **PMID:40618934** (2025 collagen IV review) — [source: PMID:40618934 "These PPIases can catalyze prolyl isomerization, although their activity varies depending on the amino acid combinations in the X-Pro bond and the presence or absence of proline hydroxylations"]. The clearest
  statement that substrate preference among the ER FKBPs is not interchangeable.
- **PMID:21761186** — FKBP65 ERAD on ER stress or EF-hand mutation; [source: PMID:21761186 "FKBP65 is an endoplasmic reticulum (ER)-localized chaperone and rotamase, with cargo proteins that include tropoelastin and collagen"]. Family parallel for both the EF-hand and the stress-degradation
  behaviour.
- **PMID:42204437** (colon cancer, GPX4/ferroptosis) and **PMID:37441553** (miR-3074-3p target
  in human dental pulp stem cells) were read. Both are downstream-phenotype studies in single
  model systems with no molecular evidence about FKBP9 itself; neither supports any annotation
  and neither is cited in a verdict.

## Verdicts, in one table

| term | rows | action | one-line reason |
|---|---|---|---|
| `GO:0003755` PPIase activity | IBA, IEA | ACCEPT (both) | Four intact FKBP PPIase domains; seed mouse FKBP65 has the activity by IDA; FK506-inhibitable activity measured for recombinant FKBP60 itself. Core. |
| `GO:0006457` protein folding | IBA, IEA(Compara), ISS | ACCEPT (all three) | Mouse orthologue IDA, plus human knockdown→aggresome+UPR with rescue. Core. |
| `GO:0005783` endoplasmic reticulum | IBA, IEA, ISS | ACCEPT (all three) | Root organelle term, informative; endogenous human protein colocalises with calnexin; HDEL motif; mouse orthologue IDA. |
| `GO:0005509` calcium ion binding | IEA, ISS | KEEP_AS_NON_CORE (both) | Real (mouse IDA in vitro; two EF-hands with ten annotated Ca2+ ligands), but nothing has been shown to depend on it. |
| `GO:0005788` endoplasmic reticulum lumen | **NEW**, IC | — | Signal peptide + no TM + HDEL retention shown by deletion mutant + BiP partner; ORGANELLES rule 7's lumen route. |
| `GO:0051087` protein-folding chaperone binding | **NEW**, IPI, PMID:39281835 | — | Endogenous co-IP in two lines plus SPR, Kd 2.7e-7 M, against BiP. Not core (FKBP9 is the client). |

The `GO:0005788` row is the one place where a `NEW` term is deliberately a descendant of a term
the gene already carries. CLAUDE.md's flat rule against that is suspended for the five root
organelle terms by its own "keep the organelle, add the sub-compartment" section and by
`projects/ORGANELLES.md` rule 7, and the project page records two precedents with exactly this
shape and the same evidence code: POFUT1 (`root; NEW GO:0005788 ER lumen (IC)`, "signal peptide,
no TM, C-terminal RDEF retention motif") and PRDX4, both from the 2026-11-05 ER batch. That same
batch settled the `core_functions` question the other way for POFUT1 — "Only when an assay places
the activity itself there, not when it is inferred from the protein's location" — which is why
`core_functions.locations` here stays at `GO:0005783` and not at the lumen.

### Terms deliberately **not** proposed

- **`GO:0034976` response to endoplasmic reticulum stress.** Tempting: FKBP9 overexpression
  protects against thapsigargin and tunicamycin, and its loss activates the UPR. But both
  observations are downstream of the folding activity already annotated, and the one direct
  result — FKBP9's own degradation under ER stress — makes FKBP9 the *target* of the response,
  not a participant in it. Under CLAUDE.md's `NEW` bar ("do not use for indirect or
  pleiotropic effects"; "name the entity that performs the step") this does not qualify.
  Raised in `suggested_questions` instead.
- **Negative regulation of the IRE1-mediated UPR.** Same reasoning, and the paper itself
  attributes the UPR activation to accumulated misfolded protein rather than to a direct action
  of FKBP9 on IRE1α.
- **Anything from the m6A/IGF2BP1, SEPT6, p38/ASK1 or GPX4 work.** Blocked by the topology
  problem above, by reliance on overexpressed tagged protein, and because each is a single
  report.
- **`GO:0005515` protein binding** as such — excluded by the repo's protein-binding policy;
  `GO:0051087` is the informative term for the BiP interaction.

### Source defects filed

1. **AFFINAGE, `uniprot_accession: P68106`.** The Affinage record's front-matter accession is
   human **FKBP1B** (`P68106 = FKB1B_HUMAN`, EBI proteins API, 2026-12-23), not FKBP9
   (`O95302`). The body of the record is unambiguously about FKBP9, so only the metadata field
   is wrong. CONFIRMED; `REPOINT` to `UniProtKB:O95302`.
2. **AFFINAGE, 2001 finding row.** [source: file:human/FKBP9/FKBP9-deep-research-affinage.md "the Fkbp9 gene maps to mouse chromosome 6 (distinct from Fkbp6 on chromosome 11)"] — PMID:11710534 writes "FKBP6/65" for the 65 kDa protein it maps
   to chromosome 11, which under current nomenclature is FKBP65 = Fkbp10 (MGI:104769), a
   different gene from mouse `Fkbp6` (MGI:2137612). Affinage reproduced the paper's dated
   naming as a current gene symbol. PROBABLE; `CHECK`. No chromosome assignment is asserted
   here for either gene.
3. **AFFINAGE, mechanism profile `molecular_activity`.** [source: file:human/FKBP9/FKBP9-deep-research-affinage.md "**molecular_activity:** GO:0016853 isomerase activity, GO:0140096 catalytic activity, acting on a protein"] — both terms are
   true but sit well above `GO:0003755`, the term GOA, InterPro, PANTHER and the UniProt EC
   number all give FKBP9. SUSPECTED; `CHECK`.
4. **UNIPROT, `UniProtKB:O95302`, `CC:SUBCELLULAR LOCATION`.** The human entry says
   [source: file:human/FKBP9/FKBP9-uniprot.txt "SUBCELLULAR LOCATION: Endoplasmic reticulum"] from `PROSITE-ProRule:PRU10138`, while the
   one-to-one mouse orthologue Q9Z247 says "Endoplasmic reticulum lumen" from the *same* rule
   plus `ECO:0000269|PubMed:10524204` (flat file fetched from the EBI proteins API,
   2026-12-23), and human FKBP10 carries `GO:0005788` by IEA from `UniProtKB-SubCell:SL-0096`.
   The human entry is less specific than its own orthologue on identical evidence. CONFIRMED;
   `ADD`.

### Curation gaps (not knowledge gaps, per CLAUDE.md)

- No experimental `GO:0003755` row exists on either O95302 or Q9Z247, although PMID:10524204
  measured FK506-inhibitable PPIase activity and UniProt curated three other IDA rows from that
  paper onto the mouse record.
- The human results in PMID:32111229 (endogenous calnexin colocalisation; knockdown-plus-rescue
  aggresome and UPR phenotypes) are entirely uncurated. They are cited here on the existing
  rows for those terms rather than as duplicate `NEW` rows, per the batch policy.
- Mouse Q9Z247 carries `GO:0005788` while human O95302 does not; see defect 4.

## Open questions

1. What does FKBP9 actually isomerise? The only substrate ever used is a synthetic
   tetrapeptide. Its two closest paralogues act on collagens and tropoelastin, and
   PMID:40618934 says explicitly that ER PPIase substrate preference varies with the X-Pro
   context — so the family's substrates cannot simply be assumed for FKBP9.
2. What do the two EF-hands do? Ca2+ binding was shown in vitro and the attribution to the
   EF-hands is the authors' inference ("presumably"). For FKBP65, mutating an EF-hand sends the
   protein to ERAD (PMID:21761186), suggesting the EF-hands could be a Ca2+-sensing stability
   switch — untested for FKBP9.
3. How does a lumenal protein reach IGF2BP1, SEPT6 and ASK1? See above. Resolving this would
   decide whether most of the cancer literature on FKBP9 describes a second, cytosolic pool or
   an artefact.
4. Which species was the `GST-FKBP60` of PMID:10524204? The paper cloned both; the abstract
   does not say, and the full text is not in the cache.

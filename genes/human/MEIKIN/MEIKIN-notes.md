# MEIKIN (A0A087WXM9) research notes

Human MEIKIN is a 373-residue (40,829 Da; read off the SQ line of `MEIKIN-uniprot.txt`),
testis-enriched, largely disordered protein with no catalytic domain, no transmembrane
segment and no recognisable fold beyond its own family signature (Pfam PF27928 Meikin,
InterPro IPR034545, PANTHER PTHR38006). It is the vertebrate member of a single-copy
meiosis-specific kinetochore family whose other characterised members are *Schizosaccharomyces
pombe* Moa1 and *Saccharomyces cerevisiae* Spo13. Its job in meiosis I is to sit on CENP-C at
the inner kinetochore and dock Polo-like kinase 1 there; the kinetochore-local PLK1 pool then
drives the two adaptations that make the first meiotic division reductional - sister
kinetochore mono-orientation and protection of centromeric cohesin from separase - and is
removed at the meiosis I/II transition by separase cleavage of MEIKIN itself.

## GOA state for the human protein

**No positive experimental annotation.** All 16 rows (`MEIKIN-goa.tsv`, matching a live
QuickGO read of `UniProtKB:A0A087WXM9` on 2026-12-22, 16 annotations, 16 including
descendants) are IBA (5), ISS (6), or IEA (5). No duplicate rows, no NOT rows, no ND rows,
no Reactome TAS rows, no GO-CAM (`gocams/index.tsv` has no entry for MEIKIN or A0A087WXM9),
and **no molecular-function annotation of any kind**.

Every ISS row names one donor, mouse Meikin `UniProtKB:Q5F2C3`; every IBA row names the same
mouse gene `MGI:MGI:1922097` plus the PAINT node `PANTHER:PTN002210704`; the human gene is not
itself among the seeds, which is consistent with it having no experimental rows of its own.

### What the donor actually carries (QuickGO, `UniProtKB:Q5F2C3`, read 2026-12-22; 20 annotations)

| term | mouse evidence | reference | assignedBy |
|------|----------------|-----------|------------|
| GO:0007060 male meiosis chromosome segregation | IMP (`acts_upstream_of_or_within`) | PMID:25533956 | MGI |
| GO:0010789 meiosis I sister chromatid cohesion | IMP (`acts_upstream_of_or_within`) | PMID:25533956 | MGI |
| GO:0016321 female meiosis chromosome segregation | IMP (`acts_upstream_of_or_within`) | PMID:25533956 | MGI |
| GO:0045143 homologous chromosome segregation | IMP (`acts_upstream_of_or_within`) | PMID:25533956 | MGI |
| GO:0051754 meiotic sister chromatid cohesion, centromeric | IMP (`acts_upstream_of_or_within`) | PMID:25533956 | MGI |
| GO:0000776 kinetochore | IDA | PMID:25533956 | UniProt |
| GO:0000779 condensed chromosome, centromeric region | IDA (two rows) | PMID:25533956 | MGI |
| GO:0005515 protein binding | IPI with PR:P49452 (Cenpc1) and PR:Q07832 (Plk1) | PMID:25533956 | MGI, IntAct |
| GO:0000775 chromosome, centromeric region | IEA | GO_REF:0000044 | UniProt |

So **every** term transferred to human by ISS is carried by the donor itself, experimentally,
from one paper (PMID:25533956). Assigners verified in QuickGO's `assignedBy` field: the five
process rows and the two GO:0000779 rows are MGI, the GO:0000776 row is UniProt. Under the
repo's settled convention ISO would also fit these transfers, since the donor does carry each
term; the rows are UniProt's GO_REF:0000024 ISS set and are left as ISS, which is noted on each
row rather than recoded.

Two gaps in the donor's own record are worth recording as curation gaps rather than defects on
a human row: mouse Meikin has no molecular-function annotation beyond bare `GO:0005515`
protein binding, although the interactions behind that row (CENP-C and PLK1) are exactly what
`GO:0140483` kinetochore adaptor activity names; and it carries no mono-orientation term,
although mono-orientation is the headline finding of the paper MGI curated.

## The literature

### The founding paper (mouse; abstract only in the cache)

**PMID:25533956** (Kim et al. 2015, *Nature*). `full_text_available: false`, so everything
below is from the abstract and from later papers that restate it.
[source: PMID:25533956 "Here we have identified in mouse a meiosis-specific kinetochore factor that we termed MEIKIN, which functions in meiosis I but not in meiosis II or mitosis."]
[source: PMID:25533956 "MEIKIN plays a crucial role in both mono-orientation and centromeric cohesion protection, partly by stabilizing the localization of the cohesin protector shugoshin."]
[source: PMID:25533956 "These functions are mediated mainly by the activity of Polo-like kinase PLK1, which is enriched to kinetochores in a MEIKIN-dependent manner."]
[source: PMID:25533956 "Our integrative analysis indicates that the long-awaited key regulator of meiotic kinetochore function is Meikin, which is conserved from yeasts to humans."]

**A 2018 Author Correction exists** (PMID:30275477, *Nature* 563:E23). The cached record is
abstract-level and does not state what was corrected, so nothing is inferred from it here; it
is flagged so that a human reviewer with journal access can check whether any figure behind the
mouse rows was affected. The paper is not retracted and is still the reference for every mouse
row.

### The human experiments nobody has annotated (PMID:34331869)

**PMID:34331869** (Maier, Cheeseman *et al.* 2021, *Developmental Cell*, "Separase cleaves the
kinetochore protein Meikin at the meiosis I/II transition"). `full_text_available: true`;
Results read in full. This is the paper that matters most for a *human* review, because a
substantial part of it is done on the **human** protein in human cells, and none of it has
reached GOA.

- Human protein, human cells, kinetochore localisation:
  [source: PMID:34331869 "ectopically-expressed mNeonGreen-tagged hMeikin localized to kinetochores during both interphase and mitosis in mitotically-dividing human HeLa cells (Figure 1A)."]
- The localisation determinant, in human numbering:
  [source: PMID:34331869 "we identified a Meikin C-terminal domain (amino acids 328-373) that is both necessary and sufficient for kinetochore localization when expressed ectopically in HeLa cells (Figure 2A)."]
- Direct CENP-C binding by recombinant human protein:
  [source: PMID:34331869 "the Meikin C-terminal region was sufficient to bind to CENP-C directly in vitro (Figure 2C)."] and [source: PMID:34331869 "Meikin also co-localizes with CENP-C to the inner kinetochore (Figure S2B)."]
- Both partners recovered from human cells:
  [source: PMID:34331869 "immunoprecipitation of ectopically-expressed Meikin from HeLa cells arrested in mitosis isolated both CENP-C and Plk1 (Figure S2A; Table S1)."]
- The adaptor function, assayed in human cells:
  [source: PMID:34331869 "ectopic Meikin expression in HeLa cells results in increased Plk1 localization to mitotic kinetochores and the corresponding increased phosphorylation of Plk1-dependent kinetochore substrates (Figure S3B-C)."] and the authors' summary,
  [source: PMID:34331869 "Meikin acts as a targeting subunit for Plk1 to recruit Plk1 to meiotic kinetochores, where it can then phosphorylate downstream targets."]
- Separase cleavage, mapped on the human sequence:
  [source: PMID:34331869 "Human Meikin contains one conserved ExxR sequence (Figure 1F)."] The paper's
  fragments are N-Meikin 1-154 and C-Meikin 155-373.
- PLK1 docking sites, in human numbering:
  [source: PMID:34331869 "Human Meikin contains three S-[pT/pS]-P (STP) motifs (T251, T264, T276), which provide potential docking sites for Plk1 (Elia et al., 2003), and which have been implicated previously in Plk1 binding (Kim et al., 2015a)."]

**Every one of those residue numbers was checked against this entry's own sequence** (373 aa
from the SQ line): position 149 is Ser (the P6 site the paper names), 151-154 is `ELFR`, an
ExxR separase consensus whose cleavage after R154 gives exactly the 1-154 / 155-373 fragments
the paper reports; 250-252, 263-265 and 275-277 are all `STP`; and UniProt's own
`FT MOTIF 275..277 POLO box domain (PBD)-binding` is the third of those three motifs. UniProt's
`FT REGION 332..335 Required for localization to kinetochores` lies inside the 328-373 domain
the paper mapped. The human numbering in PMID:34331869 therefore refers to this entry and not
to the 434-residue mouse protein.

Caveats a curator must keep in view: the human work is **ectopic expression of a
meiosis-specific protein in mitotically dividing HeLa cells**, which the authors themselves
call non-physiological for the overexpression arrest phenotype
([source: PMID:34331869 "This overexpression phenotype is inherently non-physiological as it occurs in mitotic cells that normally do not express Meikin."]). The clean part is the biochemistry
(recombinant human C-terminus binds CENP-C directly) and the localisation; the loss-of-function
evidence for PLK1 recruitment is mouse, not human. The oocyte experiments in the same paper use
murine Meikin.

### Mechanism in fission yeast (Moa1)

- **PMID:28497540** (Miyazaki et al. 2017, *Genes Cells*; abstract only):
  [source: PMID:28497540 "Here, we show that fission yeast Moa1 (meikin), which associates stably with CENP-C during meiosis I, recruits Plo1 (polo-like kinase) to the kinetochores and phosphorylates Spc7 (KNL1) to accumulate Bub1."]
- **PMID:29196561** (Miyazaki et al. 2017, *CSH Symp Quant Biol*; a symposium review, abstract
  only): [source: PMID:29196561 "Moa1, which associates stably with CENP-C during meiosis I, recruits Plo1 (polo-like kinase) to the kinetochores and phosphorylates Spc7 (KNL1), inducing the persistent accumulation of Bub1 at kinetochores."]
- **PMID:33888556** (Ma et al. 2021, *Genes Dev*; full text): Moa1-Plo1 phosphorylates Rec8 at
  S450, and [source: PMID:33888556 "The phosphorylation of Rec8 by Moa1-Plo1 potentiates the activity of PP2A associated with Sgo1."] A 2021 erratum exists (PMID:34210806); the cached record does
  not say what it corrects.
- **PMID:38448160** (Liu et al. 2024, *Life Sci Alliance*; full text): separates the two halves
  of meikin function genetically - [source: PMID:38448160 "The non-phosphorylatable mutations at these sites showed specific defects in mono-orientation."] Its introduction states the division of
  labour plainly: [source: PMID:38448160 "Mono-orientation is established by cohesion of the core centromere, whereas cohesion protection acts at the pericentromere."] This is the paper
  PomBase used for moa1's `GO:0031619` row.

### Budding yeast (Spo13)

- **PMID:15620644** (Lee, Kiburz & Amon 2004, *Curr Biol*; abstract only): [source: PMID:15620644 "In cells lacking SPO13, cohesin, which is the protein complex that holds sister chromatids together, is not protected from removal around kinetochores during meiosis I but is instead lost along the entire length of the chromosomes."] and [source: PMID:15620644 "We furthermore find that Spo13 promotes sister kinetochore coorientation by maintaining the monopolin complex at kinetochores."]
- **PMID:15620645** (Katis et al. 2004, *Curr Biol*; abstract only): [source: PMID:15620645 "Spo13, a centromere-associated protein produced exclusively during meiosis I, is required to prevent sister kinetochore biorientation by facilitating the recruitment of the monopolin complex to kinetochores."] Monopolin (Mam1, Lrs4, Csm1) is a budding-yeast complex with no vertebrate
  counterpart; this mechanism does **not** transfer to MEIKIN (see the Affinage defects below).
- **PMID:12101124** (Shonn, McCarroll & Murray 2002, *Genes Dev*; full text): co-overexpression
  of Spo13 with Rec8, but not with mitotic Scc1/Mcd1, blocks sister separation in mitotic
  cells.
- **PMID:30906881** (Galander et al. 2019, *Wellcome Open Res*; full text): tethering the PP2A
  subunit Rts1 to Rec8 blocks cohesin loss in *spo13*Δ anaphase I, so Rec8 phosphorylation is
  needed for its premature cleavage without Spo13.
- **PMID:17493939** (Sullivan & Morgan 2007, *JBC*; abstract only): the LxExxxN destruction
  sequence at **Spo13 residues 26-32** targets it to the APC/C. This is a *yeast* motif; MEIKIN
  has no such annotated motif.
- **PMID:20407133** (Varela et al. 2010, *Genetics*; abstract only): when Spo13 is
  **overexpressed in mitotic budding yeast**, it is primarily nucleolar and retains Cdc14 in
  the nucleolus. This is the only source of any "nucleolus" claim anywhere in the family, and it
  is a yeast overexpression artefact (see the Affinage defects).

### Mouse oocytes, later work

- **PMID:39093409** (Fan et al. 2024, *Histochem Cell Biol*; abstract only): [source: PMID:39093409 "MEIKIN is a germ cell-specific protein that can regulate the mono-orientation of sister chromatids and the protection of the centromeric cohesin complex during meiosis I."] Reports
  that suppressing MEIKIN degradation in mouse oocytes causes chromosome misalignment and MI
  arrest through a spindle-assembly-checkpoint-independent route. Mouse only.
- **PMID:41223273** (2025, *Sci Adv*, "Substrate recognition by human separase"; full text):
  mentions MEIKIN only in passing - [source: PMID:41223273 "This conserved positive patch on separase explains how negatively charged residues usually conserved at the P7 and the P6 substrate positions are recognized and how phosphorylation at the P6 position stimulates cleavage of SCC1 in budding yeast (18, 19, 23) and likely the human kinetochore protein Meikin (37)."]
  It corroborates the human S149 P6 mechanism but assays no MEIKIN; not used to support any row.

## Term choices, and the ones that were checked and rejected

Ontology state checked in QuickGO and OLS on 2026-12-22; none of the terms below is obsolete.
`cache/go/terms.csv` in this checkout is stale and was not used.

Ancestry actually queried, rather than assumed:

- `GO:0000776` kinetochore ⊂ `GO:0000779` condensed chromosome, centromeric region ⊂
  `GO:0000775` chromosome, centromeric region. All three are on the gene with `located_in`.
- `GO:0007060` and `GO:0016321` are **siblings**, not ancestor and descendant: both sit under
  `GO:0045132` meiotic chromosome segregation, and neither appears in the other's ancestor list.
  `GO:0045143` homologous chromosome segregation is also a sibling of those two, not their
  parent.
- `GO:0010789` meiosis I sister chromatid cohesion and `GO:0051754` meiotic sister chromatid
  cohesion, centromeric are **siblings** under `GO:0051177` meiotic sister chromatid cohesion.
  `GO:0010789` is *not* an ancestor of `GO:0051754`, so `TOO_GENERAL` is not available for it.
- `GO:0031619` homologous chromosome orientation in meiotic metaphase I **is** a descendant of
  `GO:0045143`; it has no descendants of its own.
- `GO:1990813` meiotic centromeric cohesion protection in anaphase I is a descendant of both
  `GO:0051754` and `GO:0045143`; it has no descendants.
- `GO:0140483` kinetochore adaptor activity sits under `GO:0030674` protein-macromolecule
  adaptor activity and `GO:0060090` molecular adaptor activity; it has no descendants.

### Proposed: GO:0140483 kinetochore adaptor activity

The gene has no MF row at all, and this term's definition is a description of MEIKIN: "The
binding activity of a protein that brings the kinetochore and another molecule into contact,
permitting those molecules to function in a coordinated way." Comparator check (QuickGO, exact
term): 334 annotations, 334 including descendants. Curated rows in human/mouse/*S. cerevisiae*/
*S. pombe* include human NDC80 by IDA (PMID:30409912), *S. pombe* cnp3 (CENP-C) by EXP
(PMID:16325576), *S. pombe* spc7 by IPI, and - decisively - **moa1 itself**, by IPI from
PMID:25533956 and by EXP from PMID:28497540 and PMID:33888556. So the query returns positives,
a human gene carries the term experimentally, and the direct orthologue carries it three times
from the same body of work.

### Proposed: GO:0034501 protein localization to kinetochore

Comparator check: 11,669 annotations exact, 14,153 including descendants; curated human rows
include ZW10 (IMP), CDK1 (IDA, IMP), BUB3 (IPI), KNL1 (IDA), CHAMP1 (IMP), AURKB (IMP), SPDL1
(IMP) and ZWILCH (IMP). The convention plainly covers kinetochore proteins that recruit other
proteins to the kinetochore, which is what MEIKIN does for PLK1. Proposed as ISS rather than
IDA because the loss-of-function evidence is mouse (PLK1 enrichment is MEIKIN-dependent) and
the human result is a gain-of-function in cells that do not normally express MEIKIN.

### Considered and **withdrawn**: GO:0031619 homologous chromosome orientation in meiotic metaphase I

An earlier draft of this review proposed this term as a `NEW` ISS row and named it in
`core_functions` in place of `GO:0045143`. It is **withdrawn**, on the redundancy rule in
`CLAUDE.md`: "Reject a term that is an ancestor or descendant of another you are proposing, or
of one the gene already carries. That is redundancy, not added coverage." `GO:0031619` is an
is_a/part_of descendant of `GO:0045143` (QuickGO ancestor list re-queried 2026-12-22, see the
ancestry list above), and the gene carries `GO:0045143` on two rows that this review accepts
(IBA and ISS). The draft's argument - that the descendant names a mechanism the parent does not
and so adds coverage rather than repeating it - is an argument against the rule, and a flat rule
in `CLAUDE.md` is not a reviewer's or a writer's to override. `GO:0045143` now carries the claim
and is named in `core_functions`; the mono-orientation point is recorded as a
`suggested_questions` entry that states the ancestry and asks a maintainer whether an explicit
exception is wanted here.

The supporting material, which the question reuses, stands: mono-orientation is half of what
MEIKIN does and no row on the human or mouse gene says so. Comparator check: 134 annotations
exact, 134 including descendants; in human and mouse there are 3 (human ZWINT ISS, mouse Zwint
IMP PMID:26486467, mouse Brca2 ISO), and in *S. pombe* the term is carried by moa1 (IMP,
PMID:38448160), plo1, rec8, psm3, rec12, rec11, rec7 and dam1. The term is therefore in
mammalian use and the query returns positives. The absence on mouse Meikin reads as
under-annotation of the 2015 paper rather than a convention, because the orthologue carries the
term and the mechanism the term names is the paper's main claim. `GO:0051455` spindle attachment
to meiosis I kinetochore was considered as an alternative - moa1 carries that too - and not
chosen: it names the microtubule-capture event, whereas `GO:0031619` names the fusion and
co-orientation of the sister kinetochores, which is the step MEIKIN-PLK1 acts on through
core-centromeric Rec8. The two are not ancestor and descendant.

### Checked and **rejected**: GO:1990813 meiotic centromeric cohesion protection in anaphase I

This looked like the sharpest possible term for MEIKIN's cohesion role, and the comparator
check settled it the other way. `GO:1990813` has **0 annotations in human and mouse under any
evidence code** (QuickGO, 2026-12-22; 373 annotations in all, essentially a PomBase-and-IEA
term). The gene standing in exactly the same role in mammals is mouse shugoshin-2, and
`UniProtKB:Q7TSY8` (Sgol2a) carries `GO:0051754` by IMP from PMID:18084284 **and from
PMID:25533956** - the Meikin paper itself - together with `GO:0010789` by IMP from the same
paper. In other words, MGI's deliberate representation of "protects centromeric cohesion in
meiosis I" in mammals is the `GO:0051754` + `GO:0010789` pair that human MEIKIN already
carries. Proposing `GO:1990813` would have been fighting a convention, so it is not proposed.
That the same curator put the same pair of terms on Meikin and on Sgol2a on the same paper is
also the reason `GO:0010789` is kept rather than flagged.

### Why the kinetochore is the core location and the two enclosing terms are not

`GO:0000775` chromosome, centromeric region comes from a SubCell keyword mapping
(`UniProtKB-SubCell:SL-0047`) of a UniProt location that is itself `ECO:0000250` from mouse,
and it is the grandparent of the kinetochore row; nothing in the gene's evidence stops at the
centromeric region. `GO:0000779` condensed chromosome, centromeric region is where the mouse
immunofluorescence on meiotic chromosome spreads was curated (two MGI IDA rows), and its
definition explicitly contains the kinetochore, so the claim is right; it is kept rather than
called imprecise, but the kinetochore is the sub-compartment where the activity happens, and
`core_functions.locations` may not hold a term together with its own descendant.

## PANTHER and PAINT

`just phylo` cannot run here: `data.pantherdb.org` is blocked in this environment, so there is
no `MEIKIN-phylo.yaml`, and the PAINT node `PANTHER:PTN002210704` behind all five IBA rows
could not be inspected. There is **no** `interpro/panther/PTHR38006/PTHR38006-paint.tsv` in
this checkout; the only family files are `PTHR38006-entries.csv` (two proteins: human
A0A087WXM9 and mouse Q5F2C3, both in `PTHR38006:SF1`) and `PTHR38006-metadata.yaml`
(631 proteins, 489 proteomes, 1560 taxa, 1 subfamily). The entries file is a representative
subset, not the family membership and not a PAINT extract, and is used only as a lead: it is
consistent with a single-copy family with no paralogue a transfer could land on, which is the
configuration orthology transfer handles best. No IBA row is overruled in this review, so no
tree-evidence citation is required; the limitation is recorded on GO_REF:0000033 instead.

## Aliases: MEIKIN is not C4orf46 and not CCDC188

The task brief described MEIKIN as "also called C4orf46/CCDC188". That is wrong, and it
matters, because both of those names belong to real human genes with their own
testis/sperm literature that could be mis-attributed here:

- `CCDC188` is coiled-coil domain-containing protein 188, `UniProtKB:H7C350`, 402 aa (EBI
  Proteins API, 2026-12-22). Its literature is acephalic spermatozoa syndrome and the sperm
  head-neck connection (PMID:38616611, PMID:39292630, PMID:41004021).
- `C4orf46` is `UniProtKB:Q504U0`, 113 aa, "Renal cancer differentiation gene 1 protein"
  (RCDG1). PMID:34076717 reports that knocking it out in mouse leaves spermatogenesis and
  fertility intact.
- MEIKIN is `UniProtKB:A0A087WXM9`, 373 aa, `HGNC:51253`, `MIM:616223`, and its UniProt entry
  places it on chromosome 5 (`Proteomes; UP000005640; Chromosome 5`) with its genomic clones
  reported in the chromosome 5 sequencing paper (PMID:15372022) - so a "C4orf" name is
  excluded on chromosome alone. The entry carries `GN Name=MEIKIN` with no synonyms.

Nothing from the CCDC188 or C4orf46 literature is used in this review.

## Affinage record: assessment

`MEIKIN-deep-research-affinage.md` is accurate about the core biology - mono-orientation plus
centromeric cohesion protection, CENP-C association, PLK1/Plo1/Cdc5 recruitment, Rec8-S450
phosphorylation, separase cleavage and APC/C degradation - and its narrative is the framing
this review relies on. Its dated findings were checked against the papers they cite and the
findings themselves are supported. Five defects, all filed as structured `source_defects` on
its `reference_review`:

1. **`localization: GO:0005730 nucleolus`.** The only nucleolar observation in the whole family
   is budding-yeast Spo13 *overexpressed in mitotic cells* (PMID:20407133). Attaching it to a
   human meiosis-specific kinetochore protein is a species-plus-context over-reach.
2. **Monopolin recruitment attributed to MEIKIN.** The narrative says MEIKIN "promotes
   mono-orientation by recruiting the monopolin complex (Mam1, Lrs4)". Mam1 and Lrs4 are
   *S. cerevisiae* proteins; vertebrates have no monopolin complex, and the vertebrate
   mono-orientation mechanism in the same narrative's own later sentences runs through PLK1 and
   Rec8.
3. **The LxExxxN destruction motif attributed to MEIKIN.** "it is an APC/C substrate degraded at
   anaphase I via a defined LxExxxN destruction motif" - that motif is Spo13 residues 26-32
   (PMID:17493939) and has never been shown on MEIKIN, whose UniProt entry annotates no such
   motif.
4. **`molecular_activity: GO:0060090, GO:0098772`.** Both are broad ancestors;
   `GO:0140483` kinetochore adaptor activity is the precise descendant of `GO:0060090` that the
   orthologue already carries experimentally, so importing the ancestors would lose
   information.
5. **`PMID:bio_10.1101_2025.09.19.677360`.** A bioRxiv DOI written in a PMID slot, in both the
   findings table and the citation list. It is not a resolvable PMID and cannot be fetched or
   quoted.

Its Reactome grounding (`R-HSA-1640170 Cell Cycle`, `R-HSA-1474165 Reproduction`) is two
top-level Reactome categories rather than MEIKIN pathways. Neither has a cached entry in
`reactome/` (checked: no `R-HSA-1640170.md`, no `R-HSA-1474165.md`), reactome.org is
unreachable here, so neither could be judged and nothing is quoted from them. MEIKIN's GOA
carries no Reactome row at all, so no Reactome id on this gene needed assessing.

## Open questions

- Is MEIKIN expressed and functional in human meiosis as it is in mouse? Every functional
  result is mouse or yeast; the human results are all from ectopic expression in HeLa.
- Does any human MEIKIN variant cause meiotic non-disjunction, oocyte aneuploidy or
  spermatogenic failure? A Europe PMC search (2026-12-22) returns none, while the related
  cohesion/kinetochore genes do have human cases. The mouse null is sterile, so a human null
  would be expected to present as infertility with normal somatic development.
- Does human MEIKIN bind PLK1 at the same three STP motifs? The motifs are present at T251,
  T264 and T276 in the human sequence and UniProt annotates 275-277 as PBD-binding by
  similarity, but the human interaction has only been shown as a co-immunoprecipitation from
  overexpressing HeLa cells.
- Is there a vertebrate equivalent of the Moa1-Plo1 → Spc7/KNL1 → Bub1 → Sgo1 relay? The
  mouse paper reports shugoshin stabilisation but the intermediate steps are fission yeast.

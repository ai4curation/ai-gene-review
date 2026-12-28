# PHACTR4 (Q8IZ21) — research notes

Human phosphatase and actin regulator 4. UniProtKB Q8IZ21 (PHAR4_HUMAN), 702 aa, 78,211 Da
(read off the entry's own `SQ` line in `PHACTR4-uniprot.txt`). Chromosome 1; HGNC:25793;
MIM:608726. PANTHER family `PANTHER:PTHR12751`, whose official name in the committed
`interpro/panther/panther.obo` is "PHOSPHATASE AND ACTIN REGULATOR  PHACTR" (subfamily
`PTHR12751:SF4`). Three RPEL repeats (63–88, 583–608, 621–646), three Pfam PF02755 / PROSITE
PS51073 matches, and a protein that is otherwise largely disordered (five MobiDB-lite
disordered regions covering most of the sequence).

## State of the annotations

`PHACTR4-goa.tsv` holds 29 annotation rows under a one-line header (30 lines in all).
Counted in the gene's own GOA file:

- 3 IBA rows (`grep -c GO_REF:0000033` = 3), assigned by GO_Central;
- 11 Ensembl Compara projections (`grep -c GO_REF:0000107` = 11), assigned by Ensembl;
- 13 ISS rows (`grep -c GO_REF:0000024` = 13), assigned by UniProt;
- 1 UniProt Subcellular-Location keyword mapping (`grep -c GO_REF:0000044` = 1, cytoplasm);
- 1 combined-IEA row (`grep -c GO_REF:0000120` = 1, lamellipodium).

3 + 11 + 13 + 1 + 1 = 29. A QuickGO query on `UniProtKB:Q8IZ21` returns the same 29 rows and
the same split by code (13 ISS, 13 IEA, 3 IBA) — **no experimental row of any kind on the
human protein**, which is the premise of this exercise. There are no Reactome rows on this
gene, so no `reactome/R-*.md` entry was read for any row; nothing was quoted from Reactome.

Fourteen distinct terms are involved. Nine of them are carried twice (once by Ensembl
projection, once by ISS); `GO:0001755`, `GO:0003779` and `GO:0030036` are carried three
times (IBA as well); `GO:0005737` and `GO:0043085` once each. No two rows are byte-identical,
so no `DUPLICATE_ASSERTION` defect is filed.

## The donor: mouse Phactr4, Q501J7

Every ISS row and every Ensembl projection names `UniProtKB:Q501J7` (mouse Phactr4) in
WITH/FROM. A QuickGO query on that accession returns 19 rows, and **the donor carries an
experimental row for every term transferred to human**, all assigned by UniProt:

| term | donor evidence | donor reference |
|---|---|---|
| GO:0003779 actin binding | IDA | PMID:17609112 |
| GO:0008157 protein phosphatase 1 binding | IDA | PMID:17609112 |
| GO:0072542 protein phosphatase activator activity | IDA, IMP | PMID:17609112, PMID:22215812 |
| GO:0043085 positive regulation of catalytic activity | IDA | PMID:17609112 |
| GO:0001843 neural tube closure | IMP | PMID:17609112 |
| GO:0061386 closure of optic fissure | IMP | PMID:17609112 |
| GO:0051726 regulation of cell cycle | IMP | PMID:17609112 |
| GO:0001755 neural crest cell migration | IMP | PMID:22215812 |
| GO:0030036 actin cytoskeleton organization | IMP | PMID:22215812 |
| GO:0048484 enteric nervous system development | IMP | PMID:22215812 |
| GO:0007266 Rho protein signal transduction | IMP | PMID:22215812 |
| GO:2001045 negative regulation of integrin-mediated signaling pathway | IMP | PMID:22215812 |
| GO:0030027 lamellipodium | IDA | PMID:22215812 |

The assigner was checked field by field in QuickGO (`assignedBy`): it is `UniProt` for all
thirteen, not MGI. This matters for `just export-source-defects`, which routes by `resource`:
the one defect filed against a donor row below therefore names `UNIPROT`.

Two consequences for the settled ISS convention. (1) Because the donor does carry each
term, `ISO` would also have fitted these rows; `ISS` is kept, and each row's reason says so.
(2) The two terms the donor does *not* carry are the two this review proposes as NEW; a
descendant-inclusive QuickGO query on `UniProtKB:Q501J7` for `GO:0019215` and for
`GO:0008285` returns 0 hits in each case, so the absence is real and not an artefact of
querying the exact term. The same query for the two replacement terms proposed here
(`GO:0010922`, `GO:0045786`) returns 0 hits on both the mouse and the human accession. (The
same was true of `GO:0035024`, which an earlier draft proposed for `GO:0007266`; that
replacement was withdrawn — see below.)

## The IBA rows and the PANTHER seeds

The WITH/FROM identifiers were resolved through the EBI proteins API (MGI and RGD
cross-references), never guessed:

- `MGI:MGI:2140327` = mouse *Phactr4* (Q501J7) — the gene's own one-to-one orthologue;
- `MGI:MGI:2659021` = mouse *Phactr1* (Q2M3X8);
- `RGD:1303029` = rat *Phactr3* (Q6RFY2);
- `UniProtKB:Q9C0D0` = human PHACTR1.

Each of those seeds carries real experimental evidence for the term it seeds: mouse Phactr1
has `GO:0003779` by IDA and `GO:0030036` by IMP (both PMID:22976292, assigned by UniProt),
rat Phactr3 has `GO:0003779` by IDA (PMID:15107502, assigned by RGD), and human PHACTR1 has
`GO:0030036`-adjacent rows (actomyosin structure organization and stress fibre assembly, IMP,
PMID:22976292). The target's own orthologue appearing among the seeds is the expected marker
of experimental grounding on the orthologue, not circularity (CLAUDE.md, "What an IBA
asserts").

No IBA row is overruled here, so no `propagation_review` block is needed. It could not have
been grounded anyway: `data.pantherdb.org` is unreachable in this environment, so
`just phylo` could not be run and no `PHACTR4-phylo.yaml` exists; there is no
`interpro/panther/PTHR12751/` directory in this checkout (so no `-entries.csv` and no
`-paint.tsv`), and the node ids `PTN000297672` and `PTN002653873` appear nowhere under
`interpro/`. Those facts are stated plainly rather than papered over.

## Key papers

**PMID:17609112 — Kim, Goodman, Anderson, Niswander, *Dev Cell* 2007.** The founding paper.
Mouse *humpty dumpty* (*humdy*) ENU allele: "The humdy mutation disrupts Phactr4, an
uncharacterized protein phosphatase 1 (PP1) and actin regulator family member, and the
missense mutation specifically disrupts binding to PP1." Phenotype is failure of neural tube
and optic fissure closure (exencephaly, retinal coloboma). Mechanism: "humdy embryos display
elevated proliferation and abnormally phosphorylated, inactive PP1, resulting in Rb
hyperphosphorylation, derepression of E2F targets, and abnormal cell-cycle progression", and
"Exencephaly, coloboma, and abnormal proliferation in humdy embryos are rescued by loss of
E2f1, demonstrating the cell cycle is the key target controlled by Phactr4." **Mouse, in
vivo.** Cached abstract only (`full_text_available: false`, checked by grep). Source of seven
donor rows.

**PMID:22215812 — Zhang, Kim, Niswander, *Genes Dev* 2012.** Enteric neural crest cells
(ENCCs) in *Phactr4* mutant mice: colon hypoganglionosis resembling Hirschsprung disease,
"Mutant ENCCs show undirected cellular protrusions and disrupted directional and chain
migration", "Phactr4 acts cell-autonomously in ENCCs and colocalizes with integrin and
cofilin at cell protrusions", and "Mechanistically, we show that Phactr4 negatively regulates
integrin signaling through the RHO/ROCK pathway and coordinates protein phosphatase 1 (PP1)
with cofilin activity to regulate cytoskeletal dynamics." Rescue by ROCK or integrin
inhibition. **Mouse, in vivo plus explants.** Cached abstract only. Source of six donor rows,
including the lamellipodium IDA.

**PMID:23203801 — Huet et al., *J Cell Sci* 2013.** The mechanism of the RPEL domain:
"in contrast to MRTF-A, the RPEL domain is dispensable for the subcellular localization of
Phactr4. Instead, we find the domain facilitating competitive binding of monomeric actin and
PP1 to Phactr4", and "at low actin monomer levels, Phactr4 guides PP1 to dephosphorylate
cofilin", restoring the monomer pool. This is the paper that makes PHACTR4 a G-actin sensor
rather than a generic actin-binding protein. Cached abstract only; the abstract does not name
the cell line used, so no species is asserted for the biochemistry here.

**PMID:23319639 — Solimini et al., *PNAS* 2013.** STOP-gene screen follow-up: "Our work
suggests that Phactr4 restrains normal cell proliferation and transformation", "Depletion of
Phactr4 with multiple shRNAs leads to increased proliferation and soft agar colony
formation", and "Phactr4 acts, in part, through an Rb-dependent pathway, because Rb
phosphorylation is maintained upon growth factor withdrawal in Phactr4-depleted cells."
*PHACTR4* is deleted or mutant in several human tumour types. Cached abstract only; a
Europe PMC `fullTextXML` request for PMC3562831 returned HTTP 500, so the full text could
not be read. **The abstract does not state the species or cell type of the shRNA
experiments**, so this review does not assert one.

**PMID:27608898 — Cao et al., *Eur Rev Med Pharmacol Sci* 2016.** The only functional
experiment on the *human* protein that this review found. HepG2 cells, "Retrovirus-based gene
transduction was used to generate Flag-tagged PHACTR4 HepG2 stable cell line"; result,
"Overexpression of PHACTR4 inhibited HCC cells proliferation, colony formation, migration and
invasion, and resulted in significant cycle arrest", with attenuated constitutive and
IL-6-induced STAT3 phosphorylation. Gain of function in a cancer line, in a low-impact
journal; a companion editorial exists (PMID:27775809, not fetched). Treated as real but
modest evidence, and the basis of one NEW row.

**PMID:24748504 — Cho, Kim, Kim, Sun, *Histochem Cell Biol* 2014.** Mouse adult neural stem
cells: "Phactr4 formed punctiform clusters in the cytosol of subventricular zone-derived
adult NSCs and their progeny in vitro. These Phactr4 signals were not associated with F-actin
fibers but were closely associated with intermediate filaments such as nestin and glial
fibrillary acidic protein (GFAP) fibers. Direct binding of Phactr4 with nestin and GFAP
filaments was demonstrated using Duolink protein interaction analyses and immunoprecipitation
assays." Basis of the NEW `GO:0019215` row. Note that this abstract describes Phactr4 as a
protein "that inhibits protein phosphatase 1", the opposite sign to UniProt's curated
FUNCTION text — see the open questions below. **Mouse.** Abstract only.

**PMID:40462895 — Manickam & Rotty, *bioRxiv* 2025 (preprint).** Mouse macrophages (RAW 264.7
and bone-marrow-derived). Phactr4 knockdown destabilises lamellipodia and impairs
iC3b-mediated phagocytosis; "GFP-Phactr4 enrichment at the leading edge corresponds strongly
with lamellipodial retraction"; ezrin becomes hyperphosphorylated on Phactr4 loss and ezrin
inhibition rescues the protrusion defect. Full text cached (`full_text_available: true`), so
Results were read and quoted rather than the abstract. Independent support for the
lamellipodium location.

**PMID:40967008 — Lan et al., *Redox Biol* 2025.** Mouse hippocampus and rat PC12 cells.
"Endogenous CoIP revealed that Phactr4 protein could directly bind to PP1 protein" in PC12
cells, "with this interaction predominantly localized to the cytoplasm". Full text cached and
read. **Internal inconsistency:** the Results say that after Myc-Phactr4 transfection
"p-GSK3β (Ser9) ... and p-GSK3α (Ser21) expression ... were reduced", and the next sentence
concludes that "Phactr4 overexpression increases p-GSK3β (Ser9) and p-GSK3α (Ser21) protein
levels in neurons". The abstract ("synergistically reducing the level of phosphorylation of
glycogen synthase kinase 3β") agrees with the data, not with that sentence. Recorded as a
`LOW_QUALITY` reference assessment; nothing in this review rests on the GSK3β direction.

**PMID:38838879 — Li et al., *Int J Biol Macromol* 2024.** **Rat** (not mouse) hippocampal CA1
in a chronic-stress depression model: elevated Phactr4 suppresses p-LIMK/p-cofilin and
activates NF-κB/NLRP3; knockdown alleviates the behaviours. Consistent with a PP1–cofilin
axis, but a disease-model expression study; no annotation rests on it.

**PMID:40012205 — Torti et al., *HGG Adv* 2025.** Human clinical genetics, no functional
assay: two consented individuals plus fewer than five further GeneDx cases with de novo
missense variants in the RPEL3 domain ("This region, comprising amino acids 621–646, is
significant as the last of three RPEL (arginine-proline-glutamine-leucine) repeat domains in
PHACTR4"), overlapping cleft palate, eye, skeletal, renal, hearing and neurodevelopmental
features. The variants are classified as VUS. Useful for the gene description and for the
knowledge gap; not evidence for any GO term.

Not fetched, and therefore not cited anywhere in the review: the Wnt/PCP proximity-interactomics
preprint that the Affinage record lists (Europe PMC `PPR967473`, DOI 10.1101/2025.01.15.633117),
which has no PMID.

## Verdict summary

Eleven terms are kept as they stand, two are refined and one is marked as over-annotated:

- **Core molecular function.** `GO:0072542` protein phosphatase activator activity and
  `GO:0008157` protein phosphatase 1 binding — ACCEPT. UniProt's own FUNCTION text gives the
  mechanism ("Acts as an activator of PP1 by interacting with PPP1CA and preventing
  phosphorylation of PPP1CA at 'Thr-320'"), and the *humdy* missense allele that abolishes
  PP1 binding is the phenotype-causing lesion.
- **Core actin arm.** `GO:0003779` actin binding and `GO:0030036` actin cytoskeleton
  organization — ACCEPT. `GO:0030027` lamellipodium — ACCEPT as the core location.
- **Core migration arm.** `GO:0001755` neural crest cell migration and `GO:2001045` negative
  regulation of integrin-mediated signaling pathway — ACCEPT.
- **Developmental outcomes, kept as non-core.** `GO:0001843` neural tube closure,
  `GO:0061386` closure of optic fissure, `GO:0048484` enteric nervous system development.
  These are the organism-level results of the two core arms, not steps PHACTR4 performs.
  The distinction against `GO:0001755`, which comes from the same experiment, is that Phactr4
  acts cell-autonomously *in the migrating ENCCs themselves* and localises to their
  protrusions, whereas the ganglionated gut is what follows.
- **`GO:0005737` cytoplasm — KEEP_AS_NON_CORE.** Under `projects/CYTOPLASM.md` a eukaryotic
  cytoplasm row is never ACCEPT and a propagated row is never MODIFY. It is not `TOO_GENERAL`
  either: the only specific location this review asserts is lamellipodium, and QuickGO's
  is_a/part_of ancestor list for `GO:0030027` is `GO:0120025`, `GO:0031252`, `GO:0042995`,
  `GO:0110165`, `GO:0005575` — cytoplasm is not among them, so nothing asserted here entails
  the row. Hence KEEP_AS_NON_CORE, with positive support from the rodent localisation data.
- **Two refinements (MODIFY).**
  - `GO:0043085` positive regulation of catalytic activity → `GO:0010922` positive regulation
    of phosphatase activity. A descendant (QuickGO ancestor list for `GO:0010922` includes
    `GO:0043085`), supported by this row's own evidence: the donor row is an IDA from
    PMID:17609112, where loss of Phactr4 leaves PP1 "abnormally phosphorylated, inactive".
    "Positive regulation of protein dephosphorylation" would have been the natural target and
    is **obsolete** (`GO:0035307`, checked in QuickGO), which is why the phosphatase-activity
    term is used instead.
  - `GO:0051726` regulation of cell cycle → `GO:0045786` negative regulation of cell cycle.
    A descendant, and the sign is exactly what this row's own evidence establishes (loss of
    function gives elevated proliferation and derepressed E2F targets, rescued by loss of
    *E2f1*).
- **One over-annotated term (MARK_AS_OVER_ANNOTATED).**
  - `GO:0007266` Rho protein signal transduction, on both its rows (Ensembl IEA and UniProt
    ISS). Phactr4 restrains integrin→RHO/ROCK signalling; it does not transduce it, so an
    earlier draft proposed the lateral correction to `GO:0035024` negative regulation of Rho
    protein signal transduction. That replacement is withdrawn:
    `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION.md` records the maintainer decision
    of 2026-12-03 to drop the generic Rho signal-transduction classes **and** their regulation
    terms, and `projects/SMALL_GTPASE_SIGNAL_TRANSDUCTION_OBSOLETION/target_terms.tsv` lists
    both `GO:0007266` and `GO:0035024`. The prescribed case applies instead: the source
    identifies the switch or its effector, the review preserves that relationship and its
    demonstrated outputs (`GO:2001045`, `GO:0030036`, `GO:0001755`, `GO:0030027`, all ACCEPT),
    and the family-level BP row adds no distinct process claim. The claim behind the row is not
    false; the term is the wrong grain for it. `propagation_review.root_cause:
    TERM_SCOPING_PROBLEM`, `failure_modes: [GRANULARITY_MISMATCH]`.
- **Two NEW rows**, both for terms absent from GOA under every evidence code:
  `GO:0019215` intermediate filament binding (ISS from mouse) and `GO:0008285` negative
  regulation of cell population proliferation (IMP, human HepG2).

## Candidates considered and rejected

- **`GO:0003785` actin monomer binding.** This is what the RPEL repeats actually do, and the
  evidence (competitive G-actin/PP1 binding, PMID:23203801) is good. It is nevertheless an
  is_a descendant of `GO:0003779` actin binding, which the gene already carries on three rows
  (QuickGO ancestors of `GO:0003785`: `GO:0005515`, `GO:0003779`, `GO:0008092`, `GO:0005488`,
  `GO:0003674`). CLAUDE.md forbids proposing a descendant of a term the gene already carries,
  so it is raised as a `suggested_questions` entry instead.
- **`GO:0071933` Arp2/3 complex binding.** The only evidence is a 2025 preprint
  (PMID:40462895), and within it the interaction rests on colocalisation, inhibitor-induced
  delocalisation and proximity ligation — "ezrin and Phactr4 were also found in close
  proximity to each other via proximity ligation assay" is the comparable wording for the
  other partner. No co-immunoprecipitation or pull-down is shown. Proximity is not binding;
  left as a question.
- **`GO:0005829` cytosol.** `projects/CYTOPLASM.md` does sanction adding a specific location
  beside a root cytoplasm row, but the two available statements ("punctiform clusters in the
  cytosol" of mouse NSCs; a PC12 co-IP "predominantly localized to the cytoplasm") are
  immunofluorescence wording rather than a fractionation, and they disagree about whether the
  signal is diffuse or punctate. Stayed at the root.
- **A PHACTR1-style nuclear role.** Mouse Phactr1 carries `GO:0005634` nucleus by IDA
  (PMID:22976292) and PHACTR4 is often discussed alongside the MRTF family, whose RPEL domains
  do control nuclear shuttling. PMID:23203801 settles it the other way for this paralogue:
  "the RPEL domain is dispensable for the subcellular localization of Phactr4". No nuclear
  term proposed.

## Open questions

1. **Activator or inhibitor?** UniProt's curated FUNCTION calls PHACTR4 "an activator of PP1",
   and GO carries `GO:0072542` protein phosphatase activator activity on both the mouse and
   the human entry. But PMID:24748504's abstract describes Phactr4 as a protein "that inhibits
   protein phosphatase 1", and rat Phactr3 carries `GO:0004864` protein phosphatase inhibitor
   activity by TAS (PMID:12925532 and PMID:15107502, assigned by RGD). The resolution is
   probably that PHACTR proteins are PP1 *targeting* subunits whose net effect on a given
   substrate can be activating or inhibiting, which is also how PMID:23203801 frames the
   actin-dependent switch — but it is not resolved by any experiment this review found, and
   GO has no "phosphatase targeting subunit" activity term that would avoid the choice.
2. **Has the human protein ever been assayed?** Everything mechanistic is mouse (PMID:17609112,
   PMID:22215812, PMID:40462895), rat (PMID:38838879, and the PC12 work in PMID:40967008) or
   of unstated species (PMID:23203801, PMID:23319639). The one human experiment is an
   overexpression in HepG2 (PMID:27608898). A single PP1-binding or cofilin-dephosphorylation
   assay on endogenous human PHACTR4 would convert thirteen ISS rows into direct evidence.
3. **Do the RPEL3 disease variants break anything measurable?** p.Arg622Pro and p.Leu623Pro
   sit inside RPEL 3 (621–646). Neither has been tested for G-actin binding, PP1 competition
   or cofilin phosphorylation.
4. **How many RPEL repeats does PHACTR4 have?** UniProt annotates three (63–88, 583–608,
   621–646), Pfam PF02755 and PROSITE PS51073 each match three times, and PMID:40012205 counts
   three. But PMID:22976292, writing about the family, states that "Each Phactr protein contains
   four G-actin binding RPEL motifs, including an N-terminal motif, abutting a basic element, and
   a C-terminal triple RPEL repeat" — one N-terminal plus three C-terminal, where Q8IZ21 shows
   one N-terminal plus two. The paper gives residue positions for Phactr1, not Phactr4, so this
   is not filed as a UniProt feature defect; it is noted because the RPEL3 disease variants are
   numbered against UniProt's count, and because a missing C-terminal motif would matter for the
   actin/PP1 competition.
5. **Isoforms.** The entry lists four. Isoform 2 (`VSP_025437`) replaces residues 1–5 and
   isoform 3 (`VSP_025436`) removes residues 1–16; neither touches RPEL 1 (63–88), RPEL 2
   (583–608) or RPEL 3 (621–646), so both retain the full RPEL complement. Only isoform 4
   (`VSP_039730` + `VSP_039731`, which removes 7–702) loses the RPEL repeats and the
   PP1-binding region altogether, and UniProt notes it "May be produced at very low levels due
   to a premature stop codon in the mRNA, leading to nonsense-mediated mRNA decay". No
   isoform-specific annotation is proposed.

## Curation gaps (not knowledge gaps)

- Mouse Phactr4 (Q501J7) has no `GO:0019215` row, and a descendant-inclusive QuickGO query
  returns nothing, although PMID:24748504 shows nestin/GFAP binding by immunoprecipitation in
  mouse NSCs. The human NEW row is therefore ISS from a donor that does not itself carry the
  term — the settled repo convention keeps ISS in that case, and the missing mouse annotation
  is recorded here as the gap it is.
- Likewise neither entry carries `GO:0008285`, despite the *humdy* proliferation phenotype.
- `cache/go/terms.csv` in this checkout is stale, so every obsoletion check above was made
  against QuickGO and the OLS MCP, not against the cache.

## Source defects filed

1. `WRONG_TERM` / `UNIPROT` / `UniProtKB:Q501J7` — the donor's `GO:0007266` IMP row from
   PMID:22215812 shows negative regulation of the pathway, not transduction of a Rho signal.
   Filed as a `CHECK` on whether the family-level BP row adds any process claim beyond the
   specific rows the same paper supports; no replacement term is named, because `GO:0035024`
   is on the drop list too. `PROBABLE` (abstract only).
2. `WRONG_TERM` / `ENSEMBL` — the projected human `GO:0007266` row carries the same fault and
   gets the same treatment, filed against Ensembl because only Ensembl can change the
   projection.
3. Three defects on the Affinage record: a catalytic-activity grounding the protein cannot
   support (`CONFIRMED`), a plasma-membrane localisation that no feature of the sequence and
   none of the record's own dated findings reaches (`SUSPECTED`, filed as a query — the
   leading-edge data support lamellipodium, which GOA already carries), and a malformed
   citation (`PMID:bio_10.1101_2025.01.15.633117`, a bioRxiv DOI dressed as a PMID).

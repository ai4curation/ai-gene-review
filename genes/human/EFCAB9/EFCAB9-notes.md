# EFCAB9 (A8MZ26) research notes

Human EFCAB9 (EF-hand calcium-binding domain-containing protein 9) is a 197-residue,
testis-enriched protein with three EF-hand motifs (UniProt DOMAIN 59-94, 100-135, 136-171)
and no transmembrane segment. It is the calmodulin-like cytosolic subunit of the sperm
CatSper calcium channel: with CATSPERZ (and, in the 2025 structure, ARMH2) it forms the
intracellular subcomplex sitting under the channel pore in the principal piece of the sperm
flagellum, and it couples intraflagellar pH and Ca2+ to channel gating.

**GOA for the human protein holds no positive experimental annotation.** All 28 rows are
IBA (5), IEA (9), ISS (9) or NAS (5). Every ISS and Ensembl-projection row traces to one
mouse ortholog, Efcab9 (UniProtKB:Q9DAM2); every IBA row names the same mouse gene
(MGI:MGI:1916556) as its seed; the five NAS rows are ComplexPortal complex-level
annotations from two papers. So the entire human annotation set rests on mouse work, chiefly
one paper (PMID:31056283).

## Upstream evidence actually behind the rows (QuickGO, mouse Q9DAM2, read 2026-12-19)

| term | mouse evidence | reference |
|------|----------------|-----------|
| GO:0005509 calcium ion binding | IDA | PMID:31056283 |
| GO:0061891 calcium ion sensor activity | IDA | PMID:31056283 |
| GO:0005737 cytoplasm | IDA (+ IEA SubCell) | PMID:31056283 |
| GO:0097228 sperm principal piece | IDA; IPI | PMID:31056283; PMID:34225353 |
| GO:0030317 flagellated sperm motility | IDA | PMID:31056283 |
| GO:0048240 sperm capacitation | IDA | PMID:31056283 |
| GO:0007283 spermatogenesis | IDA | PMID:31056283 |
| GO:0036128 CatSper complex | IDA; IPI | PMID:34225353; PMID:34919125 |

Note that the mouse process rows (spermatogenesis, motility, capacitation) are recorded as
IDA although the evidence in PMID:31056283 for those three is a CRISPR knockout phenotype,
which is IMP-shaped. That is a UniProt-wide convention question rather than a per-row slip
and is recorded in this review only as an observation on GO_REF:0000024, not as a formal
defect on a human row.

## Key papers

### The one primary study (mouse, with a single human experiment)
- **PMID:31056283** (Hwang et al. 2019, *Cell*, full text). Identified EFCAB9 by comparative
  proteomics of Catsper1-null vs WT mouse sperm. Core findings, all mouse unless stated:
  - Localisation, and the only human-protein experiment in the paper:
    [source: PMID:31056283 "EFCAB9 is localized to the principal piece of the WT mouse and human sperm tail (Figures 1E and 1F), as are other CatSper subunits, but is not detected in mouse sperm lacking the CatSper channel (Figure 1D)."] The antibody was raised against a mouse peptide
    chosen to recognise both species [source: PMID:31056283 "To produce EFCAB9 antibody recognizing both mouse and human EFCAB9, peptide corresponding to mouse EFCAB9 (137-154, KKQELRDLFHDFDITGDR) was synthesized"]. This is human IDA-grade support for `GO:0097228` and, by entailment, for the
    motile-cilium/flagellum rows.
  - Ca2+-dependent binding to CATSPERZ through the EF-hands, abolished by the D72N/E160Q
    charge-neutralising mutant: [source: PMID:31056283 "These results confirm that the EF-hands of EFCAB9 mediate Ca2+-sensitive interaction, and EFCAB9, in complex with CatSperζ, can function as a Ca2+ sensor for the CatSper channel."]
  - pH tuning of that interaction and of channel gating: [source: PMID:31056283 "These results provide evidence that EFCAB9-CatSperζ regulates pH-dependent CatSper activation."] and, from the
    electrophysiology, [source: PMID:31056283 "alkaline intracellular pH (pHi = 7.4) dramatically potentiated CatSper channel activation in WT sperm (12- to 20-fold) in a concentration-dependent manner but to a much lower degree in Efcab9 null sperm (~5-fold)"].
  - Knockout phenotype: subfertile males with **normal sperm production**:
    [source: PMID:31056283 "However, fertility was severely impaired in Efcab9 null males (Figures 2A, 2B, and S4A), despite normal sperm morphology and epididymal sperm count (Figures 2H and S4B)."] Flagellar waveform is abnormal [source: PMID:31056283 "Importantly, Efcab9 null spermatozoa displayed stiff flagella with a fixed curvature from the midpiece to the proximal region of the principal piece (Figures 2D and 2G; Video S1)."] and does not respond to capacitating
    conditions [source: PMID:31056283 "In contrast, the beat frequency of Efcab9 null sperm, which is faster than het spermatozoa, did not change by capacitation."] while the biochemical
    capacitation programme still runs, indeed overshoots [source: PMID:31056283 "Therefore, elevation of the capacitation-associated P-Tyr in Efcab9 null sperm (Figure S4C) indicates the CatSper-mediated Ca2+ current was aberrant, further supporting EFCAB9 regulation of CatSper."].
  - Complex stability: [source: PMID:31056283 "In Efcab9 null sperm, we found all CatSper TM subunits express at 20%-30% of their normal range (Figures 3A and 3B), identical to the CatSperz null phenotypes"].
  - Expression: testis-only [source: PMID:31056283 "We confirmed that Efcab9 is expressed only in the testis"], post-meiotic [source: PMID:31056283 "Efcab9 transcripts are detected after meiosis, similar to the CatSper genes encoding the pore-forming α-subunits and unlike the other auxiliary subunits"].
  - The protein is treated throughout as the cytosolic partner of the channel
    [source: PMID:31056283 "to examine the molecular interaction between cytosolic EFCAB9-CatSperζ and individual CatSper TM subunits"].
  - Species caveat the authors themselves raise: the EF-loop residues differ between species
    [source: PMID:31056283 "The same position in EF1 is glutamine in mouse EFCAB9, while lysine in human."] and [source: PMID:31056283 "These changes can contribute to different pH sensitivities between mouse and human CatSper."] So the *quantitative* pH set-point may not transfer even
    though the mechanism does.

### Structure and complex membership (mouse)
- **PMID:34225353** (Lin et al. 2021, *Nature*, abstract only in cache). Cryo-EM of the
  CatSpermasome **isolated from mouse sperm**; EFCAB9 is listed among the auxiliary subunits
  [source: PMID:34225353 "CatSper comprises the pore-forming proteins CATSPER1-4 and multiple auxiliary subunits, including CATSPERβ, γ, δ, ε, ζ, and EFCAB91,3-9."] The abstract states the
  complex's role as [source: PMID:34225353 "The cation channel of sperm (CatSper) is essential for sperm motility and fertility1,2."] - motility and fertility, **not** spermatogenesis. This is the
  paper behind four of the five human NAS rows.
- **PMID:41271765** (Zhao, Lin et al. 2025, *Nat Commun*, full text). Identifies ARMH2 and
  resolves the cytosolic ternary subcomplex [source: PMID:41271765 "We find that ARMH2 interacts with EFCAB9 and CATSPERζ to form an intracellular ternary subcomplex."]; the three subunits are
  mutually dependent in sperm [source: PMID:41271765 "These results suggest that the three components of the cytosolic ARMH2-EFCAB9-CATSPERζ subcomplex are interdependent, yet their assembly or stability is largely independent of other CatSper components."] Mouse sperm throughout; the
  word "human" appears only in background sentences, so nothing here is human evidence.
- **PMID:35715406** (Zhao et al. 2022, *Nat Commun*, full text). Cryo-ET of intact mouse and
  human sperm flagella. Places the EFCAB9-CATSPERZ density on the intracellular face of the
  channel [source: PMID:35715406 "The filled cyan arrowhead in (g) indicates the position of the EFCAB9-CATSPERζ subcomplex, which is missing in Efcab9−/− flagella (white arrowheads in l and q)."] and shows the higher-order role [source: PMID:35715406 "Taken all together, these results suggest that the absence of the EFCAB9-CATSPERζ complex from the intracellular side of the channel causes disruption of the higher-order arrangement of the CatSper channel complex and the linear alignment within the longitudinal nanodomains."] Human relevance is at the level of the channel
  array, not of EFCAB9 [source: PMID:35715406 "Cryo-tomograms of human sperm flagella revealed similar linear rows that are ~24 nm wide and consist of repeating units that are also arranged in a zigzag pattern (Fig. 2u-x), suggesting that assembly of the higher-order CatSper complex is conserved in mammalian sperm."]

### Conservation of the interaction, including human recombinant protein
- **PMID:33946695** (Hwang et al. 2021, *Cells*, full text). Opossum study. Reports that the
  interaction works across eutherian species with human protein included
  [source: PMID:33946695 "Mouse and human recombinant EFCAB9 and CatSperζ can interact with each other across species despite sequence variability of the eutherian CatSperζ orthologs (Figure 5B,C) [14,15]."] (stated with this paper's own figure call-out as well as citations to the earlier
  papers), and that opossum EFCAB9 complexes with eutherian CATSPERZ
  [source: PMID:33946695 "Opossum EFCAB9 was found in the same complex with human and mouse CatSperζ, indicating that opossum EFCAB9 can interact with eutherian CatSperζ."] via a CATSPERZ IQ-like
  motif. Useful for judging how safe the mouse-to-human transfer is: the binding module is
  conserved well beyond the mouse-human split.

### Downstream phenotype (mouse)
- **PMID:35438819** (Wiesehöfer et al. 2022, *FASEB J*, full text). Swim-path chirality
  [source: PMID:35438819 "Sperm from CatSper1 or EFCAB9 mutant mice - which lack the entire channel or the Ca2+ sensitivity, respectively - display no chiral memory."] Mouse only; a motility
  parameter, so it reinforces `GO:0030317` rather than adding a term.
- **PMID:34919125** (Yang et al. 2022, *Development*, abstract only). C2CD6/CATSPERT
  [source: PMID:34919125 "C2CD6 interacts with EFCAB9, a pH-dependent calcium sensor in the CatSper complex."] Partner statement; mouse.

### Human genetics and human functional data: none found
Europe PMC searches (`EFCAB9`, 87 hits; `EFCAB9 AND (infertility OR asthenozoospermia OR
variant)`, 63 hits; `EFCAB9 AND human sperm`, 67 hits; run 2026-12-19) return no paper
reporting an *EFCAB9* variant in infertile men, no human knockout/knockdown and no human
electrophysiology on this subunit. Human CatSper loss-of-function cases published so far are
in *CATSPER1*, *CATSPER2*, *CATSPERE* and *CATSPERB*. UniProt's `PE: 1` and the
`Proteomics identification` keyword mean peptides have been observed in human samples; that
supports existence, not function or location.

## Evidence for and against each claim

- **`GO:0005509` calcium ion binding / `GO:0061891` calcium ion sensor activity** - well
  supported. Three EF-hands on the human sequence (PROSITE PS50222, Pfam PF13499,
  InterPro IPR002048), a mouse IDA, and mutagenesis of the EF-loop acidic residues that
  abolishes the Ca2+-dependent interaction. Human protein itself never assayed. Accept both.
- **`GO:0036128` CatSper complex** - well supported for mouse by cryo-EM and by ComplexPortal
  CPX-9165; for human by one-to-one orthology plus the reported interaction of human
  recombinant EFCAB9 with human CATSPERZ. Accept.
- **`GO:0097228` sperm principal piece** - the only human-protein experimental claim available
  (Fig. 1F of PMID:31056283). Accept, and cite the human result on the existing rows rather
  than adding a duplicate NEW row (batch policy).
- **`GO:0031514` motile cilium** - true (the sperm flagellum is a motile cilium) but the gene
  carries `GO:0097228`, which is a `part_of`/`is_a` descendant of it (QuickGO ancestors of
  GO:0097228: GO:0097228 -> GO:0036126 -> GO:0005929/GO:0031514). TOO_GENERAL.
- **`GO:0030317` flagellated sperm motility** - core. The knockout's stiff, non-responsive
  flagella and loss of hyperactivation are the central phenotype. Rodent in vivo evidence only.
- **`GO:0048240` sperm capacitation** - true but secondary. EFCAB9 is needed for the
  capacitation-associated waveform change, yet the capacitation programme itself proceeds in
  null sperm (P-Tyr is in fact elevated), so the protein is not part of capacitation as such.
  Keep as non-core.
- **`GO:0007283` spermatogenesis** - the weakest of the propagated process claims. GO defines
  the term as development from male germ-line stem cells to spermatozoa, and Efcab9-null males
  make morphologically normal sperm in normal numbers. What is true is that the gene is
  expressed post-meiotically and that its absence leaves mature sperm with 20-30% of the normal
  CatSper subunit complement, i.e. an assembly contribution in spermatids. Kept as broad
  developmental context (non-core), consistent with how `genes/human/CATSPERT` treated the same
  term for a CatSper trafficking subunit. Not removed: the term is not false, and REMOVE is not
  the tool for a true-but-broad term.
- **`GO:0005737` cytoplasm** - true (no TM segment; the subcomplex sits on the intracellular
  face of the channel) but uninformative in a eukaryote. Under `projects/CYTOPLASM.md` it is not
  TOO_GENERAL here, because nothing asserted elsewhere in this review entails it: `GO:0097228`
  and `GO:0031514` are cilium/cell-projection terms and `GO:0036128` sits under plasma membrane,
  none of them under `GO:0005737`. Propagated rows are never MODIFY, so KEEP_AS_NON_CORE on all
  three, and cytoplasm is kept out of `core_functions.locations`.

## Term relationships checked by hand

`just validate --ontology-checks` (and `--terms`) cannot run here: both pull oaklib's GO sqlite
from `semanticsql.berkeleybop.io`, which is blocked, so the ancestor/descendant
action-consistency rules were checked by hand in QuickGO instead (read 2026-12-19):

- `GO:0097228` sperm principal piece is a descendant of `GO:0031514` motile cilium
  (GO:0097228 -> GO:0036126 -> GO:0005929/GO:0031514), which is what makes the motile-cilium row
  TOO_GENERAL.
- `GO:0048240` sperm capacitation is a descendant of `GO:0007283` spermatogenesis (via GO:0007286
  spermatid development), so keeping both as non-core is internally coherent. Spermatogenesis was
  nonetheless not marked TOO_GENERAL: the descendant asserted here is itself only context, and the
  2026-11-14 maintainer ruling reserves that action for terms imprecise on their own.
- `GO:0030317` flagellated sperm motility is **not** under spermatogenesis (its ancestors run
  through GO:0060294 cilium movement involved in cell motility), so accepting it while keeping
  spermatogenesis non-core is not a parent/child conflict.
- `GO:0005246` and `GO:0061891` are siblings under `GO:0098772`, neither an ancestor of the other.
- Nothing asserted in this review sits under `GO:0005737` cytoplasm: the principal piece and motile
  cilium are cilium/cell-projection terms and the CatSper complex sits under plasma membrane.

## The IBA rows and the thin PANTHER node

PTHR47065 (integrated as InterPro IPR042798) is a single-subfamily family; InterPro's metadata
records 408 member proteins over 1315 taxa, but the representative-entry file the seeding step
fetched lists exactly two proteins, human A8MZ26 and mouse Q9DAM2, both in PTHR47065:SF1
(`interpro/panther/PTHR47065/PTHR47065-entries.csv`). Consistent with that, all five IBA rows
name a single seed, the mouse gene MGI:MGI:1916556, and the human gene is **not** itself a seed,
because it has no experimental rows of its own.

Reading this the way `CLAUDE.md` prescribes: a short `WITH/FROM` donor list is not weak support,
and a node seeded by one well-characterised MOD gene can be entirely sound. What is actually
thin here is species coverage, not the node: the family's whole experimental base is one mouse
gene in one laboratory's study, so every IBA, ISS and IEA row on the human protein is a single
point of failure. It is nonetheless a safe transfer as these go - a single-copy, 1:1 orthologous
family with no paralogues to confuse, a conserved domain architecture, and an interaction module
shown to work across therian mammals (PMID:33946695). The three distinct PTN nodes on the rows
(PTN005331151 for cytoplasm and Ca2+ sensor activity, PTN000744067 for motility and principal
piece, PTN001495899 for capacitation) could not be inspected: `data.pantherdb.org` is blocked in
this environment, so `just phylo` cannot run and no `EFCAB9-phylo.yaml` exists. No IBA row is
overruled in this review, so no tree-evidence citation is required; the node placements are
simply not verified. Nothing in the biology argues against any of them.

## ComplexPortal NAS rows: a complex-level practice, not per-row judgements

Reference-level QuickGO views (read 2026-12-19) show both NAS references were applied across the
whole complex, not to EFCAB9 individually:

- `PMID:30239785` - 27 annotations, all `GO:0048240` NAS by ComplexPortal, 13 human and 14 mouse
  entries (CATSPER1-4, B, D, E, G, H, Q, Z, EFCAB9, Slco6c1 and the two complex objects).
- `PMID:34225353` - 125 annotations; the human share is 10 entries each for `GO:0007283`,
  `GO:0030317`, `GO:0097228` and `GO:0036128`, all NAS by ComplexPortal.

That matters for two citation problems:

1. `PMID:30239785` (Brown et al. 2018) is a human *CATSPERE* case report. Its cached full text
   contains neither the string "EFCAB9" nor "capacitat"; it reports a homozygous in-frame
   deletion, absent CatSper currents and failed IVF. It is a reasonable source for "the human
   CatSper complex is required for fertilising capacity" and a poor one for an EFCAB9
   capacitation annotation. Raised as a CHECK query against ComplexPortal, not as a per-row
   error, because the batch shape shows a deliberate convention.
2. `PMID:34225353` makes no statement about spermatogenesis - its claim is motility and
   fertility - yet it carries the human `GO:0007283` NAS rows. Same treatment: a CHECK query,
   confidence held down to SUSPECTED because only the abstract is cached.

A third, species point: the four `PMID:34225353` NAS rows put a structure determined on
**mouse** sperm onto the human entries. The human CatSpermasome has never been purified; the
human rows are therefore orthology inferences wearing a complex-curation code.

## Duplicate GOA row

`GO:0005737` `located_in` ISS `GO_REF:0000024` `UniProtKB:Q9DAM2` appears twice in
`EFCAB9-goa.tsv`, differing only in date (2025-10-27 and 2019-05-27). The stub collapsed the
pair to one row and this review keeps it collapsed. Filed as a DUPLICATE_ASSERTION at SUSPECTED
only: the mouse donor carries two cytoplasm rows of its own (an IDA from PMID:31056283 and a
SubCell-keyword IEA), so one ISS emitted per donor row is a plausible benign explanation rather
than a curator slip.

## The one NEW row, and why

`GO:0005246` calcium channel regulator activity ("Modulates the activity of a calcium channel",
checked live in QuickGO, not obsolete) is absent from EFCAB9 in every species, yet it is the
protein's defining output: the EF-hands bind Ca2+, the Ca2+-loaded protein grips CATSPERZ at the
cytoplasmic mouth of the pore, pH releases that grip, and the channel's pH-dependent potentiation
collapses from 12-20-fold to ~5-fold when the protein is gone. `GO:0061891` names the sensing
half and `GO:0005246` the regulatory half; they are siblings under `GO:0098772`, not
parent-and-child (QuickGO ancestors: GO:0061891 -> GO:0140784/GO:0140299 -> GO:0098772;
GO:0005246 -> GO:0016247 -> GO:0098772), so the pair is not redundant.

Comparator check, run by term id so a null result would be interpretable (QuickGO `goId=GO:0005246`,
`goUsage=descendants`, `taxonId=9606`, 182 hits): the term is carried by CALM1, CALM2 and CALM3 by
IDA, by CACNB4 by IDA, and by STIM1/STIM2, i.e. exactly the class of Ca2+ sensors and auxiliary
subunits that tune channels, and EFCAB9 is repeatedly described as the CaM-like sensor of CatSper.
No CatSper subunit carries it, so the convention within this complex is to annotate subunits with
process and complex terms only; the positive comparators are the calmodulins. The entity that
performs the step is EFCAB9 itself (it binds the ion, changes conformation and changes the
channel's open probability through its own contact with the complex), not another gene product.

The row is proposed as ISS from `UniProtKB:Q9DAM2`. Note explicitly: the mouse record does **not**
carry `GO:0005246`, so this is not the transfer of an existing row but a curator inference from the
ortholog's experimental data, which is what ISS means. There is no human experimental support.

A second candidate was considered and left out: protein-complex stabilisation (the 20-30% CatSper
subunit levels in null sperm, the interdependence of ARMH2-EFCAB9-CATSPERZ). It is real in mouse,
but a component whose absence destabilises its own complex is close to the "necessary, not
participating" line, and the complex row plus the core-function prose already carry it. Raised as a
question instead.

## Assessment of the Affinage record

`EFCAB9-deep-research-affinage.md` is accurate on the biology and its six dated findings map onto
papers that exist and say what it claims, with two qualifications recorded in the review:

- Its GO grounding is coarser than GOA's and partly unsupported. `GO:0140299` molecular sensor
  activity and `GO:0098772` molecular function regulator activity are ancestors of the terms GOA
  already carries, so importing them would lose information. `GO:0005829` cytosol is a sharper
  claim than any evidence supports: the protein is cytosolic in the sense of having no TM segment,
  but every localisation result places it on the intracellular face of the channel in the principal
  piece, not free in cytosol.
- `R-HSA-1474165 Reproduction` is named as a pathway; there is no `reactome/R-HSA-1474165.md` in the
  local cache and `reactome.org` is blocked here, so it could not be checked and nothing is quoted
  from it. No Reactome row appears in this gene's GOA.
- Its claim that EFCAB9 interacts with C2CD6 (PMID:34919125) is supported by that paper's abstract.
  Its claim that the 2025 cryo-EM work shows the ARMH2 ternary subcomplex is supported by
  PMID:41271765. Its 2021 opossum claim is supported by PMID:33946695.
- Nowhere does the record flag that essentially all of this is mouse, which is the single most
  important fact for a human review. Recorded in the reference review.

## Open questions

1. Is the human pH set-point the same? The authors themselves note an EF1 glutamine-to-lysine
   difference between mouse and human EFCAB9 and link it to the known difference in CatSper pH
   sensitivity between the species.
2. Are there *EFCAB9* loss-of-function variants in men with asthenozoospermia or unexplained
   infertility? None published; the gene is a plausible candidate given the mouse phenotype and
   its `Tdark` status in Pharos.
3. Does EFCAB9 stabilise the complex during spermiogenesis, or maintain it in mature sperm? This
   decides whether `GO:0007283` should be replaced by a specific complex-assembly term.
4. Does the human protein bind Ca2+ with the same stoichiometry and affinity? UniProt's Ca2+
   `BINDING` sites on A8MZ26 are `ECO:0000305` curator inferences, not measurements.

## Independent review fixes

Applied 2026-12-19 after an independent review of this batch.

### 1. GO:0005246 added as a second core function

The NEW row argues that GO:0005246 is "the point of the protein" and that GO:0061891 records only
the sensing half, yet `core_functions` held one entry whose `molecular_function` was GO:0061891
and GO:0005246 appeared nowhere in it. The independent reviewer offered either a second entry or
one sentence saying the regulator activity is deliberately not core. **Chose the second entry**,
because the review cannot call the activity the point of the protein in one place and leave it out
of the core synthesis in another; the existing entry's own description already states the gating
("gates the sperm CatSper channel", "the channel's Ca2+ sensitivity is itself set by pH") while
its `molecular_function` named only the sensor.

The new entry carries `molecular_function: GO:0005246`, the same `locations` (GO:0097228 sperm
principal piece) and `in_complex` (GO:0036128 CatSper complex) as the sensor entry, and the two
PMID:31056283 electrophysiology quotes already on the NEW row (the 12-20-fold versus ~5-fold
potentiation, and "These results provide evidence that EFCAB9-CatSperζ regulates pH-dependent
CatSper activation."). `directly_involved_in` was deliberately left off rather than repeating
GO:0030317 from the sensor entry: the process is served by the mechanism as a whole, which the
first entry already records. Both entries say the evidence is mouse-only.

Re-checked before writing it: GO:0005246 is live and defined "Modulates the activity of a calcium
channel" (QuickGO term service); GO:0005246 and GO:0061891 are neither ancestor nor descendant of
each other (ancestors with `relations=is_a,part_of`: GO:0005246 -> GO:0016247/GO:0099106/GO:0141108
-> GO:0098772; GO:0061891 -> GO:0140299/GO:0140784 -> GO:0098772).

### 2. Duplicate-row defect lowered to CHECK

The DUPLICATE_ASSERTION defect on the duplicated GO:0005737 ISS row carried
`requested_change: DELETE_ROW` while its own explanation hedged ("if they are indeed one
assertion") and its confidence was SUSPECTED. Changed to `requested_change: CHECK` and reworded
the explanation as a query: are these one assertion emitted twice, or two transfers by design? The
duplicate itself was re-verified in `EFCAB9-goa.tsv` — two rows, `located_in GO:0005737`, ISS,
GO_REF:0000024, donor UniProtKB:Q9DAM2, assigned by UniProt, dated 20251027 and 20190527,
identical in every other column. Confidence stays SUSPECTED.

### 3. ISS on the NEW row: checked and left

Per the batch-wide decision, an ISS row whose WITH/FROM donor does not itself carry the term keeps
its ISS code: ECO:0000250 is a curator's inference from a similar protein's experimental data,
whereas ECO:0000266 (ISO) is the code that requires the donor to carry the annotation. Checked and
left unchanged. The row's reason already states the limitation in as many words ("this is ISS and
the mouse record does not itself carry GO:0005246, so the row is a curator inference from the
ortholog's experimental data rather than the transfer of an existing annotation"), and
`propagation_review.source_entities` says the same.

Re-verified the premise: mouse Efcab9 (UniProtKB:Q9DAM2) has 23 GOA rows and **none** is
GO:0005246 (QuickGO, read 2026-12-19). Its molecular-function rows are GO:0005509 calcium ion
binding (IDA, PMID:31056283), GO:0005515 protein binding (IPI, PMID:31056283) and GO:0061891
calcium ion sensor activity (IDA from PMID:31056283, plus the GO_Central IBA).

**Curation gap (not a knowledge gap).** Mouse Efcab9 ought to carry GO:0005246 itself: the
electrophysiology behind the human ISS row is mouse electrophysiology on the mouse protein, so the
donor's record is missing an IDA that its own primary paper supports. Recorded here rather than in
`knowledge_gaps`, per CLAUDE.md — a curator could close it by annotating PMID:31056283 on
Q9DAM2; no new experiment is needed. Worth raising with UniProt or MGI separately from this
review; no source defect was filed, because a missing annotation on another species' record is not
a defect in a row under review here.

### Validation

`ai-gene-review validate --verbose` on the review file: valid, with the same single generic
reference-validation warning as before these fixes. `quote_check`: all quotes verified, none
unchecked. `backfill-record-sections` was not re-run: no UniProt quote was added (the new quotes
are PMID:31056283 literature quotes).

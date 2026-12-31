# GPR139 (Q6DWJ6) — curation notes

Human GPR139, "Probable G protein-coupled receptor 139" (aliases GPRg1, PGR3).
Class A (rhodopsin-like) GPCR, 353 aa, 7 TM helices (UniProt FT TRANSMEM
30..50, 66..86, 103..123, 149..169, 182..202, 229..249, 269..289),
PE 1 (evidence at protein level), PANTHER PTHR46272:SF3, InterPro IPR037486
(GPR139) and IPR052477 (Orphan_GPCR1).

## Provenance of this file

No provider deep-research file could be generated in this environment: the
`falcon` and `perplexity-lite` providers both exited with
`Provider 'X' not available. Available: openscientist, claude_code` (no API
credentials present). Per the project rule, this is recorded here rather than
written as a `-deep-research-*.md` file. The literature below was found by a
PubMed search (`GPR139[tiab]`, 73 records on 2026-12-18) and every claim is
traced to a cached publication in `publications/`.

## Summary of function

GPR139 is a brain-restricted, Gq/11-coupled neuromodulatory receptor. It is
**polymodal**: three chemically unrelated classes of endogenous agonist have
been reported, and the picture changed substantially between 2015 and 2026.

### Expression — brain and pituitary only

The cloning paper reports it is
[source: PMID:15845401 "expressed almost exclusively in the brain"], specifically
"abundantly expressed in the ventrolateral region of caudate putamen, the
habenular nucleus, the zona incerta, and the medial mammillary nucleus".
RNA-seq across human and rat tissues gave
[source: PMID:26349500 "its exclusive expression in the brain and pituitary gland"],
with protein "specific expression of the receptor in circumventricular regions
of the habenula and septum in mice". It is co-expressed with DRD2
[source: PMID:30971885 "in a majority of same cells within part of the dopaminergic mesolimbic pathways"] and is also present in hypothalamic POMC and AgRP neurons
[source: PMID:36347339 "expressed in the hypothalamus and particularly in proopiomelanocortin and agouti-related peptide neurons of the mediobasal hypothalamus"].

### Transduction — Gq/11 primary, broader coupling in vitro

The cloning paper showed Gq coupling directly: overexpression
[source: PMID:15845401 "activates serum response factor mediated transcription, which was completely inhibited by the Gq/11 selective inhibitor YM-254890, indicating the coupling of GPRg1 with Gq/11"]. The mouse receptor's signal was shown to be
[source: PMID:16378626 "mediated by phospholipase C"]. Systematic reconstitution found
[source: PMID:32576659 "GPR139 activates multiple heterotrimeric G proteins, including members of the Gq/11 and Gi/o families"], and in habenular neurons
[source: PMID:32576659 "GPR139 signaling via Gq/11 is necessary and sufficient for counteracting MOR-mediated inhibition of neuronal firing"]. Cryo-EM structures
were solved with both miniGs/q and Gi [source: PMID:34916631 "GPR139 activation triggers several G protein pathways of which Gq/11 is the primary"]. The most recent
systematic profiling reports
[source: PMID:42619573 "broad coupling to multiple G protein families, including Gi/o, Gq/11 and G12/13, but not detectably to Gs/olf in standard G protein coupling assays"] plus a hidden Gs-driven cAMP rise; these are heterologous-cell results
and the authors note "translation to physiological systems remains to be
established".

**Curation consequence:** Gq/11→PLC is the well-grounded pathway claim
(GO:0007200). The Gi/o, G12/13 and Gs observations are in vitro,
context-dependent, and not yet tied to a physiological readout, so no coupling
term beyond GO:0007200 is proposed.

### Ligands — three classes, and one retracted claim

**(1) Aromatic L-amino acids.** Pharmacophore-driven testing of all 20
proteinogenic amino acids found
[source: PMID:24826842 "L-tryptophan and l-phenylalanine were found to have EC50 values of 220 and 320 μM, respectively, making them the first putative endogenous agonists for GPR139"]. Independently, and decisively, chromatography of tissue
extracts showed
[source: PMID:26349500 "two peaks of GPR139 activity, which corresponded to the elution peaks of L-Trp and L-Phe"], with potencies
[source: PMID:26349500 "EC50 values in the 30- to 300-μM range, consistent with the physiologic concentrations of L-Trp and L-Phe in tissues"], and the radioligand
[source: PMID:26349500 "could be specifically displaced by L-Trp and L-Phe"].

**(2) Dynorphin peptides (2025).** A ~100-neuropeptide screen found
[source: PMID:40701991 "orphan receptor GPR139 binds to and is activated by a series of dynorphin peptides"]. The construct was human: the paper states the cDNA
"contained an N-terminal HA signal peptide (HASP), followed by an HA tag and
human GPR139 (NM_001002911.4)". Binding is direct — radioligand competition
showed [source: PMID:40701991 "all PDYN-derived peptides tested were able to compete with [3H]-JNJ-63533054 binding to the same extent"] — and functional:
[source: PMID:40701991 "dynorphin A peptides were the most efficacious, exhibiting ~70% efficacy relative to reference agonist JNJ-63533054 and had potency in the micromolar range"]. Importantly this extends to native tissue:
[source: PMID:40701991 "dynorphin release upon neuronal excitation is capable of activating GPR139 in endogenous circuits"]. The authors position it as
[source: PMID:40701991 "a non-canonical dynorphin receptor as an essential component of the opioid system"], noting [source: PMID:40701991 "Unlike other opioid receptors, GPR139 couples to Gq/11 and avoids β-arrestin"]. The same assays found only
[source: PMID:40701991 "modest binding of α-MSH and ACTH with no saturation to discern Ki values"].

**(3) Tryptamine (2026).** A trace amine derived from L-Trp:
[source: PMID:42321470 "released TrpA binds to G-protein-coupled receptor 139 (GPR139) and enhances neuronal excitability in the hypothalamic preoptic area to promote sleep"], and [source: PMID:42321470 "TrpA-GPR139 signaling was necessary for homeostatic sleep rebound"].

**The retracted claim — melanocortin peptides.** An earlier report that ACTH and
α/β-MSH activate GPR139 was tested directly and did not hold:
[source: PMID:29599718 "our findings do not support that GPR139 is activated by ACTH, α-MSH, and β-MSH at physiologically relevant concentration but we did unravel an in vitro interaction between GPR139 and the MCRs"]. In the GTPγS assay
[source: PMID:29599718 "α-MSH, α-MSH1-9/α-MSH1-10, and β-MSH had no effect on [35S]GTPγS incorporation in cell membranes expressing GPR139 up to 30 μM"].

**This matters for the GOA rows.** The InterPro2GO mapping
`IPR037486 → GO:0008188 neuropeptide receptor activity` and the mouse IDA for
the same term both predate the dynorphin work. The mouse IDA (PMID:16378626,
MGI) rests on a hedged, preliminary inference: the paper says only
[source: PMID:16378626 "Preliminary results suggest that the cognate ligand is present in brain extracts and is, most likely, a small peptide"] — and that brain-extract
activity was later shown to be L-Trp/L-Phe, not a peptide (PMID:26349500). So
the *original basis* for the neuropeptide-receptor annotation was wrong, yet the
*claim itself* is now true for an entirely different ligand (dynorphin,
PMID:40701991). The review therefore accepts GO:0008188 on the 2025 evidence and
says so explicitly, rather than removing it on the strength of the refuted
melanocortin story. Judging the claim, not the evidence code, flips the verdict
here.

### Physiology

- **Anti-opioid.** Forward genetics in *C. elegans* identified
  [source: PMID:31416932 "a conserved orphan receptor, GPR139, with anti-opioid activity"]; it [source: PMID:31416932 "is coexpressed with MOR in opioid-sensitive brain circuits, binds to MOR, and inhibits signaling to heterotrimeric guanine nucleotide-binding proteins (G proteins)"], and
  [source: PMID:31416932 "Deletion of GPR139 in mice enhanced opioid-induced inhibition of neuronal firing to modulate morphine-induced analgesia, reward, and withdrawal"].
- **Sleep.** A selective agonist [source: PMID:32531213 "dose-dependently reduced non-rapid eye movement (NREM) latency and increased NREM sleep duration without altering rapid eye movement (REM) sleep"]; KO mice
  [source: PMID:32531213 "spent less time in REM sleep compared to their wild type littermates during the dark phase"]. Independently reinforced by the
  tryptamine work (PMID:42321470).
- **Energy balance.** Hypothalamic knockdown produced
  [source: PMID:36347339 "an increase in body mass, a reduction in fasting blood glucose levels, and an increase in insulin levels"]; agonist dosing
  [source: PMID:43103604 "improved insulin sensitivity without significant changes in cumulative food intake or body composition"].
- **Drug target.** TAK-041 is in clinical development for negative symptoms of
  schizophrenia and for anhedonia in MDD (PMID:34260228 for the discovery).

These are downstream, systems-level phenotypes of a neuromodulatory receptor
acting in several circuits. Per the "do not add what curators deliberately
declined to add" rule, none is proposed as a `NEW` BP term: the gene product's
own step is receptor activation, and sleep/feeding/opioid-response outcomes are
circuit-level consequences several steps removed.

## Annotation decisions

| Term | Evidence | Action | Why |
|---|---|---|---|
| GO:0004930 GPCR activity | IEA | ACCEPT | Core. Direct: Gq coupling (PMID:15845401), structures (PMID:34916631). Kept at this depth — the row's own evidence is a generic InterPro signature, and the amino-acid-sensing comparator GPRC6A also stops here. |
| GO:0005886 plasma membrane | IEA | ACCEPT | Core location; UniProt "Cell membrane; Multi-pass membrane protein"; membrane radioligand binding (PMID:26349500). |
| GO:0007186 GPCR signaling pathway (IDA) | IDA | ACCEPT | The row the cloning paper supports. |
| GO:0007186 GPCR signaling pathway (IEA) | IEA | ACCEPT | Same claim, same action (consistency rule). |
| GO:0007200 PLC-activating GPCR signaling | IBA | ACCEPT | Core. Gq/11→PLC→Ca2+ shown repeatedly. |
| GO:0007218 neuropeptide signaling pathway | IEA | ACCEPT | True via dynorphin (PMID:40701991), including endogenous circuits. |
| GO:0008188 neuropeptide receptor activity | IEA | ACCEPT | See above — claim true on new evidence though original basis was refuted. |
| GO:0016020 membrane | IEA | TOO_GENERAL | "Which membrane?"; plasma membrane asserted and accepted. |
| GO:0042802 identical protein binding | IEA | KEEP_AS_NON_CORE | Homodimerisation, transferred from a hedged mouse observation ("Dimer formation may be necessary for proper function"); real but peripheral. |
| GO:0004985 G protein-coupled opioid receptor activity | NEW (IDA) | NEW | Proposed. See below. |

### On proposing GO:0004985

The comparator check (CLAUDE.md) was run and **returns positives**, so the
negative-result trap does not apply: querying GO:0004985 by term id over human
and mouse returns MRGPRX2 by IDA alongside the canonical opioid receptors.
MRGPRX2 is the relevant precedent — a non-canonical, Gq-coupled receptor for
opioid peptides that carries the term by direct assay. GPR139's case is the same
shape and rests on direct binding plus activation of the *human* receptor
(PMID:40701991).

Checks applied:
- *Which entity performs the step?* GPR139 itself; it is the receptor.
- *Term parents?* GO:0004985 sits under GO:0004930, not under GO:0008188, so it
  is a sibling claim (ligand class) rather than a redundant descendant of a term
  already asserted.
- *Caveats, stated in the row's `reason`:* micromolar potency, ~70% efficacy
  relative to the synthetic reference agonist, and a single group's 2025 report.

## Open questions

- Which of the three agonist classes dominates in vivo, and in which circuit?
  L-Trp/L-Phe are tonic and near-saturating at physiological concentrations,
  whereas dynorphin and tryptamine are released on demand — these imply very
  different modes of signalling for one receptor.
- Does GO want a non-canonical opioid receptor annotated with GO:0004985, given
  the MRGPRX2 precedent, or a new term distinguishing excitatory Gq-coupled
  opioid-peptide receptors from the canonical inhibitory four?
- There is no GO term for a receptor for free aromatic L-amino acids; GPRC6A has
  the same gap. Worth raising as an ontology request rather than forcing an
  ill-fitting term.
- The anti-opioid activity (PMID:31416932) is attributed partly to a direct
  GPR139–MOR interaction. That is a protein-binding claim that would need
  the partner named; it is not currently in GOA for the human gene.

## Review response (2026-12-18, after automated PR review)

The automated reviewer on the PR raised two items; both checked out against the
schema and the cached sources, and both are fixed.

**1. The out-of-date UniProt text is a source defect, and my stated reason for
not filing one was simply wrong about the schema.** I had written that it was
raised in `suggested_questions` "since defects here attach to annotation rows".
`ReferenceReview` does carry a `source_defects` slot, and its `slot_usage` names
this exact case — "a UniProt FUNCTION or other comment cited as the
`-uniprot.txt` file" — as does `docs/source_defects.md` under "Cited source
text". The practical consequence was real, not cosmetic: a correction sitting
only in `suggested_questions` never reaches `just export-source-defects`, so it
would never have been reported to UniProt. Two `OUTDATED_STATEMENT` defects are
now filed on the UniProt file reference:

| slot | asserted_value | why superseded |
|---|---|---|
| `CC:FUNCTION` | "Orphan receptor. Seems to act through a G(q/11)-mediated pathway." | Two agonist classes established on the human receptor (PMID:26349500, PMID:40701991); the G(q/11) clause itself is sound and should stay |
| `DE:RecName` | "Probable G protein-coupled receptor 139" | Cryo-EM structures with heterotrimeric G protein bound (PMID:34916631) |

Both use `requested_change: CHECK`, which is what the schema prescribes for this
defect type, leaving UniProt to choose the replacement wording. Verified after
filing: both now appear in `reports/source-defects/UNIPROT.md`.

**2. The description overstated the tryptamine evidence, against this file's own
`reference_review`.** The top-level `description` said all three agonist classes
were "established by direct assay on the human receptor". For L-Trp/L-Phe and
dynorphin that is checkable and true. For tryptamine it is not: PMID:42321470 is
marked `correctness: UNVERIFIED` here precisely because only the abstract is
cached, and that abstract is about "nocturnal mice and diurnal pigs" with no
human-receptor assay described. Re-read it to confirm rather than taking the
review comment's word for it — the comment was right.

Narrowed to the two classes the claim holds for, with tryptamine stated at the
strength the abstract supports - reported in mammalian brain, in mice and pigs,
with no receptor species named. Same correction applied in three other places where the
file asserted the stronger claim: `core_functions[0].description` (which also
had no tryptamine quote in its `supported_by` at all — clause dropped rather
than propped up with an abstract that names no receptor species), the
`GO:0004930` `reason`, and a
`suggested_questions` entry now reading "three reported classes".

The general lesson for my own drafting: the `description` is the one field read
without the rest of the file, so it must not assert a standard of evidence that
the file's own `reference_review` declines to vouch for. Worth checking that
specific direction of inconsistency before opening a PR.

Items 3-7 of the review were suggestions, not change requests. Item 3, the
`full_text_request` on the PMID:16378626 dimerisation hedge, landed in
22c4595961 before the PR merged. Item 7, the IPR052477 description, is recorded
in this follow-up as two `WRONG_STATEMENT` defects against InterPro (below).
Items 4, 5 and 6 are still open: 4 (a cross-reference from an opioid module) and
6 belong to slices this PR does not own, and 5 (a `WRONG_QUALIFIER` claim
against MGI on the 2005 IDA) is declined for now because the full text is
unread, which is exactly the depth the wrong-gene ruling asks for.

## Follow-up (2026-12-19)

### InterPro IPR052477: the family description is machine-generated and wrong

Item 7 of the review. GPR139's InterPro family entry is IPR052477 "Orphan
G-protein coupled receptor 1", which integrates PANTHER PTHR46272. Fetched from
the InterPro entry API on 2026-12-19 and cached verbatim as
`GPR139-InterPro-IPR052477.md`, because the API text is the thing being faulted
and a defect whose `asserted_value` cannot be checked against a source is not
worth filing.

The entry reports `is_llm: true`, `is_reviewed_llm: false`,
`is_updated_llm: false`, and its single description block carries
`llm: true, checked: false`. So this is a generated description that no curator
has signed off. Its first sentence says the members are "classified as orphan
receptors, which means their endogenous ligands have not been identified". For
this family that is false, and falsified by the same evidence that drives this
whole review: L-Trp and L-Phe activate GPR139 at physiological concentrations
(PMID:26349500), prodynorphin peptides compete at the orthosteric site of the
human receptor (PMID:40701991), and there are cryo-EM structures of the
agonist-bound receptor (PMID:34916631).

Filed as two entries under
`references[].reference_review.source_defects`, which is the right home for a
defect in a *cited source's own text* (`docs/source_defects.md`, "Cited source
text") and is the slot `export_source_defects.py` actually traverses:

| slot | asserted value | why it is wrong |
|---|---|---|
| `description` | "classified as orphan receptors, which means their endogenous ligands have not been identified" | three agonist classes reported; two verified here on the human receptor |
| `entry name` | "Orphan G-protein coupled receptor 1" | both Swiss-Prot gene products in the family (GPR139, GPR142) have reported endogenous agonists |

Both are `WRONG_STATEMENT` / `resource: INTERPRO` / `requested_change: CHECK`.
CHECK rather than a proposed replacement sentence because the G(q/11) clause of
the description is sound and should survive, and because renaming a family is
InterPro's call, not ours. Recorded as two entries rather than one because they
are different fields of the record.

Note on scope: the `is_llm` flags say this may be one of a cohort rather than a
one-off, so a sweep of LLM-generated InterPro descriptions over families whose
members we have reviewed would be a reasonable separate project. Not attempted
here.

### The chondrichthyan question: what PTHR46272 does and does not show

This review started from a Claude Conjectures page
(`https://conjectures.claude.com/genome-gazing/22`) proposing that "most
olfactory receptors in sharks may belong to a largely overlooked GPR139-like
family". That is a claim about sharks, not about human GPR139, so none of it
entered the review file. It is recorded here because the family-level question
is a fair one, and because what this repository can and cannot say about it
divides sharply - which is the distinction `projects/CLAUDE_CONJECTURES.md` was
written to keep straight.

Nothing in this repository bore on it when this section was written; the
OpenScientist report added later in the same PR does, and is summarised at the
end of this section. `PTHR46272-entries.csv` holds five rows,
all Swiss-Prot, all mammalian (human/mouse/rat GPR139 in SF3, human/mouse GPR142
in SF1). Re-derived on 2026-12-19 from the InterPro API, taxon 7777
(Chondrichthyes):

`protein/uniprot/entry/panther/PTHR46272/taxonomy/uniprot/7777/`

- **69 proteins**, all of them from UniProtKB/TrEMBL (`source_database:
  unreviewed`) — i.e. automatic gene models, none curated.
- Three proteomes only: *Callorhinchus milii* (ghost shark) 48,
  *Scyliorhinus torazame* (cloudy catshark) 11, *Chiloscyllium punctatum*
  (brownbanded bambooshark) 10.
- Subfamilies: SF6 58, SF5 4, SF1 3 (GPR142 orthologs), SF3 2 (GPR139
  orthologs), SF4 2. The expansion is almost entirely SF6, and almost entirely
  *C. milii* (45 of its 48). **The SF6 entries are not GPR139-related**, which is
  the correction the report at the end of this section makes; an earlier draft of
  this line called them that on the strength of the family label alone.

**"Largely overlooked" is well supported.** *(Partly superseded - the
repertoire number below is corrected at the end of this section; the uncurated
half stands.)* Sixty-nine members, zero curated
entries, zero literature cross-references on the InterPro entry, and a family
description that a language model wrote and nobody checked. That is the state of
a family nobody has looked at.

**"Most olfactory receptors" is not adjudicated here, and an earlier draft of
this section got that wrong.** For the record, because the mistake is
instructive. I first counted the other chemosensory families in the same three
proteomes and read the result as a refutation:

| family | InterPro/PANTHER | proteins in the 3 UniProt chondrichthyan proteomes |
|---|---|---|
| V2R / OlfC (family 3 GPCR) | IPR004073 | 103 |
| PTHR46272 members (see correction below) | PTHR46272 | 69 |
| canonical olfactory receptor | IPR000725 | 4 |
| V1R | IPR004072 | 3 |

The numbers are right; the inference from them was not. These are counts of what
UniProt has **catalogued**, and the conjecture's claim is about what the genomes
**contain** - which it establishes by annotation-independent HMM search of
assemblies, not from any database. Its figures are 1,270 intact GPR139-like
genes per haploid genome in the zebra shark, about 5,200 in the Niger stingray,
about 300 in the elephant shark, and 368-7,781 uninterrupted main-exon copies in
35 of 36 species against at most about 138 classical olfactory receptor genes in
any of them. And it states the cataloguing gap directly: in RefSeq these entries
"amounted to only 8-43% of the intact genes in six species (60% in a seventh
species). Most of the family is therefore missing from the catalogs."

So a thin UniProt count is what the conjecture **predicts**, not what it has to
survive. Comparing 69 against 103 compares the coverage of two families that are
catalogued to very different depths; it is not a comparison of repertoire sizes,
and treating it as one was a category error. Nothing available here tests the
organismal claim: that needs assembly search, nose RNA-seq and deorphanisation,
none of which this repository does.

The one thing worth keeping from that detour is the query check. The canonical OR
count of 4 is a real count and not a broken query - the same shape returns 604
for human and 164 for zebrafish, which is the positive control CLAUDE.md asks for
before trusting a conspicuously clean negative. I did get a genuine false zero
earlier in the session from a PANTHER-path URL that failed at the HTTP layer and
parsed as empty; an `ERR` is not a zero, and it only surfaced because the
subfamily totals stopped summing to 69.

**On the functional premise, this repository was silent rather than negative
when this section was written, and is no longer silent.** See the correction at
the end of the section.
None of the 69 carries an olfactory annotation of any kind - 67 are named
"G-protein coupled receptors family 1 profile domain-containing protein" and the
remaining 2 "Uncharacterized protein", with no name in the set containing
"olfactory" or "odorant" - and the one member whose expression this review did
establish, human GPR139, is a brain and pituitary receptor (see "Expression"
above). But absence of annotation in a family nobody has curated is not evidence
against function, which is the same trap in a different costume. The conjecture
offers real evidence on this point that is simply out of this repository's
reach: nose transcript share of 92-98% across eight samples from four species
with a blind test at about 97% in the Greenland shark, 16-23x enrichment over
brain tissue from the same animals, and co-variation with the olfactory-neuron
marker TRPC2 within a pre-specified window. It also states its own limitations,
including that counting two nose-enriched MS4A-like genes as receptors drops the
share below half in three of six species, and that supporting cells rather than
neurons could be the source.

Two points of contact worth noting. The mechanistic prior that makes the
conjecture plausible - fish olfaction is heavily amino-acid driven and this
family senses free aromatic amino acids - is a prior, not evidence, but it is the
same ligand chemistry this review spent its time on. And GPRC6A, which the
conjecture includes in one of its sensitivity analyses because its fish relatives
are olfactory receptors, is the comparator this review used to justify leaving
`GO:0004930` unrefined.

Caveats that matter for anyone picking this up. The three proteomes are a thin
and skewed sample: *C. milii* is a chimaera (Holocephali) rather than a true
shark (Elasmobranchii) and contributes 48 of the 69, so this set says little
about sharks specifically. That is a limitation of the sample, not of the
conjecture, which addresses sharks, rays and chimaeras together and reports the
elephant shark as the *smallest* repertoire of the three it counted. Note also
that signature-match counts over draft proteomes are not gene counts in either
direction: fragments, allelic variants and mispredictions inflate them, while
uncatalogued genes are missing from them entirely.

The useful contribution from here is narrower than a verdict and more specific
than agreement. The conjecture says the family is missing from the catalogs; this
review can add that where it *is* catalogued, it is catalogued wrongly - InterPro
names the family "Orphan G-protein coupled receptor 1" and its generated
description asserts that the members' endogenous ligands are unidentified, when
two agonist classes are established on the human member. A deorphanisation screen
of one or two SF6 members against the amino-acid panel from PMID:26349500 would
be the natural bridge between the two halves, and is the one experiment this
review would actually ask for.

#### Correction from the OpenScientist pocket-conservation report (2026-12-24)

An OpenScientist run on the hypothesis that the GPR139 orthosteric pocket is
conserved in the chondrichthyan members of PTHR46272 returned **partially
supported**, and it corrects this section in two places rather than only
extending it. Report at
`file:human/GPR139/GPR139-hypotheses/chondrichthyan-pthr46272-pocket-conservation/openscientist.md`;
it is a machine analysis, and only the parts named here were checked against
primary records.

**The pocket is conserved, in genuine orthologs.** Across 31 GPR139 proteins
from 25 cartilaginous fish species covering all three lineages, 14 of 17
structure-defined pocket positions are invariant with human GPR139 and R6.51 is
present in 31 of 31; the pocket is more conserved than the protein carrying it
(90.7% against 82.3% full length, paired Wilcoxon p = 1.8e-06). The 17 positions
were fixed from the 7VUH cryo-EM structure before any comparison, so the test is
not circular.

**But most of the 69 are not GPR139-like, and this section said they were.** The
69 split by PANTHER subfamily into SF3 (GPR139 orthologs) 2, SF1 (GPR142
orthologs) 3, SF4 2, SF5 4 and SF6 58.

Be careful which group each statistic covers, because **the report is internally
inconsistent here and an earlier draft of this paragraph inherited the error**.
The figures of 16.1% mean pocket identity and R6.51 in 3.9% are computed in the
report's table over **SF4 + SF5 + SF6 together, 64 entries, of which 51 passed
its coverage filter** (`openscientist.md:488`). The report's prose nevertheless
calls that group "the 58 SF4/5/6 entries" (`:461`, `:508`, `:510`), which is the
SF6 count alone; 58 is not the size of the group the statistics describe.

So the set this leaves is smaller than "69 minus 58". Subtracting only SF6 counts
SF4 and SF5 as GPR139-like, which is the opposite of how the report groups them.
On its own grouping the GPR139/GPR142 family in these three proteomes is **5
entries** - 2 GPR139 orthologs (SF3) and 3 GPR142 orthologs (SF1) - rising to 11
only if SF4 and SF5 are left open rather than counted with the refuted set. The
report itself says the three proteomes "contain only one full-length GPR139
ortholog", so the confident count is lower still. The operative number for the
"largely overlooked" argument above is therefore 5, or 2 for GPR139 proper, not
69 and not 11. That argument needs re-making on whichever of those is meant, or
dropping; it is not re-made here.

**The functional premise now has a datum, pointing the other way.** Five long SF6
representatives searched against 773 human reviewed class A GPCRs returned
olfactory receptors, MRGPRE, taste 2 receptors and MC2R as their best hits, with
GPR139 ranking 50th to 206th. So the shark sequences PANTHER files under the
GPR139-like family are OR-like rather than GPR139-like. This does not touch the
conjecture's own transcript evidence, which stands on its own; what it removes is
the inference that PTHR46272 membership makes a shark sequence GPR139-like. If
the conjecture's family assignment rests on that membership, the overlap it
reports may be an artifact of automatic assignment on unreviewed TrEMBL
predictions rather than a finding.

**R6x51 is a family signature, not a GPR139 marker.** Arginine at 6x51 occurs in
3 of 288 human class A receptors: GPR139, GPR142 and NPY6R. Human NPY6R is an
expressed pseudogene whose product is truncated before TM7 (UniProtKB Q99463,
`CAUTION`, citing PMID:8910290, PMID:8910373, PMID:9013614 - checked directly,
not taken from the report), so among functional human receptors the residue is
restricted to the GPR139/GPR142 pair, but it does not discriminate between them.
The review file previously asserted bare exclusivity in three places; that is
corrected.

**Not recorded as a source defect.** The membership finding is a genuine
candidate PANTHER over-inclusion, and the commit that added the report described
it as extending the `IPR052477` defect. It is deliberately not entered as a third
`source_defects` item: the alignment and UniRef work behind it was not reproduced
here, the entries concerned are chondrichthyan rather than human GPR139, and
CLAUDE.md asks that a correction request to a resource carry confidence matching
what was actually verified. It belongs in the register entry or a PANTHER report,
as a `CHECK`-level query naming the report as its basis.

### OpenScientist check of the GO:0004985 proposal (2026-12-20)

The proposed opioid-receptor annotation was put to OpenScientist as a
function-assignment hypothesis, blind to this file and to the review's own
reasoning. Report:
`genes/human/GPR139/GPR139-hypotheses/function-hypothesis-go-0004985/openscientist.md`.
It was queued for about nine hours before the provider dispatched it, which is
why it lands after the review rather than before.

**Verdict: partially supported — the claim holds, the term was one level too
broad.** The run agreed that PMID:40701991 establishes the activity (binding
plus ligand-dependent Gq/11 activation plus knockout validation, so IDA is the
right code) and that `GO:0004985` is not disqualified by family or coupling,
since the term is defined by ligand class and GO already applies it outside the
OPR family. What it caught is that the term asserts responsiveness to opioids
generally, while [source: file:human/GPR139/GPR139-hypotheses/function-hypothesis-go-0004985/openscientist.md "Every demonstrated GPR139 ligand is prodynorphin-derived."] — Leu-enkephalin
did not compete, and beta-endorphin, morphine and nociceptin were never tested.

The row therefore now proposes `GO:0038048` dynorphin receptor activity, a
direct `is_a` child that matches the measured ligand set and still carries the
opioid-receptor assertion through the ontology. Both terms were confirmed
current and the ancestry confirmed against QuickGO on 2026-12-20, rather than
taken from the report.

What the term change does **not** rest on: the report's two structural analyses,
which were not reproduced here. They transfer a canonical dynorphin pose from
the KOR complex onto both solved GPR139 structures and report 66.7% and 73.9%
heavy-atom clash against 2.9-29.0% in four opioid peptide receptors, and find
zero acidic residues in the GPR139 orthosteric shell where all six comparators
carry the position 3.32 carboxylate that anchors the opioid message residue.
If they hold they are a good argument that
[source: file:human/GPR139/GPR139-hypotheses/function-hypothesis-go-0004985/openscientist.md "GPR139 therefore cannot recognise dynorphin the way OPRM1, OPRD1, OPRK1 and OPRL1 do."], and so against propagating this annotation by ISS or IBA in either
direction. That is recorded in the row's reason as an argument, not asserted as
a finding.

Caveats the run raised that were already on the record: one group, one 2025
paper; a 100-1000 fold gap between Ki (12-85 nM) and functional potency, with
the transducer assays at 40 uM and the calcium puff at 160 uM, leaving the
500 nM slice-firing experiment as the only one near a plausible concentration;
and `[3H]-JNJ-63533054` binding "not completely abolished" in Gpr139 knockout
membranes. It also noted that L-Trp and L-Phe were never tested head to head
against dynorphin, which is the open question this review already asks.

The run did not change the core function, which stays at `GO:0004930`: the
dynorphin activity is not claimed as core, pending replication.

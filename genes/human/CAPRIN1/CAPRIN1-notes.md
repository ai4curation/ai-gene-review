# CAPRIN1 (Caprin-1, Q14444) — curation notes

Reviewed for the [Stress Granule Assembly Project](../../../projects/STRESS_GRANULES.md)
(issue 3953). CAPRIN1 is one of the nine candidate genes in that project's table that had
no local gene folder.

## Provider deep research

No `-deep-research-<provider>.md` file could be generated for this gene in the run that
created this folder: `just deep-research-perplexity human CAPRIN1` failed with
`Provider 'perplexity' not available. Available: claude_code`, and the `claude_code`
provider needs `agentapi`, which is not on PATH in this environment. Per the repository
rule that self-written content must never be named `-deep-research-<provider>.md`, the
literature synthesis below lives in this notes file instead. Everything here is taken
from the cached publications under `publications/` and from the curated UniProt record
`CAPRIN1-uniprot.txt`.

## What the protein is

Caprin-1 is a 709-residue, ubiquitously expressed cytoplasmic phosphoprotein with an
N-terminal coiled-coil/dimerisation region (UniProt `COILED 60..94`, `COILED 125..153`)
and a long C-terminal intrinsically disordered region (`REGION 524..709 /note="Disordered"`,
evidence `ECO:0000269|PubMed:31439799`) that carries the RGG motifs used for RNA binding.
A discrete G3BP1-binding region is annotated at residues 360-381
(`ECO:0000269|PubMed:17210633, ECO:0000269|PubMed:36279435`).

The old names in the record — "GPI-anchored protein p137", "membrane component chromosome
11 surface marker 1" — are historical and wrong. UniProt carries an explicit caution:
[source: file:human/CAPRIN1/CAPRIN1-uniprot.txt "Was originally thought to be a GPI-anchored membrane protein."] (CC CAUTION). There is no transmembrane segment, signal peptide or lipid-anchor feature in
the record. This matters for the review, because GOA still carries a `GO:0016020 membrane`
row from an NK-cell membrane-fraction proteomics screen (PMID:19946888).

Paralog: CAPRIN2/RNG140 (Q6IMN6). Rodent orthologs are called RNG105 (Caprin1); the
paralog RNG140 is Caprin2.

## Core molecular activities

**Selective mRNA binding through C-terminal RGG motifs.**
[source: PMID:17210633 "The carboxy-terminal region of Caprin-1 selectively bound mRNA for c-Myc or cyclin D2, this binding being diminished by mutation of the three RGG motifs and abolished by deletion of the RGG-rich region."] The curated UniProt FUNCTION adds the
neuronal targets: "In neuronal cells, directly binds to several mRNAs associated with RNA
granules, including BDNF, CAMK2A, CREB1, MAP2, NTRK2 mRNAs, as well as to GRIN1 and KPNB1
mRNAs, but not to rRNAs (PubMed:17210633)." The two human mRNA-interactome-capture screens
that annotate CAPRIN1 (PMID:22658674, PMID:22681889) are oligo(dT)-based poly(A)+ captures,
so their own evidence is mRNA-specific rather than generic RNA binding.

**Condensate scaffolding by the C-terminal IDR.**
[source: PMID:34074792 "Using the C-terminal IDR (607 to 709) of CAPRIN1, an RNA-binding protein found in stress granules, P bodies, and messenger RNA transport granules, we have developed and applied a variety of NMR methods for studies of condensed IDR states to provide insights into interactions driving and modulating phase separation."] UniProt's DOMAIN block states
it directly: [source: file:human/CAPRIN1/CAPRIN1-uniprot.txt "The C-terminal disordered region undergoes liquid-liquid phase separation (LLPS) for the formation of a membraneless compartment that concentrates mRNAs with associated regulatory factors"] (CC DOMAIN).

**ATP as a modulator of that condensation, not a catalytic cofactor.**
[source: PMID:36040869 "Upon phase separation, CAPRIN1 molecules in the condensed phase are neutral (ϕENS [Formula: see text] 0 mV), with ∼five molecules of ATP associated with each CAPRIN1 chain."] and [source: PMID:34074792 "We identify ATP interactions with CAPRIN1 that can enhance or reduce phase separation."] CAPRIN1 has no Walker motif or nucleotide-binding fold; the ATP
association is a direct but low-specificity electrostatic/hydrotropic interaction that tunes
LLPS. Real binding, peripheral function — reviewed as `KEEP_AS_NON_CORE`.

**Phospho-dependent co-condensation with FMRP, and recruitment of the CCR4-NOT deadenylase.**
[source: PMID:31439799 "We found that different FMRP serine/threonine and CAPRIN1 tyrosine phosphorylation patterns control phase separation propensity with RNA, including subcompartmentalization, and tune deadenylation and translation rates in vitro."] UniProt
records the tyrosine kinase and the recruited enzyme: nine `MOD_RES ... Phosphotyrosine; by
EPHA4` sites (625, 636, 639, 651, 662, 665, 670) with evidence `ECO:0000269|PubMed:31439799`,
and [source: file:human/CAPRIN1/CAPRIN1-uniprot.txt "In these cytoplasmic ribonucleoprotein granules, CAPRIN1 mediates recruitment of CNOT7 deadenylase, leading to mRNA deadenylation and degradation"] (CC FUNCTION).
This is modelled as a production GO-CAM, `gomodel:63894f2500001378` ("FMR1 and CAPRIN1
undergo liquid-liquid phase separation following phosphorylation, leading to formation of
non-membrane-bounded organelle that prevent mRNA translation"), whose CAPRIN1 nodes are
`GO:0003729`, `GO:0140693` and `GO:0035591`.

## Role in stress granules

CAPRIN1 is one of the two mutually exclusive partners of the G3BP1 NTF2-like domain, and the
one that pushes the switch towards assembly.

- [source: PMID:17210633 "Caprin-1 exhibits a highly conserved motif, F(M/I/L)Q(D/E)Sx(I/L)D that binds to the NTF-2-like domain of G3BP-1."]
- [source: PMID:27022092 "Caprin1/USP10 binding to G3BP is mutually exclusive: Caprin binding promotes, but USP10 binding inhibits, SG formation."]
- [source: PMID:32302571 "Further regulation of SG assembly arises through positive or negative cooperativity by extrinsic G3BP1-binding factors that strengthen or weaken, respectively, the core SG network."]
- [source: PMID:17210633 "Overexpression of Caprin-1 induced the formation of cytoplasmic stress granules (SG). Its ability to bind RNA was required to induce SG formation but not necessarily its ability to enter SG."]

The mechanism is not simply "Caprin-1 glues G3BP1 together": the two halves of the protein
pull in opposite directions. [source: PMID:36279435 "The C-terminal domain of Caprin-1 underwent spontaneous LLPS, whereas the N-terminal domain and GIM of Caprin-1 suppressed LLPS of G3BP1."] The net cellular effect of full-length Caprin-1 is still positive, which is what
the five IDA `GO:0062029` rows record.

Disease genetics reinforce the SG role from the other direction. [source: PMID:35977029 "We validated that NDD-related de novo variants in newly implicated and known NDD genes, such as CAPRIN1, disrupt the interaction of the core SG network and interfere with SG formation."]

## Translation repression is selective, not global

This is the point most likely to be mis-annotated. Overexpression does inhibit bulk
synthesis, but loss of the protein does not:
[source: PMID:17210633 "However, cells lacking Caprin-1 exhibited no changes in global rates of protein synthesis, suggesting that physiologically, the effects of Caprin-1 on translation were limited to restricted subsets of mRNAs."] So `GO:0017148 negative regulation of
translation` is correct, but it is target-mRNA-selective repression inside condensates, not
a global shutdown, and the eIF2-alpha phosphorylation seen on overexpression in that paper
should not be read as CAPRIN1 being an ISR kinase activator.

## Neuronal mRNA transport (basis for the one NEW row)

The rodent ortholog RNG105 is the founding dendritic RNA-granule protein, and the knockout
shows the transport defect directly: [source: PMID:20861386 "Here, we demonstrate that RNG105 knock-out in mice reduces the dendritic localization of mRNAs for Na+/K+ ATPase (NKA) subunit isoforms (i.e., α3, FXYD1, FXYD6, and FXYD7)."] Mouse Caprin1 (Q60865) accordingly
carries `GO:0008298 intracellular mRNA localization` by IMP from that paper (MGI), but human
CAPRIN1 has no row for it, even though Ensembl Compara (`GO_REF:0000107`) transferred the
neighbouring `GO:0050775` and `GO:0061003` rows from the same mouse gene.

Comparator check before proposing it (per the `NEW` rules in CLAUDE.md): a QuickGO query by
term id for `GO:0008298` in human returns 20 annotations and is non-empty, so a negative
result would have been meaningful — and it is positive. mRNA-transport RBPs in the same role
do carry the term: STAU1 and STAU2 (IBA), PUM2 (IEA), QKI (IDA, PMID:37379838), ZNF385A
(ISS), HNRNPAB (IEA). CAPRIN1 performs the work rather than merely being required for it: it
binds the cargo mRNAs itself and is the granule component that carries them. Proposed as a
`NEW` ISS row from the mouse IMP, not as an experimental human claim.

The human phenotype is consistent: [source: PMID:35979925 "CAPRIN1 encodes a ubiquitous protein that regulates the transport and translation of neuronal mRNAs critical for synaptic plasticity, as well as mRNAs encoding proteins important for cell proliferation and migration in multiple cell types."] Two Mendelian disorders are recorded in UniProt — NEDLAAD from haploinsufficiency
(PMID:35979925) and CONDCAC from the aggregation-prone P512L allele
[source: PMID:36136249 "Indeed, overexpressed CAPRIN1P512L forms insoluble ubiquitinated aggregates, sequestrating proteins associated with neurodegenerative disorders (ATXN2, GEMIN5, SNRNP200 and SNCA)."].

## Annotation decisions worth recording

- **`GO:0016020 membrane` (HDA, PMID:19946888) → REMOVE.** A crude NK-cell membrane-fraction
  proteome hit for a protein with no transmembrane segment, signal peptide or lipid anchor,
  on an entry whose name history is precisely a refuted GPI-anchor claim that UniProt
  cautions against. Keeping it revives the error.
- **`GO:0035591 signaling adaptor activity` (IDA, PMID:31439799) → MODIFY to `GO:0060090`
  molecular adaptor activity.** The adaptor claim is right — CAPRIN1 brings CNOT7 to the
  condensed mRNA — but GO:0035591 is defined as bringing molecules together *in a signaling
  pathway* ("The binding activity of a molecule that brings together two or more molecules in
  a signaling pathway"). Deadenylase recruitment to an mRNP condensate is RNA processing, not
  signal transduction. The replacement is the parent term with the signaling restriction
  dropped, so this is a generalising MODIFY, not a demotion of the curator's reading. The same
  term is used for CAPRIN1 and for FMR1 in `gomodel:63894f2500001378`, so this is an explicit
  argument with a modelling decision rather than a gap being filled.
- **`GO:0140677 molecular function activator activity` (IDA, PMID:32302570) → MODIFY to
  `GO:0140693`.** GO:0140677's own comment restricts it to a regulator that directly interacts
  with an enzyme: "This term should only be used in cases when the regulator directly
  interacts with the enzyme, but does not result in a covalent modification." (confirmed
  verbatim against the live ontology via OLS, 2026-11-27). The target here is G3BP1's
  condensate-scaffold activity, not an enzyme. CAPRIN1 is one of the connecting nodes of the reconstituted SG protein-RNA network
  in that paper, which is condensate scaffolding, and the review accepts `GO:0140693` on three
  other IDA rows.
- **`GO:0043232 intracellular membraneless organelle` (IDA, PMID:31439799) → MODIFY to
  `GO:0036464`.** On its own the term does not say which condensate, and `GO:0010494` and
  `GO:0036464` are both asserted elsewhere in the review. The reason this is MODIFY rather
  than TOO_GENERAL is that the row's own paper reaches the descendant: PMID:31439799 is one of
  the two references UniProt cites for `Cytoplasm, Cytoplasmic ribonucleoprotein granule`
  with experimental evidence [source: file:human/CAPRIN1/CAPRIN1-uniprot.txt "Cytoplasm, Cytoplasmic ribonucleoprotein granule"] (CC:SUBCELLULAR LOCATION) ({ECO:0000269|PubMed:17210633, ECO:0000269|PubMed:31439799}),
  and the same reference carries the curated note that CAPRIN1 mediates formation of and
  localises to cytoplasmic ribonucleoprotein membraneless compartments.
- **`GO:0106288 regulation of deadenylation-dependent decapping of nuclear-transcribed mRNA`
  (IDA, PMID:31439799) → MODIFY to `GO:0060213 positive regulation of nuclear-transcribed
  mRNA poly(A) tail shortening`.** Right pathway, wrong step. What the paper and the curated
  record show is CNOT7 recruitment and faster poly(A) shortening [source: file:human/CAPRIN1/CAPRIN1-uniprot.txt "In these cytoplasmic ribonucleoprotein granules, CAPRIN1 mediates recruitment of CNOT7 deadenylase, leading to mRNA deadenylation and degradation"] (UniProt `CC:FUNCTION`) [source: PMID:31439799 "tune deadenylation and translation rates in vitro"]. `GO:0106288` modulates the *decapping* step
  that follows deadenylation in the same decay pathway, and neither source assays decapping,
  so an effect there would be indirect. `GO:0060213` has "positive regulation of mRNA
  deadenylation" as an exact synonym, so it names the assayed step and keeps the direction.
  This is a lateral correction within the pathway, not a generalisation, and it disagrees with
  the UniProt curator's term choice rather than with the annotation's substance.
- **`GO:0000932 P-body` (ISS from rat Q5M9G3) → KEEP_AS_NON_CORE.** The rat row is an IDA
  from PMID:20516077, and PMID:34074792 independently describes CAPRIN1 as found in P-bodies.
  Supported, but peripheral to the stress-granule/transport-granule core.
- **The 14 bare `GO:0005515` rows → REMOVE**, per the repository protein-binding policy. The
  interactions themselves (G3BP1, FXR2, FMR1, DDX3X, GIGYF2) are real and are recorded in the
  notes and in the informative MF/BP rows; removal says the generic term carries no functional
  information, not that the interactions are false.
- All four `GO:0003723 RNA binding` rows are MODIFYed to `GO:0003729 mRNA binding`, because
  each row's own evidence is mRNA-specific. The two HDA rows are oligo(dT)-based poly(A)+
  interactome captures and the rat ISS traces to an IDA showing mRNA binding. For the IBA row
  the evidence is the set of descendant experiments the PAINT curator used to place the IBD,
  which is what the `WITH/FROM` lists: human CAPRIN1's own IDA for MYC and CCND2 mRNA
  (PMID:17210633) and the rat IDA in PMID:20516077, both mRNA-specific, and the curated human
  record states that caprin-1 binds its target mRNAs but not rRNA. So the row's own evidence
  chain reaches mRNA, which is the bar the 2026-11-14 MODIFY ruling sets; it does not stop at
  the general term. The node placement itself is sound and the MODIFY is **not** a request to
  move the IBD: `GO:0003723` remains the right node-level statement at
  `PANTHER:PTN001116222`, which also covers the *Drosophila* member, and the row's
  `propagation_review` records that (`TERM_SCOPING_PROBLEM` / `GRANULARITY_MISMATCH`).

## Review response (2026-11-27)

Changes made in answer to the `CHANGES_REQUESTED` review on PR #6731.

- **Blocking item — the notes contradicted the shipped IBA decision.** The paragraph above on
  the four `GO:0003723` rows previously said the IBA row "stays `ACCEPT`" while the YAML
  shipped it as `MODIFY`. Resolved in favour of keeping `MODIFY` (the reviewer's option 2) and
  rewriting the paragraph, because for an IBA the row's own evidence *is* the set of descendant
  experiments the PAINT curator used, which the `WITH/FROM` lists and which are mRNA-specific
  here. The paragraph now states that basis explicitly instead of resting on node placement,
  and says that the MODIFY is not a request to move the IBD. All four rows now carry the same
  action, so nothing in `action_consistency` is split across the shared term.
- **`GO:0043232` `TOO_GENERAL` → `MODIFY` to `GO:0036464`** (suggestion 2): accepted, because
  the row's own reference is one UniProt cites for the granule location with `ECO:0000269`.
- **`GO:0106288` `ACCEPT` → `MODIFY` to `GO:0060213`** (suggestion 1): accepted. The term named
  the decapping step while every piece of evidence on the row is poly(A) shortening.
- **`GO:0140677` comment confirmed verbatim** (suggestion 3) against the live ontology through
  the OLS service, and now quoted exactly in both the `reason` and the paragraph above. The
  text is unchanged from the paraphrase, so the MODIFY stands.
- **The adaptor activity now lands in `core_functions`** (suggestion 4): `GO:0060090` is a
  fourth core function with `GO:0060213` as its process, instead of being described only in
  the prose of the condensate-scaffold core function. That also removes the duplication where
  two core functions shared `GO:0140693` and one of them carried the mRNA-fate process.
- **`GO:0005524` stays `KEEP_AS_NON_CORE`** (suggestion 5), with the alternative now argued in
  `reason`: the relevance of the ATP association is established rather than unknown (UniProt
  curates it as activity regulation and the enhancement/inhibition switch sits in the
  millimolar range of cellular ATP), which is the `KEEP_AS_NON_CORE` tier rather than the
  `MARK_AS_OVER_ANNOTATED` one.
- **`GO:0030425` `reason` reworded** (suggestion 6): UniProt's dendrite statement carries human
  experimental evidence (`ECO:0000269|PubMed:35979925`), so the earlier "inherited from the
  rodent RNA-granule literature" described the row's IEA provenance but misdescribed the
  curated record. The action is unchanged.

Action tally after these changes: 28 ACCEPT, 11 KEEP_AS_NON_CORE, 15 REMOVE, 8 MODIFY, 1 NEW
(no `TOO_GENERAL` rows remain).

Follow-up on the approving re-review: the two `core_functions` descriptions that had picked up
curation framing ("recorded as its own core function below"; "which is why the review MODIFYs
the GO:0035591 row...") are now plain biology. The rationale for splitting the adaptor
activity out stays here in the notes, where it belongs. The `GO:0060213` synonym the
re-review could not check offline is confirmed through OLS: the term carries "positive
regulation of mRNA deadenylation" and "positive regulation of 3' to 5' mRNA deadenylation"
as exact synonyms.

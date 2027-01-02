# AGAP3 (Q96P47) — research notes

Human *AGAP3* / *CENTG3*; protein "Arf-GAP with GTPase, ANK repeat and PH
domain-containing protein 3", also centaurin-γ3, CRAG, MRIP-1. Reviewed Swiss-Prot entry,
displayed sequence = isoform 1, **875 aa, 95,044 Da** (read off the `SQ   SEQUENCE   875 AA;
95044 MW;` line of `AGAP3-uniprot.txt`, not from any paper). Six annotated isoforms;
MANE Select is `ENST00000397238.7` for **isoform 4** (`DR   MANE-Select` line), which
differs from the displayed form only by the 36-residue N-terminal insertion `VSP_040373`
(a 1→37 residue replacement at position 15, so 911 aa by arithmetic on the VAR_SEQ
feature).

## Why this gene is in the batch

GOA holds **19 rows and not one positive experimental row**: 5 IBA (GO_REF:0000033),
7 IEA (3 InterPro2GO GO_REF:0000002, 1 UniProt SubCell GO_REF:0000044, 3 Ensembl Compara
GO_REF:0000107) and 7 ISO (GO_REF:0000024). No PMID is cited by any row, so the
`publications/` cache held nothing for this gene before this review; every paper quoted
here was fetched with `just fetch-pmid`. There is no Reactome row on the gene, no GO-CAM
(`gocams/index.tsv` has no `Q96P47`/`AGAP3`), no module, no ND row and no NOT row.

## Domain architecture (from the UniProt feature table)

`GLD 87..261` (within `REGION 84..375 "Small GTPase-like"`) — `PH 367..605` —
`Arf-GAP 626..746` with a `C4-type ZN_FING 641..664` — `ANK 1-3 748..847`. Three GTP
`BINDING` features (98..105, 142..146, 198..201, all `ECO:0000255`). PROSITE profiles
`PS52057 GLD`, `PS50115 ARFGAP`, `PS50003 PH_DOMAIN`, `PS50297/PS50088 ANK`. PANTHER
family `PTHR45819` subfamily `SF2`; InterPro family `IPR051282`. PDB `3IHW` is the
Ras-like domain of CENTG3 itself (90–255).

## The two-output problem: AGAP3 vs CRAG

This is the single fact that governs most of the verdicts. **CRAG is a short splice
variant of this same gene**, and almost every experiment that GOA's ISO rows rest on was
done on CRAG, not on the full-length protein.

- CRAG was cloned from a **mouse** brain cDNA library: [source: PMID:16461359 "Based on this information, we cloned a novel gene encoding a GTPase from the mouse brain cDNA library"], as a CRMP5/CRAM-associated protein purified from developing **rat** brain.
  It is 369 aa in that paper: [source: PMID:16461359 "The full-length CRAG cDNA presents an open reading frame of 369 amino acid residues containing a glutamine-rich domain at the NH2 terminus, a Ras homology domain in the middle, and an NLS at the COOH terminus"].
- The relationship to the full-length protein is stated explicitly:
  [source: PMID:21832068 "CRAG is an alternative splicing variant of centaurin-γ3/AGAP3, and the regions common to CRAG and centaurin-γ3 are the GTPase domain and the nuclear localization signal (NLS)."] The PH, Arf-GAP and ankyrin domains are absent from CRAG.
- Human isoforms 3 and 6 are the CRAG-shaped forms: `VSP_018536` replaces 341..360 with
  `ICATVSNFSSTKRPFQLLPN` and `VSP_018537` deletes 361..875, so isoform 3 stops at 360 aa
  just past the GLD with a variant C-terminus, and isoform 6 is the same plus
  `VSP_040373` (396 aa). That matches CRAG's architecture (GLD + variant tail, no
  PH/ArfGAP/ANK) and matches the 2011 paper's ΔC construct, "a C-terminal deletion mutant
  (ΔC, 1–374) lacking the CRAG-specific region that is absent from the centaurin-γ3".
  **Not established**: that the human alternative C-terminus carries a functional NLS
  equivalent to the rodent `KR342-343` / `K386E,R369E` motif. The human tail does contain
  a basic `TKRPF` stretch, but no one has tested it. Recorded as a knowledge gap and a
  suggested experiment, not asserted.
- The functional split is explicit and experimentally demonstrated, not inferred:
  [source: PMID:21832068 "Here we report that CRAG, but not centaurin-γ3, induces transcriptional activation of c-Fos-dependent activator protein-1 (AP-1) via serum response factor (SRF)."] and [source: PMID:21832068 "As shown in Fig. 3 A , CRAG was found to induce SRF activity; however, no significant activation of SRF was observed in cells expressing centaurin-γ3 (G3) or the centaurin-γ2 short variant (G2-s)."] So at least one activity
  of the short form is *absent* from the full-length protein. GOA records the ISO rows on
  the gene product with no `isoform:` qualifier; GO has no row that distinguishes them.

Consequence for the review: the ISO rows are kept (the transfers themselves are sound,
see below), but each one's `reason` says that the donor evidence is CRAG-specific, and
the review does not pretend the full-length protein was assayed.

## The ISO set: all seven transfers verified against the donor

`WITH/FROM` for all seven is `UniProtKB:Q8VHH5` = mouse Agap3 (910 aa, 97,965 Da; EBI
proteins API, gene name `Agap3`, same PANTHER subfamily `PTHR45819:SF2` as Q96P47 in
`interpro/panther/PTHR45819/PTHR45819-entries.csv`). Querying QuickGO for Q8VHH5
(2026-12-22) returns **20 annotations (exact-term query, not descendant-inclusive)**, of
which **eight are MGI IDA/IMP rows from PMID:16461359** — the `assignedBy` field was read
for every one of them, and it is `MGI`, not GO_Central or UniProt:

| term | donor code | donor qualifier | human ISO qualifier |
|---|---|---|---|
| GO:0003924 GTPase activity | IDA | enables | enables |
| GO:0031593 polyubiquitin modification-dependent protein binding | IDA | enables | enables |
| GO:0005634 nucleus | IDA | located_in | located_in |
| GO:0005737 cytoplasm | IDA | located_in | located_in |
| GO:0071944 cell periphery | IDA | located_in | located_in |
| GO:0034614 cellular response to reactive oxygen species | IDA | acts_upstream_of_or_within | **involved_in** |
| GO:0043161 proteasome-mediated ubiquitin-dependent protein catabolic process | IDA | acts_upstream_of_or_within | **involved_in** |
| GO:0006606 protein import into nucleus | IMP | acts_upstream_of_or_within | *not transferred* |

Three findings fall out of that table.

1. **Every human ISO row's donor still carries its term experimentally.** This is the
   best case in the ISO taxonomy (`projects/ISO.md`): namesake one-to-one orthologue,
   donor support present, source experimental. None of the ISO rows is a transfer of a
   transfer, and none is stale. The code is right: ISO (ECO:0000266) is the code that
   requires the donor to carry the annotation, and here it does.
2. **Two rows had their qualifier strengthened in transfer.** MGI used
   `acts_upstream_of_or_within` for both BP terms — the hedged qualifier a curator picks
   when it is not settled that the gene product is an agent of the process — and the
   UniProt transfer records them on the human entry as `involved_in`. Filed once, as a
   `WRONG_QUALIFIER` defect (resource UNIPROT) on the GO:0043161 ISO row, as a query rather
   than a correction, because a documented normalisation convention would explain it. It is
   filed there and not on both rows because that is the row whose own evidence supports the
   weaker qualifier — the protein delivers a substrate and activates a ligase rather than
   performing a step of the proteolysis — whereas on GO:0034614 this review holds
   `involved_in` correct, ROS being the signal the protein is built to respond to, and asking
   UniProt to weaken that qualifier would contradict the review's own verdict. The GO:0034614
   row says so in its `reason`. Human MEIKIN, in the same batch, carries the same
   normalisation and is filed the same way: once per gene, and with no `corrected_value` there
   because no row on that gene supports the weaker qualifier.
3. **One row was not transferred at all.** GO:0006606 protein import into nucleus is on
   the donor by IMP from the same paper, is absent from Q96P47 under every evidence code
   (QuickGO, exact term and descendant-inclusive: 0 hits), and is the term for the single
   best-characterised thing this gene does. Added as a NEW ISO row.

## GO:0006606 — the comparator check before proposing it

CLAUDE.md requires naming the entity that performs the step and running a comparator
check whose query is first shown capable of returning a positive.

- Who does the work: the NPC and the importins translocate; CRAG supplies the NLS and
  binds the cargo. That is the *adaptor/carrier* role, not the translocase role.
- Comparator, same role: human KPNA2 (`UniProtKB:P52292`), the import adaptor that
  recognises the NLS and supplies no translocation energy, carries GO:0006606 by **IDA**
  (UniProt) plus GO:0006607 by IDA and IBA — so GO does annotate the adaptor under this
  term. The query returns positives (GO:0006606 has 160,263 exact annotations;
  170,966 descendant-inclusive), so the negative on Q96P47 is a real absence and not a
  malformed query.
- Evidence on the gene: CRAG promotes nuclear translocation of expanded polyQ in an
  NLS-dependent way, and knocking it down blocks it — [source: PMID:16461359 "Statistical analysis indicated that siRNA-mediated CRAG depletion blocked the nuclear translocation of Q69 in DRG neurons"]. The qualifier mirrors the donor's
  `acts_upstream_of_or_within`, so the row claims no more than MGI's does.

## GO:0016605 PML body — the other gap

Neither Q96P47 nor Q8VHH5 carries GO:0016605 or any descendant (QuickGO,
descendant-inclusive: 0 hits for both), yet the PML body is where everything the gene is
known for happens, and UniProt curates it on the human entry:
`Note=In cells upon oxidative stress or in brains of Machado-Joseph disease patients,
translocates to PML nuclear bodies.` The evidence:

- [source: PMID:16461359 "Merged images demonstrated the colocalization of endogenous CRAG and PML bodies with an enlarged ring-like structure in a UV- stimulated dorsal root ganglion (DRG) neuron"] (rodent) and [source: PMID:16461359 "A coimmunoprecipitation assay demonstrated that endogenous CRAG associated with PML in UV-stimulated neurons"].
- GTPase activity is required for it: [source: PMID:16461359 "Statistical analysis indicated that GTPase activity was essential for colocalization of GFP-CRAG with PML."]
- The 2019 paper's title is itself the claim: "Critical role of CRAG, a splicing variant
  of centaurin-γ3/AGAP3, in ELK1-dependent SRF activation at PML bodies", and
  [source: PMID:31882856 "Furthermore, CRAG and ELK1 interact with promyelocytic leukaemia bodies through SUMO-interacting motifs, which is required for SRF activation."]
- Human tissue: [source: PMID:16461359 "we examined subcellular localization of CRAG in the brains of Machado-Joseph disease (MJD) patients and detected specific CRAG inclusion"].

Added as a NEW **ISS** row with donor `UniProtKB:Q8VHH5`. The donor does not carry the
term, which under the settled repo convention is exactly what ISS (ECO:0000250) is for —
a curator's inference from a similar protein's experimental data — rather than ISO, which
requires the donor row. The donor's missing GO:0016605 row is a curation gap at MGI, not
a reason to recode. Adding it does **not** make the two nucleus rows TOO_GENERAL: see
below.

## Why the nucleus rows stay ACCEPT

GO:0016605 is a descendant of GO:0005634 (QuickGO ancestors of GO:0016605 include
GO:0005634, GO:0005654, GO:0016604), so TOO_GENERAL would be formally available. It is
wrong here. The nucleus is not a "which membrane?" term: for this protein the *entry into*
the nucleus is the regulated event and the claim with content. The NLS mutant stays out
of it — [source: PMID:16461359 "These results demonstrated that NLS, but not GTPase activity, was required for nuclear translocation and NI formation by CRAG."] — and the GTPase mutant
enters but fails to reach PML. The nucleus is also not one of the five root organelle
terms `projects/ORGANELLES.md` governs (that policy explicitly leaves the nucleus out).

## Why the cytoplasm rows are KEEP_AS_NON_CORE, not TOO_GENERAL

`projects/CYTOPLASM.md` makes TOO_GENERAL available only when the review asserts a
location GO places *under* cytoplasm with an entailing qualifier. This review asserts
GO:0016605 (under nucleus), GO:0014069 and GO:0098978 (under synapse/cell junction —
QuickGO ancestors of GO:0014069 are GO:0030054, GO:0043226, GO:0045202, GO:0098794,
GO:0098984, GO:0032279, GO:0099572; of GO:0098978 are GO:0030054, GO:0045202) and GO:0071944 (a
direct child of GO:0110165). **None of them is a cytoplasm descendant**, so nothing
entails the cytoplasm rows and TOO_GENERAL is not earned. The rows are true —
[source: PMID:16461359 "Immunohistochemical analysis revealed a diffuse cytoplasmic distribution of CRAG in rat hippocampal neurons at rest"], and the entry's `CC SUBCELLULAR LOCATION`
is `Cytoplasm {ECO:0000269|PubMed:16461359}` — and non-core, which is what the policy
prescribes. Propagated rows are never MODIFY under that policy anyway.

## GO:0014069 / GO:0098978 / GO:0099072 — the synaptic rows

`WITH/FROM` is `UniProtKB:A0A0G2K2D4|ensembl:ENSRNOP00000072199` = **rat** Agap3. QuickGO
on A0A0G2K2D4 (32 annotations, exact-term query) shows all three terms present from
PMID:23904596, `assignedBy` **SynGO** (checked, not assumed; it is not RGD, which supplies
the entry's other rows by ISO from MGI):

- GO:0099072 — IDA + IMP, `involved_in`
- GO:0014069 — IDA + **IEP**, `is_active_in`
- GO:0098978 — IDA + **IEP** + IMP, `is_active_in`

The IDA and IMP rows carry the claim and all three human rows are accepted on them. The
two **IEP rows on cellular-component terms break GORULE:0000006**, which restricts IEP
(and HEP) to biological process. That rule violation is **not a curation error**, and the
first draft of this review read it as one and asked for the rows to be deleted. Both IEP
rows carry `ECO:0000279` *qualitative western immunoblotting evidence used in manual
assertion* (QuickGO, re-read 2026-12-22) — the class for detecting a protein in a
fractionated preparation such as a synaptosome or PSD prep, which is what SynGO assayed.
`projects/IEP.md`, in *GORULE:0000006 violations are an ECO-mapping artifact*, documents
exactly this cohort — SynGO CC rows on postsynaptic density and glutamatergic synapse
carrying `ECO:0000279` — and reports that `ECO:0000279` alone supplies 1,110 of the 1,147
cellular-component GORULE:0000006 violations in GOA (96.8%). `ECO:0000279` is multiply
parented across GAF code boundaries: `ECO:0000314` (→ IDA) is a **direct** parent and
`ECO:0000270` (→ IEP) is one step further up via `ECO:0000284` (verified against OLS,
2026-12-22). The GAF collapse has to pick one and picks IEP, dragging a localization assay
into a BP-only code. GORULE:0000006 names the resolution itself: "For CC annotations that
assess the localization of a gene product, IDA should be used."

So the defect is filed as a `WRONG_EVIDENCE_CODE` **`REPOINT`** (IEP → IDA), once, covering
both rows, against **GOA_EBI** — the pipeline that performs the collapse — not against
SynGO, whose own record carries the correct and specific ECO class. The explanation says
that if the preferred fix is to re-code at source instead, the same request goes to SynGO.
No deletion is requested.

The underlying biology, **rat primary neuronal culture, not human**:
[source: PMID:23904596 "AGAP3 contains multiple signaling domains, a GTPase-like domain, a pleckstrin homology domain, and an ArfGAP domain, and exists as a component of the NMDA receptor complex."]; [source: PMID:23904596 "we found that AGAP3 regulates NMDA receptor-mediated Ras/ERK and Arf6 signaling pathways during chemically induced LTP in rat primary neuronal cultures"]; [source: PMID:23904596 "Finally, knocking down AGAP3 expression leads to occlusion of AMPA receptor trafficking during chemically induced LTP."] Only the
abstract is cached (`full_text_available: false`, PMC3728681 not released to the PMC OA
service), so no figure- or methods-level claim is made from it, and a `full_text_request`
is attached where it matters.

Independent corroboration that this is the conserved role: [source: PMID:37749596 "Comparison across species revealed that ArfGAP with a GTPase domain, an ankyrin repeat and PH domain 3 (Agap3) was the only gene being upregulated in both, suggesting a potentially conserved role for Agap3"] (hippocampal novelty response, mouse and rat) — expression
data, cited as context only, never as support for a CC or MF row.

## The GTPase rows and the pseudoGTPase problem — the biggest surprise

GO:0003924 is on the gene three times (IBA, InterPro IEA, ISO) and GO:0005525 once. The
activity is real but the term names only part of it.

- Direct measurement exists, on the mouse protein: the MGI IDA row, and in the paper
  [source: PMID:16461359 "An in vitro GTPase assay demonstrated that coexpression with Q69 but not Q12 activated CRAG GTPase, and this activation was blocked by the treatment of ROS scavenger Radicut"]. UniProt's curated `CC ACTIVITY REGULATION` says `GTPase activity
  is stimulated by oxidative stress. {ECO:0000269|PubMed:16461359}`.
- Family-level measurement: [source: PMID:12640130 "GTPase assays demonstrate that GGAPs have high GTPase activity through direct intramolecular interaction of the N-terminal G domain and the C-terminal GAP domain."] and [source: PMID:12640130 "In the absence of the GAP domain, the N-terminal G domain has very low activity"] — the GLD and the ArfGAP domain
  regulate each other intramolecularly, which also explains why the CRAG variant, which
  has no ArfGAP domain, needs a conformational trigger.
- **But the GLD is a class-iii pseudoGTPase.** For the paralogue CENTG1/AGAP2 the G4
  motif is degenerate: [source: PMID:17037982 "For CENTG1 GLD, the equivalent of the NKXD motif is TQDR ( Figure 1 B)."], and the consequence is measured:
  [source: PMID:17037982 "CENTG1 GLD actively catalyses the hydrolysis of GTP, ATP, UTP and CTP ( Figure 4 A)."] with kcat 16–29 min⁻¹. A 2020 review puts the whole subgroup, AGAP3
  named, in that class: [source: PMID:32893973 "The centaurin-γ GTPase domains contain multiple sequence divergences in their G2, G3, G4 and G5 motifs [80], and biochemical studies have found that the centaurin-γ group harbor very low nucleotide selectivity."].
- **AGAP3 shares the degeneration.** The residues UniProt annotates as the third GTP
  `BINDING` site, 198..201, read `TQDA` in the displayed sequence (extracted from the `SQ`
  block: residues 196–203 are `VGTQDAIS`). Same T-Q-D as CENTG1's TQDR, differing only at
  the fourth position. This is a sequence observation made here, not a published claim
  about AGAP3, and it is reported as such.

Verdict: keep GO:0003924 on all three rows (GTP *is* hydrolysed, and the mouse row
measured exactly that). Do **not** generalise to GO:0017111 ribonucleoside triphosphate
phosphatase activity — it is an ancestor of GO:0003924, so swapping it in would lose the
GTP claim rather than refine it, and proposing it as a NEW row would be proposing an
ancestor of a term the gene already carries, which CLAUDE.md forbids. The broader
specificity is raised as a suggested question and a suggested experiment instead.
GO:0005525 GTP binding is kept non-core: nucleotide binding is the substrate-binding step
of the GLD's activity rather than a function in its own right, and GO:0003924 is the row
that carries the activity.

## GO:0005096 GTPase activator activity — and why it is not refined

Two rows (IBA; InterPro IEA from `IPR001164` ArfGAP_dom). No direct GAP assay has ever
been run on AGAP3 — UniProt hedges it: `GTPase-activating protein for the ADP
ribosylation factor family (Potential).` What supports it:

- A complete, canonical ArfGAP module: `DOMAIN 626..746 Arf-GAP` with the `C4-type
  ZN_FING 641..664` and the PROSITE `PS50115 ARFGAP` profile match.
- Demonstrated Arf-GAP activity in the subgroup, in vivo: [source: PMID:18003747 "AGAP1 is unique among the AZAPs in its specificity for Arf1, and this activity is dependent on its NH(2)-terminal GTPase-like domain."]
- Two cell-biological studies that put AGAP3 upstream of ARF6: PMID:23904596 (above), and
  PMID:38071109, whose title is "HUNK inhibits cargo uptake and lysosomal traffic in the
  caveolar pathway via the AGAP3/ARF6." Only the title and author block are in the cache
  for that one — Sci Bull is not in PMC — so it is cited as a lead and nothing is quoted
  from an abstract that is not there.

**There is no ARF-specific child term to refine to.** "ARF GTPase activator activity" and
"ARF GAP activity" are *narrow synonyms* of GO:0005096 itself (QuickGO term record,
2026-12-22); the former id GO:0008060 does not resolve as a separate term. So the apparent
refinement does not exist in the ontology, and the 2026-11-14 MODIFY ruling is moot for
these rows — there is nothing deeper to move to, quite apart from the rule that an
InterPro2GO row has no evidence of its own beyond the signature.

**A defect in the evidence chain, on another gene's row.** The GO:0005096 IBA's
`WITH/FROM` is `FB:FBgn0028509|PANTHER:PTN002910880|UniProtKB:Q99490`. Q99490 is human
AGAP2 (`PTHR45819:SF3` in the representative-entry file). Its own GO:0005096 row is an
**MGI IDA keyed to PMID:1238857** — which Europe PMC resolves to "Studies on hemorrhagic
diathesis of experimental bovine bracken poisoning. I. Detection of circulating
anticoagulants." (*Nihon Juigaku Zasshi*, 1975). That is CLAUDE.md's first bullet: a title
on an unrelated subject, in a journal and year that predate the discovery of Arf GAPs
entirely, so the claim can be confident from the record alone. No intended paper is named
— the digit string is close to several real PMIDs and guessing one would be exactly the
mechanical repointing CLAUDE.md warns against. Filed as `WRONG_REFERENCE` against MGI with
no `corrected_value`. Note what this does *not* show: the IBA on AGAP3 is not thereby
wrong. Q99490 also carries GO:0003924 by IDA from PMID:11136977 and PMID:12640130, the
node has a second seed, and the ArfGAP domain argument stands on its own.

## GO:0031593 and GO:0071944 — the two weak ISO rows

Both come from the same mouse IDA set, and the full text of PMID:16461359 is cached and
was read, which is what licenses arguing with them at all.

**GO:0031593 polyubiquitin modification-dependent protein binding.** What the paper shows
is that CRAG binds *expanded polyQ* and that ubiquitination follows:
[source: PMID:16461359 "An immunoprecipitation assay also demonstrated that CRAG interacted with GFP-Q69 but not -Q12"]; the association is **ROS**-dependent, not ubiquitin-dependent
([source: PMID:16461359 "A coimmunoprecipitation assay also indicated that Radicut blocked the association of CRAG with Q69 in a Radicut dose–dependent manner"]); and CRAG then
*increases* the substrate's ubiquitination ([source: PMID:16461359 "As shown in Fig. 4 h, the ubiquitinated Q69 significantly increased by CRAG expression."]). The dependence runs the
other way round from what the term asserts. MARK_AS_OVER_ANNOTATED, with a `WRONG_TERM`
query to MGI. A candidate replacement exists in principle (a misfolded-protein-binding
term), but the binding partner here is a specific expanded-polyQ protein, not a generic
misfolded one, so no `corrected_value` is asserted.

**GO:0071944 cell periphery.** Nothing in the cached full text supports a peripheral
location. The paper reports diffuse cytoplasmic staining at rest, perinuclear polyQ
aggregates, and nuclear inclusions on stress; the only peripheral-sounding observation is
a knockdown control figure legend distinguishing "CRAG-deficient cell body and neurite".
UniProt's own `CC SUBCELLULAR LOCATION` for both the human and the mouse entry lists
`Cytoplasm` and nothing else. Marked over-annotated with a SUSPECTED `WRONG_TERM` query
and no candidate correction — a curator reading the images may have seen cortical signal
that the text does not describe, and that possibility is why this is a query and not a
removal.

## UniProt's evidence tags point the wrong way round

The human entry carries `{ECO:0000269|PubMed:16461359}` — an experimental tag — on
`CC FUNCTION`, `CC ACTIVITY REGULATION`, `CC SUBUNIT` and `CC SUBCELLULAR LOCATION`. The
mouse entry Q8VHH5, whose own gene the CRAG clone came from, marks `SUBUNIT` as
`(By similarity)` / `ECO:0000250` (EBI proteins API, 2026-12-22). The two are inverted:
the protein assayed in that paper was cloned from a mouse brain cDNA library and
expressed in HeLa/COS-7, so the mouse entry is the one with the experimental claim.
Filed as `WRONG_EVIDENCE_CODE` / `ORTHOLOG_TRANSFER_AS_EXPERIMENTAL` against UniProt, as
a query, because one part of the human claim genuinely is human: the Machado-Joseph
disease patient brain immunostaining, which is human tissue and does support the
localisation note. This defect is about the entry's own curated text, not about an
annotation row — its own explanation says the GOA rows derived from those statements are
correctly coded ISO — so, per `docs/source_defects.md`, it lives on the
`reference_review.source_defects` of the `file:human/AGAP3/AGAP3-uniprot.txt` reference
with `record` naming the entry and `slot` the field, and not on the GO:0003924 ISO row
where an earlier draft put it.

## PANTHER: what could and could not be checked

Two nodes. `PANTHER:PTN002910880` carries the MF rows, seeded by
`FB:FBgn0028509|UniProtKB:Q99490` (+ `MGI:MGI:2183446` for GTPase activity but **not** for
GTPase activator activity — consistent with the mouse entry having an IDA for the former
and none for the latter, which reads as a careful PAINT curator rather than a careless
one). `PANTHER:PTN002910897` carries the CC/BP rows and is seeded by `MGI:MGI:2183446`
alone; a single MOD seed is not weak support (CLAUDE.md), and that seed does carry IDA
rows for every term the node asserts.

`data.pantherdb.org` is blocked in this environment, so `just phylo` cannot run, there is
no `AGAP3-phylo.yaml`, and the node placements were **not** inspected. There is also no
`interpro/panther/PTHR45819/PTHR45819-paint.tsv` — only `PTHR45819-entries.csv`, which is
InterPro's small representative subset (16 proteins against the family's 7,423 members
over 4,257 taxa per `PTHR45819-metadata.yaml`) and is **not** a PAINT extract. It was read
as a lead only: Q96P47 and Q8VHH5 are both in `PTHR45819:SF2`, consistent with seed and
target being orthologues. Because no IBA row is overruled in this review, no tree extract
is required and the `missing_tree_evidence` check does not apply. `MGI:MGI:2183446` could
not be resolved to a symbol from here (the Alliance and HGNC hosts are both refused), and
`FB:FBgn0028509` likewise; QuickGO's annotation search rejects both identifier forms. They
are reported as read off the `WITH/FROM` column and nothing is asserted about their
symbols.

## Assessment of the Affinage record

Broadly accurate on the CRAG axis and on the BRAF fusions, and it gets the hard part right
— that the SRF/c-Fos activity belongs to the short variant and not to the full-length
protein. Four defects, all filed as structured `source_defects` on that reference:

1. `localization: GO:0005634 nucleus, GO:0005886 plasma membrane` — **plasma membrane is
   unsupported**. Nothing in the literature puts AGAP3 at the plasma membrane; GOA's
   nearest row is GO:0071944 cell periphery, which this review marks over-annotated, and
   which is in any case a direct child of `cellular anatomical entity` rather than a
   membrane term (QuickGO ancestors: GO:0005575, GO:0110165 only).
2. The mechanism profile **omits GTPase activator activity / Arf-GAP entirely**, which is
   the activity the protein is named for and the basis of 2 of its 19 GO rows, and omits
   cytoplasm, the only location UniProt curates for it.
3. `molecular_activity: ... GO:0140110 transcription regulator activity` — over-reach.
   CRAG activates SRF *in an ELK1-dependent manner* and binds ELK1; nobody has shown
   DNA binding or coregulator activity for CRAG itself. Raised as a query.
4. The Reactome grounding is three top-level pathways (R-HSA-162582 Signal Transduction,
   R-HSA-112316 Neuronal System, R-HSA-74160 Gene expression). All three are cached in
   `reactome/`; all three are pathway summaries with no participant list, so they can
   neither confirm nor refute AGAP3's membership, and AGAP3 has no Reactome row in GOA.
   Grounding a gene in umbrella pathways of this size says nothing testable.

Minor, not filed: the partner list `ELK1, CLASP2, CLIP2, BRAF, SRRM2` mixes species
without saying so — CLASP2/CLIP2 come from mouse 3T3-L1 adipocyte proteomics
([source: PMID:28550165 "The GTPase-activating proteins AGAP1 and AGAP3 were also enriched in the CLASP2 interactome, although subsequent AGAP3 and CLIP2 interactome analysis suggests a preference of AGAP3 for CLIP2."]), and the SRRM2 relation is regulatory, not a physical
interaction ([source: PMID:42189682 "Human induced pluripotent stem cell (iPSC)-derived neurons deficient in SRRM2 display conserved AGAP3 splicing defects."]). PMID:28550165's own row
in the dated-findings table says "3T3-L1 adipocytes", so the species is recorded
somewhere in the file.

## Collapsed, not dropped

No byte-identical duplicate GOA row exists on this gene; the 19 rows are 19 distinct
(term, evidence code, reference) triples. Two terms carry three rows each (GO:0003924,
GO:0005737) and three carry two (GO:0005096, GO:0005634, GO:0043161); all rows for one
term are given the same action, as the action-consistency rules require.

## Curation gaps recorded here rather than as knowledge gaps

- Mouse Q8VHH5 lacks GO:0016605 PML body although PMID:16461359 and PMID:31882856 both
  establish it for the mouse protein. A curation gap at MGI.
- Neither the human nor the mouse entry carries any row for the ELK1 interaction or for
  SRF-dependent transcription, 15 years after PMID:21832068. A curation gap, and arguably
  the right outcome given that the activity is isoform-restricted and GO has no
  mechanism here for "this splice form only".
- PMID:33811862 (forebrain-specific knockout → immature dentate gyrus, hyperactivity) and
  PMID:31882856 (knockout → suppressed kainate-induced hippocampal c-fos) support mouse
  developmental-process annotations that MGI has not made. Mouse-side curation, out of
  scope here; deliberately not proposed as human NEW rows, since the evidence is a rodent
  organismal phenotype and the review already carries the synaptic process term.

## Things deliberately not annotated

- **NMDA receptor complex membership** (GO:0017146 or similar). PMID:23904596 reports it
  by co-IP in rat and SynGO, which curated that paper, did not annotate complex
  membership. Raised as a suggested question.
- **Microtubule plus-end / +TIP network** (PMID:28550165, PMID:31018989). Affinity
  proteomics in mouse adipocytes, no function tested; this is exactly the "enriched in an
  interactome" evidence the repo treats as a lead.
- **BRAF fusion oncogenicity** (PMID:31911540, PMID:28539463, and several case reports).
  A fusion protein's behaviour is not a function of the wild-type gene product; the 5′
  partner contributes its promoter and the loss of BRAF's autoinhibitory N-terminus. No
  GO claim about AGAP3 follows.
- **Cellular response to UV / response to oxidative stress beyond GO:0034614.** The ROS
  term is already on the gene and is accepted; adding UV-specific terms would multiply
  one observation.

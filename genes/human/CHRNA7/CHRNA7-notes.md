# CHRNA7 evidence journal

## 2026-10-26 full annotation audit

All151 original rows are retained without machine-field or sign edits, and no NEW annotations are proposed. The normal Falcon/fallback attempts failed authentication/quota; literature acquisition and donor tracing, not provider prose, ground this audit. Human PMID:33735609 / PMID:8145738 supports the homopentameric cation channel, while PMID:38161283 establishes experimentally expressed alpha7beta2 comparisons. Human PMID:16968406 and macrophage PMID:12508119 support a separate anti-inflammatory receptor branch; ion conduction is not assumed necessary for every non-neuronal response.

Primary/term adjudications: GO:0017081 requires binding/modulating a chloride channel. PMID:8145738 reports human alpha7 calcium-permeable currents triggering endogenous oocyte calcium-sensitive chloride channels, so its measured activity is refined to alpha7 cation-channel activity. GO:0042803 requires a homodimer; human homopentamer structures instead support identical-protein binding interfaces. APP full-protein versus amyloid-beta-fragment identifiers are not conflated. Calnexin binding is supported by the curated SUBUNIT statement and assembly primary PMID:32783947; receptor client binding is not chaperone activity.

Normal QuickGO source tracing identifies mouseP49582, ratQ05941 and monkeyQ866A2. The trace is provenance rather than support for the assertions under review. PMID:17898229 explicitly separates monkey working-memory, rat recognition and mouse inhibitory-avoidance/sensory-gating assays;PMID:16754836 adds a small human agonist trial. PMID:23270857 measures P24 mouse spine classes/proximal arborization. PMID:16033766 identifies luminal mouse lung epithelial membranes, not human developmental timing. PMID:24607281 shows compartmental diversity among rodent striatal receptor chains;PMID:12079404 supports alpha7-positive SCG postsynaptic specializations. PMID:22250215 separates rat urothelial alpha7 intracellular-store signaling from alpha3-mediated influx.

Amyloid direction remains context-dependent. Human engineered-cell PMID:20708605 directly reports reduced secreted amyloid and gamma-secretase activity after alpha7 agonism; the receptor is a regulator, not a secretase. Mouse PMID:20164328 and PMID:19587288 describe different AD models/stages with divergent effects; normal force refresh remained abstract-only. The specific positive-amyloid-formation, fibril-versus-soluble-oligomer and broad protein-metabolism transfers remain UNDECIDED, rather than reversed from titles/abstracts. The cold-response transfer traces to drug treatment in a hypothermia/tau model PMID:19230830 and remains unresolved. The PKC transfer points to full PMID:16785311, which did not expose the claimed PKC assay; generic calcium signaling is not substituted for that evidence.

Additional normal recovery resolved PMID:18458158: full mouse sensory-neuron surface labeling directly supports the axolemma donor assertion, now ACCEPT as qualified human inference. Full PMID:25259522 supports human macrophage IRAK-M/JAK2-STAT3 signaling;PMID:17709503 explicitly reports T-cell intracellular-store calcium responses without extracellular calcium, and is abstract-only. These support separating receptor signaling from obligatory pore conduction.


## PR #5582 follow-up, 2026-10-26

Replaced blanket reference VERIFIED templates with specific assessments only where a scientific judgment is recorded, and mined six mechanistic findings with actual source quotations. The ER membrane row is KEEP_AS_NON_CORE on the independent assembly evidence in PMID:32783947. PMID:22250215 full Methods/Results were read at https://pmc.ncbi.nlm.nih.gov/articles/PMC3382334/; normal PMID force refresh remained abstract-only. Figure 7 concerns ryanodine-sensitive store release, not an alpha7 pore located at ER. Figures 9–10 use kinase modulators to test receptor cross-talk; alpha3 phosphorylation sites are explicitly left for further experimentation. The annotation-reviewer skill treats ordinary relationship qualifiers as inert; therefore the unchanged is_active_in payload is not used to turn a supported peripheral ER pool into a false claim. No ER alpha7 ion-conduction activity is asserted, and no absence claim is inferred from surface localization. Existing quotation values and all original annotation fields remain unchanged. The trace script now carries literal term-query inputs and can start without prior JSON output.


## Full-text correction for PR #5582, 2026-10-26

The earlier abstract-only statement about PMID:20164328 was stale: the committed cache contains the full paper. Methods and Results/Figures 3–4 distinguish reduced total Aβ and amyloidogenic APP-processing products after alpha7 knockout from increased soluble OC-positive fibrillar oligomers at five months and reduced Congo-Red-positive plaque burden at 16–19 months. The six transferred rows are now adjudicated from those distinct readouts: the broad positive protein-metabolism term is MODIFY to the already-present GO:1902004; GO:1902004 and unsigned GO:1905906 are KEEP_AS_NON_CORE with mouse-ortholog and disease-context limits. Agonist-treated engineered human-cell PMID:20708605 and the different APP model in PMID:19587288 are retained as limits on generalizing the direction. No NEW row, machine annotation field, raw source, or core function changed. Live QuickGO confirms GO:1902004 descends from GO:0051247; directionless fibrillar regulation is retained as an inference from later Congo Red plaque burden with formation-versus-clearance unresolved. GO:1990000 defines insoluble fibrils, so the younger animals' soluble OC-positive oligomers are a distinct endpoint and do not alone directly assay that process. The source README and three mined findings now agree with the actual cache.


## Rhea term request: RHEA:28747 NH4(+)(in) = NH4(+)(out), 2026-12-23

**Reaction.** RHEA:28747, the undirected ammonium uniport. Staged in
`projects/RHEA/rhea2go.sssom.yaml` as `sssom:NoTermFound` (best current
broader term GO:0022857 transmembrane transporter activity). Rhea gives no EC
number for it.

**Backer choice.** The CHRNA7 UniProt entry carries the reaction with
experimental evidence [source: file:human/CHRNA7/CHRNA7-uniprot.txt "Reaction=NH4(+)(in) = NH4(+)(out); Xref=Rhea:RHEA:28747"] (ECO:0000269, PubMed:33735609). The paper measured reversal potentials for a size series of
organic cations [source: PMID:33735609 "we measured IV relationships for both WT and the E97A mutant for a series of organic cations that varied in size"]; the
cached main text does not name NH4+, so the NH4+ value rests on UniProt's
reading of Figure S7. Other candidates: CNGA3 carries the line only by
similarity (ECO:0000250); CNGB3 carries it by ECO:0000269 (PubMed:12815043,
abstract-only and silent on NH4+) but is a modulatory subunit that does not
form a channel alone; CHRNA7 forms homopentamers. In all three, NH4+ is a side
permeant of a non-selective cation pore, which by the "measured activity is not
automatically function" rule is not the gene's function. So the proposal is
recorded here, but no CHRNA7 row and no CHRNA7 core function changes.

The dedicated human ammonium transporters are the Rh-family proteins. Their
UniProt entries (checked live on rest.uniprot.org, 2026-12-23) carry RHEA:28747
with experimental evidence: RHCG Q9UBD6 (ECO:0000269, PubMed:11062476), RHBG
Q9H310 (ECO:0000269, PubMed:15284342), RHAG Q02094 (ECO:0000269,
PubMed:15856280). No review exists for any of them in this repository, and a
term-backing batch is not the place to write a full new review, so the
Rh paper is cited in the proposal as evidence that the term is needed
[source: PMID:11062476 "RhAG and RhGK also promote ammonium export"]. RHCG is the
natural future backer and annotation target.

**Design decision (shared with SLC1A4 thiocyanate and PTCH1 cholesterol).**
GO separates substance from mechanism for small solutes: a generic
`<X> transmembrane transporter activity` (GO:0022857 + has_primary_input X)
with the channel term beneath it (methylammonium GO:0015200 / GO:0015264;
iodide GO:0015111 / GO:0160081; water GO:0005372 / GO:0015250). For
ammonium the generic term was merged into GO:0008519 ammonium channel activity
(now a BROAD synonym there), so only the mechanism-specific term exists. An
existing channel term would fit CHRNA7's mechanism (pore permeation) but not
the reaction, which says nothing about mechanism, and GO's own xrefs put the
undirected reaction as `broadMatch` on channel terms. So: propose
"ammonium transmembrane transporter activity" under GO:0022857; GO:0008519
(whose logical definition already intersects GO:0022857 and ammonium) and
GO:7770002 sodium:ammonium:chloride symporter would fall under it.

**Predicate.** `skos:narrowMatch` (proposed term as subject; RHEA narrower),
matching GO's convention on the sibling generic terms (e.g. GO:0015079
potassium ion transmembrane transporter activity has RHEA:29463
`{source="skos:narrowMatch"}`, GO:0005267 potassium channel has it as
`broadMatch`). The term also covers coupled ammonium transport, whose Rhea
reactions differ, so it is not an exact match.

**Gap check** (go-edit.obo snapshot, origin/master 1fa35227b, 2026-12-08):

| Query | Result |
|---|---|
| `RHEA:28747` anywhere | 0 hits |
| EC number | none: Rhea lists no EC for RHEA:28747 |
| `^name: ammonium transmembrane transporter activity` | 0 hits |
| `ammonium transmembrane transporter activity` anywhere | BROAD synonym on GO:0008519; obsolete GO:0015398 / GO:0015400 (secondary active, high/low affinity) |
| MF names matching `ammoni.*(transport\|channel)` | GO:0008519 ammonium channel activity, GO:0015200 / GO:0015264 methylammonium, GO:0036081 ammonia-gated channel, quaternary ammonium terms, obsolete secondary-active terms |
| Positive control `^name: methylammonium transmembrane transporter activity$` | 1 hit (GO:0015200), so the query form works |
| Positive control `RHEA:29463` | 3 hits (GO:0005267, GO:0015079, GO:0022819) |
| `^id: GO:0008519$` stanza | `alt_id: GO:0015251` and `alt_id: GO:0051739`, the two secondary ids named in the ammonium term request as candidates to revive |

Parent GO:0022857 checked in the snapshot: is_a chain GO:0005215 transporter
activity, GO:0003674 molecular_function; part_of GO:0055085 transmembrane
transport. Nothing wrongly inherited. The inorganic cation grouping term
GO:0022890 is obsolete (replaced_by GO:0022857), and NH4+ is polyatomic, so the
monoatomic cation terms do not apply. ChEBI: ammonium CHEBI:28938 is an onium
cation and a monovalent inorganic cation; the "ammonia transmembrane
transporter activity" synonym on GO:0008519 names the neutral species and
should not move to the new term.

Cellular component: this change makes no new CC judgement; the existing
plasma membrane (GO:0005886) and acetylcholine-gated channel complex
(GO:0005892) rows, accepted earlier, stand. No row, core function or
reference other than the new PMID:11062476 entry changed in CHRNA7.

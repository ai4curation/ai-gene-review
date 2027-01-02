# PANX3 (human, UniProtKB:Q96QZ0) — research notes

Curation session: December 2026. Branch `human-no-exp-go-batch7`.
Scope: this gene was selected because **no GOA row on Q96QZ0 carries a positive experimental
evidence code** — all 24 rows are IBA, IEA or ISS (see `PANX3-goa.tsv`).

## 1. The protein

- 392 aa, 44 683 Da, read off the SQ line of `PANX3-uniprot.txt`
  (`SQ   SEQUENCE   392 AA;  44683 MW;`). PMID:38580658 states the same length
  ("the shortest among the three isoforms with a length of 392 residues").
- Four transmembrane helices (FT TRANSMEM 40..60, 114..134, 216..236, 268..288), cytoplasmic
  N- and C-termini, two extracellular loops, one N-glycosylation site at Asn71 in the first
  extracellular loop (FT CARBOHYD 71).
- `DR PANTHER; PTHR15759; PANNEXIN` and subfamily `PTHR15759:SF3; PANNEXIN-3`.
  `interpro/panther/PTHR15759/PTHR15759-entries.csv` (a *representative-entry subset*, not a
  PAINT extract) places human Q96QZ0, mouse Q8CEG0 and rat P60572 in `PTHR15759:SF3`
  "PANNEXIN-1"/"PANNEXIN-3" rows, with PANX1 in SF5 and PANX2 in SF7. That is a lead on
  orthology, not proof.
- UniProt protein existence `PE 1: Evidence at protein level`, from recombinant cryo-EM
  structures and proteomics, not from a function assay. `DR HPA; ENSG00000154143; Not detected.`
  — Human Protein Atlas does not detect the protein in its tissue panel, which is worth
  remembering before treating any human in-tissue localisation claim as established.
- Fifteen PDB entries (7XL6, 8WZA, 9JCC …), all cryo-EM of the full-length human protein with
  7 chains (A/B/C/D/E/F/G), i.e. a homoheptamer. UniProt records
  `CC -!- SUBUNIT: Homoheptameric. {ECO:0000269|Ref.2, ECO:0007744|PDB:7XL6}.`

## 2. What is actually known, and in which species

### 2a. Human experimental evidence (the new material in this review)

Three papers assay the **human** protein. None of them has been curated into GOA.

- **PMID:38580658** (Nat Commun 2024, Mim/Mishra lab). Methods state the construct explicitly:
  "Full-length human PANX1 (UniprotID-Q96RD7) and PANX3 (UniprotID-Q96QZ0) were synthesized by
  Geneart (Invitrogen)." Cryo-EM structure of human PANX3 at 3.9 Å, heptameric, with
  "The human PANX3's pore is lined by two residues, I74 and R75, with a width of 13.2 Å at the
  narrowest point created by I74 (Fig. 2b)." Whole-cell patch clamp in HEK293:
  "We could observe outward rectifying currents similar to PANX1 as it responds to positive
  voltage but has a lower affinity for ATP-γS and is observed with the widest pore of 13.2 Å
  among the three isoforms suggesting that PANX3 is in a conformation with an open pore".
  The same paper carries the field's main caveat verbatim: "Multiple attempts to observe PANX3
  channel activity in different cellular contexts have been unsuccessful".
- **PMID:39721314** (BBRC 2025, abstract only in the cache; `full_text_available: false`).
  Independent cryo-EM of human PANX3 at 2.9–3.2 Å: "The PANX3 channel is heptameric and forms a
  transmembrane pore along the central symmetric axis."
- **PMID:42127103** (PNAS 2026). The first germline human *PANX3* mutation, p.Arg24His,
  segregating with erosive hand osteoarthritis in a dominant pedigree. Functional work on the
  human protein: WT and R24H both traffic to the surface
  ("Localization of WT and R24H PANX3 was predominantly at the cell surface …"), and WT human
  PANX3 supports mechanically stimulated TO-PRO-3 uptake that the mutant loses —
  "WT PANX3-expressing cells show increased dye uptake compared to R24H-expressing and
  WT+R24H-expressing (half concentration each) cells, which are comparable to nontransfected
  (NT) controls". TO-PRO-3 is a ~670 Da dye, so this is wide-pore permeation, not ion
  selectivity. Their human ATP-release assay was uninformative because the host line expresses
  endogenous PANX1 ("Although stretch significantly increased ATP release, WT and MT channels
  did not differ").

So: for the human protein we now have **surface localisation, an outward-rectifying CBX-sensitive
current, wide-pore dye permeation, and a heptameric open-pore structure**. We do *not* have human
evidence for ATP permeation, for the ER Ca²⁺-channel pool, or for any process.

### 2b. Mouse/rat evidence (the basis of every ISS and IEA row)

- **PMID:21690309** (Ishikawa et al. 2011, J Cell Biol, mouse) is the paper behind essentially the
  whole curated record: QuickGO shows mouse Q8CEG0 carrying GO:0005262 (IDA), GO:0055077 (IDA),
  GO:0005789 (IDA), GO:0005921 (IDA), GO:0005886 (EXP) and GO:0001649 (IDA) all from this one
  PMID, assigned by UniProt. It reports, in C2C12 osteoprogenitors and primary calvarial cells:
  - localisation — "In differentiating C2C12 cells, Panx3 was localized to the plasma membrane and
    within cell–cell contact areas, as well as diffusely in the cytosol"; and for the ER,
    "Calnexin, an ER marker, was colocalized with Panx3, which suggests that Panx3 is localized in
    the ER (Fig. 1 C, f)" with "Quantitative analysis revealed that 60% of the Panx3 protein was
    colocalized with calnexin, whereas 90% of calnexin was colocalized with Panx3";
  - an ER Ca²⁺ channel — "[Ca2+]i was approximately twofold higher in Panx3-overexpressing C2C12
    and calvarial cells than in control cells. This suggests that Panx3 may act as an ER Ca2+
    channel." The evidence is Fura-2 imaging in Ca²⁺-free medium plus a pharmacological
    dissection (2-APB, U-73122, thapsigargin, IP3R3 siRNA, PPADS, suramin) that separates it from
    IP3R. There is no single-channel recording and no direct ER flux measurement;
  - ATP release — "The extracellular ATP level was approximately twofold higher in
    Panx3-expressing cells than in control cells" and "These results indicated that Panx3 caused
    the release of intracellular ATP into the extracellular space though the hemichannel" [sic];
  - osteoblast differentiation — "Panx3 overexpression also promoted ALP activity and
    mineralization, whereas suppression of endogenous Panx3 by shPanx3 inhibited these processes";
  - gap junctions — "These results indicated that Panx3 can function as a gap junction and
    propagate Ca2+ waves from cell to cell, and that this activity also promotes osteoblast
    differentiation." The Ca²⁺-wave assay is carbenoxolone-sensitive and apyrase-insensitive.
- **PMID:20404334** (Iwamoto et al. 2010, JBC, mouse; abstract only). Chondrocytes:
  "Panx3-transfected ATDC5 cells reduced parathyroid hormone-induced cell proliferation and
  promoted the release of ATP into the extracellular space, possibly by action of Panx3 as a
  hemichannel."
- **PMID:42835090** (Front Physiol 2026, mouse MC3T3-E1, endogenous protein, siRNA + rescue):
  "Extracellular ATP levels were reduced in Panx3 knockdown MC3T3-E1 cells following 7 days of
  osteogenic differentiation. Importantly, Panx3 overexpression significantly rescued the
  reduction in ATP release from Panx3-knockdown cells (Figure 2I), demonstrating that Panx3
  positively regulates ATP release during osteoblast differentiation." This is the strongest
  ATP-release evidence because it is loss-of-function on the endogenous protein with rescue.
- **PMID:31822768** (Sci Rep 2019, mouse): Ser68 phosphorylation gates the ER Ca²⁺ channel
  specifically — from the Results, "The Ser68Ala mutation inhibited Panx3-mediated Ca2+ efflux
  (Fig. 5A). The other functions of Panx3, such as ATP release from the hemichannel and Ca2+
  propagation of gap junction activity, were not affected by Ser68Ala". Same laboratory lineage as
  PMID:21690309, and the ER readout is again cytosolic Ca²⁺ on ATP stimulation, not a measured flux.
- **PMID:17925379** (Penuela et al. 2007, J Cell Sci; abstract only) is the decisive negative on
  intercellular channels: "functional assays in cultured cells transiently expressing Panx1 and
  Panx3 were incapable of forming intercellular channels, but assembled into functional cell
  surface channels" and the authors conclude the pannexins "probably play an important biological
  role as single membrane channels". The same abstract establishes glycosylation:
  "both Panx1 (approximately 41-48 kD species) and Panx3 (approximately 43 kD) were glycosylated,
  whereas N-linked glycosylation-defective mutants exhibited a decreased ability to be transported
  to the cell surface". **The abstract does not state the species of the constructs**, so this
  note does not assign one (the tissue survey in the same paper is murine).
- **PMID:17715132** (Boassa et al. 2007, JBC, rat Panx1) is the paper that grounds the
  `NOT|enables GO:0055077` row: "The glycosylation of Pannexin1 at its extracellular surface makes
  it unlikely that two oligomers could dock to form an intercellular channel."
- **PMID:20086016** (Bhalla-Gehi et al. 2010, JBC; abstract only) is the MGI IDA source for
  mouse Panx3 plasma membrane: Panx1 and Panx3 reach the surface through COPII vesicles and
  "their ultimate cell surface residency appears to be independent of cell contacts" — a second
  observation that cuts against a junctional pool.

### 2c. Rodent physiology (process context, all in vivo work is rodent)

- **PMID:31202927** (Bone 2019): osteoblast-specific (Runx2-Cre) *Panx3* deletion gives no
  histomorphometric phenotype at 24 weeks; ubiquitous deletion delays endochondral ossification
  in neonates only, with compensatory *Panx1* induction; newborn knockouts are hypoglycaemic.
  "Our findings demonstrate that Panx3 expression in osteoblasts is not required for postnatal
  bone remodeling". This is the main reason the osteoblast-differentiation rows are kept as
  non-core here rather than accepted as the gene's core process.
- **PMID:36813158** (J Invest Dermatol 2023, global KO): skin architecture, E-cadherin
  stabilisation, Wnt signalling, keratinocyte adhesion and barrier function; notably
  "increased inflammatory signaling in the KO epidermis" — the *opposite* sign to a positive
  regulator of interleukin-1 production.
- **PMID:41857514** (Mol Med 2026): *Panx3*-deficient mice have impaired fracture healing,
  dysregulated inflammation, fewer type-H vessels, and raised serum C1QTNF3 with neonatal
  hypoglycaemia.
- **PMID:38289985** (Sci Signal 2024): a **channel-independent** role — Golgi-localised Panx3
  binds and stabilises Bcl6 in endothelium; endothelial *Panx3* knockouts are hypertensive, and in
  the Results, "Mesenteric arteries exhibited no change in intracellular or stimulated release of
  ATP (Fig. 4, A and B), suggesting that Panx3 may not contribute to endothelial purinergic
  signaling." Two things follow. First, a Golgi pool is reported that GOA does not carry;
  it rests on one paper in one tissue and is left out of the annotations here (recorded instead as
  a suggested question). Second, the absence of a Ca²⁺-handling change in that tissue is a
  context-specific negative; it does not refute the osteoblast ER-Ca²⁺ data, but it is part of why
  GO:0005262 is kept non-core.
- Rodent disease models not used for any verdict here, listed for completeness: knee OA and IVD
  degeneration after forced running (PMID:38499500), aged-KO osteoarthritis (PMID:40386290),
  IVD hypertrophic response (PMID:33499145), TMJ OA via P2X7 (PMID:37021698 — note the direction
  there is IL-1β *driving* Panx3-mediated ATP release, not the reverse), OSCC ferroptosis
  (PMID:40441467), cutaneous SCC (PMID:39560179), plasma-cell survival via P2X4
  (PMID:38772961).

## 3. Reading of the GOA record

24 rows, 0 experimental. Donor and node identifiers were resolved rather than assumed:

| WITH/FROM id | resolved to | how |
|---|---|---|
| UniProtKB:Q8CEG0 | mouse Panx3 | `PTHR15759-entries.csv`; EBI proteins API gives `MGI:1918881` |
| UniProtKB:Q96RD7 / Q96RD6 | human PANX1 / PANX2 | `PTHR15759-entries.csv` |
| UniProtKB:P60570 / P60572 | rat Panx1 / Panx3 | `PTHR15759-entries.csv`; RGD 735204 / 735137 |
| MGI:1860055 / 1890615 / 1918881 | mouse Panx1 / Panx2 / Panx3 | EBI proteins API MGI cross-refs of Q9JIP4 / Q6IMP4 / Q8CEG0 |
| RGD:735204 / 735191 / 735137 | rat Panx1 / Panx2 / Panx3 | EBI proteins API RGD cross-refs of P60570 / P60571 / P60572 |
| ZFIN:ZDB-GENE-040426-766, ZDB-GENE-070705-192 | two zebrafish pannexin genes | not resolved to symbols here; left unnamed rather than guessed |

### 3a. The duplicated ER-membrane ISS row

GOA carries **two** `located_in GO:0005789 ISS GO_REF:0000024 UniProtKB:Q8CEG0` rows, dated
20251027 and 20231214; QuickGO confirms `('GO:0005789', 'ISS', 'located_in') 2` for Q96QZ0. The
seeding step collapsed them into one row in the stub, and this review keeps one row and says so in
its `reason`. No duplicate defect is filed: the donor itself carries GO:0005789 twice (IDA from
PMID:21690309 and IEA from UniProtKB-SubCell SL-0097), so this is one transfer per donor
annotation, which the repo treats as normal practice rather than a curator error. The pattern is
not perfectly consistent — the donor carries GO:0005886 three times (IDA, EXP, IEA) but only one
plasma-membrane ISS reached the human entry — so the explanation is offered as the likely one, not
as certain.

### 3b. The GO:0055077 contradiction

UniProt asserts both of these on Q96QZ0, from the same GO_REF:

- `enables GO:0055077` ISS from Q8CEG0 (20231214), tracing to the mouse IDA in PMID:21690309;
- `NOT|enables GO:0055077` ISS from P60570 (20191125), tracing to rat Panx1's
  `NOT|enables GO:0055077 IDA PMID:17715132` (verified in QuickGO: 1 hit, assigned by UniProt).

Mouse Q8CEG0 carries the identical contradictory pair. This review resolves it in favour of the
negative, because (i) Penuela et al. tested Panx3 itself and found no intercellular channels while
confirming functional single-membrane channels, (ii) the mechanistic reason given for the negative —
extracellular-loop glycosylation blocking docking — is a property PANX3 demonstrably shares
(Asn71 in `PANX3-uniprot.txt`; glycosylated Gly1/Gly2 species confirmed on the *human* protein by
PNGase F/EndoH in PMID:42127103), and (iii) the field's framing, including the structural paper,
is that pannexins "remain as single-membrane channels".

The positive row is therefore **REMOVE**d. The first draft of this review marked it as an
over-annotation, on the reasoning that PANX3 really does form a large-pore single-membrane channel
and really does sit at cell–cell contact areas, and that only the docked-gap-junction reading — the
part GO:0055077 and GO:0005921 add over GO:0022829 — is unsupported. That reasoning still holds for
the two GO:0005921 rows, which stay `MARK_AS_OVER_ANNOTATED`, but it will not do here, because this
term has an accepted `NOT|enables` row beside it. `docs/action_consistency.md`, "NOT annotations",
requires the review to **decide** a positive/NOT contradiction by REMOVE or UNDECIDED on one side,
or to record a per-annotation `consistency_exception`; `MARK_AS_OVER_ANNOTATED` is none of those,
and it is incoherent beside the accepted negative — it holds the claim to be "not entirely wrong"
while the NOT row holds it to be false. (It escaped the warning only because the action is absent
from that rule's `action_2` list, which is a gap in the table rather than a licence.) The same page
records REMOVE-the-positive/keep-the-NOT as the consistent pairing. Nothing is lost: the blockable
large-pore conduit is retained on the GO:0022829 row and in the proposed ATP-transport rows. The donor of the NOT row
does carry the negated term, so ISO would fit it as well as ISS; the row is kept as it stands
because the donor is the **paralogue** PANX1, which is the point worth recording about it.

### 3c. The InterPro IL-1 row

`IPR039099` (Pannexin, family) maps to GO:0015267, GO:0006812 **and GO:0032732 positive regulation
of interleukin-1 production** (read from the live InterPro API, 2026-12-22). Checks run:

- human PANX1 Q96RD7 carries `GO:0032731 positive regulation of interleukin-1 beta production` by
  **IDA**, PMID:17036048, assigned by BHF-UCL (QuickGO, assignedBy field read directly);
- for PANX3 orthologues the only IL-1 row anywhere is the same InterPro IEA: Q96QZ0, Q8CEG0 and
  P60572 each return exactly 1 hit for GO:0032732 and 1 for GO:0032732-with-descendants, and that
  hit is `IEA GO_REF:0000002` in every case. No experimental IL-1 annotation exists on any Panx3.

So a PANX1-specific IL-1β result has been generalised to IL-1 and applied to the whole pannexin
family, including the two isoforms it was never shown for. Filed as a source defect against
InterPro with `cause: OVER_PROPAGATION`. The row is removed rather than kept, and the rodent data
point the other way in skin (PMID:36813158, increased inflammatory signalling in the knockout).

### 3d. The donor-less structural-molecule row

`enables GO:0005198 structural molecule activity ISS GO_REF:0000024` carries **no WITH/FROM at
all** on Q96QZ0, and the only candidate donor, mouse Q8CEG0, carries the same term by an equally
donor-less ISS. There is therefore no experimental ground anywhere in the chain. On top of that the
term's definition ("The action of a molecule that contributes to the structural integrity of a
complex") is not what this protein is for: PANX3's activity is the conduit, and every subunit of
every oligomer trivially satisfies a structural-integrity reading. Removed here, with a `CHECK`
query to UniProt rather than a deletion request, because the judgement that the term is wrong is
not mechanical even though the missing donor is.

### 3e. Term granularity

Ancestry checked in QuickGO (`/ontology/go/terms/<id>/ancestors?relations=is_a,part_of`), not from
`cache/go/terms.csv`, which is stale in this checkout:

- GO:0015267 channel activity is an **ancestor** of GO:0022829, which the gene asserts (IBA) →
  the InterPro channel-activity row is too general.
- GO:0006812 monoatomic cation transport and GO:0055085 transmembrane transport are both
  **ancestors** of GO:0070588 calcium ion transmembrane transport, which the gene asserts (IEA,
  GO_REF:0000108) → both are too general.
- GO:0055077 is a **descendant** of GO:0022829 (so the hemichannel term is the specific one, and
  GO:0022829 is not too general relative to it).
- GO:0007267 cell-cell signaling has no asserted descendant on this gene, so it is kept as
  non-core rather than called too general. GO:1904669 ATP export is **not** a descendant of
  GO:0007267 (its ancestors are the transport branch), checked rather than assumed.
- Every term id used in this review was confirmed non-obsolete: the authored ones (GO:0005347,
  GO:1904669, GO:0022829, GO:0005886) via the OLS MCP, the GOA ones via QuickGO.

## 4. The two proposed new annotations

GOA records no ATP-transport term for PANX3 in any species, although ATP permeation is the single
most-reported property of the protein and UniProt already asserts the reaction.

- **Comparator check (positive).** Human PANX1 Q96RD7 carries `GO:0005347 ATP transmembrane
  transporter activity` **IDA** and `GO:0015867 ATP transport` **IDA**, both from PMID:15304325
  ("Pannexin membrane channels are mechanosensitive conduits for ATP"); mouse Q9JIP4 and rat
  P60570 carry both by ISS/ISO/IEA. The query returns positives (GO:0005347 has 23 859
  annotations, GO:0015867 50 975, GO:1904669 2 374, all descendant-inclusive counts from QuickGO,
  read 2026-12-22), so the zero on PANX3 is a real absence and not a malformed query.
- **Absence verified both ways.** Q96QZ0, Q8CEG0 and P60572 each return 0 for GO:0005347,
  GO:0015867 and GO:1904669 with `goUsage=exact` **and** with `goUsage=descendants`.
- **Participation test.** The channel is the conduit: ATP leaves through the pore. PANX3 does the
  work of the export step, it is not merely necessary for someone else's.
- **UniProt has already made the molecular claim** without a GO row behind it:
  `CC -!- CATALYTIC ACTIVITY: Reaction=ATP(in) = ATP(out); Xref=Rhea:RHEA:75687,` with
  `Evidence={ECO:0000250|UniProtKB:Q8CEG0}`.

Proposed: `GO:0005347` (enables, ISS) and `GO:1904669 ATP export` (involved_in, ISS), donor
UniProtKB:Q8CEG0 in both. ISS, not ISO: the donor does **not** itself carry either term (checked
above), so these record a curator's inference from the donor's experimental data rather than the
transfer of an existing donor annotation. GO:1904669 was chosen over PANX1's GO:0015867 because
the direction is established (release into the extracellular space) and GO:1904669 is its
descendant; both are not asserted.

**The orthologue's missing rows are a curation gap worth reporting separately**: mouse Panx3
Q8CEG0 has the ATP-release IDA data of PMID:21690309 and PMID:42835090 and still carries no
ATP-transport term.

### Rejected candidates

- `GO:0051260 protein homooligomerization` — the human heptamer is as well established as anything
  about this protein (three independent cryo-EM studies, seven chains in every PDB entry,
  `CC SUBUNIT: Homoheptameric` with ECO:0000269). **Not proposed**: the comparator check comes back
  negative in a way that reads as a convention, not an oversight. Human PANX1, PANX2, mouse Panx1,
  mouse Panx3 and connexin-43 (P17302) all return 0 for GO:0051260, while the term itself has
  89 498 annotations, so the query can return positives. GO curators do not appear to annotate
  channel-subunit self-assembly this way.
- `GO:0005794 Golgi apparatus` — one paper, one tissue, channel-independent (PMID:38289985).
  Recorded as a question instead.
- A mechanosensitivity term — "mechanically stimulated" dye uptake in PMID:42127103 describes the
  assay's stimulus, and the paper cites mechanosensitivity to prior work rather than measuring a
  stimulus-response relation for PANX3. Left out.
- A `positive regulation of osteoblast differentiation` (GO:0045669) swap for GO:0001649 —
  arguable, but PANX3 acts inside the differentiating osteoblast lineage rather than on it from
  outside, and the conditional-knockout result (PMID:31202927) makes the in vivo
  osteoblast-autonomous claim the weaker half of the story, so the existing term is kept and
  marked non-core.

## 5. Sources that could not be consulted

- **PANTHER.** `data.pantherdb.org` is blocked in this environment, so no `PANX3-phylo.yaml` was
  generated and node PTN000405776 could not be inspected. `interpro/panther/PTHR15759/` holds only
  `PTHR15759-entries.csv` (10 representative proteins) and `PTHR15759-metadata.yaml`; **there is
  no `PTHR15759-paint.tsv`**, so no PAINT seed list could be compared with the GOA WITH/FROM
  columns. No verdict in this review overrules an IBA node; the two IBA rows that are not accepted
  are judged on term granularity, not on node placement.
- **Reactome.** The gene has no Reactome reference in GOA, so there is no Reactome row to judge.
  Of the four ids in the Affinage record, `reactome/R-HSA-1266738.md` and `reactome/R-HSA-162582.md`
  are cached but hold only top-level pathway summaries with no participant list, and neither names
  PANX3; `R-HSA-5357801` and `R-HSA-1430728` have no cached file. Membership therefore could not be
  checked either way and nothing is quoted from them.
- **Full text** of PMID:17925379, PMID:20404334, PMID:20086016, PMID:31202927, PMID:36813158 and
  PMID:39721314 is not in `publications/` (`full_text_available: false` in each); quotes from those
  six are from the cached abstract, and every other quote in the review comes from cached full
  text, which was checked for the flag before the quote was chosen.

## 6. Assessment of the Affinage record

`PANX3-deep-research-affinage.md` (run 2026-06-10) is accurate about what it covers and
usefully current on the rodent phenotype literature — its eight dated findings match the abstracts
I read, it does not overstate the retracted miR-367 paper (PMID:30556206, independently confirmed
as retracted in Europe PMC, retraction notice PMID:34288077), and its channel sentence is fair.
Two things are wrong with it, both filed as structured source defects on the rows they bear on:

1. **It omits the literature that grounds the curated record.** Ishikawa et al. 2011
   (PMID:21690309) and Iwamoto et al. 2010 (PMID:20404334) are the experimental basis of UniProt's
   FUNCTION line and of every ISS row on this entry, and neither appears among its eight
   citations; nor do the human cryo-EM structures (PMID:38580658, PMID:39721314) or the
   channel-independent Bcl6 work (PMID:38289985). A reader of the record alone would not know
   where the ER Ca²⁺-channel claim comes from.
2. **Its molecular grounding is wrong.** The mechanism profile gives `GO:0140104 molecular carrier
   activity`, whose definition is "Directly binding to a specific ion or molecule and delivering it
   either to an acceptor molecule or to a specific location" — a carrier, which is the opposite of
   how a large-pore channel works — alongside the uninformative `GO:0005215 transporter activity`.
   The supported term is GO:0022829.

Two further limitations are recorded in `reference_review` rather than as defects, because they are
imprecision rather than false statements: the record nowhere states the **species** of an
experimental system, although seven of its eight findings are mouse and its lead sentence reads as
though the channel properties were established for the human protein; and its Reactome grounding is
four top-level pathways that carry no mechanistic content at that granularity.

## 7. Open questions

1. Does human PANX3 conduct ATP? Every ATP-release measurement is rodent; the one human attempt
   (PMID:42127103) was swamped by endogenous PANX1. A PANX1-null host line would settle it.
2. Is the ER Ca²⁺-channel pool real outside the Yamada-lab systems? It rests on overexpression
   plus pharmacology, PMID:38580658 reports repeated failures to see PANX3 channel activity in
   other contexts, and endothelial knockouts show no Ca²⁺-handling change (PMID:38289985).
3. Is the Golgi pool (PMID:38289985) general or endothelium-specific, and is the Bcl6 interaction
   conserved in human PANX3?
4. Does p.Arg24His alter the structure at the N-terminal region resolved in 8WZA (HELIX 3..10),
   and does it change ATP permeation as well as dye uptake?
5. Why does global but not osteoblast-specific deletion affect the neonatal skeleton — which cell
   type is the relevant one (PMID:31202927)?

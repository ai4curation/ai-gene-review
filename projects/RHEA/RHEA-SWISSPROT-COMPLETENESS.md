---
title: "RHEA -> GO completeness for Swiss-Prot reactions, and consistency with native GO"
---

# RHEA → GO completeness for Swiss-Prot reactions

**Parent project:** [RHEA.md](../RHEA.md)

**Goal.** Every RHEA reaction used in at least one Swiss-Prot catalytic-activity annotation gets a
predicated mapping in GO: an `xref: RHEA:n {source="skos:exactMatch"}` (GO term equals the reaction)
or `{source="skos:narrowMatch"}` (the reaction is narrower than the GO term, so GO is the broader term).
A `skos:broadMatch` xref (GO term narrower than the reaction) does not count. In parallel, for every
reaction that is already mapped, we check whether the Swiss-Prot entries carrying it agree with their
native GO molecular-function annotations.

The mappings live in GO itself: `rhea2go` is generated from the RHEA xrefs on GO terms in
`go-edit.obo`. So coverage is measured against `go-edit.obo` at go-ontology HEAD (`3ce60f4`,
2026-11-04), not against the last `rhea2go` release.

## Coverage (go-ontology HEAD, 2026-11-04)

The unit is the RHEA **master** (undirected) id. Every Swiss-Prot catalytic-activity row carries
the master id; about one in five also carries a directional id. A master counts as covered only by
an xref on the master itself. An xref on a directional child (for example `RHEA:57722` ATP synthesis)
does not cover the undirected master that most entries carry.

| Status | Reactions | Swiss-Prot entry–reaction pairs |
|---|---:|---:|
| `exactMatch` on the master | 3,734 | 219,937 |
| `narrowMatch` on the master (GO broader) | 2,782 | 37,741 |
| **unmapped** | **7,610** | **71,604** |
| only `broadMatch` (GO narrower), needs a broader call | 30 | 3,128 |
| xref with no predicate | 5 | 248 |
| only directional children mapped | 2 | 2,155 |
| **total** | **14,163** | |

So **46% of Swiss-Prot-used reactions are covered** and **7,647 need a call**. 144 of them already
have a curated proposal in [`rhea2go.sssom.yaml`](rhea2go.sssom.yaml) that has not been taken
into GO.

**Update (go-ontology HEAD, 2026-11-23):** 3,742 exact and 2,814 GO-broader, so 6,556 covered
(46%); 7,575 unmapped; 30 with only a GO-narrower xref; 2 directional-only. The 5 xrefs with no
predicate were typed upstream (go-ontology 32888), and the 5 staged rows they matched were dropped
from the SSSOM file. Current numbers are in
[`completeness/coverage_summary.txt`](completeness/coverage_summary.txt).

### Shape of the unmapped set

- **Size:** 2,773 reactions are on a single Swiss-Prot entry, and 325 are on more than 20.
  The largest are `RHEA:46608` (protein threonine phosphorylation, 3,735 entries; GO has no
  threonine-only kinase term, so it needs `narrowMatch` to GO:0004674), the complex I / NDH
  quinone reductases `RHEA:57888`, `RHEA:42608` and `RHEA:42612` (about 1,700–2,900 each), and
  `RHEA:54728` acetyl-CoA carboxylase carboxyltransferase (980).
- **Kind:** 5,530 small-molecule reactions, 1,141 transport reactions, 939 macromolecule
  (protein/RNA/DNA/ACP) reactions.
- **EC:** 5,451 have no EC number, so the EC bridge does not reach them.

### Candidate tiers for unmapped reactions

[`completeness/unmapped_candidates.tsv`](completeness/unmapped_candidates.tsv) lists every reaction
that needs a call, with the candidates from each tier:

| Tier | Rule | Reactions |
|---|---|---:|
| `A_rhea_parent` | A RHEA `is_a` ancestor reaction is mapped, so `narrowMatch` to its GO term | 34 |
| `B_ec_exact` | Single EC, the EC has only this reaction, and GO has the EC as `exactMatch`: candidate `exactMatch` | 12 |
| `B_ec` | Full EC mapped in GO, but the EC spans several reactions: candidate `narrowMatch` | 209 |
| `C_ec_parent` | Full EC not in GO; nearest EC sub-subclass in GO (usually a class term such as GO:0016838): candidate `narrowMatch` | 1,930 |
| `E_noec` | No EC: needs chemistry-aware judgement | 5,460 |
| `defmatch` column | RHEA equation equals a GO definition equation, meaning the GO term exists but the xref is missing | 14 |
| `native_cand` column | Most specific catalytic/transporter term shared by at least 60% of the carrying entries' non-circular MF annotations | 6,850 have one |

The `native_cand` column is a hint, not a mapping. Spot checks show it often names the enzyme's
*other* activity: a fatty-acid transport reaction on FATPs gets "long-chain fatty acid-CoA ligase",
and a side reaction of PPC decarboxylase gets the main activity. Every row still needs a check that
the GO definition subsumes the reaction's participants.

## Progress (staged in rhea2go.sssom.yaml)

| Batch | Scope | Reactions | Notes |
|---|---|---:|---|
| 9 | edge cases: untyped, broadMatch-only, directional-only | 37 | includes 3 predicate corrections |
| 10 | top 200 unmapped by Swiss-Prot entry count | 200 | 80 also flagged `NoTermFound` (new-term proposals); partial reactions mapped by their own chemistry |

**`none` versus `broad`.** A batch row is `none` (it also writes a `sssom:NoTermFound` row, plus a
`broadMatch` to the best broader term when one exists) whenever we judge that GO should have a
specific term for the reaction. A `broad` row whose comment notes that no more specific term exists
means the broader term is judged adequate, for example a generic rRNA (uridine-C5-)-methyltransferase
for a position-specific reaction. 107 staged reactions carry a `NoTermFound` row.

With the staged rows counted ([`projected_coverage.py`](completeness/projected_coverage.py), run
separately from `run_all.sh` because it also needs the SSSOM path), on go-ontology HEAD 2026-11-23:

| | Reactions | Entry–reaction pairs |
|---|---:|---:|
| covered in GO | 6,556 | 258,486 |
| staged here | 347 | 47,454 |
| still open | 7,260 | 28,873 |

"Staged" counts any staged exact or broad row to a GO id, including the few whose only GO target is
a transport root (`GO:0005215`, `GO:0022857`); those reactions also carry a `NoTermFound` row.

The open set is a long tail averaging about 4 entries per reaction. Problems found in GO and
in the mappings that feed it are recorded in [`completeness/GO-FOLLOWUPS.md`](completeness/GO-FOLLOWUPS.md).

**Delivery policy (project lead, 2026-11-23):** no further issues or PRs go to the go-ontology
tracker from this project. Mappings are staged in [`rhea2go.sssom.yaml`](rhea2go.sssom.yaml) and
backed by gene reviews in this repository; the rules below describe how a staged mapping is backed,
and applied to the two GO PRs already opened (go-ontology 32884, closed, and go-ontology 32998).

**Rules for backing a mapping** (set by the project lead, 2026-11-05, for GO PRs, after
go-ontology 32884
was closed as too large):

1. **Small PRs.** One coherent unit a reviewer can check in a sitting: one reaction family,
   one corrected term, or a handful of xrefs.
2. **The PR description carries the evidence.** For each RHEA xref: the reaction equation
   (a reaction figure or rendered equation where possible), the GO definition it is
   compared with, and why the predicate is exact or narrow.
3. **Backed by gene reviews.** Every mapping in a PR is backed by a merged or open
   ai-gene-review review of at least one Swiss-Prot enzyme carrying the reaction, linked
   from the PR.

Staged batches 9 and 10 stay here, and are being backed by gene reviews row by row.

**Partial-reaction policy.** A half-reaction of a multi-step enzyme gets the GO term that describes
its own chemistry (often a class term), never `broadMatch` to the overall activity, which would be
a part-of claim rather than is-a. Such rows have comments starting with `PARTIAL REACTION:`, so the
policy can be revisited in one pass.

## When the carriers of a reaction do not share a function

Three of the 107 `NoTermFound` reactions are undirected transport reactions, `X(in) = X(out)`, and
looking for a Swiss-Prot entry to back a term request showed that the entries carrying them do not
do one thing. Rhea defines the reaction; UniProt curators choose which entries carry it as a
`CATALYTIC ACTIVITY`. Both practices show up here, and both differ from GO's, which annotates the
function a protein evolved for rather than every species shown to cross a membrane with its help.

Carriers below are the reviewed UniProtKB entries returned by
`https://rest.uniprot.org/uniprotkb/search?query=rhea:<id>+AND+reviewed:true` on 2026-12-20,
grouped by gene.

| Reaction | Reviewed carriers | What they actually do |
|---|---:|---|
| RHEA:28747 `NH4(+)(in) = NH4(+)(out)` | 88 | Rh-family ammonium transporters (RHAG, RHBG, RHCG; 27 entries) and aquaporins AQP6, AQP8, AQP9 move ammonia/ammonium as a function. The rest are channels whose permeant-species list includes NH4+: CHRNA7, CNGA1-4, CNGB1, CNGB3, HCN2, KCNK1, and the paracellular pores CLDN10 and CLDN15. |
| RHEA:75347 `thiocyanate(in) = thiocyanate(out)` | 36 | Every carrier is an anion channel or anion conductance through which SCN- passes: CLCN1, CLCN2, CLIC1, CLIC4, SLC26A7 (described as an anion channel), CLDN17, and the uncoupled anion conductance of the amino-acid exchangers SLC1A4 and SLC1A5. |
| RHEA:39747 `cholesterol(in) = cholesterol(out)` | 76 | Three activities GO keeps apart: intermembrane transfer (human/STAR, STARD3, STARD4, NPC2, GRAMD1B/Aster-B, PDZD8; GO:0120020 cholesterol transfer activity), scrambling between leaflets (TMEM41B, VMP1; the VMP1 review uses GO:0017128 phospholipid scramblase activity), and movement into or through a membrane by NPC1, NPC1L1 and the patched proteins (the PTCH1 review uses GO:0140303 intramembrane lipid carrier activity). |

**Channel permeant species: UniProt annotates the experiment.** The CHRNA7 NH4+ row sits in a run of
permeant-species rows from one channel-permeability study:

```
CC       Reaction=NH4(+)(in) = NH4(+)(out); Xref=Rhea:RHEA:28747,
CC         ChEBI:CHEBI:28938; Evidence={ECO:0000269|PubMed:33735609};
CC   -!- CATALYTIC ACTIVITY:
CC       Reaction=L-arginine(in) = L-arginine(out); Xref=Rhea:RHEA:32143,
```

followed by guanidine; the CNGA1 and HCN2 rows are propagated `By similarity` (ECO:0000250). The
SLC1A4 thiocyanate row (`Evidence={ECO:0000269|PubMed:8910405}`) records what UniProt's own FUNCTION
text calls an "uncoupled channel-like anion conductance with a preference SCN(-) > NO3(-) > I(-) >
Cl(-)", in a sodium-coupled neutral amino acid exchanger. These are accurate records of measured
permeation, so they are a difference in practice rather than errors. GO describes the same
proteins by channel class (the SLC1A4 review keeps chloride channel activity for the conductance)
and does not give a ligand-gated cation channel an ammonium transporter function. The consequence
for mapping: if RHEA:28747 were `exactMatch` to a new "ammonium transmembrane transporter activity"
term, every annotation pipeline that projects Rhea to GO would give that function to nicotinic
receptors, CNG channels and claudins.

**Cholesterol: one Rhea reaction for three activities.** Rhea's page for RHEA:39747 cites
intermembrane-transfer papers (NPC2, Sec14/CRAL-TRIO lipid transfer proteins) alongside NPC1L1
uptake, so the (in)/(out) notation is being used for transfer between membranes as well as across
one. For human/STAR the Rhea row reflects the FUNCTION line "Mediates the transfer of cholesterol from the
outer mitochondrial membrane to the inner mitochondrial membrane", which GO represents as
GO:0120020, already in the human/STAR review. Whether this is deliberate Rhea scope or a misapplied
reaction is a question for Rhea, not something we can settle here.

**What this changes here.**

- Term requests are now recorded for all three, each mapped with `skos:narrowMatch` rather than
  `exactMatch`. The reaction is then one case of the term, and the request does not claim that
  every carrier has the function. The requests are "ammonium transmembrane transporter
  activity" on human/CHRNA7, "thiocyanate transmembrane transporter activity" on human/SLC1A4, and
  "cholesterol intramembrane carrier activity", under GO:0140303 rather than a transmembrane
  transporter term, on human/PTCH1. Neither CHRNA7 nor SLC1A4 gains an annotation from its request
  now. CHRNA7's NH4+ permeation stays a side permeability. SLC1A4 keeps chloride channel activity for
  the conductance, and its review defers a thiocyanate row from the same IDA until GO creates the
  term, since a NEW row cannot carry an NTR id. As an `exactMatch`, any of these would project a substrate-specific function onto
  channels whose permeation is incidental, and, for cholesterol, onto transfer proteins and
  scramblases that do not move it across a membrane. The staged broader rows (GO:0022857,
  GO:0022857, GO:0005215) stay as they are until the reactions are split or scoped.
- RHEA:28747 does have function-bearing carriers, and an Rh-protein review (RHCG or RHBG) would be
  a better backer for the ammonium request than CHRNA7. Such a review is also the right place to
  decide whether the reaction is covered by GO:0008519 ammonium channel activity. GO:0008519 was
  itself named "ammonium transmembrane transporter activity" until GO renamed it and narrowed its
  definition to channels on 2024-05-01 (QuickGO term history). The old name survives as a BROAD
  synonym, so the generic transporter term being requested is in effect what GO:0008519 meant
  before 2024.
- The fourth reaction held back for a decision, RHEA:77711 (heme-protein nitrite reductase), has no
  such problem: its carriers are globins that perform the reaction. It is backed by the human/MB
  (myoglobin) review.

**Feedback worth sending upstream** (not sent; recorded for the project lead):

1. To Rhea: is RHEA:39747 intended to cover intermembrane transfer and leaflet scrambling as well
   as transmembrane movement? If so, child reactions or a scope note would let GO map them to
   GO:0120020, GO:0017128 and a transporter term separately.
2. To UniProt: for channels, a permeant-species row is indistinguishable from a transport function
   once it is a `CATALYTIC ACTIVITY` with a Rhea xref. A qualifier, or keeping such rows in the
   biophysicochemical-properties block, would stop the permeant species from reading as function.

## Consistency of mapped reactions with native GO annotations

For each GO xref RHEA:id → GO term *g* (exactMatch or narrowMatch), and each Swiss-Prot entry whose
catalytic-activity annotation carries that exact RHEA id, the entry is classified by its MF annotations
(UniProt REST, all sources) **excluding the circular ones**: `IEA:RHEA` and `IEA:UniProtKB-EC`, which
are generated from these mappings and the EC bridge. Closure uses go-basic `is_a`
(`releases/2026-07-26`).

| Class | Meaning | Curated sources only | All non-circular sources |
|---|---|---:|---:|
| consistent | has *g* or an `is_a` descendant | 61,147 | 195,752 |
| ancestor_only | only less specific terms in *g*'s lineage | 5,597 | 5,864 |
| disjoint | has catalytic/transporter terms, none in *g*'s lineage | 6,852 | 24,054 |
| none | no catalytic/transporter MF | 184,093 | 32,019 |

**How independent is the agreement?** Over entries with any catalytic or transporter MF, the
all-sources column gives about 87% consistent and the curated-only column about 83%. Only the
curated column is a real test of the mapping. GO rows from UniRule, HAMAP and PIRNR are emitted by
the same rules that attach the catalytic activity, and so the RHEA id, to the entry, so their
agreement counts the same assertion twice.

This consistency check was run on the 2026-11-04 base. Of the 6,518 mappings checked, 1,552 have at least one disjoint entry, and 373 (with at least 3
entries) are majority-disjoint. Thirty-four of those 373 point at `GO:777xxxx` terms that exist only
on go-ontology HEAD. Native annotations cannot use those yet (release lag, not conflict).
Per-mapping detail, with example accessions and the conflicting terms, is in
[`completeness/consistency.tsv`](completeness/consistency.tsv).

### What drives "disjoint"

The most frequent (mapped term, conflicting native term) pairs fall into three classes. Each needs a
different fix.

1. **Partial or component reactions.** UniProt records a half-reaction or coupled reaction whose
   GO mapping is chemically exact, while GO annotates the whole activity:
   - glutaminase half-reaction (`L-glutamine + H2O = L-glutamate + NH4+` → GO:0004359) on CTP
     synthase, GMP synthase and carbamoyl-phosphate synthase (1,921 disjoint entries, most carrying
     GO:0003883 CTP synthase activity);
   - ATP hydrolysis (→ GO:0016887) on RuvB four-way-junction helicase (2,104) and on ABC
     transporters.

   The mapping is right; the comparison needs `has_part`. **Not a conflict.**
2. **Sibling-specificity disagreements.** UniProt's reaction and the native GO term name sibling
   chemistries. **These are the real annotation-review targets:**
   - GuaA: RHEA glutamine-dependent GMP synthase (GO:0003922) vs native GO:0003921
     ammonia-dependent, from InterPro2GO, TreeGrafter and IBA (634);
   - succinyl-CoA ligase GDP-forming (GO:0004776) vs ADP-forming GO:0004775 (514);
   - GatCAB Asn-tRNA(Asn) amidotransferase (GO:0050566) vs Gln-tRNA(Gln) GO:0050567 only (564);
   - carbamoyl-phosphate synthase ammonia (GO:0004087) vs glutamine-hydrolysing GO:0004088 (240);
   - MsrA free L-Met-(S)-oxide reductase (GO:0033744) vs peptide-Met-(S)-oxide GO:0008113 (291);
   - archaeal tRNA-guanine15 transglycosylase (ArcTGT): every entry gets queuine TGT GO:0008479
     (guanine34) from InterPro2GO, an apparent InterPro2GO over-propagation.
3. **Ontology structure.** GO:0106310 protein serine kinase activity is not `is_a` GO:0004674
   protein serine/threonine kinase activity, so 1,409 Ser/Thr kinases look disjoint.

### Suspect mappings in GO (for go-ontology follow-up)

- `RHEA:30783` (D-glyceraldehyde + **NAD+** + H2O = (R)-glycerate + NADH) is `narrowMatch` to
  GO:0043795 glyceraldehyde oxidoreductase activity. That term is EC 1.2.99.8, the generic-acceptor
  (Mo/W) enzyme, while every carrying entry is an NAD-dependent ALDH. A better target is
  GO:0004029 aldehyde dehydrogenase (NAD+) activity.
- The 5 untyped xrefs (`RHEA:83435`, `55132`, `33179`, `69416`, `44884`) need a predicate.
- The 30 masters with only `broadMatch` xrefs need a broader GO call. These are mainly the uniporter
  and channel reactions (`K+(in) = K+(out)` has only channel/uniporter children) and the generic
  phosphomonoester hydrolysis `RHEA:15017`.
- The undirected masters `RHEA:57720` (H+-ATPase/ATP synthase, rotational; 2,150 entries) and
  `RHEA:58156` (Na+ analogue) are mapped only through their directional children.

## Reproduce

```bash
projects/RHEA/completeness/fetch_data.sh .cache/rhea-completeness        # RHEA TSVs, go-basic, UniProt MF GO (~5 min)
projects/RHEA/completeness/run_all.sh ../go-ontology/src/ontology/go-edit.obo .cache/rhea-completeness
```

Scripts: [`coverage.py`](completeness/coverage.py), [`candidates.py`](completeness/candidates.py),
[`defmatch.py`](completeness/defmatch.py), [`native_consensus.py`](completeness/native_consensus.py),
[`consistency.py`](completeness/consistency.py), shared parsing in
[`rheago_lib.py`](completeness/rheago_lib.py).

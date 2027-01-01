# phhB (Q88EH2, PP_4491) — *Pseudomonas putida* KT2440

Working notes for the review. Provenance is given inline; claims without a
citation are reasoning, not evidence.

## What the protein is

Pterin-4-alpha-carbinolamine dehydratase (PCD), EC 4.2.1.96, 118 residues,
Swiss-Prot reviewed but protein existence level 3 — nothing on the UniProt record
is an experimental observation of the KT2440 protein. Its name, EC number, Rhea
reaction and family assignment all come from HAMAP-Rule MF_00434, a curated
UniRule [source: file:PSEPK/phhB/phhB-uniprot.txt "Belongs to the pterin-4-alpha-carbinolamine dehydratase"].
Family membership is corroborated independently by NCBIfam NF002016, Pfam PF01329
and PANTHER PTHR42805 on the same record.

The chemistry is not in dispute: PCD dehydrates the 4a-carbinolamine formed during
aromatic amino acid hydroxylase turnover to quinonoid dihydropterin, which
dihydropterin reductase then re-reduces, so the pterin cofactor is regenerated
rather than made de novo
[source: file:PSEPK/phhB/phhB-deep-research-falcon.md "regenerates reduced tetrahydropterin cofactor by dehydrating **pterin-4α-carbinolamine** to **quinonoid dihydropterin**, enabling continued turnover of tetrahydropterin-dependent hydroxylases"].

## The BH4-vs-MH4 question, and which half of it is actually open

The review previously treated "which pterin?" as a single wet-lab unknown. It is
two questions, and only one needs a bench.

**Can the organism make BH4 at all?** This is gene content and was checked
(`phhB-bioinformatics/`, run 2026-12-19, UniProt proteome UP000000556). De novo BH4
needs 6-pyruvoyl-tetrahydropterin synthase (EC 4.2.3.12) and sepiapterin reductase
(EC 1.1.1.153) downstream of GTP cyclohydrolase I. **Neither is annotated in
KT2440.** The genome has three GTP cyclohydrolase I entries (PP_1823, PP_2512,
PP_3324), so dihydroneopterin triphosphate is made, but nothing annotated carries it
on to biopterin. The one PTPS-fold (PF01242) protein in the genome is QueD
(PP_2341), the queuosine-pathway 6-carboxy-tetrahydropterin synthase — the fold is
present, the BH4 activity is not. This is an *annotation* negative: a diverged or
uncalled PTPS would be invisible to it. Two committed steps missing together with
no PTPS-fold protein other than QueD is why it is reported as a result.

**Which pterin does PhhB actually turn over?** Still unmeasured, and still a
`knowledge_gaps` entry. Gene content leans MH4 — the monapterin reductase FolM is
present (Q88E36, PP_4632, `PTHR43639:SF6 DIHYDROMONAPTERIN REDUCTASE`) — but no one
has measured the KT2440 pterin pool or assayed this enzyme on either pterin.

A detail worth recording because it changes a proposed experiment: KT2440 has **no
dedicated folX** epimerase. The only EC 5.1.99.8 hit is FolB (PP_0392), whose
epimerase activity is annotated solely as `ECO:0000256|ARBA:ARBA00000693` — an ARBA
prediction, which this repository does not accept as support. FolB is also the
folate pathway's dihydroneopterin aldolase, so knocking it out is not a clean
single-branch lesion. The earlier "folX/folM deletions" experiment presupposed a
gene that is not there.

## Why the process row moved and the function row did not

`GO:0006729` (tetrahydrobiopterin biosynthetic process) reaches this gene by
InterPro2GO mapping of the PCD signatures IPR001533/IPR036428 — family membership
alone, which cannot know an organism's pterin. Since KT2440 is not annotated to run
BH4 synthesis, the row was generalised to `GO:0042559` pteridine-containing compound
biosynthetic process (synonym "pterin biosynthetic process"; confirmed current via
OLS, 2026-12-19). That is precisely what the signature supports: acts on a pterin
carbinolamine, side chain unknown. `REMOVE` would discard a true claim;
`MARK_AS_OVER_ANNOTATED` would understate the problem, which is a wrong chemical
species rather than excess enthusiasm.

`GO:0008124` stays `ACCEPT`. It names an activity, not a pathway, and the
carbinolamine dehydration is the same reaction on either side chain. GO has no
pterin-neutral dehydratase term, which is now a `suggested_questions` entry rather
than a reason to downgrade a correct activity call. `GO:0102434` was checked and
is not a usable alternative — its reaction is the
10-formyltetrahydrofolate-4a-carbinolamine one, a different substrate.

## Organism-specific evidence for the PhhA partnership

The operon argument had rested on the *P. aeruginosa* phhABC model. There is direct
*P. putida* evidence: PhhR induces *phhA* and *phhB* as a unit, and is a global
activator of phenylalanine degradation
[source: PMID:20050871 "the PhhR transcriptional regulator induces phhAB genes encoding a phenylalanine"],
[source: PMID:20050871 "PhhR is a global regulator responsible for the activation of genes"].
So the pterin recycling PhhB sustains feeds aromatic amino acid **catabolism** in this
organism, not a biosynthetic or neurotransmitter-cofactor demand. The paper is
abstract-only in the cache and assays PhhR targets rather than PhhB enzymology, so it
is cited for expression context only. Whether a *phhC* completes a three-gene unit in
KT2440 is still unestablished.

## Open items not acted on here

- The sibling `genes/PSEPK/phhA` review calls PhhA "biopterin-dependent" with no MH4
  caveat. The gene-content finding above applies to it equally, but that file is not
  in this PR's slice and should be revisited in its own change.
- The falcon report's primary sources (Pribat 2010, `10.1128/jb.01198-09`; Naponelli
  2008, `10.1104/pp.107.114090`; Thöny 2000, `10.1042/bj3470001`) are named in
  `reference_review` but not cached here, so they are not quoted as support. Fetching
  them would let the MH4 cofactor claim rest on the primary genetics rather than a
  paraphrase.
- `reference_section_type` on the UniProt findings is `RESULTS` where `DATABASE_ENTRY`
  arguably fits; the corpus is genuinely split on this and it is a maintainer
  convention call, not a defect introduced here.

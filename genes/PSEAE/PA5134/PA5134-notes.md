# PA5134 (Q9HU50, CtpA) review notes

No deep-research provider was available. Sources: UniProt record (TrEMBL), cached
abstracts of PMID:21204920, PMID:24082078 and PMID:24928312 (none with full text).
PubMed and Europe PMC searches failed on 2026-11-05 (server errors), so later CtpA
literature could not be retrieved.

## Function

- PA5134 is CtpA, one of two carboxyl-terminal processing proteases (CTPs, peptidase S41A)
  in PAO1, the other being Prc (PA3257)
  [source: PMID:24082078 "The P. aeruginosa genome encodes two CTPs annotated as PA3257/Prc and PA5134/CtpA in strain PAO1."].
- CTPs are serine proteases
  [source: PMID:21204920 "Carboxy (C)-terminal processing proteases (CTP) are a relatively new group of serine proteases."].
- Periplasmic location by fractionation
  [source: PMID:21204920 "We show for the first time the subcellular localization of a CTP-3 family protein from Pseudomonas aeruginosa, named CtpA, in the periplasm"];
  [source: PMID:24082078 "We have now found that endogenous CtpA is a soluble periplasmic protein"].
- Mutant phenotypes: altered envelope, defective T3SS, attenuated virulence; overexpression
  induces an ECF sigma factor regulon
  [source: PMID:24082078 "a ctpA null mutant has specific phenotypes consistent with an altered cell envelope"];
  [source: PMID:24082078 "CtpA is essential for the normal function of the type 3 secretion system (T3SS)"].
- Signal peptide 1-23 (SignalP); PDZ domain 93-161; Peptidase_S41 (PF03572); PANTHER PTHR32060:SF30 (CtpA).

## PMID:24928312 is a Staphylococcus aureus paper

PseudoCAP cites PMID:24928312 for three PA5134 rows (IDA signal transduction, IDA cell wall
biogenesis, ISS serine-type endopeptidase with E. coli Prc P23865). The abstract is about
the S. aureus CtpA only
[source: PMID:24928312 "Our results represent the first characterization of a C-terminal processing protease in a pathogenic Gram-positive bacterium"].
It cannot provide IDA evidence for a P. aeruginosa protein, and it reports neither signal
transduction nor cell wall biogenesis (it reports cell-wall localisation, stress sensitivity
and virulence). The two IDA rows are removed with CONFIRMED PSEUDOCAP WRONG_REFERENCE
defects. The ISS row's term (serine-type endopeptidase) is correct from family membership, so
it is accepted; only its reference is odd.

## PseudoCAP IBA-seed assessment

| PTN node | node term | n_seeds | leaf IBAs | seed annotation (term, evidence, PMID) | verdict | rationale | other seeds | IBD stands without this seed? |
|---|---|---|---|---|---|---|---|---|
| PTN001279639 | GO:0007165 signal transduction | 3 | 58 (32 taxa) | GO:0007165 signal transduction, IDA, PMID:24928312 (PseudoCAP) | WRONG | The cited paper is about S. aureus CtpA and reports no signalling role; no P. aeruginosa CtpA paper seen here shows one. PSEUDOCAP WRONG_REFERENCE, CONFIRMED. | B. subtilis CtpB O35002 (SpoIVFA cleavage in sigma-K activation); P. aeruginosa Prc Q9HYY3 (PMID:24373018, cell-surface signalling; reviewed in this batch, seed SOUND) | Partly. The two remaining seeds support signal transduction for their own proteins, so the IBD is not baseless, but they are paralogous CTP lineages that each acquired a signalling role. Placed at their common ancestor, the term reaches CtpA-type members (PA5134) and E. coli Prc/Tsp (P23865), which have no signalling role on record. GO_CENTRAL defect recorded here (now CONFIRMED after the tree check, CHECK): drop Q9HU50 from WITH/FROM and move the term to the subfamily nodes that support it. |

Cross-reference: prc (PA3257, Q9HYY3) seeds the same node term; its seed is SOUND, and the
node-level defect is recorded once, here, as PA5134 has the decisive (wrong-reference) evidence.

Defects recorded: PSEUDOCAP 2 (WRONG_REFERENCE x2, CONFIRMED); GO_CENTRAL 1 (OTHER on
PTN001279639, CONFIRMED, CHECK).

## PANTHER tree check (2026-11-05)

Topology of PTN001279639 in PTHR32060 fetched with `projects/PSEUDOCAP/panther_tree.py node
PTN001279639 --depth 3`, then `--contains` for each seed and `--family PTHR32060` for the subclades.
The node is a **DUPLICATION** with 58 leaves spanning three subfamilies (SF22 9, SF29 2, SF30 47) and
exactly two children.

| Node | Event | Leaves | Subfamilies | Contents | Verdict |
|---|---|---|---|---|---|
| **PTN004918760** | SPECIATION (Eubacteria) | 9 | SF22 | Prc / tail-specific proteases: *Rhodopirellula* prc + PTN000786025 | signalling supported (Prc lineage) |
| &nbsp;&nbsp;PTN000786025 | SPECIATION (Gammaproteobacteria) | 8 | SF22 | *Haemophilus*, *Shewanella*, *Vibrio*, *Xanthomonas* prc; **PAO1 Prc Q9HYY3**; PTN002078873 (Enterobacteriaceae, incl. **E. coli Prc/Tsp P23865**) | smallest clade holding both Prc seeds |
| **PTN008644010** | SPECIATION (Eubacteria) | 49 | SF29 + SF30 | the CtpA branch (Terrabacteria, Cyanobacteria, Bacteroidetes, PVC, Proteobacteria ...) | no signalling evidence except CtpB |
| &nbsp;&nbsp;PTN002078920 | SPECIATION (Bacillus) | 2 | SF29 | **B. subtilis CtpB O35002**, *B. cereus* BC_5184 | signalling supported (CtpB) |
| &nbsp;&nbsp;PTN002078922 | SPECIATION (Gammaproteobacteria) | 6 | SF30 | *Coxiella*, *Shewanella*, three *Xanthomonas*, **PA5134 Q9HU50 (PTN002424651)** | no signalling evidence |

`--contains Q9HYY3,P23865` returns PTN000786025 (8 leaves); `--contains O35002,Q9HU50` returns
PTN008644010 (49 leaves). So the two sound seeds sit on **opposite sides** of the duplication that
defines PTN001279639, which is exactly why the IBD landed at the family root and reaches all 58
leaves. B. subtilis CtpA (O34666) is a separate SF30 leaf in the same Firmicutes clade as CtpB's
SF29 pair, so even within Bacillales the signalling role belongs to the CtpB subfamily, not to
CtpA-type proteases.

Verdict: concern CONFIRMED, raised from SUSPECTED (topology is primary data checked here). Requested
fix in the defect: drop Q9HU50 from the WITH/FROM (its seed row is mis-referenced - note that a gene
appearing in its own WITH/FROM is not in itself circular), and move GO:0007165 to PTN000786025 (or
PTN004918760) for the Prc lineage and PTN002078920 for CtpB, removing it from PTN001279639.

## 2026-12-25: re-review of REMOVE actions

- `GO:0007165 signal transduction` (IDA, PMID:24928312, PseudoCAP) is now MARK_AS_OVER_ANNOTATED, not REMOVE. The IBA row on the same term is marked as an over-annotation in this review, and an action judges the claim, whatever paper a row cites, so the two rows take one action. The claim is unsupported and is not shown to be false. What is wrong with this row is its reference, and that stays recorded as the CONFIRMED wrong-reference source defect, which asks PseudoCAP to delete the row. The defect was not changed. The summary of the IBA row said that the seed row "is removed in this review"; it now says that the review reports a wrong reference on that row.
- `GO:0042546 cell wall biogenesis` (IDA, same paper) stays REMOVE. It has the same wrong reference, but no other row in the review asserts the term, and the removal says that the claim is wrong for PA5134 and names the row that captures its envelope role. That is a judgement on the claim, so it was left alone. MARK_AS_OVER_ANNOTATED would also have been defensible.
- The IBA row on GO:0007165 still does not quote `PA5134-phylo.yaml`; its tree argument cites the check of 2026-11-05 above. That gap predates this pass and is listed among the follow-ups of the re-review.

## 2026-12-26: wrong-reference claim is now a query; the three rows that depend on it are left undecided

The review of the pull request for the REMOVE re-review pointed out that the wrong-reference defect on the two rows that cite PMID:24928312 was CONFIRMED, with a request to delete the rows, although only the title and abstract of the paper had been read. Under the maintainer ruling of 2026-11-16 a title or abstract that foregrounds another organism supports a query at most. Checked again:

- The full text is not in the cache. The PubMed Central interface returned no full text for PMC4117222 on 2026-12-26, because the publisher does not let it be given out, and the repository's fetcher (`fetch-pmid`, run again the same day into a scratch directory) cached the abstract only. No other route was tried.
- QuickGO lists three annotations from the paper (checked 2026-12-26). All are on PA5134 and all were made by PseudoCAP on 2019-03-11: IDA signal transduction, IDA cell wall biogenesis, and ISS serine-type endopeptidase activity with E. coli Prc (P23865). No S. aureus protein has an annotation from it.
- What the sections above call a CONFIRMED wrong reference is therefore a probable one. The two defects are now `PROBABLE` with `requested_change: CHECK`, and the reference review of the paper is `UNVERIFIED` instead of `MISCITED`.
- Both IDA rows are now UNDECIDED. This replaces the two decisions of 2026-12-25 above (MARK_AS_OVER_ANNOTATED for signal transduction, REMOVE kept for cell wall biogenesis), each of which still rested on the abstract. Each row carries a `full_text_request` (FIND_SUPPORT, OPEN).
- The IBA row on signal transduction is UNDECIDED as well (it was MARK_AS_OVER_ANNOTATED). PA5134 is itself a seed of that row, and the verdict rested on the seed being a confirmed wrong reference; rows that share a term are judged alike. The row now quotes the gene's phylo extract, which it did not before: the node is the root duplication of the family, the three seeds sit in both branches below it, PA5134 is inside the clade they span, Prc is a paralog and CtpB an ortholog across a later duplication in PA5134's own branch. The earlier reason called both CtpB and Prc paralogs, which the extract does not bear out for CtpB. The root cause of the propagation review is `UNRESOLVED` instead of `TERM_SCOPING_PROBLEM`, the self-seed is `UNRESOLVED` instead of `SOURCE_BAD`, and the GO_CENTRAL defect is `PROBABLE`: its request to move the term to the Prc and CtpB clades holds only if the PA5134 seed has no experiment behind it. The topology of the tree check above is unchanged.
- What is known of P. aeruginosa CtpA speaks against a signalling role, which is why the rows were not kept either: [source: PMID:30018106 "CtpA overproduction induces an ECF sigma factor that can be activated by the cell wall-inhibitory antibiotic d-cycloserine, but CtpA is unlikely to cleave its anti-sigma factor"]. This does not show what experiment the IDA row records.

The cell wall claim is not shown to be wrong for the gene. A P. aeruginosa study that no annotation row cites shows that CtpA degrades four predicted peptidoglycan cross-link hydrolases [source: PMID:30018106 "We have also identified four proteolytic substrates of CtpA, all of which are uncharacterized proteins predicted to cleave the peptide cross-links within peptidoglycan."], that it needs a lipoprotein partner [source: PMID:30018106 "LbcA is required for CtpA activity in vivo"], that the ctpA null mutant has fewer cross-links [source: PMID:30018106 "a ctpA null mutant was found to have fewer peptidoglycan cross-links than the wild type"], and that the accumulation of one substrate explains the type III secretion defect [source: PMID:30018106 "These data suggest that MepM accumulation was responsible for the defective T3SS of the ΔctpA mutant."]. It was published on 2018-07-17, before PseudoCAP made the row. The defect names it as a candidate for the intended reference only: nothing shows which paper the curator meant.

The paper is now a reference of the review, with its full text in the cache. The abstract and the results on the substrates and on peptidoglycan composition were read. Three statements of the review that it contradicts were brought up to date: the last sentence of the description (substrates not defined), the first suggested question (what are the substrates) and the suggested experiment (substrate trapping with a catalytic-serine mutant, which is the experiment the paper reports).

The validator's warning that the IBA row overrules PAINT without tree evidence is gone, because the row is no longer an overruling and now cites the tree.

Not done, and left for a later revisit of this review: the paper was not used to judge the other rows again. It bears on `GO:0043163 cell envelope organization` (IMP, KEEP_AS_NON_CORE), on `GO:0030254` type III secretion (IMP, marked as over-annotated, which the MepM result supports), on the core function, and on whether a term for the control of peptidoglycan hydrolases should be proposed. Whether `GO:0042546 cell wall biogenesis` or a term for cell wall organization or its regulation fits the role was not judged either.

Defects recorded now: PSEUDOCAP 2 (WRONG_REFERENCE x2, PROBABLE, CHECK); GO_CENTRAL 1 (OTHER on PTN001279639, PROBABLE, CHECK).

## 2027-01-01: optional notes of the second review taken up; core function judged against PMID:30018106

The pull request for the bacteria REMOVE re-review merged on 2026-12-28. Its second review left optional notes on this gene, which are taken up here. No action changed.

- Serine-type endopeptidase row (`GO:0004252`, ISS, PMID:24928312, ACCEPT). The summary and reason said flatly that the cited reference is about the S. aureus CtpA. They now say that this is so by its title and abstract, in line with the rest of the review, where that claim is a query. The verdict does not depend on it: an ISS row needs only the similarity.
- Plasma membrane row (`GO:0005886`, IDA, PMID:21204920, UNDECIDED). The row now carries a `full_text_request` (FIND_SUPPORT, OPEN), like the two undecided rows that cite PMID:24928312, so that `just full-text-requests` lists all three rows that wait for a paper. It is attached to the abstract sentence on the periplasmic location [source: PMID:21204920 "We show for the first time the subcellular localization of a CTP-3 family protein from Pseudomonas aeruginosa, named CtpA, in the periplasm"]. The question for a reader of the full text is whether the fractionation also detects CtpA in a cytoplasmic membrane fraction. PubMed lists no PubMed Central copy of the paper (checked 2027-01-01), and only the abstract is cached.
- Core function. The entry of 2026-12-26 left the core function unjudged against PMID:30018106. The results on proteolysis in vitro were read now. Purified CtpA degrades MepM [source: PMID:30018106 "MepM was stable when incubated alone, but in the presence of CtpA, the amount of MepM decreased"], the catalytic-serine mutant does not [source: PMID:30018106 "There was no MepM degradation when it was incubated with CtpA-S302A"], and the three other substrates behave alike [source: PMID:30018106 "All were degraded when incubated with LbcA and CtpA, but there was no degradation by CtpA-S302A"]. This is direct evidence for `GO:0004252` on the P. aeruginosa protein, for which the review had family membership only. The core function keeps its terms (serine-type endopeptidase activity, proteolysis, outer membrane-bounded periplasmic space). Its description now names the substrates and the partner LbcA, and its `supported_by` cites the paper. The two rows on its terms cite it too, the serine-type endopeptidase row and the InterPro2GO proteolysis row (`GO:0006508`, ACCEPT, which until now quoted a family label only), and the reference entry has two new findings for the in vitro results.
- Still not done: the paper was not used to judge `GO:0043163` cell envelope organization or `GO:0030254` type III secretion again, and whether a term for the control of peptidoglycan hydrolases should be proposed was not decided. The three undecided IDA rows wait for the full text of the papers they cite, and the undecided IBA row on signal transduction waits for its seed row.

## 2027-01-02: fixes from the checklist filled before the follow-up pull request

The gene-review checklist was filled for this review before the follow-up pull request was opened (`rubrics/checklists/genes/PSEAE/PA5134/`). It turned up two things in rows that the pull request had not touched. Both are fixed. No action changed.

- The two TOO_GENERAL rows, `GO:0004175` endopeptidase activity (IBA) and `GO:0008236` serine-type peptidase activity (IEA), had no `supported_by`. Both are entailed by the accepted `GO:0004252`, which is_a each of them (QuickGO ancestors, checked 2027-01-02), so each now quotes the direct evidence for that activity in the P. aeruginosa protein [source: PMID:30018106 "All were degraded when incubated with LbcA and CtpA, but there was no degradation by CtpA-S302A"].
- The cell envelope row (`GO:0030313`, IDA, MODIFY to `GO:0030288`) said that the periplasmic space is not part_of cell envelope in GO, and that the replacement was therefore not a descendant. That holds for the general `GO:0042597` periplasmic space only. `GO:0030288` outer membrane-bounded periplasmic space is part_of `GO:0030313` cell envelope (QuickGO ancestors over is_a and part_of, checked 2027-01-02), so the replacement is a refinement, and the reason now says so.
- Unchanged from the entry of 2027-01-01: `GO:0043163` and `GO:0030254` were not judged again against PMID:30018106.

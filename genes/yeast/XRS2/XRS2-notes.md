# XRS2 (Saccharomyces cerevisiae, P33301, YDR369C) — review notes

De-novo review for issue 3963 (yeast DNA-repair cohort). Third MRX subunit after the
merged `genes/yeast/MRE11` review and the open RAD50 review (PR #7723); shared rows are
judged consistently with those two and the divergences are flagged below.

## What the protein is

854 residues, 96 kDa. One N-terminal forkhead-associated (FHA) domain
(`FT DOMAIN 28..50`, PROSITE-ProRule:PRU00086; the folded N-terminal module crystallised
as PDB 9EE7 spans 1-325), then a long, largely low-complexity C-terminal half with two
MobiDB-lite disordered stretches (429-455, 807-854) and five mapped phosphosites
(Ser349, Ser533, Ser534, Ser553, Thr555). No catalytic motif of any kind. The orthologue
of human NBN/Nbs1 and *S. pombe* Nbs1, but the least conserved of the three MRX subunits:
"The third component, Xrs2 in budding yeast or Nbs1 in mammal and fission yeast, is
relatively less conserved among species. A comparison of amino acid sequences of Xrs2 and
Nbs1 from different species revealed that similarity is limited to two regions, namely the
N-terminal fork-head-associated (FHA) domain and the C-terminal conserved region"
[PMID:15716496]. UniProt finds no PANTHER family for the entry, so `just phylo` has no
tree to read and there are no IBA rows in the GOA file — every row is either experimental,
an electronic UniProt mapping, an ISS from human NBN (O43070), or a Reactome TAS.

## Complex membership and architecture

MRX is two Mre11-Rad50 heterodimers plus one Xrs2: "Component of the MRN complex composed
of two heterodimers RAD50 and MRE11 associated with a single XRS2"
[file:yeast/XRS2/XRS2-uniprot.txt, CC:SUBUNIT]. The *in vitro* reconstitution agrees, with
the caveat that the stoichiometry is not fixed: "MR was shown to dimerize to M2R2 complexes
with one or two subunits of NBS1/Xrs2" [PMID:35501303], and in purified preparations Xrs2
"integrated with variable copy numbers into purified MRX complexes". Mre11 is the binding
core — "Mre11 forms a complex with Rad50 and Xrs2, acting as the binding core"
[PMID:9845372] — and Xrs2 binds Mre11, not Rad50.

Three interaction surfaces on Xrs2 have been mapped, and they are what the gene's whole
annotation set rests on:

- **Mre11-binding, C-terminal conserved region.** "A 32-amino acid region near the C
  terminus of Xrs2p was identified as an Mre11p-binding site" [PMID:15548595]. Alleles
  that lose it behave like `xrs2Δ`.
- **Tel1-binding, extreme C-terminus.** "These results indicate that Xrs2 contains two
  functional domains, Mre11- and Tel1-binding domains" and "The second class, lacking a
  C-terminal end, showed defects only in telomere control" [PMID:15716496]; the full text
  attributes the residue-level mapping to an earlier study — "It has already been reported
  that Tel1 associates with the C-terminal (693–854 aa) region of Xrs2 and is recruited at
  the DSB site through this region of the Xrs2 protein" [PMID:15716496].
- **Lif1-binding, FHA domain.** "ablating Lif1 interaction by mutation of conserved
  residues within the Xrs2 FHA domain (xrs2-SH mutant) reduced NHEJ by 10-fold"
  [PMID:27746018].

SGD's description attributes Tel1 activation to the FHA domain instead — "FHA domain is
required for activation of Tel1p" [file:yeast/XRS2/XRS2-deep-research-sgd.md] — which reads
at first sight as a conflict with the C-terminal mapping above, and an earlier draft of
these notes claimed the discrepancy had been recorded as a `source_defects` query on the
SGD text. It had not been, and on checking it should not be: the two statements are about
different steps. Iwasaki et al. show that "the Xrs2 FHA domain of budding yeast is required
both to suppress the imprecise repair of DSBs and to promote the robust activation of Tel1
in the DNA damage response pathway", and that "The role of the Xrs2 FHA domain in Tel1
activation was independent of the Tel1-binding activity of the Xrs2 C terminus, which
mediates Tel1 recruitment to DSB ends" [PMID:26990569]. What the FHA domain supplies is
sustained rather than initial signalling — "The FHA domain function of Xrs2 is not required
for initial activation of Tel1 but is required for robust activation as well as its
maintenance" [PMID:26990569]; in an `xrs2-SH` FHA point mutant Tel1 still assembles at the
break at wild-type levels. SGD is therefore right and terse, not wrong: no source defect is
recorded, the description is adjudicated as `VERIFIED` in `references[].reference_review`,
and core function 1 now carries both steps (C terminus recruits, FHA sustains).

## The key experiment for reading this gene's annotations

Oh et al. fused an NLS to Mre11 and asked which `xrs2Δ` defects that rescues
[PMID:27746018]. The answer splits the gene's functions in two:

- **Bypassed by nuclear Mre11** (so Xrs2's contribution is delivery, not mechanism):
  "nuclear localization of Mre11 (Mre11-NLS) is able to bypass several functions of Xrs2,
  including DNA end resection, meiosis, hairpin resolution, and cellular resistance to
  clastogens"; "expression of MRE11-NLS restores resection to the wild-type level in the
  xrs2Δ mutant".
- **Not bypassed** (so Xrs2 does the work itself): "MRE11-NLS was unable to rescue the
  xrs2Δ defects in Tel1/ATM kinase signaling and non-homologous end joining, consistent
  with the role of Xrs2 as a chaperone and adaptor protein coordinating interactions
  between the MR complex and other repair proteins"; "Repair was completely eliminated in
  the xrs2Δ mutant and expression of MRE11-NLS did not complement this defect, indicating
  that Xrs2 has a direct role in promoting NHEJ"; "We also showed that MRE11-NLS does not
  restore normal telomere length to the xrs2Δ mutant"; "These data indicate that Tel1
  binding to the MR complex through its interaction with Xrs2 is necessary for
  Tel1-dependent checkpoint signaling and telomere maintenance functions."

This is why the review's core functions are the adaptor activity and the two processes it
is required for directly (NHEJ, telomere maintenance), and why no homologous-recombination
or end-resection process term is proposed for XRS2 even though `xrs2Δ` is a classic
*RAD52*-epistasis-group mutant: nuclear Mre11 does resection without Xrs2.

## Xrs2's own DNA binding

"Here we present biochemical evidence that Xrs2 has an associated DNA-binding activity
that is specific for DNA structures" and "we demonstrate that Xrs2 is critical for
targeting of Rad50 and Mre11 to DNA ends" [PMID:14522986]. The paper is abstract-only in
our cache, so which structure Xrs2 prefers is not recoverable here; the abstract is
explicit that the specificity is structural, not sequence-based. That matters for the
telomeric-DNA rows below. Independently, "Xrs2, albeit not essential for resection in vivo,
facilitates end-binding of the MRX complex" [PMID:35501303], and Xrs2 raises Rad50's
turnover: "interaction of Rad50 with Xrs2 and/or Mre11 led to a twofold increase in the
rates of ATP hydrolysis" [PMID:17698079].

## Telomeric-DNA rows: substrate choice, not specificity

Four IDA rows claim telomere-sequence binding. They come from two papers:

- PMID:17698079 reports the opposite of what the terms say: "the Saccharomyces cerevisiae
  MRX complex, or its subunits, display an overwhelming preference for G-quadruplex DNA
  than for telomeric single-stranded or double-stranded DNA implicating the possible
  existence of this DNA structure in vivo". Telomeric ss- and dsDNA are the *dispreferred*
  substrates in the very experiments behind `GO:0043047` and `GO:0003691`.
- PMID:15721260 is a ChIP study: "MRX (Mre11-Rad50-Xrs2), an evolutionarily conserved
  protein complex involved in DNA double-strand break (DSB) repair, is recruited to the
  telomeres in late S phase". That is occupancy, not the *selective* sequence interaction
  `GO:0042162` is defined as.

So `GO:0003691`, `GO:0043047` and `GO:0042162` are marked over-annotated and `GO:0051880`
(the paper's actual finding) is kept as non-core, exactly as in the RAD50 review. **This
diverges from the merged MRE11 review**, which kept all four as `KEEP_AS_NON_CORE`; the
RAD50 reading is the later and better-argued one and the GOA rows are identical in origin,
so XRS2 follows RAD50. Being present at telomeres is already recorded by
`GO:0000781`/`GO:0005694` and by the accepted `GO:0000723` rows.

## Two `NEW` candidates checked and dropped

Both were checked against the comparator rule in CLAUDE.md, with a positive control to
make sure the query shape can return hits.

1. **DNA damage checkpoint signalling (`GO:0000077` and descendants).** The temptation is
   obvious: `xrs2Δ` abolishes Tel1-dependent signalling and the defect is *not* rescued by
   Mre11-NLS [PMID:27746018], so this is the one thing Xrs2 does that Mre11 and Rad50
   cannot. QuickGO (2026-12-06), `GO:0000077` with `is_a`/`part_of` descendants in taxon
   559292, returns 99 annotations over 60-odd genes — the query clearly returns positives.
   Of the MRX subunits, only MRE11 appears, and only by IBA (`GO:0007095`, `GO:0031573`);
   RAD50 and XRS2 are absent, and even TEL1 carries nothing but an IBA. The experimental
   annotations all sit on the kinase cascade and the clamp that loads it: the 9-1-1 clamp,
   RAD17, RAD24, MEC3, DDC1, RAD9, RAD53, CHK1, DUN1, LCD1. That is a convention, not a
   twenty-year oversight — SGD annotates the signal transducers, not the sensor complex
   that presents the kinase. Raised as a `suggested_questions` entry instead.
2. **Site of double-strand break (`GO:0035861`).** 27 yeast annotations (same date), with
   IDA rows for genes that have a direct localisation assay (SPO11, DNA2, NEJ1, PIF1,
   CHD1, SMC6, CST9). MRE11 has only an IBA; RAD50 and XRS2 are absent. More to the point,
   the ChIP experiments that put MRX at an HO break tag Mre11 and Rad50, not Xrs2
   [PMID:26901759], so there is no Xrs2-specific localisation assay to cite. Left as a
   `suggested_experiments` entry.

## Shared rows, decided consistently with MRE11 and RAD50

- **`GO:0006284` base-excision repair** (one IMP + three IGI rows, with NTG1
  (SGD:S000000013), APN1 (SGD:S000001597) and NTG2 (SGD:S000005403)) — `KEEP_AS_NON_CORE`,
  as in both sibling reviews. Note that XRS2 is the subunit actually assayed here: "Both
  approaches show a clear BER deficiency for the xrs2 mutant as compared to wildtype
  cells", with the generalisation to the complex stated rather than measured ("all
  components of the MRX complex are similarly important for the new function in BER")
  [PMID:20040573]. The mechanism is undefined — "base recognition and strand incision are
  not affected by the MRX complex" — so it stays non-core despite being, for once, direct
  evidence on this gene.
- **`GO:0035753` maintenance of DNA trinucleotide repeats** — `MARK_AS_OVER_ANNOTATED`.
  The term asserts fidelity maintenance; the paper shows MRX *drives* expansion:
  "Mutations that eliminate MRX subunits led to significant suppression of expansions"
  [PMID:27173583]. Same verdict and the same missing-term complaint as MRE11 and RAD50.
- **`GO:0062176` R-loop processing** — `KEEP_AS_NON_CORE` with a `WRONG_EVIDENCE_CODE`
  source defect (IDA → IMP). `xrs2Δ` was used directly, not inferred from the complex:
  "triple mutants of rnhΔΔ and either rad50Δ or xrs2Δ had a significant loss of fitness"
  and XRS2 is named among the factors that "were both negative genetic interactors of
  rnhΔΔ and also accumulated DNA:RNA hybrids when mutated" [PMID:31537797]. Every yeast
  experiment is a deletion, so the code should be IMP — the identical defect the RAD50
  review records.
- **`GO:0097552` mitochondrial DSB repair via HR** — `KEEP_AS_NON_CORE`, as in both.

## `GO:0030435` sporulation: over-annotated

PMID:15548595 did score spore formation and viability ("Therefore, a region necessary for
both spore formation and meiotic viability is located between the N terminus and the
32-amino acid region"), so the row is not unsupported. But spore failure is the readout of
the meiotic recombination defect, and Xrs2 does none of the work of spore morphogenesis.

The comparator check is a clean absence. Of 226 yeast annotations to `GO:0030435`
(QuickGO, 2026-12-06, 166 distinct symbols, so the query returns positives freely), the set
is dominated by spore-wall and morphogenesis genes (CDA1, CDA2, DIT1, DIT2, ADY3, ADY4,
CHS3), and SPO11, RAD50, RAD51, DMC1 and SAE2 are all absent. **MRE11 does not carry
`GO:0030435`**, contrary to what an earlier draft of these notes said: the descendant-
inclusive QuickGO query that reported it was matching `GO:0030437 ascospore formation`,
which MRE11 carries twice by IMP from PMID:7625279 and PMID:17396017. Those two rows are in
the cached `genes/yeast/MRE11/MRE11-goa.tsv` (lines 84 and 92), the merged MRE11 review did
see them, and it marked **both** `MARK_AS_OVER_ANNOTATED` on the same argument used here —
the spore defect is downstream of failed meiotic DSB formation and processing, and Mre11
does no part of the work of building the spore.

So the one near neighbour invoked in support of keeping the row is a row this corpus has
already rejected, and nothing in the same role carries the term at all. The row is
`MARK_AS_OVER_ANNOTATED`, consistent with MRE11; it is not `REMOVE`, because the mutant
really does fail to sporulate. The participation question is still raised for the experts,
reframed to ask whether the XRS2 `GO:0030435` and MRE11 `GO:0030437` rows should be retired
together.

## The mis-keyed IntAct reference

One of the 13 bare `GO:0005515` rows cites PMID:23267104, "Proteome-wide protein
interaction measurements of bacterial proteins of unknown function" — a microfluidic
interaction screen of *Streptococcus pneumoniae* TIGR4 proteins. The cached record (title,
abstract and body) contains no occurrence of "yeast", "cerevisiae", "Xrs2", "Mre11" or
"P32829". The merged MRE11 review reached the same conclusion from the other side of the
same interaction and flagged it `MISCITED`. The cached body is short, so a buried
control pair cannot be formally excluded; recorded as `WRONG_REFERENCE` at `PROBABLE`
with `requested_change: CHECK`, not as a confirmed defect, and the row's `REMOVE` rests on
the protein-binding policy rather than on the reference problem.

## Row tally

44 GOA rows. 17 `ACCEPT`, 13 `REMOVE` (all bare `GO:0005515`), 9 `KEEP_AS_NON_CORE`,
5 `MARK_AS_OVER_ANNOTATED`. No `TOO_GENERAL`, no `NEW` rows, no `UNDECIDED`. All quotes
verify and `just validate yeast XRS2` passes.

(First pass: 10 `KEEP_AS_NON_CORE` and 4 `MARK_AS_OVER_ANNOTATED`; the `GO:0030435` row
moved after the comparator claim was corrected — see the sporulation section above.)

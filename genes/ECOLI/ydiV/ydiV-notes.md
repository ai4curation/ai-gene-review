# ydiV (P76204, b1707) — curation notes

*E. coli* K-12 YdiV (synonym CdgR). 237 aa, a single stand-alone EAL domain.
Reviewed 2027-01-01.

## Provider research

`just deep-research-falcon` failed: the Edison/Falcon key returns
`403 Failed to authenticate`, and the `perplexity-lite` fallback is not installed
in the pinned `deep-research-client` (`Provider 'perplexity' not available.
Available: falcon, openscientist, claude_code`). Research was therefore generated
with the repo's `claude_code` provider and is in
`ydiV-deep-research-claude-code.md` (provider content; not edited by hand).
`just fetch-fitness ECOLI ydiV` also found no data source
(`no FEBA data source was reachable`), so there is no `ydiV-fitness.md`.

That report states that the 2016 *E. coli* c-di-GMP nomenclature paper renamed
ydiV to *rflP* ("Regulator of FlhDC Proteolysis")
[source: file:ECOLI/ydiV/ydiV-deep-research-claude-code.md "explicitly classed as a degenerate, enzymatically inactive xEAL protein"].
That renaming sits in the full text of PMID:26148715, which is not in our cache
(the cached abstract proposes the *dgc*/*pde* nomenclature for the
*enzymatically active* proteins only), so the *rflP* name is recorded here as
reported and is not asserted in the review. The cached abstract does support the
class: *E. coli* K-12 has
[source: PMID:26148715 "enzymatically inactive proteins"]
among its 29 GGDEF/EAL proteins. UniProt still uses ydiV/cdgR only.

## The central finding: a catalytically dead EAL domain

Annotation-wise this is the whole story. YdiV keeps the EAL fold and has lost the
chemistry, so every annotation inherited from the c-di-GMP phosphodiesterase
family is wrong for this protein.

- The *E. coli* YdiV crystal structure paper says so from its own structure:
  [source: PMID:23002140 "Sequence analysis shows that 8 out of the 10 conserved catalytic residues are not preserved."]
  and
  [source: PMID:23002140 "Structure analysis indicates that, due to the key residue changes, the potential substrate binding site is no longer compatible for c-di-GMP binding."]
- Its introduction also reports, from earlier work, that
  [source: PMID:23002140 "YdiV does not show catalytic activity to c-di-GMP and cannot bind c-di-GMP"].
- The family survey puts YdiV in the inactive subclass:
  [source: PMID:28652301 "catalytically inactive YdiV/CdgR-like proteins that regulate bacterial motility by binding to the flagellar master regulator, FlhDC, and are found primarily in enterobacteria"].
- Sequence check of my own (`ai-gene-review sequence-read residues ECOLI ydiV`):
  the position of the canonical EAL triad reads V28-E29-L30, and the four FlhD
  interface residues named by PMID:23002140 check out (F155, F168, F181, A184).
  The vestigial pocket is still there but empty of substrate
  [source: PMID:23002140 "Although YdiV cannot bind to c-di-GMP, a large hydrophobic groove is still observed at the potential active site."].

## What YdiV actually does

Binds the FlhD subunit of the flagellar master activator FlhD4C2 and, above a
stoichiometric threshold, displaces it from class 2 flagellar promoters.

- *E. coli* protein, directly:
  [source: PMID:22461489 "We showed further that E. coli YdiV binds to FlhD(4)C(2) and inhibits its binding to the class 2 flagellar promoter."]
- Threshold behaviour, from the structures and EM:
  [source: PMID:23002140 "Our work shows that only when the molar ratio of YdiV:FlhD4C2 is higher than two, DNA begins to be displaced from the transcriptor complex."]
- In *Salmonella* YdiV is bifunctional, also delivering FlhD4C2 to ClpXP
  [source: PMID:22380597 "ClpXP protease degrades FlhD(4)C(2), and this degradation is accelerated in the presence of YdiV."].
  Not tested with the *E. coli* protein, so it is not annotated here.

## The K-12 caveat, and why the motility row still stands

In K-12 the protein is scarce and the clean deletion has no phenotype
[source: PMID:22461489 "the intracellular level of the YdiV protein was extremely low due to its inefficient translation"],
[source: file:ECOLI/ydiV/ydiV-uniprot.txt "Unlike the case in Salmonella typhimurium, disruption has no effect on motility or FliC levels."].
The IMP row is nevertheless sound, because loss of function does repress motility
in *E. coli* strains that express it:
[source: PMID:23667238 "Deletion of ydiV increases motility by increasing expression of fliA"]
and, in ST131 EC958,
[source: PMID:28489862 "four of which (lrhA, ihfA, ydiV, lrp) were confirmed in EC958"].
So the claim "YdiV negatively regulates flagellum-dependent motility" is true of
*E. coli*; what is conditional is whether K-12 ever makes enough of it.

## Tree reading (`just phylo ECOLI ydiV`)

Both root-level IBAs come from PANTHER node PTN002105365, which is the family
root at LUCA (162 leaves, 20 subfamilies). ydiV sits 9 steps and 4 duplications
below it in PTHR33121:SF69 (ANTI-FLHC(2)FLHD(4) FACTOR YDIV-RELATED), and **no
seed is a one-to-one ortholog** — 16 paralogs and 2 orthologs-across-duplications
for GO:0071111. The honest counter-argument is that ydiV *is* inside the clade the
seeds span, and all seeds sit on its own branch below the node; but that clade is
the entire eubacterial part of the family (156 of 162 leaves), so membership in it
says nothing about the subfamily. `just paint-losses` reports no IRD/IKR on this
lineage: PAINT has not yet pruned either row.

The plasma-membrane row is the same mistake in a second aspect. Its 8 seeds are
multidomain, membrane-anchored PDEs (pdeA 729 aa, pdeF 747 aa, pdeK 662 aa ...)
whose N-terminal sensor/TM regions are exactly the stretches the alignment shows
as absent from ydiV (`seed_regions_without_target: [8-504]`, `[16-509]`,
`[9-425]`). The alignment covers 91% of ydiV and 32% of the nearest seed: ydiV is
the EAL domain with the membrane anchor deleted. UniProt lists no TM segment or
signal peptide, and the protein crystallises as a soluble 27 kDa species.

The biofilm row (PTN009140332) is weaker but not clearly false: its seeds are
active PDEs (E. coli pdeF; P. aeruginosa bifA, arr, PA2133) that reach biofilm
through c-di-GMP turnover, a route YdiV lacks — yet the family survey does credit
the inactive subclass with biofilm regulation via FlhDC
[source: PMID:28652301 "some EAL-only proteins evolved to become catalytically inactive and regulate motility and biofilm formation by interacting with FlhDC"].
No *E. coli* ydiV biofilm assay turned up in any cached paper, so the row is
marked over-annotated rather than removed.

## Comparator check for the proposed MF term

GO:0140416 transcription regulator inhibitor activity, for the anti-FlhD4C2
activity. The QuickGO query returns 6474 annotations overall (so it can return a
positive) and 3 in bacteria, including two by IDA on *E. coli* O157 nleH1
(Q8X831, Q8XAL6) and one on glnA (P12425) — the term is usable for a bacterial
protein and has been used by IDA. No enterobacterial anti-FlhDC factor carries
it: E. coli FliT (P0ABY2), which inhibits the same complex by binding FlhC, has
only `GO:0005515 protein binding` (IPI) plus `GO:1902209` by IEA, and *Salmonella*
YdiV (Q8ZPS6) has `GO:0005515` from PMID:21278297. That reads as under-curation of
a specific MF rather than a convention against the term, since in both cases the
binding row exists and nothing more specific was added; but it is a judgement, and
it is raised as a question for the GO editors rather than asserted as settled.

## Not annotated

- **Iron uptake via Fur/SlyD** (PMID:32813023): YdiV is induced by iron
  starvation and, with SlyD, converts Fur to a non-DNA-binding form. A single
  study, leaning on overexpression, not independently replicated; the partner
  review `genes/ECOLI/SlyD` treats it the same way. Left as a question.
- **ClpXP adaptor activity**: shown for *Salmonella* only.
- **cAMP/quorum sensing** (PMID:18560382) and **host STING responses**
  (PMID:34419774): downstream or pleiotropic.
- **P fimbrial adherence** (PMID:23667238): a UPEC trait acting through cya/crp;
  CFT073, not K-12.

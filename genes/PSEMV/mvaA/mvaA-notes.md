# mvaA (P13702) — *Pseudomonas* sp. 'mevalonii' HMG-CoA reductase

Curation journal. Research done 2026-12-19 from Europe PMC / PubMed, UniProt REST,
QuickGO, the committed InterPro2GO snapshot and the PANTHER 19.0 release database.
No deep-research provider was available in this environment, so everything below is
my own reading of the primary literature with inline provenance.

## Literature searches run

- Europe PMC `TITLE:"Pseudomonas mevalonii"` (29 hits) — gave the whole Rodwell-lab series
  on this enzyme plus the HMG-CoA lyase (mvaB) papers and the unrelated MvaT/H-NS literature
  of other pseudomonads.
- Europe PMC `AUTH:"Rodwell VW" AND ("mevalonate utilization" OR "Pseudomonas sp. M")` —
  found the original isolation/characterisation papers (PMID:4019479, PMID:6434521).
- Europe PMC `AUTH:"Hedl M" AND (mevalonate OR HMG)` — the class II review (PMID:15028676)
  and the Enterococcus papers.
- Europe PMC `"two classes of 3-hydroxy-3-methylglutaryl coenzyme A reductase"` — PMID:10068515.
- UniProt REST: reviewed bacterial entries with EC 1.1.1.88 or 1.1.1.34 (only P13702 and
  O51628 *Borreliella burgdorferi*); whole `taxonomy_id:32044` proteome (4 entries: mvaA,
  mvaB, MvaT p16, and an unreviewed HMG-CoA-reductase fragment Q51913).
- QuickGO annotation counts for GO:0004420, GO:0140643, GO:1901736, GO:0019287 and controls.

## Organism and physiological direction

The strain was isolated on mevalonate as sole carbon source and both mevalonate uptake and
HMG-CoA reductase are mevalonate-inducible
[source: PMID:6434521 "Pseudomonas sp. M, isolated from soil by elective culture on R,S-mevalonate as the sole source of carbon, possessed an inducible transport system for mevalonate."],
[source: PMID:4019479 "Pseudomonas sp. M grown on mevalonate as the sole source of carbon has 200- to 800-fold induced levels of 3-hydroxy-3-methylglutaryl coenzyme A (HMG-CoA) reductase."].
Induction is transcriptional, from the mva operon promoter
[source: PMID:2477360 "Transcription in vivo was induced by mevalonate."].
So the physiological direction is **catabolic**: mevalonate is oxidised and acylated to
HMG-CoA, the opposite of the biosynthetic direction used by class I enzymes.
[source: PMID:2681185 "The enzyme catalyzes its normal catabolic reaction (mevalonate + 2 NAD+ + CoASH----HMG-CoA + 2NADH + 2H+)"].
The purified enzyme converts (R)-mevalonate to (S)-HMG-CoA
[source: PMID:4019479 "converted R-mevalonate (Km = 0.15 mM) to S-HMG-CoA"].
HMG-CoA is then cleaved by the mvaB HMG-CoA lyase (P13703) to acetyl-CoA + acetoacetate,
completing mevalonate catabolism.

Note: the abstract of PMID:10413460 states the reaction backwards ("catalyzes the
NAD(+)-dependent conversion of (S)-HMG-CoA to (R)-mevalonate"); NAD+ is the oxidant, so the
direction it names cannot be the NAD+-dependent one. This is an error in that abstract, not
in a database record, so it is recorded here rather than as a `source_defect`.

## Cofactor: NAD(H), not NADP(H)

This is the single most important point for the GO review. The enzyme is NAD(H)-specific:

- [source: PMID:8810898 "The 102-residue small domain of the 428-residue NAD(H)-dependent HMG-CoA reductase of Pseudomonas mevalonii (EC 1.1.1.88) binds NAD(H) at a distinctive, non-Rossmann dinucleotide binding fold."]
- Asp146 hydrogen-bonds the NAD 2'-OH. Engineering it away raises relative NADP+ specificity by
  three to four orders of magnitude, which is the measure of how poor wild-type NADP+ use is:
  [source: PMID:8810898 "Mutation of Asp146 to Ala or Gly increased the specificity for NADP+, expressed as the ratio of kcat/K(m) for NADP+ to kcat/K(m) for NAD+, 1200-fold (enzyme D146G) and 6700-fold (enzyme D146A)."].
  Even after those substitutions NADH remains the better cofactor
  [source: PMID:29224355 "its mutation to alanine, glycine, asparagine, or serine did not switch cofactor preference"].
- A later survey states the specificity flatly:
  [source: PMID:29224355 "Some class II enzymes use only NADH, including the HMGRs from Pseudomonas mevalonii (PmHMGR)"].

Sequence basis (checked with `ai-gene-review sequence-read residues`, all matching
UniProtKB:P13702 sequence version 1): Asp146, Gln147, Leu148, Leu149, Thr192 — the positions
PMID:8810898 mutated. The same paper's companion analysis of SpHMGR identifies the
NADPH-preferring signature at the equivalent positions
[source: PMID:29224355 "this serine residue appears to be highly conserved among HMGRs that prefer NADPH, while HMGRs that prefer NADH have a hydrophobic residue in this position"],
[source: PMID:29224355 "such as Leu148 in PmHMGR"].

A global pairwise alignment of P13702 against Q8DNS5 (BLOSUM62, 40.7% identity; catalytic
Glu83→Glu81, Lys267→Lys263, His381→His378 all aligned) maps P13702 Leu148 onto
S. pneumoniae Ser146, in agreement with the paper. The same alignment against Q9FD70 (E. faecalis
mvaE, 41.6% identity local) maps His381→His756 — the residue PMID:11914342 predicted as the
mvaE active-site histidine — and Leu148→Ser528.

## Catalysis and structure

- Glu83 is the catalytic acid: [source: PMID:2123872 "only mutant enzyme Glu83----Gln was essentially inactive under all conditions studied"].
- His381 is the catalytic base: [source: PMID:1634543 "We identify His381 of Pseudomonas mevalonii 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase as the basic residue functional in catalysis."].
- Lys267 completes the charge-relay system; replacing it with aminoethylcysteine restores activity,
  showing a precisely positioned positive charge is required (PMID:10413460).
- First class II HMGR structure: [source: PMID:7792601 "The crystal structure of HMG-CoA reductase from Pseudomonas mevalonii was determined at 3.0 angstrom resolution by multiple isomorphous replacement."]
- Ternary complexes show the flap domain closing over the site:
  [source: PMID:10377386 "The structures of the ternary complexes reported here reveal a substrate-induced closing of the flap domain that completes the active site and aligns the catalytic histidine proximal to the thioester of HMG-CoA."]
- Oligomer: reported as a tetramer by gel filtration in 1985
  [source: PMID:4019479 "The enzyme thus appears to be a tetramer."], revised to a hexamer
  [source: PMID:9232206 "indicated that the active form of P. mevalonii HMG-CoA reductase was a hexamer and not a dimer as previously thought"].
  UniProt still says "Homotetramer"; the discrepancy is noted in that reference's `reference_review`.

## Statin insensitivity (class II)

[source: PMID:15152097 "The statin drug Lovastatin inhibited both the conversion of HMG-CoA to mevalonate and the reverse of this reaction."],
[source: PMID:15152097 "K(i) values were millimolar."],
[source: PMID:15152097 "The over 10(4)-fold difference in statin K(i) values that distinguishes the two classes of HMG-CoA reductase"].
This enzyme is the defining class II sequence
[source: PMID:10068515 "we propose the catalytic domain of the human enzyme and the enzyme from Pseudomonas mevalonii as the canonical sequences for Class I and Class II HMG-CoA reductases, respectively"].

## GO terms checked (QuickGO / OLS, 2026-12-19)

| term | label | note |
|---|---|---|
| GO:0004420 | hydroxymethylglutaryl-CoA reductase (NADPH) activity | EC 1.1.1.34, RHEA:15989 — the NADP reaction. Wrong cofactor for this protein. |
| GO:0140643 | hydroxymethylglutaryl-CoA reductase (NADH) activity | EC 1.1.1.88, RHEA:14833 — exactly this protein's reaction. |
| GO:0016616 | oxidoreductase activity, CH-OH donors, NAD or NADP acceptor | the shared `is_a` parent of both; cofactor-agnostic. |
| GO:1901736 | (R)-mevalonic acid catabolic process | live (relations last edited 2025-08-27), `is_a` GO:0072329 monocarboxylic acid catabolic process. **Zero annotations in all of GOA.** |
| GO:0019287 | isopentenyl diphosphate biosynthetic process, mevalonate pathway | the biosynthetic direction; wrong for this gene. |

Comparator check for the GO:1901736 proposal (CLAUDE.md "Do not add what curators deliberately
declined to add"). The query shape returns positives for sibling "X catabolic process" terms
(GO:0019605 butyrate catabolic process, 3337 annotations; GO:0019543 propionate catabolic
process, 28316), so the zero for GO:1901736 is real and not a malformed query. There is,
however, no comparator cohort to read it against: mevalonate catabolism is known in essentially
this one organism, and its only other pathway enzyme, the mvaB HMG-CoA lyase P13703, carries no
mevalonate-related process term either — its process rows are GO:0006552 leucine catabolic
process and GO:0046951 ketone body biosynthetic process, transferred by TreeGrafter from the
mammalian HMGCL role, which is not what the bacterium does. So the absence reads as nobody
having curated this organism, not as a convention that substrates or catabolic enzymes are
excluded; mvaA performs the chemistry of the step, so the participation test is satisfied.

## InterPro2GO defect

The GO:0004420 row's signatures are, by InterPro's own names, class I/II entries:

```
InterPro:IPR002202 Hydroxymethylglutaryl-CoA reductase, class I/II > GO:0004420
InterPro:IPR023074 Hydroxymethylglutaryl-CoA reductase, class I/II, catalytic domain superfamily > GO:0004420
InterPro:IPR023076 Hydroxymethylglutaryl-CoA reductase, class I/II, conserved site > GO:0004420
```
(`rules/arba/_interpro2go.txt`, version date 2025/09/01). All three therefore assert the NADPH
reaction for every class II NAD(H) enzyme that matches them. The bacterial-specific entry
IPR004553 and the substrate-binding superfamily IPR009029 already use the cofactor-agnostic
GO:0016616, which is the right target for a class I/II signature. Recorded as a `source_defect`
on the GO:0004420 row with `requested_change: REPOINT`.

## PANTHER

P13702 is listed by InterPro as a PTHR10572:SF24 member (HMM assignment) but is **not** a leaf
of the PANTHER 19.0 PTHR10572 tree (checked directly against
`.cache/panther_release/PANTHER19.0.sqlite`: `select family,an from leaf where
accession='P13702'` returns nothing). It therefore receives no PAINT propagation, which is
consistent with its GOA holding no IBA row; `just phylo PSEMV mvaA` reports "no IBA rows;
nothing written". Note that SF24 is the same subfamily as S. cerevisiae HMG1 and human HMGCR,
so the subfamily is **not** a class I selector — see the batch report.

# mvaE (Q9FD70) — *Enterococcus faecalis* bifunctional acetoacetyl-CoA thiolase / class II HMG-CoA reductase

Curation journal, 2026-12-19. No deep-research provider was available in this environment;
this is my own reading of the primary literature with inline provenance.

## Finding the accession

The task gave no accession. Resolved by UniProt REST:
`query=(taxonomy_id:1351) AND (protein_name:"hydroxymethylglutaryl" OR ec:1.1.1.88 OR ec:1.1.1.34
OR gene:mvaE OR gene:mvaS OR ec:2.3.1.9)`. The *E. faecalis* (taxon 1351) entry with gene name
`mvaE` is **Q9FD70** (803 aa, unreviewed/TrEMBL), from EMBL AF290092 / AAG02439, the same
GenBank submission as mvaS (AAG02438). Strain-specific duplicates exist (Q835L3 for V583,
A0ACD6TBQ2 for OG1RF, A0A4U3MLJ4), all 803 aa and all in PTHR18919:SF107; Q9FD70 is the entry
for the species node and the one GOA annotates under the gene symbol `mvaE`, so it is the right
subject. The folder was created with `just fetch-gene ENTFL Q9FD70 --alias mvaE`, which took
`gene_symbol: mvaE` from the record.

PANTHER classification, from the record's own cross-references: `PTHR18919` (ACETYL-COA
C-ACYLTRANSFERASE) and `PTHR18919:SF107` (ACETYL-COA ACETYLTRANSFERASE, CYTOSOLIC). It is
**not** classified in PTHR10572, the HMG-CoA reductase family, even though its C-terminal half
is an HMG-CoA reductase: the 378-residue thiolase domain dominates the HMM assignment. The
record carries both sets of signatures, however (IPR002155/IPR020610/IPR020615/IPR020616/
IPR020617 thiolase, plus IPR002202/IPR004553/IPR023074/IPR023076/IPR009023/IPR009029 HMG-CoA
reductase), together with `CDD cd00644 HMG-CoA_reductase_classII` and `CDD cd00751 thiolase`,
and `NCBIfam TIGR01930 AcCoA-C-Actrans` and `TIGR00532 HMG_CoA_R_NAD`.

## Literature searches run

- Europe PMC `AUTH:"Hedl M" AND (mevalonate OR HMG)` — gave PMID:11914342, the characterisation
  of this protein, and PMID:15028676, the class II minireview.
- Europe PMC `"Enterococcus faecalis" AND (mvaE OR "dual-function protein" OR "acetoacetyl-coenzyme A thiolase")`
  — mostly metabolic engineering; the one structural paper is PMID:37012403.
- Europe PMC `"Enterococcus faecalis" AND "HMG-CoA reductase"` — same.
- QuickGO for every term in the gene's GOA, plus the GO:0019287 comparator queries.

## What the protein does

One polypeptide, two consecutive mevalonate-pathway reactions:
[source: PMID:10894743 "Enterococci uniquely encode a bifunctional protein predicted to possess both 3-hydroxy-3-methylglutaryl coenzyme A (HMG-CoA) reductase and acetyl-CoA acetyltransferase activities."],
[source: PMID:11914342 "Uniquely, the enterococci possess a single open reading frame, mvaE, that appears to encode two enzymes of the mevalonate pathway, acetoacetyl-coenzyme A thiolase and 3-hydroxy-3-methylglutaryl-coenzyme A (HMG-CoA) reductase."],
[source: PMID:11914342 "Western blotting revealed that the mvaE gene product is a single polypeptide in Enterococcus faecalis, Enterococcus faecium, and Enterococcus hirae."],
[source: PMID:11914342 "As predicted, the 86.5-kDa mvaE gene product catalyzed both the acetoacetyl-CoA thiolase and HMG-CoA reductase reactions."],
[source: PMID:11914342 "The mvaE gene product represents the first example of an HMG-CoA reductase fused to another enzyme."].

Domain split:
[source: PMID:37012403 "The N-terminal domain (1-378) harbors the Acetoacetyl-CoA thiolase activity while the C-terminal domain contains the HMG-CoA reductase activity."].

Thiolase half: condensation of two acetyl-CoA to acetoacetyl-CoA (EC 2.3.1.9), with a ping-pong
mechanism and CoA competitive with acetyl-CoA
[source: PMID:11914342 "Kinetic studies of acetoacetyl-CoA thiolase implicated a ping-pong mechanism. CoA acted as an inhibitor competitive with acetyl-CoA."],
[source: PMID:37012403 "Acetoacetyl-CoA thiolase catalyzes the condensation of two acetyl-CoA molecules to produce acetoacetyl-CoA."].
UniProt places the thiolase proton acceptor at Cys372 (PROSITE-ProRule PRU10020); checked against
the sequence with `ai-gene-review sequence-read residues` (residue 372 of Q9FD70 is Cys).

Reductase half: NADPH-dependent reduction of HMG-CoA to mevalonate (EC 1.1.1.34), and *only*
NADPH:
[source: PMID:11914342 "A millimolar K(i) for a statin drug confirmed that E. faecalis HMG-CoA reductase is a class II enzyme. The oxidoreductant was NADP(H)."],
[source: PMID:37012403 "In fact, efHMGR showed no activity when NADH was used and a ten-fold excess of NADH over NADPH could not inhibit the reaction"],
[source: PMID:29224355 "while others use only NADPH, such as HMGR from Enterococcus faecalis"].
This is the point that matters for the GO review: **class II does not mean NAD-dependent.**
[source: PMID:37012403 "While the Class I eukaryotic homologs exclusively utilize NADPH, the Class II prokaryotic homologs can utilize either NADH or NADPH."].

The active-site histidine predicted by sequence comparison is His756
[source: PMID:11914342 "Sequence comparisons with other HMG-CoA reductases suggest that the essential active-site histidine is His756."],
and this is confirmed independently here: a local pairwise alignment of P13702 (P. mevalonii
mvaA) against Q9FD70 (41.6% identity over the aligned region) maps the catalytic His381 of the
P. mevalonii enzyme onto **His756** of mvaE, and Glu83 onto Glu466 and Lys267 onto Lys643.
UniProt independently annotates ACT_SITE 756 as "Proton donor". Residues checked with
`ai-gene-review sequence-read residues`: 756 is His, 466 is Glu and 643 is Lys, so all three
charge-relay residues of the P. mevalonii enzyme are present in the mvaE reductase domain.

Cofactor-specificity residues. The same alignment maps P. mevalonii Asp146 (which
hydrogen-bonds the NAD 2'-OH) onto Tyr526 and Leu148 onto Ser528 of mvaE; both were checked
against the sequence. The structural paper uses HMG-CoA-reductase-domain-local numbering,
offset by exactly 380 from the full-length protein, and names the same pair:
[source: PMID:37012403 "analogous to Ser-148 in efHMGR"] (Ser-148 + 380 = Ser528; Tyr-146 + 380 = Tyr526).
So mvaE carries the Tyr/Ser signature of NADPH-preferring class II reductases, not the
Asp/Leu signature of the NADH-specific P. mevalonii enzyme — an independent, residue-level
confirmation of the measured NADP(H) specificity.

Structure and inhibition:
[source: PMID:37012403 "we report the crystal structures of HMGR from Enterococcus faecalis (efHMGR) in the apo and liganded forms"],
[source: PMID:37012403 "Previous research has shown that statins are weak inhibitors of the Class II HMG-CoA reductases, such as efHMGR, as compared to the nanomolar inhibition of Class I homologs."],
[source: PMID:37012403 "At 50 μM concentration, 315 achieves 80% inhibition of efHMGR as opposed to lovastatin achieving 32% inhibition."].

## Pathway role and the GO:0019287 proposal

Gram-positive cocci have no methylerythritol-phosphate route
[source: PMID:10894743 "Genomic analysis revealed that the staphylococci, streptococci, and enterococci possess genes predicted to encode all of the enzymes of the mevalonate pathway and not the GAP-pyruvate pathway"],
so mvaE supplies steps 1 and 3 of the only route to isopentenyl diphosphate the cell has, and
the segment was reconstituted in vitro with the two E. faecalis enzymes
[source: PMID:12107122 "Coupled conversion of acetyl-CoA to mevalonate was demonstrated by using HMG-CoA synthase and acetoacetyl-CoA thiolase/HMG-CoA reductase from E. faecalis."].

Participation test: mvaE performs the chemistry of two of the three steps — it is the catalyst,
not a substrate or a mere requirement. Comparator check, with the query shape confirmed by
positives: in E. faecalis itself, mvaK1 (Q9FD69), mvaK2 (Q9FD67) and mvaD (Q9FD68) all carry
GO:0019287, as do their V583, S. pneumoniae and S. aureus counterparts; the three upper-pathway
enzymes carry it in none of those species. The cause is a pipeline boundary rather than a
curation convention: the lower enzymes get the term from UniPathway UPA00057 ("isopentenyl
diphosphate biosynthesis via mevalonate pathway") through GO_REF:0000041, while the upper
enzymes are keyed to UPA00058 ("(R)-mevalonate biosynthesis"), which has no GO mapping.
GO:0019287 is not an ancestor or descendant of any term mvaE already carries (its ancestors are
GO:0006084, GO:0006637, GO:0008299-side lipid/isoprenoid terms and so on, but not GO:0015936),
so adding it is coverage rather than redundancy.

## GO rows

Six IEA rows. GO:0003985 (acetyl-CoA C-acetyltransferase activity, from EC 2.3.1.9) and
GO:0004420 (HMG-CoA reductase (NADPH) activity, from EC 1.1.1.34 plus the class I/II InterPro
signatures) are the two measured activities and both are core. GO:0016616 is the
cofactor-agnostic oxidoreductase parent of GO:0004420; GO:0016747 and GO:0016746 are the
acyltransferase parents of GO:0003985; all three are entailed by accepted specific terms, so
TOO_GENERAL. GO:0015936 coenzyme A metabolic process is the usual by-product mapping.

Note on GO:0004420 here versus in the P. mevalonii review. The same InterPro2GO mapping
(IPR002202/IPR023074/IPR023076 → GO:0004420) is a source defect for the NADH-specific
P. mevalonii enzyme and is *correct* for mvaE. That is the point of the defect: a class I/II
signature cannot resolve the cofactor, so it happens to be right for some members and wrong for
others. No defect is recorded on this row.

On GO:0015936: the HMG-CoA reductase reviews in this repository (yeast HMG1/HMG2, S. pombe
hmg1, A. fumigatus hmg1/hmg2, C. albicans HMG1, E. nidulans AN1593) all mark this mapping
over-annotated, while the human ACAT1 review ACCEPTs an IDA row to the same term for a thiolase,
on the grounds that the thiolase reaction interconverts CoA and acyl-CoA species. mvaE is both
enzymes at once. The row's WITH/FROM cites only the HMG-CoA reductase signatures
(IPR002202, IPR004553, IPR009029), so it is the reductase-side mapping that is under review, and
I follow the HMG-CoA reductase precedent: MARK_AS_OVER_ANNOTATED, with the ACAT1 divergence
stated in the reason rather than passed over.

## PANTHER PTHR18919

- Q9FD70 is in PTHR18919:SF107 by HMM assignment but is **not** a leaf of the PANTHER 19.0 tree
  (`select family,an from leaf where accession='Q9FD70'` returns nothing), and it is absent from
  the family's reviewed-entry list; `just phylo ENTFL mvaE` reports "no IBA rows; nothing
  written". None of its GOA rows is an IBA.
- The family's PAINT assertions are all eukaryote-scoped or thiolase-specific: GO:0003985 IBD at
  PTN000432378 (taxon blank, 14 seeds), GO:0005739 and GO:0016125 at PTN000432235 (taxon 2759),
  GO:0016507/GO:0006635 at PTN000432325 (2759), GO:0003988/GO:0006635 at PTN001823071,
  GO:0005829 at PTN001823166 (taxon 1236, Gammaproteobacteria), plus three IRDs. Nothing in
  PTHR18919's PAINT set asserts an HMG-CoA reductase activity, so the reductase half of mvaE is
  invisible to this family's annotation, and the subfamily name "ACETYL-COA ACETYLTRANSFERASE,
  CYTOSOLIC" is a eukaryotic label carried into bacteria. Reported to the coordinator.

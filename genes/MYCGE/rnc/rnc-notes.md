# rnc (MG367, P47607) notes — Mycoplasma genitalium G37

Part of the M. genitalium whole-cell-model (Karr et al. 2012, PMID:22817898) essentiality
mismatch batch 2: the model predicts that disrupting rnc is near-lethal, yet Glass et al.
2006 (PMID:16407165) isolated a transposon disruption mutant.

## Literature search (manual; no deep-research provider available)

Date: 2026-12-06. PubMed MCP queries and outcome:

| Query | Hits | Relevant |
|---|---|---|
| `Mycoplasma ribonuclease III` | 1 | PMID:14675626 (chlorella virus RNase III; says it is most closely related to M. pneumoniae RNase III; phylogeny only, not used) |
| `Mycoplasma ribonuclease RNA degradation` | 9 | PMID:17872508 and PMID:22605341 (M. genitalium RNase R, the only identified exoribonuclease; processes pre-tRNA 3' ends), PMID:33788943 (MgR structure), PMID:18399989 (no polyadenylation in M. gallisepticum); others irrelevant (cell-culture contamination, RNase P RNA, tmRNA) |
| `ribonuclease III essential Bacillus subtilis toxin` | 2 | PMID:23300471 (Durand 2012: B. subtilis RNase III is essential only because it silences prophage toxin mRNAs), PMID:22229825 (bsrG/SR4; RNase III not essential for that TA system) |
| `Mycoplasma pneumoniae RNase Y RNase J` | 0 | — |
| `Mycoplasma pneumoniae essential genes transposon Lluch-Senar` | 3 | none on rnc |
| `Lluch-Senar M[Author] minimal cell essentiality small ORFs` | 1 | PMID:25609650 (M. pneumoniae essentiality); supplementary gene tables not accessible here, rnc status not checked |
| `minimal cell JCVI-syn3A essential genes Breuer` | 3 | PMID:30657448 (syn3A metabolic model); full text does not mention rnc or RNase III; not used |

No paper assays M. genitalium RNase III (MG367) itself: no enzyme assay, structure,
localisation, or substrate mapping. The only experimental data on the gene are the
transposon disruption (Glass 2006) and the growth measurement of that strain by Karr et
al. (below). Hutchison 2016 (PMID:27013737, syn3.0) is abstract-only in the cache and
was not used for rnc.

## Identity and sequence

- 262 aa, PE 3 (homology only). HAMAP MF_00104 (RNase III), NCBIfam TIGR02191, PROSITE
  PS00517 (RNase III signature) and PS50142 (RNase III domain), CDD cd00593 RIBOc.
- RNase III catalytic domain residues 18-141. Catalytic residues retained, checked
  against the UniProt sequence: Glu59 (Mg2+), Asp63 (active site; signature
  `RLEFLGDA`, residues 57-64), Asp127 (Mg2+) and Glu130 (active site, Mg2+) in
  `TENTVGDVLE` (121-130). So the catalytic E-box and the second acidic cluster are intact;
  not a pseudoenzyme.
- No double-stranded RNA-binding domain is recognised: UniProt lists only the RNase III
  domain (no PF00035 dsrm, no PROSITE PS50137), and in the PANTHER alignment the E. coli
  seed's region 145-223 (its dsRBD) has no counterpart in rnc
  (`seed_regions_without_target: [145-223]`). The C-terminal ~120 residues of MG367 are
  unassigned. The RNase III catalytic domain dimer itself binds dsRNA (Mini-III enzymes
  lack a dsRBD and still cleave), so lack of a dsRBD does not argue against dsRNA binding
  or activity, but substrate recognition may differ from E. coli RNase III. Not tested.

## Ribonucleases encoded by M. genitalium (UniProt REST, organism 243273, 2026-12-06)

| Locus | Gene | Protein | Whole-cell model assignment |
|---|---|---|---|
| MG367 | rnc | RNase III | RNACleavage_RNAseIII_* (rRNA, tRNA 3' ends, scRNA) |
| MG139 | rnj | RNase J | RNACleavage_RNAseJ_* (16S/23S 5' ends) |
| MG130 | rny | RNase Y | modelled as `cpdB` (2',3'-cyclic-nucleotide phosphodiesterase, reactions CpdB1-4) — a different function |
| MG104 | rnr | RNase R | RNACleavage_RNAseR_* |
| MG465 | rnpA | RNase P protein | RNACleavage_RNAseP_* |
| MG057 | rnmV | RNase M5 (5S rRNA maturase) | "small primase-like protein", no reaction |
| MG388 | ybeY | endoribonuclease YbeY | "putative metalloprotease", no reaction |
| MG199 | rnhC | RNase HIII | no reaction |

No Mini-III (mrnC) homolog was returned. So of the enzymes that mature rRNA ends without
RNase III in B. subtilis (RNase J1, Mini-III, RNase M5 [PMID:23300471 "the enzymes that
catalyze the final steps of rRNA maturation, RNase J1 [20], Mini-III [21] and RNase M5
[22], function efficiently without prior RNase III action."]), M. genitalium has RNase J
and RNase M5 but not Mini-III. It also has RNase Y and YbeY, which the model does not use
for RNA processing (it gives them other, probably wrong, functions).

## What the model assumes (CovertLab/WholeCell, commit 6cdee6b355aa0f5ff2953b1ab356eea049108e07)

`src/+edu/+stanford/+covert/+cell/+sim/+process/RNAProcessing.m` header (read
2026-12-06):

- "45S rRNA transcripts are cleaved by ribonuclease III (MG_367_DIMER) into 5S, 16S, and
  23S rRNA precursors", then RNase J (5' ends), RsgA (16S 3' end) and DeaD finish them;
  9S -> 5S has no enzyme.
- RNase III is also assigned "3' end tRNA precursors" and the scRNA (4.5S) precursor.
- The `catalysisMatrix` requires RNase III (with RNase J, RsgA and DeaD) for every
  unprocessed rRNA transcript, and RNase III plus RNase P for every unprocessed tRNA
  transcript. It is an AND requirement with no alternative route. With rnc deleted,
  newly made rRNA, tRNA and scRNA can never mature; the cell lives on its initial mature
  RNA pools, which is why simulated growth falls to ~0.05-0.06 h-1 (wild type ~0.16) and
  no division occurs (data/deletionStrainSimulations.json, 6/6 strains).

The model's assignment of RNase III to rRNA precursor processing agrees with the
reviewed annotation (GO:0004525, GO:0006364). Two parts are over-specific or wrong:

1. Making RNase III cleavage an obligatory first step: in bacteria where rnc can be
   removed, rRNA still matures through other enzymes (E. coli, S. aureus; in B. subtilis
   only trace 30S precursor accumulates without RNase III [PMID:23300471 "only trace
   amounts of 30S rRNA precursor, much lower than in E."]).
2. Assigning tRNA 3'-end maturation to RNase III: in M. genitalium the exoribonuclease
   RNase R removes 3' trailers and makes mature tRNA 3' ends in vitro [PMID:22605341
   "the only exoribonuclease identified in M. genitalium, RNase R, is able to remove tRNA
   3'-trailers and generate mature 3'-ends"]. RNase III may cleave some
   polycistronic precursors, but it is not the tRNA 3'-end maturase.

## Experimental phenotype of the disruption strain

- Glass 2006 (PMC1324956; full text read on the PMC web page, not cached — the cache
  holds only the abstract): rnc is among the 100 dispensable genes. Their criteria: an
  insertion counted as disruptive only if after the first three codons and before the
  3'-most 20% of the coding sequence; colonies were filter-subcloned and checked by
  quantitative PCR for residual wild-type copies, because many primary colonies were
  mixtures. The supplementary Table 2 with the insertion coordinates could not be
  downloaded (PMC served a bot-check page; Europe PMC says the article is not open
  access), so the exact insertion site in MG367 was not verified here.
- Karr 2012 measured the growth of the Glass disruption strains in SP-4 [PMID:22817898
  "M. genitalium wild type and mutant strains with single-gene disruptions by transposon
  insertion (Glass et al., 2006) were grown in Spiroplasma SP-4 culture media"]. The
  per-strain values are in the repository's `data/singleGeneDeletions.csv`: MG_367 rnc,
  3 replicates, doubling time 8.83 ± 0.25 h; wild type 9.03 ± 0.89 h (9 replicates);
  normalised 0.98. **The rnc disruption strain grows at the wild-type rate.**
  `data/allDeletionSimulations.json` records the experimental essentiality of MG_367 as
  "N" (non-essential).

## Essentiality mismatch: which explanation?

(a) Insertion did not inactivate the gene — cannot be excluded without the insertion
coordinate, but Glass's criteria exclude the first three codons and the last 20% of the
CDS, and the dispensable list was built from subcloned, qPCR-checked strains. A
mixed-population artefact would not give a clean wild-type growth rate in Karr's
replicate measurements as easily as a true null would; still, nobody has shown loss of
RNase III protein or activity in the strain. Possible, not supported.

(b) Another gene product does the job — plausible in part. M. genitalium has RNase J,
RNase Y, YbeY, RNase M5 and RNase R, which in other Firmicutes and E. coli mature rRNA
ends and degrade spacers without prior RNase III cleavage. No Mini-III. Untested in M.
genitalium.

(c) The model's gene-function assignment is over-specific — yes for tRNA 3' ends (RNase R
does this in M. genitalium, PMID:22605341) and for making RNase III the obligatory first
cut; the rRNA processing assignment itself is reasonable.

(d) The function is real but not essential — best supported. Across bacteria rnc is
"generally not essential" [PMID:23300471 "its gene is generally not essential, with the
remarkable exception of that of Bacillus subtilis"], and the B. subtilis exception is not
rRNA processing but silencing of prophage toxin mRNAs [PMID:23300471 "the essential role
of RNase III in this organism is to protect it from the expression of toxin genes borne
by two prophages"]; with the prophages deleted, B. subtilis Δrnc grows at the wild-type
rate (Table 1 of that paper: 24.9 vs 23.9 min). M. genitalium has no such prophages (no
evidence of RNase III-dependent toxin-antitoxin systems). The model hard-codes RNase III
as an absolute requirement for maturation of every rRNA, tRNA and scRNA transcript.

(e) Later screens — not resolved here. M. pneumoniae (Lluch-Senar 2015, PMID:25609650)
and JCVI-syn3.0/3A essentiality calls for rnc were not accessible in this session.

Conclusion: (d), with (b)/(c) as the mechanism: RNase III does process rRNA precursors,
but the cell does not depend on it; the model encodes an obligatory RNase III step and
an RNase III-dependent tRNA 3'-end step that the biology does not require. Caveat (a)
remains open until the insertion site is checked.

## Annotation decisions (summary)

- GO:0004525 ribonuclease III activity (IBA, IEA): ACCEPT, core. Catalytic residues
  intact; HAMAP MF_00104; seeds bracket the node, E. coli RNase III on rnc's branch.
- GO:0006364 rRNA processing (IEA): ACCEPT, core (the activity performs the precursor
  cleavage; dispensability does not change what it does).
- GO:0006396 RNA processing (IBA, IEA): TOO_GENERAL (rRNA processing is accepted; the
  rows' own evidence, a family root that includes Dicers, stops at RNA processing).
- GO:0003725 dsRNA binding (IBA): KEEP_AS_NON_CORE; true of the substrate-binding
  catalytic domain, but the seeds are eukaryotic dsRBD proteins, rnc is outside their
  clade and has no dsRBD.
- GO:0003723 RNA binding (IEA): TOO_GENERAL.
- GO:0006397 mRNA processing (IEA, UniRule): KEEP_AS_NON_CORE (family generalisation;
  no M. genitalium data).
- GO:0010468 regulation of gene expression (IBA): MARK_AS_OVER_ANNOTATED; all seeds are
  eukaryotic Dicer/RNAi proteins and rnc is outside their clade.
- GO:0005737 cytoplasm (IEA): ACCEPT (prokaryote). GO:0005829 cytosol (IBA): ACCEPT.

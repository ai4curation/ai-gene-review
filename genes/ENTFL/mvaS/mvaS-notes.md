# mvaS (Q9FD71) — *Enterococcus faecalis* HMG-CoA synthase

Curation journal, 2026-12-19. No deep-research provider was available in this environment,
so this is my own reading of the primary literature with inline provenance.

## Literature searches run

- Europe PMC `"Enterococcus faecalis" AND ("HMG-CoA synthase" OR "3-hydroxy-3-methylglutaryl-coenzyme A synthase" OR mvaS)`
  — most hits are metabolic-engineering papers that merely express *mvaS*; the two that
  characterise the enzyme are PMID:12107122 and PMID:22510038.
- Europe PMC `AUTH:"Hedl M" AND (mevalonate OR HMG)` — the Rodwell/Stauffacher series on the
  E. faecalis mevalonate enzymes.
- UniProt REST for *E. faecalis* entries with EC 2.3.3.10 and for the PDB/reference list of Q9FD71.
- QuickGO for GO:0004421, GO:0006084, GO:0016746 and GO:0019287 (including per-taxon queries for
  the comparator check below).

## What the protein is

Second enzyme of the mevalonate pathway in a Gram-positive coccus that has no
methylerythritol-phosphate route
[source: PMID:10894743 "Genomic analysis revealed that the staphylococci, streptococci, and enterococci possess genes predicted to encode all of the enzymes of the mevalonate pathway and not the GAP-pyruvate pathway"].
*mvaS* sits immediately upstream of *mvaE* in the same operon (EMBL AF290092 encodes
AAG02438 = mvaS and AAG02439 = mvaE).

Biochemistry, from the purified recombinant protein:
[source: PMID:12107122 "We used the PCR and Enterococcus faecalis genomic DNA to isolate the mvaS gene that encodes 3-hydroxy-3-methylglutaryl coenzyme A (HMG-CoA) synthase, the second enzyme of the mevalonate pathway."],
[source: PMID:12107122 "The expressed enzyme was purified by affinity chromatography on Ni(2+)-agarose to apparent homogeneity and a specific activity of 10 micromol/min/mg."],
[source: PMID:12107122 "Analytical ultracentrifugation showed that the enzyme is a dimer (mass, 83.9 kDa; s(20,w), 5.3)."],
[source: PMID:12107122 "The stoichiometry per monomer of acetyl-CoA binding was 1.2 +/- 0.2 and that of covalent acetylation was 0.60 +/- 0.02."].
The covalent acetyl-enzyme intermediate is the mechanistic signature of this family, and the
same paper demonstrated the enzyme working inside the pathway:
[source: PMID:12107122 "Coupled conversion of acetyl-CoA to mevalonate was demonstrated by using HMG-CoA synthase and acetoacetyl-CoA thiolase/HMG-CoA reductase from E. faecalis."].

Active site. UniProt carries ACT_SITE 79 (proton donor/acceptor), 111 (acyl-thioester
intermediate, `ECO:0000269|PubMed:16245942`) and 233 (proton donor/acceptor). All three were
checked against the sequence with `ai-gene-review sequence-read residues` (Glu79, Cys111,
His233 — all matching Q9FD71 sequence version 1). The hymeglusin cocrystal confirms Cys111 as
the nucleophile and Glu79/His233 as the polar contacts:
[source: PMID:22510038 "it was contiguous with the active site Cys111 side chain in all four copies; this was indicative of a covalent adduct that would be anticipated following hymeglusin modification of mvaS"],
[source: PMID:22510038 "Previous kinetic and structural studies have consistently suggested that Glu79 functions as a general acid/base during catalysis"].
Note that PMID:12107122's abstract attributes the pKa 8.8 to "presumably Glu78"
[source: PMID:12107122 "The pH activity profile, optimum activity at pH 9.8, yielded a pK(a) of 8.8 for a dissociating group, presumably Glu78."];
residue 78 of Q9FD71 is Thr and residue 79 is Glu, so the later structural work's Glu79 is the
correct numbering. This is a residue-numbering slip in a paper, not a database defect.

Inhibition and essentiality. Hymeglusin forms a thioester adduct with Cys111 and stops growth:
[source: PMID:22510038 "Hymeglusin blocks growth of Enterococcus faecalis."],
[source: PMID:22510038 "Cells maintained in the presence of inhibitor exhibited no growth over the 5 hour course of the experiment."].
In the closely related *S. pneumoniae* the gene is essential and its loss is rescued by mevalonate:
[source: PMID:10894743 "Allelic replacement of the HMG-CoA synthase gene rendered the organism auxotrophic for mevalonate and severely attenuated in a murine respiratory tract infection model."].
The bacterial active-site tunnel is far more occluded than the eukaryotic funnel, which is why
the adduct is more stable here than in human HMGCS (PMID:22510038).

## GO rows and reasoning

Three IEA rows: GO:0004421 (from IPR013746 + RHEA:10188 + EC:2.3.3.10 + PANTHER:PTN001725554),
GO:0006084 (IPR013746 + PTN001725554) and GO:0016746 (IPR016039, Thiolase-like).

- GO:0004421 is exactly the curated, experimentally measured reaction → ACCEPT, core.
- GO:0016746 acyltransferase activity is the thiolase-like-fold parent and is entailed by
  GO:0004421 (`is_a` chain GO:0004421 → GO:0046912 → GO:0016746), so TOO_GENERAL, as in the
  ERG13, hcs1 and CANAL ERG13 reviews.
- GO:0006084 acetyl-CoA metabolic process is correct — acetyl-CoA is a direct substrate — but
  less specific than the evidence warrants, and GO:0019287 (isopentenyl diphosphate
  biosynthetic process, mevalonate pathway) is an `is_a` descendant of it. MODIFY, as ERG13 and
  hcs1 did for their GO:0008299 rows.

I did not add GO:0019287 as a separate `NEW` row, because CLAUDE.md forbids proposing a term
that is a descendant of one the gene already carries; the right move is to refine the existing
row.

What the row's own evidence does and does not establish. IPR013746 is the HMG-CoA synthase
C-terminal domain and PTN001725554 is a PANTHER node in PTHR43323:SF2, so the signatures place
the protein in the HMG-CoA synthase family. The family alone does not fix the pathway: the very
node this row cites, PTN001725554 (PTHR43323 AN353, a 4-leaf Bacillales speciation node),
contains *Bacillus subtilis* PksG (P40830), the polyketide 3-hydroxy-3-methylglutaryl-ACP
synthase of bacillaene biosynthesis, in an organism that has no mevalonate pathway, and
*Yersinia pestis* YPO1457, likewise from a species without one. The mevalonate-pathway
assignment therefore rests on this gene's own experimental evidence — the coupled acetyl-CoA to
mevalonate conversion with the E. faecalis enzymes, the mevalonate auxotrophy of the
S. pneumoniae knockout, and UniProt's `ECO:0000269`-curated FUNCTION and PATHWAY lines — and the
MODIFY reason says so.

Comparator check for GO:0019287 (which the gene does not currently carry at any level below
GO:0006084). The other three enzymes of the same E. faecalis mva operon region all carry it:
mvaK1 (Q9FD69), mvaK2 (Q9FD67) and mvaD (Q9FD68), as do their S. pneumoniae, S. aureus and
V583 counterparts. The upper-pathway enzymes (thiolase, HMG-CoA synthase, HMG-CoA reductase) do
not, in any of those species. The reason is mechanical, not curatorial: GO:0019287 reaches the
lower enzymes through the UniPathway pipeline (GO_REF:0000041) from UPA00057 "isopentenyl
diphosphate biosynthesis via mevalonate pathway", while the upper enzymes carry UPA00058
"(R)-mevalonate biosynthesis" (mvaS's own `DR UniPathway; UPA00058; UER00102.`), which has no GO
mapping. So the absence is a pipeline boundary, and comparators in the same role — consecutive
enzymes of the same pathway in the same organism — do carry the term.

## PANTHER PTHR43323

- Q9FD71 is in PTHR43323:SF2 by HMM assignment but is **not** a leaf of the PANTHER 19.0 tree
  (`select family,an from leaf where accession='Q9FD71'` returns nothing), which is why its rows
  are IEA rather than IBA and why `just phylo ENTFL mvaS` reports "no IBA rows; nothing written".
- The family's only molecular-function PAINT assertion, GO:0004421 IBD at PTN000222418, sits at
  **AN0, the root** of the 197-leaf tree, seeded entirely by eukaryotic HMGCS genes
  (MGI:101939, MGI:107592, PomBase SPAC4F8.14c, RGD:2804, RGD:70970, SGD S000004595,
  UniProtKB:P23228, P54868, Q4P3F1). It therefore descends to every leaf, PksG included.
- PTN001725554 (AN353) is three steps below the root, reached through a HORIZONTAL_TRANSFER node
  (AN349), and its four leaves are S. aureus Q2FV76 (mvaS, adjacent to the S. aureus mvaA), 
  L. monocytogenes Q8Y781 (lmo1415, uncharacterised and not the HMGS adjacent to the Listeria
  mvaA lmo0825), Y. pestis Q0WGW3 and B. subtilis P40830 (PksG). Reported to the coordinator as
  a `functional_coherence` problem for PTHR43323:SF2 and as a reason not to treat that node as a
  safe selector for mevalonate-pathway HMG-CoA synthase.

## InterPro2GO observation (no row affected)

`rules/arba/_interpro2go.txt` still maps IPR013746 to `GO:0010142`, which QuickGO reports as
obsolete ("obsolete farnesyl diphosphate biosynthetic process, mevalonate pathway"). No row in
this gene's GOA carries that term, so there is nothing to record as a `source_defect` here; it
is passed to the coordinator as a pipeline observation instead.

# Smpd1 (mouse, UniProt Q04519) — review notes

Curation journal for `Smpd1-ai-review.yaml`. Status DRAFT. All 108 GOA rows reviewed, covering 35
distinct GO terms; every row carries its own review block and rows sharing a term share a verdict.

## What the gene is

Acid sphingomyelinase: a lysosomal and secreted glycoprotein that hydrolyses sphingomyelin to
ceramide and phosphocholine [source: PMID:27435900 "Acid sphingomyelinase (ASMase, ASM, SMPD1) converts sphingomyelin into ceramide, modulating membrane properties and signal transduction."]. The catalytic
domain is calcineurin-like with two zinc ions [source: PMID:27435900 "The catalytic domain adopts a calcineurin-like fold with two zinc ions and a hydrophobic track leading to the active site."] and the
saposin domain must open onto it for activity. One transcript gives two pools
[source: file:mouse/Smpd1/Smpd1-uniprot.txt "Exists as two enzymatic forms that arise from alternative trafficking of a single protein precursor, one that is targeted to the endolysosomal compartment, whereas the other is released extracellularly"]; knockout macrophages secrete none of the
zinc-stimulated activity [source: PMID:8702487 "Remarkably, peritoneal macrophages from mice in which the acid SMase gene had been disrupted by homologous recombination secreted no Zn-SMase activity, indicating that this enzyme and the intracellular lysosomal SMase, which is Zn-independent, arise from the same gene."].

Why it is in the inflammasome batch: caspase-7, activated by caspase-1, cleaves the secreted enzyme
and the ceramide it then makes reseals the membrane [source: PMID:35705808 "Mechanistically, caspase-7 counteracts gasdermin D pores and preserves cell integrity by cleaving and activating acid sphingomyelinase (ASM), which thereby generates copious amounts of ceramide to enable enhanced membrane repair."]. The classic mouse genetics is the ceramide-apoptosis axis [source: PMID:8706124 "Acid sphingomyelinase knockout mice also expressed defects in radiation-induced ceramide generation and apoptosis in vivo."].

## Sources read

- `Smpd1-uniprot.txt` (Q04519): all four FUNCTION blocks (precursor, lysosomal, secreted,
  caspase-7-processed), CATALYTIC ACTIVITY (EC 3.1.4.12 and EC 3.1.4.3 with their Rhea ids), COFACTOR,
  ACTIVITY REGULATION, SUBUNIT, SUBCELLULAR LOCATION, PTM, DISRUPTION PHENOTYPE, MISCELLANEOUS and the
  signal, chain, domain and zinc-binding features. DE names, keywords and `DR GO` lines are cited as
  support nowhere.
- `publications/PMID_*.md` for all nine PMIDs on GOA rows. Full text is cached for 23046545, 23973266,
  27435900 and 35705808; 8702487, 8706124, 9660788, 16025116 and 22383528 are abstract-only, and each
  `reference_review` says so.
- QuickGO for the ancestry behind each TOO_GENERAL call (GO:0061750 under GO:0004767 under GO:0016787;
  GO:0046513 under GO:0006672; GO:0001778 under GO:0042060; GO:0036019 under GO:0005764).
- Related reviews at HEAD (`genes/human/SMPD1`, `CASP1`, `GSDMD`, `NLRP3`, `PYCARD`, and
  `genes/mouse/Casp1`, `Nlrp3`) were consulted; mouse Casp1's own review already records the ASM link
  through caspase-7.

## Calls worth recording

- **This is a mouse review, and most of its rows are not mouse evidence.** Of 108 rows, the large
  majority arrive by MGI mouse-human orthology (GO_REF:0000119), mouse-rat orthology
  (GO_REF:0000096), Ensembl Compara (GO_REF:0000107), curator similarity (GO_REF:0000024) or UniProt's
  combined automatic pipeline (GO_REF:0000120), almost all from human SMPD1 (P17405). Where mouse
  evidence independently establishes the same claim - the two catalytic activities, the extracellular
  and lysosomal locations, sphingomyelin catabolism, ceramide biosynthesis, plasma membrane repair,
  apoptosis, zinc binding - the transferred rows are ACCEPTed alongside the direct ones. The
  stimulus-response and regulatory rows that exist only by transfer are KEEP_AS_NON_CORE with the
  donor stated and the doubt recorded; none is removed on the strength of its evidence code, and no
  donor annotation was read.
- **PMID:16025116 on an Smpd1 row.** One IDA row for acid sphingomyelin phosphodiesterase activity
  cites the positional cloning of the *fro* mutation as an *Smpd3* deletion. The entry is
  abstract-only, so a control ASM assay in the full text cannot be ruled out, and the activity is
  established by four other direct rows plus the crystal structure. The row is therefore **ACCEPTed**
  and a `WRONG_REFERENCE` defect (resource MGI, `CHECK`, confidence **SUSPECTED**) asks the resource to
  verify the citation — the paralogue-in-the-title case is explicitly the "could be overturned by the
  unread part" category, so no stronger claim is made and no REMOVE.
- **PMID:22383528 is also principally an Smpd3 paper**, but its abstract states the Smpd1-null
  measurement ("cholesterol levels were also elevated in lipid rafts from mouse fibroblasts deficient
  in lysosomal acid SMase activity"), so the cholesterol-metabolism row has real support for this gene
  and is kept as non-core. No defect is raised.
- **Pyroptosis direction.** `GO:0070269` arrives by orthology with `acts_upstream_of_or_within`, but
  the mouse evidence has ASM *repairing* gasdermin-D pores. Kept as non-core with the direction stated
  plainly in the reason, and raised as a question, rather than removed.
- **Two catalytic terms both kept.** `GO:0004767` sphingomyelin phosphodiesterase activity names the
  reaction and is not called TOO_GENERAL under the 2026-11-14 maintainer ruling; `GO:0061750` (acid)
  is the more informative child and both are ACCEPTed as core. `GO:0016787` hydrolase activity is the
  TOO_GENERAL one.
- **`GO:0034480` phosphatidylcholine phospholipase C activity** is KEEP_AS_NON_CORE, not removed:
  UniProt carries EC 3.1.4.3 and the Rhea reactions for this entry and states the activity explicitly,
  so it is a genuine secondary activity whose physiological weight is unknown. This also keeps the
  review clear of an `ec_class_conflict`.
- **Locations.** Lysosome (root organelle) and endolysosome are both ACCEPTed, as are the
  extracellular region rows. Endosome, plasma membrane, lipid droplet and lamellar body are
  KEEP_AS_NON_CORE: each is coherent with the mechanism but rests on propagation or on a UniProt
  keyword, and the protein is a soluble hydrolase with no membrane anchor.
- **No `NEW` rows and no REMOVEs.** Nothing in the set is contradicted, and the one row with a
  questionable basis is a reference problem rather than a wrong claim.

## Limits of this review

- No provider deep research file exists for this gene and none was generated. MGI's gene description is
  not fetched for mouse (`projects/MOD_DESCRIPTIONS.md`), and mgi.org is unreachable here.
- No PANTHER tree: `data.pantherdb.org` is blocked, so `Smpd1-phylo.yaml` does not exist and no node
  placement is asserted. All five IBA rows are accepted, so none needed tree evidence.
- The human (P17405) and rat (F7ETC0, RGD:1549719) donor annotations behind the orthology and Compara
  rows were not read; the human SMPD1 review at HEAD was consulted for consistency but its rows are
  not cited as evidence.

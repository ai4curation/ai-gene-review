# ACAT2 (human) review notes

UniProt Q9BWD1 (THIC_HUMAN), HGNC:94, 397 aa, cytosolic acetoacetyl-CoA thiolase ("CT").
PANTHER PTHR18919:SF107 (ACETYL-COA ACETYLTRANSFERASE, CYTOSOLIC). No deep-research provider
file exists (no provider keys in this environment); these notes are my own literature work.

## Nomenclature hazard

"ACAT2" is also the old name of SOAT2 (acyl-CoA:cholesterol acyltransferase 2, sterol
O-acyltransferase), an unrelated ER membrane enzyme, and "ACAT1" of SOAT1. Much of the
literature that a search for "ACAT2" returns (ACAT2-deficient mice, ACAT2 inhibitors,
intestinal cholesterol esterification) is about SOAT2. Every paper used below was checked for
which enzyme it means. The human ACAT1 review already removes a cholesterol O-acyltransferase
row that came from this confusion.

## Literature search (2026-12-19)

Europe PMC queries:

- `"cytosolic acetoacetyl-CoA thiolase" OR "cytosolic acetoacetyl-coenzyme A thiolase"`: 458
  hits, mostly omics papers that list the gene. Useful primary papers: Song 1994 cDNA cloning
  (PMID:7911016), the 2005 crystal structures (PMID:15733928), fibroblast immunotitration
  (PMID:8725269), a 1984 putative CT-deficiency patient (PMID:6150136).
- `TITLE:"acetoacetyl-CoA thiolase" AND (cytosolic OR cytoplasmic)`: 23 hits; the human ones are
  those above plus a Japanese review of CT deficiency (PMID:9590069, no abstract).
- `(ACAT2 OR Acat2) AND ("acetyl-CoA acetyltransferase 2" OR ...) AND (knockout OR deficient OR
  null)`: 409 hits, dominated by cancer papers. Read: melanoma SOX10-ACAT2 (PMID:41694582, full
  text), pancreatic cancer lactylation (PMID:40467104, full text), oesophageal cancer
  radioresistance/ferroptosis (PMID:37244629, abstract), gastric cancer YAP1 (PMID:38670954,
  abstract). Mouse papers are in the mouse Acat2 notes.
- `(SREBP OR "sterol regulatory element") AND ("acetoacetyl-CoA thiolase" OR Acat2 ...)`: the
  combined SREBP-transgenic/Scap-knockout mouse array study (PMID:14512514, abstract) and recent
  cancer papers in which SREBF2 drives ACAT2 (PMID:41654690, not read).

## Biochemistry

- Identity of the cDNA and activity. [source: PMID:7911016 "In vivo expression analysis showed that HCT10 encoded potassium-ion non-activated acetoacetyl-CoA thiolase with no 3-ketooctanoyl-CoA thiolase activity, which is characteristic for CT."] Partial peptide sequences of the purified
  liver enzyme matched the clone [source: PMID:7911016 "Partial polypeptide sequences from purified human CT were present in the deduced sequence."]. So the substrate range is acetoacetyl-CoA, not
  longer 3-oxoacyl-CoAs, and the enzyme is not potassium-activated (unlike mitochondrial T2/ACAT1).
- Structure. Homotetramer with the classical thiolase catalytic triad [source: PMID:15733928 "CT is a homotetramer of exact 222 symmetry."] [source: PMID:15733928 "the three catalytic residues Cys92, His 353, Cys383, and the two oxyanion holes, is highly conserved between the human and bacterial Zoogloea ramigera thiolase"]. CoA-bound structure (PDB 1WL4) gives the CoA contacts in UniProt.
- Pathway. The structural paper and Reactome place CT at the first step of cholesterol synthesis
  [source: PMID:15733928 "CT catalyses the condensation of two molecules of acetyl-CoA to acetoacetyl-CoA, which is the first reaction of the metabolic pathway leading to the synthesis of cholesterol."]
  [source: Reactome:R-HSA-8848215 "This is the first step in the biosynthesis of cholesterol"].
- Contribution in cells. In control fibroblasts CT is about a third of K+-independent
  acetoacetyl-CoA thiolase activity [source: PMID:8725269 "In the case of AACoAT activity in the absence of potassium ion, 26-38%, 40-47%, and 11-20% of the total activity derived from CT, T1, and T2, respectively."].
- Direction. The thiolase equilibrium favours thiolysis; the rat liver cytosolic enzyme
  synthesises acetoacetyl-CoA at about 5% of its thiolysis rate [source: PMID:4156910 "When saturated with substrate the rate of acetoacetyl-CoA synthesis is 0.055 times the rate of acetoacetyl-CoA thiolysis."]. Condensation in the cytosol is pulled by HMG-CoA synthase. UniProt Q9BWD1 gives
  only the thiolytic direction as physiological ("PhysiologicalDirection=right-to-left";
  RHEA:21038, evidence ECO:0000305 citing PMID:7911016), while its FUNCTION line says the enzyme is
  involved in cholesterol biosynthesis, which needs the condensing direction. Recorded as a CHECK
  source defect on the UniProt reference.

## Localization

- Cytosol: the enzyme was purified from liver cytosol and is defined by that fraction
  (PMID:7911016 title and abstract; UniProt SUBCELLULAR LOCATION "Cytoplasm, cytosol" with
  ECO:0000305 to that paper). No mitochondrial targeting sequence in isoform 1. Isoform 2
  (Q9BWD1-2, cDNA only, PMID:14702039) replaces residues 1-19 with a 48-residue arginine- and
  serine-rich N-terminus; whether that extension targets anything has not been tested.
- Exosome proteomics (PMID:23533145) detects it, as it detects many abundant cytosolic proteins.

## Disease

- A putative CT deficiency was reported in 1984 [source: PMID:6150136 "Enzyme analysis in cultured fibroblasts revealed a probable deficiency in cytosolic acetoacetyl-CoA thiolase which was about half the control activity with normal mitochondrial thiolase activities."], but it was never
  confirmed at the gene level and the cell lines were lost [source: PMID:8725269 "The two cell lines from patients with CT deficiency have become extinct."]. No ACAT2 Mendelian disease is established.

## Cancer-cell literature (non-canonical claims)

- Melanoma: knockdown lowers cellular cholesterol, rescue restores nascent sterol-pathway
  metabolites [source: PMID:41694582 "ACAT2 knockdown using two independent shRNAs reduced intracellular cholesterol levels (Fig. 4c)"] [source: PMID:41694582 "rescue expression of ACAT2 markedly increased the levels of nascent metabolites in the cholesterol synthesis pathway that were suppressed by SOX10 depletion"]. This is the most direct human-cell evidence that ACAT2 feeds de novo sterol
  synthesis. Used for the NEW GO:0019287 row.
- Pancreatic cancer: a claimed protein lysine acetyltransferase activity on MTCH2 K100
  [source: PMID:40467104 "ACAT2 acetylates mitochondrial carrier homolog 2 (MTCH2), stabilising it and disrupting oxidative phosphorylation"]. The in vitro assay used Flag-ACAT2 immunoprecipitated
  from HEK293T cells, which cannot exclude a co-precipitating acetyltransferase, and a cytosolic
  thiolase acetylating a mitochondrial outer-membrane protein is mechanistically unprecedented.
  Not annotated; raised as a question.
- Oesophageal cancer radioresistance via ferroptosis suppression (PMID:37244629) and gastric
  cancer SETD7/YAP1 (PMID:38670954): phenotypes downstream of the metabolic role; not annotated.

## Phylogeny (ACAT2-phylo.yaml)

- The vertebrate cytosolic thiolase clade enters animals through a horizontal-transfer node from
  Proteobacteria (PTN009034459) and sits in SF107 with bacterial PhaA/BktB-type biosynthetic
  thiolases, not with mitochondrial ACAT1 (SF156/SF145). The only IBA (GO:0003985 from the family
  root PTN000432378) is sound; ACAT2 is itself a seed.
- Mouse has two tandem copies (Acat2 and Acat3) from a murine duplication (PTN000432140); both
  are co-orthologs of human ACAT2 (see mouse Acat2 notes).

## Annotation decisions (summary)

- GO:0003985 (IBA, IDA, IEA): accept, core.
- Cytosol (IEA, TAS x2): accept, core location. Cytoplasm IDA: TOO_GENERAL beside cytosol.
- Generic acyltransferase/acetyltransferase IEA terms: TOO_GENERAL (InterPro/ARBA evidence
  supports only the general term; GO:0003985 is asserted on other rows).
- Fatty acid metabolic process (UniPathway IEA): MARK_AS_OVER_ANNOTATED. CT does not act on
  long 3-oxoacyl-CoAs and takes no part in beta-oxidation; a role in cleaving ketone-derived
  acetoacetyl-CoA for lipogenesis is conceivable but untested.
- Lipid metabolic process IC: TOO_GENERAL once the NEW GO:0019287 row is in place.
- Protein binding IPI x4: REMOVE (uninformative, binary screens).
- Extracellular exosome HDA: MARK_AS_OVER_ANNOTATED (as for ACAT1 from the same dataset).
- NEW: GO:0019287 isopentenyl diphosphate biosynthetic process, mevalonate pathway. Participation:
  ACAT2 catalyses the first step. Comparator check (QuickGO by term id, 2026-12-19): mouse Acat2
  carries GO:0019287 by IDA (MGI); human HMGCS1 and HMGCR carry it by IEA; positive control mouse
  Mvk returns IBA/ISO/IEA/IDA rows. Yeast ERG10 and S. pombe erg10 do not carry it (fungal reviews
  use ergosterol-pathway terms), which is a different convention for fungi, not a gap here.

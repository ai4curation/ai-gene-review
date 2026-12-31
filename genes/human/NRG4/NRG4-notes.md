# NRG4 (human) — curation notes

UniProt: Q8WWG1 (NRG4_HUMAN). HGNC:29862. Chromosome 15. 115 aa pro-protein.
Family: neuregulin family / EGF-family ERBB ligand (PANTHER PTHR10740, EGF/TGF-alpha-like).
NOT a TGF-beta superfamily member — mirror of the other neuregulins (NRG1, NRG2, NRG3),
not of TGFB1. Project: LIGANDS_IN_SIGNALING batch 9.

## Literature search performed (this session)
PubMed MCP queries run:
- `NRG4 neuregulin-4 ERBB4 ligand` (11 hits)
- `NRG4 brown adipose tissue hepatokine metabolism` (1 hit)
Plus the four cached GOA-cited publications (PMID:21516116, 25416956, 32296183, 23033483).
Key papers retrieved and read (abstracts): PMID:10348342 (Harari 1999, original NRG4),
PMID:23033483 (Bernard/Frey 2012, colon survival factor), PMID:25216938 (McElroy 2014, NEC),
PMID:33712997 (batokine review).

## Core biology
- **Original characterisation.** Harari et al. 1999 cloned NRG4 and defined it as a growth
  factor acting through ERBB4: "Here we characterize a fourth neuregulin, NRG-4, that acts
  through ErbB-4" and stressed "the strict specificity of this growth factor to ErbB-4"
  [source: PMID:10348342 "Here we characterize a fourth neuregulin, NRG-4, that acts through ErbB-4"],
  [source: PMID:10348342 "the strict specificity of this growth factor to ErbB-4"]. The EGF-like
  domain peptide "can induce growth of interleukin-dependent cells ectopically expressing
  ErbB-4, but not cells expressing the other three ErbB proteins or their combinations"
  [source: PMID:10348342 "A synthetic peptide encompassing the full-length EGF-like domain can induce growth of interleukin-dependent cells ectopically expressing ErbB-4, but not cells expressing the other three ErbB proteins or their combinations"].
- **ERBB4-selective ligand.** UniProt: "Low affinity ligand for the ERBB4 tyrosine kinase
  receptor" and "Does not bind to the ERBB1, ERBB2 and ERBB3 receptors"
  [source: file:human/NRG4/NRG4-uniprot.txt "Low affinity ligand for the ERBB4 tyrosine kinase receptor."].
  Confirmed experimentally in colon: "NRG4 stimulated phosphorylation of ErbB4 but not other
  ErbB receptors, indicating that this is a specific response"
  [source: PMID:23033483 "NRG4 stimulated phosphorylation of ErbB4 but not other ErbB receptors, indicating that this is a specific response"].
  So NRG4 activates ERBB4-ERBB4 homodimers (GO:0038138), not the ERBB2:ERBB3/ERBB3 route of NRG1/2.
- **Topology / processing.** Pro-NRG4 is a single-pass type I transmembrane protein; the
  extracellular EGF-like domain (res 5–46) is released by proteolysis near the membrane as a
  secreted soluble growth factor. UniProt: "Proteolytic cleavage close to the plasma membrane
  on the external face leads to the release of the soluble growth factor form"
  [source: file:human/NRG4/NRG4-uniprot.txt "release of the soluble growth factor form."]; the
  membrane-bound pro-form "Does not seem to be active"; the processed Neuregulin-4 chain is
  "Secreted". "ERBB receptor binding is elicited entirely by the EGF-like domain."
- **Survival (not proliferation) in epithelium.** In colonocytes NRG4 "enhanced cell survival
  but not proliferation or migration, and stimulated phosphorylation of the anti-apoptotic
  mediator Akt but not ERK MAPK" [source: PMID:23033483 "in contrast to related ligands, NRG4 enhanced cell survival but not proliferation or migration, and stimulated phosphorylation of the anti-apoptotic mediator Akt but not ERK MAPK"];
  protective in experimental colitis and necrotizing enterocolitis, present in human breast milk
  (McElroy 2014) [source: PMID:25216938 "Neuregulin-4 (NRG4) is an ErbB4-specific ligand that promotes epithelial cell survival"].
- **Metabolic / endocrine role.** NRG4 is a brown-adipose-tissue-derived batokine that acts on
  liver to reduce hepatic steatosis and improve insulin sensitivity
  [source: PMID:33712997 "In response to BAT thermogenic activation, batokines such as NRG4 and PLTP are released and act to reduce hepatic steatosis and improve insulin sensitivity"].
  Expressed strongly in pancreas and brown fat (UniProt/HPA tissue-enhanced brain, pancreas).

## Annotation review summary
41 existing rows. No IBA rows in GOA (only a single PAN-GO annotation noted in the UniProt DR
lines), so no `just phylo` overrule was required.

- **GO:0005515 protein binding (6 IPI rows)** — partners FATE1 (Q969F0), CISD2 (Q8N5K1),
  LHFPL5 (Q8TAF8), ERGIC3 (Q9Y282), all from high-throughput Y2H/binary-interactome screens
  (PMID:21516116, 25416956, 32296183/HuRI). None is ERBB4; all are intracellular membrane
  proteins with no plausible functional relation to a secreted ERBB4 ligand. REMOVE per the
  protein-binding policy (bare GO:0005515 with uninformative partner). The LIGANDS decision-4
  "receptor-specific binding -> MODIFY GO:0048018" rule does NOT apply because no partner is a
  signalling receptor; the betaglycan co-receptor carve-out also does not apply (no co-receptor
  partner here).
- **GO:0005576 extracellular region (1 IEA + 30 TAS Reactome)** — ACCEPT. Processed NRG4 is a
  secreted ligand; all rows describe the extracellular ligand participating in ERBB4 signalling
  events.
- **GO:0005886 plasma membrane (IEA)** — ACCEPT. Pro-NRG4 is a single-pass type I membrane
  precursor displaying the EGF domain before release.
- **GO:0038138 ERBB4-ERBB4 signaling pathway (IEA, Ensembl ortholog)** — ACCEPT. NRG4 is a
  selective ERBB4 ligand that activates ERBB4 homodimers specifically.
- **GO:0048018 receptor ligand activity (IDA PMID:23033483; IEA ARBA)** — ACCEPT. Direct,
  experimentally supported ERBB4 ligand activity; this is the canonical neuregulin MF (as for
  NRG1/NRG2).

## Core function
Core MF set to **GO:0008083 growth factor activity** (per project brief for NRG4), reflecting the
defining characterisation of NRG4 as a growth/survival factor acting selectively through ERBB4
(Harari 1999; Bernard/Frey 2012). The experimental GO:0048018 receptor ligand activity rows are
retained (ACCEPT) and the ERBB4-selective ligand role is captured in the description and
directly_involved_in (GO:0038138). Note for coordinator: NRG1/NRG2/NRG3 reviews used GO:0048018
as the core MF; NRG4's core uses growth factor activity as instructed, which is also well
supported and arguably more specific given the survival-factor phenotype.

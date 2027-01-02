# EPGN (Epigen / Epithelial mitogen) — curation notes

UniProt: Q6UW88 (EPGN_HUMAN). HGNC:17470. Gene on chr4. 154 aa precursor.
Project: LIGANDS_IN_SIGNALING batch 8. EPGN is the "last"/least-characterised EGFR (ErbB)
ligand, a low-affinity but highly mitogenic agonist of EGFR.

## PubMed queries run (2026-12-18, via PubMed MCP)
- `EPGN epigen epithelial mitogen EGFR` (18 hits)
- `Epgn mouse skin keratinocyte knockout` (1 hit)
- metadata fetched for PMIDs 27984037, 21867383, 27635238, 17169360, 23142483
Cached full-text/abstract already present for the two primary annotation sources:
PMID:15611079 (abstract only, `full_text_available: false`) and PMID:28988771
(full text, `full_text_available: true`).

## Core identity
EPGN is a member of the EGF family of EGFR (ErbB-1) ligands. The precursor is a single-pass
type I transmembrane glycoprotein; the EGF-like domain (UniProt domain 56–96) faces the
extracellular side and is released by proteolytic cleavage to yield a soluble mitogen. Seven
alternatively spliced isoforms exist: isoforms 1 and 2 are membrane-anchored, isoforms 3–6 are
directly secreted (UniProt SUBCELLULAR LOCATION). PANTHER family PTHR10740 ("TGF-alpha"),
subfamily PTHR10740:SF10 (EPIGEN). PDB 5WB8 is the EPGN EGF domain (residues 49–108).

- UniProt FUNCTION: [source: file:human/EPGN/EPGN-uniprot.txt "Promotes the growth of epithelial cells. May stimulate the phosphorylation of EGFR and mitogen-activated protein kinases."]
- Topology: [file:human/EPGN/EPGN-uniprot.txt SIGNAL 1..22; TOPO_DOM 23..110 Extracellular; TRANSMEM 111..131; TOPO_DOM 132..154 Cytoplasmic; DOMAIN 56..96 EGF-like]

## Primary literature
### PMID:15611079 Kochupurakkal et al. 2005, J Biol Chem (abstract only cached)
The defining EPGN paper. [source: PMID:15611079 "The precursor of EPG is a widely expressed transmembrane glycoprotein that undergoes cleavage at two sites to release a soluble EGF-like domain."]
[source: PMID:15611079 "A recombinant EPG cannot stimulate cells singly expressing ErbB-2, but it acts as a mitogen for cells expressing ErbB-1 and co-expressing ErbB-2 in combination with the other ErbBs."]
Central finding — mitogenicity decoupled from affinity: [source: PMID:15611079 "soluble EPG is more mitogenic than EGF, although its binding affinity is 100-fold lower"]; the paper attributes this to "evasion of receptor-mediated depletion of ligand molecules, as well as to inefficient receptor ubiquitylation and down-regulation." EPGN is the last EGF-like growth factor and defines a category of low-affinity ligands.
This paper is the IDA/IPI source for most existing experimental rows (growth factor activity,
EGFR binding, EGFR signalling, positive regulation of proliferation, positive regulation of
MAPK cascade, positive regulation of mitotic nuclear division, angiogenesis, plasma membrane).
Full text is NOT cached, so experimental rows whose assay I cannot see (e.g. angiogenesis) are
not removed — kept as non-core per CLAUDE.md "do not overrule curators from incomplete evidence".

### PMID:28988771 Freed et al. 2017, Cell (full text cached)
EPGN co-studied with EREG as the two low-affinity EGFR ligands. [source: PMID:28988771 "Using crystallography and other approaches, we show how the EGFR ligands epiregulin (EREG) and epigen (EPGN) stabilize different dimeric conformations of the EGFR extracellular region."]
[source: PMID:28988771 "As a consequence, EREG or EPGN induce less stable EGFR dimers than EGF-making them partial agonists of EGFR dimerization."]
[source: PMID:28988771 "this weakened dimerization elicits more sustained EGFR signaling than seen with EGF, provoking responses in breast cancer cells associated with differentiation rather than proliferation."]
Classification: [source: PMID:28988771 "The low-affinity ligands are epiregulin (EREG), epigen (EPGN), and amphiregulin (AREG), which bind 10-100 fold more weakly."]
This is the IntAct IPI source (GO:0005515 protein binding, partner P00533 = EGFR) — the partner
is the signalling receptor, so the row is a receptor-ligand interaction.

## Supporting background (abstracts via PubMed; not used as YAML supporting_text)
- PMID:17169360 (Sahin & Blobel 2007, FEBS Lett, doi:10.1016/j.febslet.2006.11.074): EPGN
  ectodomain shedding is mediated by ADAM17 ("a highly mitogenic ligand of the EGFR which has
  been implicated in wound healing and cancer"). Confirms the shed-soluble-ligand model.
- PMID:23142483 (Dahlhoff et al. 2013, Exp Cell Res, doi:10.1016/j.yexcr.2012.11.001): Epgn-null
  mice are viable with normal development, fertility and organ physiology; BTC and EGF are
  upregulated, suggesting functional compensation by other EGFR ligands. EPGN's in-vivo roles
  are non-essential/redundant — relevant to treating proliferation/angiogenesis/mitotic-division
  BP rows as non-core downstream consequences rather than the molecular core.
- PMID:21867383 (Taniguchi et al. 2011, Exp Lung Res, doi:10.3109/01902148.2011.596894): Epigen
  is induced by IL-13 and drives EGFR-dependent airway epithelial proliferation (airway
  remodelling) — a context-specific downstream role.
- PMID:27635238 (Singh, Carpenter & Coffey 2016, F1000Res, doi:10.12688/f1000research.9025.1):
  review classifying the seven EGFR ligands; EPGN among the three low-affinity ligands.

## Annotation decisions (summary; see YAML)
- **Core MF = GO:0008083 growth factor activity** (EGF-family child of receptor ligand activity).
  Core locations: GO:0005576 extracellular region (shed soluble form) and GO:0005886 plasma
  membrane (membrane-anchored precursor). Core process: GO:0007173 EGFR signalling pathway and
  epithelial/cell proliferation.
- **Receptor-specific binding rows → MODIFY to GO:0048018 receptor ligand activity**
  (LIGANDS_IN_SIGNALING decision 4): GO:0005154 EGFR binding (IBA + IPI) and the GO:0005515
  protein-binding IPI whose partner is EGFR (P00533). IBA row gets a propagation_review
  (TERM_SCOPING_PROBLEM, PTN000077690 SUPPORTS_TRANSFER) as in EREG/TGFA.
- The existing GO:0048018 receptor ligand activity (IEA ortholog) row is ACCEPTed as core —
  it is the target of the decision-4 modifications.
- **No carve-out rows**: EPGN has no non-signalling co-receptor (betaglycan-type) binding rows.
- **No phylo overrule**: `just fetch-panther-release` / PANTHER release is not available on this
  machine (no `PTHR*-phylo` file). Per the brief, no IBA row is REMOVEd or MARK_AS_OVER_ANNOTATED;
  IBA rows are only ACCEPT or MODIFY (to GO:0048018, with SUPPORTS_TRANSFER), which does not
  overrule the PAINT node.
- **ER/Golgi/ERGIC transit**: none present in GOA (EPGN GOA has no ER/Golgi rows).
- **Clathrin-coated endocytic vesicle membrane (GO:0030669, Reactome TAS ×7)**: KEEP_AS_NON_CORE —
  EPGN is carried into vesicles bound to internalising EGFR, not a site where it acts (as TGFA).
- **membrane (GO:0016020 IEA, SubCell Membrane) → MODIFY to GO:0005886 plasma membrane**, the
  specific location the entry's own single-pass type I topology supports and the gene already
  carries by IDA.
- **cell surface receptor signaling pathway (GO:0007166 IEA) → MODIFY to GO:0007173**, the
  specific EGFR pathway the gene already carries.

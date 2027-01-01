# PDGFC (Platelet-derived growth factor C) — curation notes

UniProt: Q9NRA1. HGNC:8801. 345 aa precursor. PANTHER PTHR11633:SF5.
Batch 8 of the LIGANDS_IN_SIGNALING project (no deep-research file; abstract-only cache for
most primary papers, so experimental rows are not overruled).

## What PDGFC is

PDGF-C is the third member of the PDGF family, a secreted PDGF/VEGF-family cystine-knot growth
factor with a **unique two-domain architecture**: an N-terminal CUB domain and a C-terminal
PDGF/VEGF growth factor domain (GFD) joined by a hinge region. It is secreted as a
disulfide-linked **latent homodimer (PDGF-CC)** and is activated extracellularly by proteolytic
removal of the CUB domains, which unmasks the receptor-binding epitopes of the GFD. Activated
PDGF-CC is a **selective PDGFR-alpha agonist** (also activates alpha/beta heterodimers), unlike
PDGF-AA/BB which are made as prodomain dimers cleaved intracellularly by furin.

- Two-domain latent structure and extracellular CUB removal:
  [source: PMID:15911618 "PDGF-C has a unique two-domain structure consisting of an N-terminal CUB and a conserved C-terminal growth factor domain that are separated by a hinge region"]
  [source: PMID:15911618 "PDGF-C is secreted as a latent dimeric factor (PDGF-CC), which undergoes extracellular removal of the CUB domains to become a PDGF receptor alpha agonist"]
- Cleavage between the two domains releases the GFD:
  [source: PMID:11297552 "A serum-sensitive cleavage site between the two domains allows release of the GFD from the CUB domain"]
- UniProt: [source: file:human/PDGFC/PDGFC-uniprot.txt "Proteolytic removal of the N-terminal CUB domain releasing the core domain is necessary for unmasking the receptor-binding epitopes of the core domain"]

## Core molecular function: secreted growth factor / PDGFR-alpha ligand

- Binds and activates PDGFR-alpha:
  [source: PMID:10806482 "we identify a new PDGF, PDGF-C, which binds to and activates the PDGF alpha-receptor"]
  [source: PMID:10806482 "PDGF-C is activated by proteolysis and induces proliferation of fibroblasts when overexpressed in transgenic mice"]
- High-affinity receptor binding to PDGFR-alpha homodimers and alpha/beta heterodimers:
  [source: PMID:11297552 "high affinity binding of recombinant GFD (PDGF-CC) to PDGF receptor-alpha homodimers and PDGF receptor-alpha/beta heterodimers"]
- Selective alpha-receptor agonist:
  [source: PMID:15061151 "PDGF C growth factor domain (GFD) was shown to preferentially bind and activate alpha PDGFR and activate beta PDGFR when it is co-expressed with alpha PDGFR through heterodimer formation"]
- Potent mitogen for mesenchymal cells:
  [source: PMID:11297552 "PDGF-CC exhibits greater mitogenic potency than PDGF-AA and comparable or greater mitogenic activity than PDGF-AB and PDGF-BB on several mesenchymal cell types"]
- UniProt SUBUNIT confirms receptor interaction and homodimer:
  [source: file:human/PDGFC/PDGFC-uniprot.txt "Homodimer; disulfide-linked. Interacts with PDGFRA homodimers,"]
  (continues: "and with heterodimers formed by PDGFRA and PDGFRB")
- Receptor partner in the IPI rows is PDGFRA (UniProtKB:P16234), the signaling receptor, so by
  LIGANDS_IN_SIGNALING decision 4 the receptor-specific binding (GO:0005161) and the receptor
  protein-binding (GO:0005515) rows are MODIFY to GO:0048018 receptor ligand activity; the core
  child GO:0008083 growth factor activity is asserted on its own row.

## Activation by tPA / plasmin

- tPA (PLAT) is a specific activator; interaction via CUB/kringle-2:
  [source: PMID:15372073 "The newly identified PDGF-C is secreted as a latent dimeric factor (PDGF-CC) that upon proteolytic removal of the N-terminal CUB domains becomes a PDGF receptor alpha agonist"]
  [source: PMID:15372073 "The CUB domains in PDGF-CC directly interact with tPA, and fibroblasts from tPA-deficient mice fail to activate latent PDGF-CC"]
- Arg231 required for tPA cleavage (MUTAGEN R231A); plasmin (PLG) also processes PDGF-C in
  vitreous (PMID:18172073, UniProt PTM).

## Downstream outputs / biological processes

- Proliferation, migration, chemotaxis of mesenchymal cells; PDGFR signaling → PI3K/Akt,
  MAPK/ERK (shared PDGF-pathway biology; IBA seeds include PDGFA/PDGFB/PDGFC).
- Fibroblast proliferation [PMID:10806482], wound healing [PMID:11297552], liver fibrosis/HCC
  (PMID:15728360), dermal fibrosis (PMID:15389578).
- CNS/spinal cord development context (SCDGF discovery):
  [source: PMID:10858496 "human SCDGF secreted from the cells showed a mitogenic activity for 10T1/2 cells in vitro"]
  [source: PMID:10858496 "These results led us to speculate that SCDGF plays an important role in the development of the spinal cord"]
  — non-core developmental context.
- Cold-induced thermogenesis / WAT browning is a mouse endothelial-PDGF-CC paracrine role
  (knockout evidence), non-core:
  [source: PMID:27492130 "endothelial production of PDGF-CC during white adipose tissue (WAT) angiogenesis regulates WAT browning"]
  [source: PMID:27492130 "knockout of the Pdgf-c gene or pharmacological blockade of PDGFR-α impair the WAT-beige transition"]

## Localization

- Secreted / extracellular is the site of action (many EXP + IDA + TAS rows). ACCEPT.
- Cell surface consistent with a secreted ligand engaging cell-surface receptors (PMID:10806482). ACCEPT.
- Nucleus: endogenous SUMO-1-modified full-length PDGF-C is nuclear (EXP), a real but
  non-core moonlighting location:
  [source: PMID:16443219 "Our data provide novel evidence for nuclear localisation of PDGF-C, post-translational modification by SUMOylation"]
  [source: PMID:16443219 "two forms of full-length PDGF-C, approximately 39 and approximately 55 kDa, in cell membrane and cytosol, while the approximately 55 kDa form dominated in the nucleus where it was partly chromatin-associated"]
  → nucleus, cytosol, plasma membrane kept as non-core (experimental / subcellular-keyword rows).
- Golgi membrane and ER lumen rows are Reactome TAS models of ER→Golgi translocation and
  secretion (transit, not residence) → MARK_AS_OVER_ANNOTATED per project rule for secreted ligands.
- InterPro-derived generic "membrane" (GO:0016020) from the PDGF/VEGF-domain signature is
  uninformative for a secreted ligand; plasma membrane is asserted on other rows → TOO_GENERAL.
- Extracellular exosome (HDA parotid proteomics) consistent with secretion → KEEP_AS_NON_CORE.

## PubMed queries run (2026-12-18)
- Reviewed cached publications/PMID_* for all GOA-cited references (10806482, 11297552, 15061151,
  15372073, 15911618, 16443219, 10858496, 19199708, 27492130, 35384245). All PDGF-C primary
  papers cached are abstract-only; experimental localization/function rows accepted or kept,
  not overruled. No new PMIDs needed beyond the cached set.

## Action summary
- MF: GO:0008083 growth factor activity ACCEPT (core). GO:0042803 homodimerization ACCEPT.
  GO:0005161 (IBA/IEA/IPI) and GO:0005515 (two IPI, partner = PDGFRA) MODIFY → GO:0048018.
- BP: PDGFR signaling pathway, proliferation, migration, PI3K/Akt, ERK, fibroblast
  proliferation ACCEPT (core/shared pathway). CNS development, cold-induced thermogenesis
  KEEP_AS_NON_CORE.
- CC: extracellular region / cell surface ACCEPT; nucleus / cytosol / plasma membrane / exosome
  KEEP_AS_NON_CORE; Golgi membrane + ER lumen MARK_AS_OVER_ANNOTATED (transit); membrane TOO_GENERAL.
- No carve-out rows (no non-signaling co-receptor partner; carve-out is for TGFB2/TGFB3).

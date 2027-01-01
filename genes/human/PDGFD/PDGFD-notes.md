# PDGFD (Platelet-derived growth factor D, UniProt Q9GZP0) — review notes

Part of the LIGANDS_IN_SIGNALING project (batch 8, EGF/PDGF/TGF-beta ligands, #8097).
No deep-research file was provided and no deep-research API key is available, so these
notes are built from the cached UniProt record, cached Reactome entries, and PubMed
abstracts cached under `publications/`. PubMed MCP tools were not needed; the UniProt
reference list already pointed to the primary papers, which were fetched with
`just fetch-pmid`.

## Core biology

PDGF-D is the fourth member of the PDGF family (A, B, C, D), discovered in 2001. Like
PDGF-C it has a **two-domain architecture**: an N-terminal CUB domain and a C-terminal
PDGF/VEGF cystine-knot growth-factor domain (UniProt DOMAIN 52..170 CUB; PDGF domain in
the C-terminus). It is a **signal-peptide–bearing secreted protein** (SIGNAL 1..18;
SUBCELLULAR LOCATION: Secreted) and forms a **disulfide-linked homodimer, PDGF-DD**.

- Secreted as a **latent** full-length dimer (CUB domain still attached), which cannot
  bind the receptor [source: Reactome:R-HSA-382057 "Novel PDGFs both PDGF-CC and PDGF-DD dimers are secreted as latent factors without removal of the N-terminal CUB domain."].
- **Activation requires extracellular proteolysis** that removes the CUB domain and
  unmasks the receptor-binding epitopes [source: file:human/PDGFD/PDGFD-uniprot.txt "Proteolytic removal of the N-terminal CUB domain releasing the core domain is necessary for unmasking the receptor-binding epitopes of the core domain."] (UniProt PTM). Plasmin and urokinase plasminogen
  activator (uPA) are implicated [Reactome:R-HSA-382061; PMID:15988036].
- Cleavage sites are after Arg-247/Arg-249; the R247A/R249A double mutant abolishes
  activation [UniProt MUTAGEN 247, 249; PMID:15988036 identifies the uPA cleavage site
  between the CUB and PDGF domains].

## Receptor specificity (molecular function)

PDGF-DD is the **first PDGFR-beta–specific ligand** [source: PMID:11331881 "Upon limited proteolysis, PDGF-DD is activated and becomes a specific agonistic ligand for PDGFR-beta."] [source: PMID:11331881 "PDGF-DD is the first known PDGFR-beta-specific ligand"]. In cells
expressing only one receptor it binds/activates PDGFR-beta but not PDGFR-alpha; in cells
with both receptors it can activate both, via PDGFRalpha/beta heterodimerization
[source: PMID:11331882 "In cells expressing individual PDGFRs, PDGF-D binds to and activates PDGFR-beta but not PDGFR-alpha. However, in cells expressing both PDGFRs, PDGF-D activates both receptors."]. UniProt SUBUNIT: "Homodimer; disulfide-linked. Interacts
with PDGFRB homodimers, and with heterodimers formed by PDGFRA and PDGFRB."

Core MF = **GO:0008083 growth factor activity** (the specific PDGF-family child). The
receptor-binding term GO:0005161 is modified to **GO:0048018 receptor ligand activity**
per LIGANDS_IN_SIGNALING decision 4: PDGF-D is the activating ligand, not the receptor.

## Biological processes / phenotype

- Potent **mitogen and chemoattractant for mesenchymal cells** [source: PMID:15988036 "(PDGF) protein family members are potent mitogens and chemoattractants for mesenchymal cells."] [source: PMID:11331882 "Recombinant, purified PDGF-D induces DNA synthesis and growth in cells expressing PDGFRs."].
- In vivo (transgenic/AAV mouse) PDGF-D **induces macrophage recruitment**, raises
  interstitial fluid pressure, and promotes blood-vessel maturation/pericyte coating
  during angiogenesis [source: PMID:15271796 "PDGF-D transgenic mice displayed increased numbers of macrophages and elevated interstitial fluid pressure in the dermis."].
- UniProt FUNCTION: mesangial proliferative glomerulonephritis, influx of
  monocytes/macrophages, ECM production; wound healing; vascular smooth muscle.
  Consistent with the Ensembl ortholog-transferred process rows (SMC proliferation and
  chemotaxis, fibroblast proliferation, mesangial cell proliferation, monocyte
  extravasation).

## Localisation

Mature site of action is the **extracellular region / pericellular space** acting on
cell-surface PDGFR-beta. ER-lumen and Golgi-membrane rows are secretory-pathway transit
of the nascent/latent protein (Reactome biosynthesis events), not the mature
site of action; per CLAUDE.md ER-transit-vs-residence and the project brief for these
secreted ligands, transit rows are marked over-annotated. The InterPro2GO
`GO:0016020 membrane` row (from the PDGF/VEGF domain signature) is wrong for a soluble
secreted ligand.

## Annotation decisions summary (23 rows)

- MF: GO:0008083 growth factor activity ACCEPT (core); GO:0005161 PDGFR binding (IBA)
  MODIFY -> GO:0048018 (propagation_review TERM_SCOPING_PROBLEM / SUPPORTS_TRANSFER).
- CC extracellular region (IBA/IEA/TAS x4): ACCEPT. ER lumen + Golgi membrane (TAS x3,
  transit): MARK_AS_OVER_ANNOTATED. membrane (IEA InterPro): MARK_AS_OVER_ANNOTATED
  (replacement extracellular region).
- BP core/ACCEPT: GO:0048008 PDGFR signaling pathway (IBA); GO:0008284 proliferation
  (IBA); GO:0030335 migration (IBA); and the cell-type-specific Ensembl rows that match
  human PDGF-D biology: GO:0048146 fibroblast proliferation, GO:0048661 SMC
  proliferation, GO:0071673 SMC chemotaxis, GO:0072126 mesangial cell proliferation,
  GO:2000439 monocyte extravasation.
- BP KEEP_AS_NON_CORE (downstream signaling or responding-cell context): GO:0051897
  PI3K/AKT (IBA), GO:0070374 ERK1/2 (IBA) — these are downstream of receptor signaling,
  but **the IBA was NOT overruled** because `just phylo` / PANTHER release is unavailable
  in this checkout (per brief, do not overrule an IBA without the tree). GO:0036120
  response to PDGF stimulus (IEA, ligand is a participant), GO:0070301 response to H2O2
  (IEA), GO:0071560 response to TGF-beta (IEA).

## Open questions for coordinator / curators
- Receptor identity (PDGFR-beta specificity) is no longer in the MF set after decision 4;
  it lives in the core description. Same open question as #8097 (annotation extension vs
  GO-CAM vs module).
- PDGFD could join a pan-species PDGF ligand -> PDGFRB signaling module (PTN000180420 node
  already seeds PDGFA/B/C/D); not created here.
</content>

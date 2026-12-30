# BMP8B (P34820) curation notes

## Identity and structure
- Human BMP8B, bone morphogenetic protein 8B; also "Osteogenic protein 2 / OP-2"; synonym BMP8. HGNC:1075; UniProt P34820; 402 aa precursor on chromosome 1.
- Secreted TGF-beta superfamily ligand (BMP subfamily). Architecture: signal peptide (1-19), TGF-beta propeptide (PROPEP 20-263), mature C-terminal TGF-beta/cystine-knot domain (CHAIN 264-402). InterPro IPR029034, IPR001839, IPR001111, IPR015615. PANTHER PTHR11848:SF305.
- Disulfide-linked homodimer (interchain Cys366). Secreted glycoprotein. Two splice isoforms (P34820-1 displayed; P34820-2).
- Close tandem-duplication paralog of BMP8A (Q7Z5Y6); near-identical mature TGF-beta domains.

## Core molecular function
- Secreted BMP agonist ligand; project-standardized core MF for TGF-beta superfamily ligands = cytokine activity (GO:0005125).
- UniProt FUNCTION (By similarity): "Induces cartilage and bone formation. May be the osteoinductive factor responsible for the phenomenon of epithelial osteogenesis. Plays a role in calcium regulation and bone homeostasis." [file:human/BMP8B/BMP8B-uniprot.txt CC:FUNCTION]
- UniProt SIMILARITY: "Belongs to the TGF-beta family." [file:human/BMP8B/BMP8B-uniprot.txt CC:SIMILARITY]

## Original discovery as OP-2 (PMID:1460021, Ozkaynak et al. 1992, JBC)
- OP-2 described as "a new member of the transforming growth factor-beta (TGF-beta) superfamily, closely related to the osteogenic/bone morphogenetic proteins ... hence OP-2 may also have bone inductive activity." [PMID:1460021 abstract]
- The bone/skeletal role here is inferred from homology ("may also have"), so the TAS GO:0001501 (skeletal system development) is a weak traceable statement; the osteogenic role is well established across the BMP8 subfamily. Expressed early in embryogenesis (mouse embryo, 8 days) and in human hippocampus cDNA.

## Spermatogenesis
- "Mutation in either of the genes encoding bone morphogenetic protein (BMP) 8A or 8B (Bmp8a or Bmp8b) causes postnatal depletion of spermatogonia in mice." [PMID:28465413 abstract] — establishes that Bmp8b (like Bmp8a) is required for spermatogonia maintenance, but the direct protein-level proliferation/differentiation assays in that paper used BMP8A protein, not BMP8B. No BMP8B-specific growth factor (mitogen) assay is available in the cache.

## Thermogenesis / energy balance (PMID:22579288, Whittle et al. 2012, Cell)
- In mouse, Bmp8b (not Bmp8a) is the BAT/brain-expressed, thermogenesis-regulating gene: "Here, we describe a role for BMP8B as a signaling molecule regulating thermogenesis and energy balance." [PMID:22579288 full text]
- NOTE: despite this being BMP8B biology, the human metabolic IDA annotations (diet induced thermogenesis, energy homeostasis, negative regulation of insulin secretion) are curated onto the paralog BMP8A, because the recombinant human protein used in the ICV pharmacology corresponds to BMP8A by supplier sequence (see BMP8A UniProt CAUTION). Those metabolic terms are therefore NOT in the human BMP8B GOA set and are not part of this review.

## Negative regulation of cell differentiation (luteinization) — paralog/subfamily context
- ISS GO:0045596 is transferred from mouse Bmp8b (MGI:107335). The BMP8 subfamily acts as a luteinization/differentiation inhibitor: in the paralog BMP8A, "BMP8A treatment can significantly inhibit gonadotropin-induced progesterone production and steroidogenesis-related gene expression in granulosa cells ... we suggest that BMP8 may act as a novel luteinization inhibitor in growing follicles." [PMID:31940275 abstract]
- The BMP8B-specific experimental basis for this ISS is not in the cache; retained as KEEP_AS_NON_CORE with a paralog caveat and a full_text_request to verify the mouse Bmp8b basis.

## Localization
- Secreted (UniProt SUBCELLULAR LOCATION). Extracellular region (GO:0005576) well supported (IBA + IEA + ISS), consistent with a secreted ligand.

## Annotation review summary (decisions)
- GO:0005125 cytokine activity (IBA; ISS) -> ACCEPT, core MF.
- GO:0005576 extracellular region (IBA; IEA; ISS) -> ACCEPT (secreted).
- GO:0030509 BMP signaling pathway (IBA) -> ACCEPT, core process.
- GO:0008083 growth factor activity (IEA, InterPro) -> MARK_AS_OVER_ANNOTATED (non-mitogenic differentiation/osteogenic ligand; no BMP8B-specific mitogen evidence; batch rule for non-mitogenic BMP ligand).
- GO:0001501 skeletal system development (TAS, PMID:1460021) -> KEEP_AS_NON_CORE (osteogenic role; weak traceable statement inferred from homology).
- GO:0045596 negative regulation of cell differentiation (ISS) -> KEEP_AS_NON_CORE (subfamily luteinization-inhibitor property; BMP8B-specific basis unverified -> full_text_request).
- GO:0032502 developmental process (IEA, ARBA) -> TOO_GENERAL (entailed by skeletal system development + BMP signaling pathway asserted elsewhere).
- No bare GO:0005515 protein binding; no receptor-specific binding rows (Decision-4 receptor-ligand MODIFY not triggered).

BMP8B is a straightforward secreted BMP agonist ligand (cytokine activity core); no evidence it is anything other than a simple agonist.

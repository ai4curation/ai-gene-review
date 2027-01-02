# BMP8A (Q7Z5Y6) curation notes

## Identity and structure
- Human BMP8A, bone morphogenetic protein 8A; HGNC:21650; UniProt Q7Z5Y6; 402 aa precursor on chromosome 1.
- Secreted TGF-beta superfamily ligand (BMP subfamily). Domain architecture: N-terminal signal peptide (1-19), TGF-beta propeptide (PROPEP 20-263), and the mature C-terminal TGF-beta/cystine-knot cytokine domain (CHAIN 264-402). InterPro: IPR029034 cystine-knot cytokine, IPR001839 TGF-b_C, IPR001111 TGF-b propeptide, IPR015615 TGF-beta-like. PANTHER PTHR11848:SF293.
- Functions as a disulfide-linked homodimer; interchain disulfide at Cys366 [source: file:human/BMP8A/BMP8A-uniprot.txt "Interchain"] (FT DISULFID 366). Secreted glycoprotein (N-glycosylation at Asn158, Asn343).
- Close tandem-duplication paralog of BMP8B (P34820): the two human mature TGF-beta domains are near-identical.

## Core molecular function
- Secreted BMP agonist ligand; acts by binding type I/II serine-threonine kinase receptors and activating R-SMADs. Project-standardized core MF for TGF-beta superfamily ligands = cytokine activity (GO:0005125).
- UniProt FUNCTION: "Growth factor of the TGF-beta superfamily that plays important role in various biological processes, including spermatogenesis, osteogenesis, steroidogenesis as well as regulation of energy balance (PubMed:22579288, PubMed:31940275). Initiates the canonical BMP signaling cascade by associating with type I receptor BMPR1A and type II receptor BMPR2 (PubMed:31940275)." [file:human/BMP8A/BMP8A-uniprot.txt CC:FUNCTION]

## Spermatogenesis (PMID:28465413, Wu et al. 2017, Sci Signal)
- "Mutation in either of the genes encoding bone morphogenetic protein (BMP) 8A or 8B (Bmp8a or Bmp8b) causes postnatal depletion of spermatogonia in mice. We found that Bmp8a, but not Bmp8b, was expressed predominantly in the neonatal mouse spermatogonia." [PMID:28465413 abstract]
- "BMP8A induced signaling through both sets of transcription factors" (SMAD1/5/8 and SMAD2/3); "Signaling through SMAD2/3 promoted the proliferation of germ cells, whereas that through SMAD1/5/8 directed the subsequent differentiation of spermatogonia." [PMID:28465413 abstract]
- "BMP8A promoted spermatogenesis in cultured mouse testis explants, and the resulting spermatids were functionally competent for fertilization." [PMID:28465413 abstract]
- IDA GO:0030154 "cell differentiation" rests on this paper; the paper's demonstrated process is spermatogenesis / spermatogonial differentiation, so the general "cell differentiation" term is refined (MODIFY -> GO:0007283 spermatogenesis). The proliferation finding (SMAD2/3) is genuine mitogen activity on germ cells, which supports retaining growth factor activity (GO:0008083) as a non-core activity for BMP8A.

## Ovary / luteinization (PMID:31940275, Wu et al. 2020, Reproduction)
- "human BMP8A protein activates the SMAD1/5/8 and the SMAD2/3 pathways simultaneously in both immature and mature granulosa cells." [PMID:31940275 abstract]
- "BMP8A treatment can significantly inhibit gonadotropin-induced progesterone production and steroidogenesis-related gene expression in granulosa cells ... we suggest that BMP8 may act as a novel luteinization inhibitor in growing follicles." [PMID:31940275 abstract]
- Confirms canonical BMP receptor/SMAD mechanism for human BMP8A; steroidogenesis link cited in UniProt FUNCTION.

## Thermogenesis / energy balance (PMID:22579288, Whittle et al. 2012, Cell) — PARALOG-AMBIGUOUS
- This paper is titled and framed around BMP8B. In mouse, "Bmp8a [is] almost absent from BAT and brain, yet enriched in WAT" while Bmp8b is the BAT/brain-expressed, thermogenesis-regulating gene; the knockout is Bmp8b-/-. [PMID:22579288 full text]
- However, the recombinant human protein used for the central (ICV) pharmacology corresponds to BMP8A by supplier sequence, per the UniProt CAUTION: "Experiments with human recombinant protein (in mouse system by intracerebroventricular treatment) are reported for BMP8B but the protein is corresponding to BMP8A according sequence data provided by the supplier; related experiments with Bmp8b-/- mice show similar results." [file:human/BMP8A/BMP8A-uniprot.txt CC:CAUTION]
- Because of this, GOA placed the metabolic IDA terms (GO:0002024 diet induced thermogenesis, GO:0046676 negative regulation of insulin secretion, GO:0097009 energy homeostasis) on BMP8A (not BMP8B). They are treated as genuine but non-core for BMP8A (the recombinant BMP8A protein drives these effects when administered; endogenous mouse Bmp8a is not BAT/brain-expressed).
- "Here, we describe a role for BMP8B as a signaling molecule regulating thermogenesis and energy balance." [PMID:22579288 full text]
- Insulin finding is weak/indirect: "ICV BMP8B-treated mice also displayed a tendency for lower serum insulin levels than controls" — a downstream metabolic consequence of BAT activation, not direct action on pancreatic beta cells. GO:0046676 is therefore an over-annotation (indirect effect).

## Osteogenesis
- UniProt (By similarity): "Induces cartilage and bone formation. May be the osteoinductive factor responsible for the phenomenon of epithelial osteogenesis." [file:human/BMP8A/BMP8A-uniprot.txt CC:FUNCTION]

## Localization
- Secreted (UniProt SUBCELLULAR LOCATION: Secreted). Extracellular region (GO:0005576) is well supported (IBA + IEA), consistent with a secreted ligand. No sub-compartment issue.

## Annotation review summary (decisions)
- GO:0005125 cytokine activity (IBA) -> ACCEPT, core MF (LIGANDS_IN_SIGNALING standard for TGF-beta superfamily ligands).
- GO:0005576 extracellular region (IBA is_active_in; IEA located_in) -> ACCEPT (secreted).
- GO:0030509 BMP signaling pathway (IBA) -> ACCEPT, core process (ligand that initiates the pathway).
- GO:0008083 growth factor activity (IEA, InterPro) -> KEEP_AS_NON_CORE (genuine germ-cell mitogen via SMAD2/3; project core MF is cytokine activity).
- GO:0030154 cell differentiation (IDA, PMID:28465413) -> MODIFY -> GO:0007283 spermatogenesis (evidence resolves the general term).
- GO:0032502 developmental process (IEA, ARBA) -> TOO_GENERAL (entailed by spermatogenesis + BMP signaling pathway asserted elsewhere).
- GO:0002024 diet induced thermogenesis (IDA, PMID:22579288) -> KEEP_AS_NON_CORE (paralog-ambiguous; recombinant BMP8A protein drives it; non-core).
- GO:0097009 energy homeostasis (IDA, PMID:22579288) -> KEEP_AS_NON_CORE (same).
- GO:0046676 negative regulation of insulin secretion (IDA, PMID:22579288) -> MARK_AS_OVER_ANNOTATED (indirect metabolic consequence; "tendency for lower serum insulin").
- No bare GO:0005515 protein binding rows; no receptor-specific binding rows in GOA (Decision-4 receptor-ligand MODIFY not triggered).

BMP8A is a straightforward secreted BMP agonist ligand (cytokine activity core); no evidence it is anything other than a simple agonist.

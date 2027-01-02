# WWTR1 mechanobiology review notes

## Deep research

- `just deep-research-falcon human WWTR1` could not run in this worktree because the Falcon provider was not available; the local provider list contained only `claude_code`. These notes therefore record a manual pass through the cached primary publications and pathway records.

## Manual evidence synthesis

- WWTR1/TAZ is the YAP1 paralog in the Hippo output tier. Lei et al. connected TAZ to the MST/LATS Hippo kinase cascade by showing that LATS2 directly phosphorylates TAZ, that LATS/MST phosphorylation promotes TAZ binding to 14-3-3 epsilon, and that this shifts TAZ from the nucleus to the cytoplasm to inhibit its transcriptional coactivator output [PMID:18227151].
- Nuclear TAZ coactivates sequence-specific transcription factors rather than binding DNA itself. Focused papers show direct activation with PAX8/NKX2-1 [PMID:19010321], TEAD1-4 as the major Hippo transcription-factor partners for proliferation and EMT programs [PMID:19324877], and SMAD2/3-SMAD4 coupling in TGF-beta-stimulated human embryonic stem cells [PMID:18568018].
- The WW domain mediates PPxY/proline-rich-region binding to regulatory partners. Focused examples include WBP2, for which the PPXY-containing C terminus binds the TAZ WW domain [PMID:20972459], AMOT family proteins that sequester YAP/TAZ [PMID:21205866, PMID:23911299], and DVL2 [PMID:20412773]. In the proline-rich PRRG4 cytosolic tail, ligand mutagenesis maps the principal TAZ contact to LPSY (Fig. 2), and deletion of the TAZ WW domain reduces binding (Fig. 3D) [PMID:23873930].
- The TAZ C-terminal PDZ-binding motif is a second regulatory binding module. Kanai et al. reported that it localizes TAZ to discrete nuclear foci and suggested that TAZ links plasma-membrane and cytoskeletal events to nuclear transcription [PMID:11118213]; UniProt separately curates cell membrane localization from that paper and a by-similarity PDZ-motif interaction at the plasma membrane with SLC9A3R2. Remue et al. showed that the first PDZ domains of ZO-1 and ZO-2 bind the TAZ C-terminal motif [PMID:20850437].
- Beta-catenin binding and SMAD-mediated TGF-beta signaling connect Hippo to Wnt and TGF-beta pathways, but these are treated as context-specific outputs rather than the core WWTR1 molecular role [PMID:20412773, PMID:22234184, PMID:18568018].
- Protein-interaction rows from BioPlex, fragmentomic, multimodal cell-map, and other proteome-scale screens were not upgraded on their own. They either remain useful only as bare interaction observations or duplicate more interpretable binding modes already supported by focused TAZ papers.
- The Human Protein Atlas WWTR1 subcellular page reported: "Mainly localized to the nucleoplasm and nuclear bodies. In addition localized to the cytosol." The page listed Nucleoplasm (supported), Nuclear bodies (supported), and Cytosol (supported) for antibody HPA007415.
- The local GO-CAM index has six UniProt-provided human Hippo models that already place WWTR1 as a nuclear `GO:0003712` transcription coregulator activity in `GO:0035329` hippo signaling. This gene-only PR reviews GOA rows and does not edit `modules/hippo_signaling.yaml` or the GO-CAM cache.

## Matrix stiffness and mesenchymal lineage choice

Dupont et al. observed nuclear YAP/TAZ on hard substrates and predominantly cytoplasmic YAP/TAZ on softer substrates (Fig. 1B). [Dupont et al., 2011](https://doi.org/10.1038/nature10137)

Hwang et al. compared human mesenchymal stem cells on two-dimensional hydrogels of defined stiffness. Immunostaining showed increased nuclear TAZ on the stiffer substrate (Fig. 1B, Fig. S1). TAZ knockdown diminished stiffness-induced osteoblast marker expression (Fig. S3). The measured stiffness range belongs to that culture system. Nuclear accumulation supports a cellular response to mechanical stimulus, with TAZ acting as a downstream transcriptional coactivator [PMID:26262877].

Guo et al. tested TAZ and YAP1 in separate add-back arms after kindlin-2 depletion. TAZ rescued osteogenic differentiation and reversed the adipogenic shift (Fig. 4G–K). The spontaneous adipogenic response to single-gene knockdown in Fig. 4A–D was measured for YAP1. The TAZ rescue establishes sufficiency in the kindlin-2-deficient cells [PMID:29496737].

Human PRRG4 residues 176–207 contain eight prolines. The LPSY contact sits in that region. In DVL2 the corresponding experimentally mapped PY sequence is QPPPY (564–568). [PRRG4 sequence](https://www.uniprot.org/uniprotkb/Q9BZD6/entry) · [DVL2 sequence](https://www.uniprot.org/uniprotkb/O14641/entry)

Varelas et al. detected association of all three full-length DVL paralogs with TAZ (Fig. 3A). Figure 3C maps the TAZ side of the DVL2 interaction and Figure 3D maps the DVL2 side. The kinase and DVL experiments are indexed by panel in the [manual evidence review](WWTR1-deep-research-manual.md). [Varelas et al., 2010](https://pubmed.ncbi.nlm.nih.gov/20412773/)

The human YAP1 GOA export lacks GO:0071260. The merged YAP1 review adds a NEW/IDA proposal based on force-induced nuclear import of YAP. For WWTR1, Hwang et al. measured TAZ nuclear localization as substrate stiffness changed in human mesenchymal stem cells. These distinct readouts support annotating each paralog on its own evidence. The human EMD review provides another NEW/IDA example for this process, based on force-induced emerin phosphorylation. [YAP1 review, PR #8871](https://github.com/ai4curation/ai-gene-review/pull/8871) · [Elosegui-Artola et al.](https://doi.org/10.1016/j.cell.2017.10.008) · [Hwang et al.](https://doi.org/10.1371/journal.pone.0135519) · [EMD review](../EMD/EMD-ai-review.yaml)

The LATS1 interaction rows identify a kinase partner for TAZ. Varelas et al. also show that LATS1 phosphorylates TAZ at Ser89 (Results, Fig. S5). The human Hippo GO-CAM for TAZ cytoplasmic retention provides the pathway context for the LATS1 kinase and TAZ coactivator activities. [Varelas et al.](https://doi.org/10.1016/j.devcel.2010.03.007) · [Hippo signaling by TAZ cytoplasmic retention](https://amigo.geneontology.org/amigo/model/65a1f4f800003760)

## Laminar shear and endothelial VWF expression

O'Donnell et al. measured TAZ localization and VWF expression across shear conditions in human endothelial cultures. High laminar flow favored cytoplasmic TAZ. In umbilical vein endothelial cells, the authors attributed the larger contribution to VWF expression to TAZ. They report a different relationship in aortic endothelial cells, where their data suggest YAP negatively regulates TAZ. The IDA proposal uses the microscopy under flow. The parallel siRNA data support TAZ as a coactivator of the VWF response. The cell-type and stimulus details here come from the primary abstract. [O'Donnell et al.](https://pubmed.ncbi.nlm.nih.gov/42829083/)

The stiffness experiments underlying GO:0071260 tested mesenchymal stem cells on gels. GO:0097700 specifies a different physical input and endothelial context. The two terms lack an is_a/part_of path in either direction. The six indexed human WWTR1 GO-CAMs cover Hippo signaling, including cytoplasmic retention of TAZ. The Reactome laminar-flow pathway R-HSA-9856530 describes other endothelial responses, including nitric oxide production and cell alignment.

QuickGO exact-term queries on 2026-12-31 returned no human GO:0097700 record for WWTR1, YAP1, or TEAD1. The same query recovered AKT1 and PDPK1, both TAS from R-HSA-9856530. Direct assays in the umbilical vein cells support this proposal independently of those pathway annotations.

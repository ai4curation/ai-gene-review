# YAP1 (human, P46937) - curation notes

**Automated deep research was unavailable** (no deep-research provider keys in this
environment). These notes were written by hand from the cached publications in
`publications/` (several are abstract-only; see `full_text_available:`) and from the
sister reviews of Capsaspora coYki (`genes/CAPO3/coYki/`) and S. rosetta yorkie
(`genes/SALRS/yorkie/`). No `-deep-research-*.md` file exists for this gene.

## Core molecular function

- YAP1 has no DNA-binding domain. It is a coactivator that pairs with TEADs
  [source: PMID:20368466 "interact with YAP (which lacks a DNA-binding domain but contains an activation domain) to form functional heterodimeric transcription factors"].
- TEADs are required for YAP-dependent transcription and growth
  [source: PMID:18579750 "Here we demonstrate that the TEAD family transcription factors are essential in mediating YAP-dependent gene expression"];
  [source: PMID:18579750 "TEAD is also required for YAP-induced cell growth, oncogenic transformation, and epithelial-mesenchymal transition"].
- Structure of YAP(50-171) bound to TEAD1
  [source: PMID:20123905 "The TEAD family of transcription factors binds directly to and mediates YAP-induced gene expression"].
- WW domain-PPxY interactions: p73 [source: PMID:11278685 "The WW domain of YAP and the PPPPY motif of p73 are directly involved in the association"];
  PTPN14 [source: PMID:22525271 "through the WW domain of YAP and the PPxY domain of PTPN14"];
  angiomotins [source: PMID:21187284 "We demonstrate that AMOTL1 and AMOTL2 can regulate YAP1 cytoplasm-to-nucleus translocation through direct protein-protein interaction"].
- p73 coactivation after DNA damage
  [source: PMID:18280240 "Tyrosine-phosphorylated Yap1 is a more stable protein that displays higher affinity to p73 and selectively coactivates p73 proapoptotic target genes"].

## Regulation (Hippo pathway)

- LATS phosphorylation leads to cytoplasmic retention
  [source: PMID:17974916 "Phosphorylation by the Lats tumor suppressor kinase leads to cytoplasmic translocation and inactivation of the YAP oncoprotein"];
  [source: PMID:18158288 "LATS1 inactivates YAP oncogenic function by suppressing its transcription regulation of cellular genes via sequestration of YAP in the cytoplasm after phosphorylation of YAP"].
- S127 phosphorylation leads to 14-3-3 binding, and a phosphodegron leads to degradation
  [source: PMID:20048001 "which results in YAP 14-3-3 binding and cytoplasmic retention"].
- Junction and polarity sequestration: [source: PMID:21145499 "TAZ/YAP dictate the localization of active SMAD complexes"];
  [source: PMID:31835537 "Dsg3 formed a complex with phospho-YAP and sequestered it to the plasma membrane"].

## Subcellular location

- HPA subcellular profile: Mainly localized to the nucleoplasm. In addition localized
  to the nucleoli and cytosol.

## Animal tissue-level roles (downstream, animal-specific)

- Epidermal stem cell proliferation via TEAD
  [source: PMID:21376238 "Yap1 is a critical modulator of epidermal stem cell proliferation and tissue expansion"].
- gp130/IL-6 family to Src/Yes to YAP in intestinal regeneration
  [source: PMID:25731159 "Through YAP and Notch, intestinal gp130 signalling stimulates epithelial cell proliferation"].
- Organ size [source: PMID:21808241 "Extensive research led to the identification of the Hippo tumour-suppressor pathway as a key regulator of organ size in Drosophila and mammals"].
- MSC fate. Loss of YAP1 alone induced adipogenesis. Separate YAP1 and TAZ rescue arms restored osteogenic differentiation to kindlin-2-depleted human MSCs [PMID:29496737].
- Ciliogenesis (YAP/TAZ together) [source: PMID:25849865 "knockdown of YAP/TAZ is sufficient to induce ciliogenesis"].

**Paralog caution:** many studies (PMID:25849865, PMID:25796446,
PMID:21145499, PMID:35429439) manipulate YAP and TAZ (WWTR1) together. I accepted
those rows as YAP1 annotations in deference to the curators, but flagged the issue as
a suggested question.

## Premetazoan evidence: what is ancestral vs animal-specific

- **Ancestral (present in Capsaspora):** TEAD binding and TEAD-dependent coactivation
  [source: PMID:22832104 "co-expression of Co-Sd and Co-Yki stimulated the transcription of the HRE-luciferase reporter in Drosophila S2R+ cells"];
  tandem WW domains and HXRXXS LATS sites [source: PMID:38729842 "Like Yorkie and YAP, Capsaspora Yorkie (coYki) contains two WW domains (Figure 2)."];
  regulation by cytoplasmic sequestration via the Hippo kinase cascade, and transcriptional
  output that depends on the TEAD interface [source: PMID:38517944 "This result indicates that these phenotypes are mediated by the transcriptional activity of coYki."].
- **Not ancestral, i.e. an animal recruitment:** control of proliferation and organ size.
  [source: PMID:35659869 "we demonstrate that coYki regulates cytoskeletal dynamics at the cell cortex but is dispensable for the proliferation of Capsaspora cells"];
  [source: PMID:38729842 "We describe new evidence indicating that the ancestral function of this pathway was not regulation of proliferation, but of cytoskeletal dynamics, and that this pathway function predated the emergence of animals"].
- **Choanoflagellate caveat:** srYki (S. rosetta) TBD is degenerate
  [source: PMID:38729842 "with srYki lacking conserved residues within the α2 helix that are critical for YAP-TEAD interaction in mammals"].
  The repo's motif scan (`genes/SALRS/yorkie/yorkie-bioinformatics/RESULTS.md`) found no
  LxxLF or PxSFF TEAD-binding motif in F2UDK1. So YAP-TEAD coupling may have diverged or been
  lost in that lineage. This is inconclusive.

Interpretation for the GO annotations: GO:0003713, GO:0140297, GO:0140552, GO:0070064 and
GO:0035329 describe ancestral activities. The proliferation, organ-growth, regeneration
and differentiation process rows are animal-specific outputs. I kept them as non-core,
except for the IBA-supported positive regulation of epithelial cell proliferation, which I accepted.

## GO-CAM

`gocams/index.tsv` lists YAP1 (P46937 / P46937-2) in 12 models. In most of them
(Hippo signaling core components; WWC2/WWC3 variants; MAP4K4; STRIPAK; contact
inhibition; AARS1/SIRT1 lactylation; GPR87) YAP1 is a `transcription coregulator activity`
node part_of `hippo signaling` in the nucleus. In the KRT14/KRT15 models (69c59f8a...) it is
`transcription coactivator activity` in positive regulation of keratinocyte proliferation.
In the ZDHHC7-SCRIB model (62900b6400001749) it is `transcription coactivator activity` in
polarized epithelial cell differentiation. That model is the source of the IC row for
GO:0030859, which I kept as non-core rather than removing.

## Decision summary

- 169 `protein binding` IPI rows. Rows whose partners are DNA-binding TFs (TEADs, p73/p63,
  RUNX1, SMAD1, TBX5, NFE2) are MODIFY to GO:0140297. Rows whose partners are 14-3-3 are MODIFY to
  GO:0071889. The WBP1 studies map a proline-rich ligand and support GO:0070064. Mixed or regulatory associations and high-throughput
  hits that do not resolve a specific binding activity are REMOVE as
  uninformative; the interactions themselves are not disputed.
- REMOVE GO:0000976 and GO:0000978 (sequence-specific DNA binding): YAP1 lacks a DBD.
- MARK_AS_OVER_ANNOTATED: chromatin binding (indirect), heart process, protein-containing
  complex assembly (x2), negative regulation of gene expression.
- UNDECIDED GO:0000122 and GO:0035331: the cached records for the ciliogenesis and
  WWC/SuperHippo papers are abstract-only and do not expose the experimental bases for
  the existing UniProt rows.
- GO:0071260 is proposed for force-dependent YAP nuclear entry and downstream coactivation.

## 2026-12-18 Force-dependent nuclear entry and MSC fate

Elosegui-Artola et al. measured YAP movement on applying force over the nucleus. The experiments
include mouse embryonic fibroblasts and human MCF10A mammary epithelial cells. In the latter,
atomic force microscopy increased the nuclear-to-cytoplasmic YAP ratio in a patterned monolayer
(Fig. 2L–M). This identifies YAP as cargo whose access to the nucleus responds to force. The
authors attribute the change in import to reduced transport resistance at nuclear pores. The
assay supports cellular response to mechanical stimulus (GO:0071260). The core nuclear function
is transcription coactivation [PMID:29107331]. [Accepted manuscript, Figure 2](https://doi.org/10.1016/j.cell.2017.10.008)

Dupont et al. tested both combined loss of YAP/TAZ and expression of activated YAP alone.
5SA-YAP could drive osteogenic differentiation on a soft matrix (Fig. 4g). That tests YAP
sufficiency. Combined depletion cannot assign the loss phenotype to either paralog individually
[PMID:21654799]. Guo et al. then tested YAP1-specific knockdown, which induced spontaneous fat
cell differentiation. Re-expression of either paralog in separate cultures restored the osteogenic
response after kindlin-2 depletion (Fig. 4). Alizarin Red S and osteogenic marker expression were
the differentiation readouts. These data support the directions of both MSC annotations. How far
endogenous TAZ compensates for YAP1 loss during osteogenesis remains open [PMID:29496737].

WWTR1 shares the transcriptional output and the MSC rescue phenotype. Its IGI annotations carry
the kindlin-2 partner, whereas the YAP1 study also tested YAP1-specific loss. TEAD-dependent
transcription is represented in the Hippo module. The AFM result concerns YAP localization and
does not establish that force activates LATS1/2 or that YAP detects the initial stimulus.

## Endothelial responses to fluid shear

Li et al. applied oscillatory shear to human umbilical vein endothelial cells. YAP accumulated in nuclei. ATN161 prevented both that redistribution and phosphorylation at the site Li et al. call Tyr357. Its local sequence SMSSYSVPR places the tyrosine at 357 in the 454-residue P46937-3 sequence and at 407 in the 504-residue displayed P46937 sequence (version 2). This identifies the residue across numbering conventions without assigning an endogenous splice isoform to the endothelial assay. The IDA for GO:0097706 rests on direct assays of YAP in the exposed cells [PMID:30629551]. Wang et al. found that active YAP was sufficient for endothelial proliferation and inflammation, whereas their loss experiment tested both YAP and TAZ [PMID:27671657].

Xu et al. detected increased YAP Ser127 phosphorylation and reduced nuclear staining under laminar flow compared with static culture. YAP depletion and laminar flow each lowered CCNA1 and CCL2 expression in separate assays [PMID:27295628]. Nakajima et al. reported laminar flow-induced nuclear import and transcription in cultured human endothelial cells. Their evidence for vessel stability comes from mutant zebrafish [PMID:28350986]. GO:0097700 captures participation across both human studies. The direction of the response depends on the conditions tested.

QuickGO exact-term checks on 2026-12-31 found neither endothelial term on human YAP1 (P46937), its paralog WWTR1 (Q9GZV5), or its transcription factor partner TEAD1 (P28347). ABL1 and PTK2 carry GO:0097706 by TAS from Reactome R-HSA-9860927. AKT1 and PDPK1 carry GO:0097700 by TAS from Reactome R-HSA-9856530. Each pair reflects one pathway source.

Reactome models YAP1 itself in PP2A-dependent dephosphorylation (R-HSA-9865226), as the ABL1 substrate (R-HSA-9865196) and as phosphorylated cargo entering the nucleus (R-HSA-9865176). The latter two reactions cite Li et al. The biological-process exporter selects proteins through the reaction’s catalyst activity. YAP1 is the substrate or cargo in these reactions, which accounts for its absence from the exact-term TAS set. The experimental IDA supplies that coverage. [Reactome export code](https://github.com/reactome/release-download-directory/blob/2b000c0da208f3acaf24973a99c9895d32edaf4f/src/main/java/org/reactome/release/downloaddirectory/GenerateGOAnnotationFile/BiologicalProcessAnnotationBuilder.java)

Both terms descend from GO:0097699, have no stricter is_a/part_of descendants, and describe distinct waveforms. Live QuickGO is_a/part_of ancestor queries on 2026-12-31 placed both terms under GO:0097699 and GO:0071498. GO:0071260 was absent from both ancestor lists and from the ancestors of GO:0071498 itself. The existing GO:0071260 proposal concerns force on nuclei and substrate stiffness. The indexed human YAP1 GO-CAMs describe Hippo signaling and cell-specific transcription in other settings. These endothelial results describe a context for YAP1 coactivation.

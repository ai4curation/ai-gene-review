---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP12A
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P54707
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 12
citation_count: 13
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP12A (human)

## Current model (mechanistic narrative)

ATP12A encodes the catalytic alpha subunit of a nongastric (colonic) H,K-ATPase, a P-type ion pump that exchanges intracellular cations for extracellular K+ to acidify luminal and extracellular secretions in epithelial tissues [PMID:7485470, PMID:8853415, PMID:16525125]. The alpha subunit cannot reach the cell surface alone—when expressed in isolation it is retained in the endoplasmic reticulum—and obligately assembles with a beta subunit, either the gastric H,K-ATPase beta or the Na,K-ATPase beta1 subunit, to form a functional ouabain-sensitive complex at the plasma membrane that mediates K+-dependent cation transport [PMID:7485470, PMID:8853415, PMID:12055100]. In vivo, beta1 is an authentic partner: in Atp12a-null mice apical beta1 localization is lost, and prostate luminal fluid fails to acidify, directly establishing the pump's proton-extruding function [PMID:16525125]. Beyond proton transport, heterologous reconstitution shows the pump can extrude Na+ in a K+- and ouabain-dependent manner, functioning as an (Na,H),K-ATPase whose ionic selectivity depends on conditions [PMID:9774385, PMID:9600998, PMID:12055100]. The alpha subunit carries intrinsic sorting information directing it predominantly to the apical membrane of epithelial cells in prostate, kidney, and airway, though this signal is interpreted in a cell-type-specific manner [PMID:10966921, PMID:11880279, PMID:30333310]. In cystic fibrosis airway epithelia ATP12A is upregulated and drives pathological apical acidification that is reversed by ouabain, with beta1 redistributing to the apical surface to colocalize with it upon inflammatory (IL-4) stimulation [PMID:30333310]. The gene is transcriptionally repressed through a promoter κB element by NF-κB p50/p65 in complex with HDAC6 [PMID:12372765], and the assembled pump can additionally be recruited to lysosomes under cAMP/PKA signaling as an alternative acidification route dependent on ZnT3 [PMID:33314298].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum, GO:0005764 lysosome
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-1643685 Disease
- **partners:** ATP1B1, ATP4B, HDAC6, RELA, NFKB1, ZNT3
- **complexes:** nongastric H,K-ATPase (alpha/beta complex)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | High | The human ATP1AL1-encoded protein (nongastric H,K-ATPase alpha subunit) requires co-expression with the gastric H,K-ATPase beta subunit to reach the cell surface; when expressed alone in COS cells it is retained in the endoplasmic reticulum. The assembled alpha/beta complex at the plasma membrane mediates ouabain-sensitive 86Rb+ uptake and proton extrusion, demonstrating K+-dependent H+ transport activity. | PMID:7485470, PMID:8853415 | The American journal of physiology |
| 1998 | Medium | ATP1AL1 assembled with the gastric H,K-ATPase beta subunit in HEK 293 cells mediates primarily Na+/K+ exchange rather than H+/K+ exchange: ouabain-sensitive Na+ efflux matched 86Rb+ influx, and the Na+ extrusion activity was ~10× larger than detectable H+ efflux, indicating the pump functions as an (Na,H),K-ATPase with predominant Na+ transport under these conditions. | PMID:9774385 | The Journal of biological chemistry |
| 1998 | Medium | When the colonic H,K-ATPase alpha subunit (rat nongastric, Atp12a ortholog) is expressed in Xenopus oocytes, it decreases intracellular Na+ in a K+- and ouabain-dependent manner comparable to Na,K-ATPase, demonstrating it can act as an (Na,H),K-ATPase transporting Na+ in addition to H+ in exchange for K+. | PMID:9600998 | Proceedings of the National Academy of Sciences of the United States of America |
| 2002 | Medium | Human nongastric H+-K+-ATPase ATP1AL1 assembled with either gastric H,K-ATPase beta or Na,K-ATPase beta1 subunit forms functional complexes at the Xenopus oocyte surface that decrease intracellular Na+ in a K+- and ouabain-dependent fashion, and undergo K+-, Na+-, and ouabain-dependent conformational changes similar to Na,K-ATPase, confirming Na+ transport in exchange for K+. The beta isoform influences structural integrity of ATP1AL1 but affects its transport properties less than those of the Na,K-ATPase alpha subunit. | PMID:12055100 | American journal of physiology. Cell physiology |
| 2006 | High | Atp12a (nongastric H-K-ATPase) knockout mice show markedly reduced acidification of anterior prostate luminal fluid (pH 6.96 vs 6.38 in wild-type), directly demonstrating that the enzyme functions as a proton pump in vivo. Additionally, the Na,K-ATPase beta1 subunit disappears from apical prostate membranes in Atp12a-null mice, establishing that beta1 is an authentic in vivo subunit of nongastric H-K-ATPase and that apical beta1 localization depends entirely on its association with the Atp12a alpha subunit. | PMID:16525125 | American journal of physiology. Cell physiology |
| 2000 | Medium | ATP1AL1 co-expressed with the gastric H,K-ATPase beta subunit localizes predominantly to the apical membrane in MDCK cells but to the lateral membrane in LLC-PK1 cells, demonstrating that the ATP1AL1 alpha subunit encodes sorting information that is interpreted differently depending on cell-type-specific sorting mechanisms. In both cases, the alpha subunit requires beta subunit co-expression to exit the ER and reach the plasma membrane. | PMID:10966921 | American journal of physiology. Renal physiology |
| 2002 | Medium | Nongastric H-K-ATPase alpha subunit (Atp12a) is expressed in rodent prostate complex (coagulating gland, dorsal and lateral lobes) at the apical membrane of epithelial cells, as shown by RT-PCR, Western blot, and immunohistochemistry, suggesting involvement in regulating K+ concentration in prostatic secretions. | PMID:11880279 | American journal of physiology. Cell physiology |
| 1998 | Low | Human ATP1AL1 and orthologous mammalian nongastric H,K-ATPase alpha subunit genes are expressed in skin, kidney, distal colon (of non-human species), coagulating and preputial glands, brain (choroid plexus and cortex in rabbit), and lung, with prominent similarity across species, establishing tissue-specific expression patterns for this pump. | PMID:9872395 | FEBS letters |
| 2018 | Medium | ATP12A protein localizes almost exclusively to the apical side of nonciliated airway epithelial cells and submucosal glands in human bronchial tissue. In cystic fibrosis (CF) samples, ATP12A expression is markedly increased. Functional studies show ATP12A acidifies apical fluid; ouabain inhibition of ATP12A minimizes abnormal acidification in CF epithelia. IL-4 treatment increases ATP12A expression and function (strong bicarbonate-free acidification). ATP1B1 (Na,K-ATPase beta1) is upregulated and translocates from basal to apical side where it colocalizes with ATP12A upon inflammatory stimulation. | PMID:30333310 | JCI insight |
| 1996 | Low | The human ATP1AL1 gene spans ~32 kb, contains 23 exons with exon-intron structure similar to related Na,K/H,K-ATPase genes, has a transcription initiation site 187 bp upstream of ATG, a CpG island in the 5'-flanking/intron 1 region, potential Sp1, AP2, and NF-κB binding sites in the promoter, and may use two tissue-specific poly(A) addition sites. | PMID:8838794 | Genomics |
| 2002 | Medium | NF-κB p50 and p65 trans-repress the HKα2 (Atp12a/ATP12A colonic H+-K+-ATPase alpha2) promoter by binding to a κB element at -104/-94; HDAC6 is recruited to the NF-κB-DNA complex, co-immunoprecipitates with p50 and p65, and its overexpression inhibits HKα2 promoter activity. The HDAC inhibitor trichostatin A partially reverses NF-κB-mediated repression, implicating histone deacetylation in transcriptional suppression of this gene. | PMID:12372765 | American journal of physiology. Renal physiology |
| 2020 | Medium | H+/K+-ATPase (including ATP12A) is recruited to lysosomes in a cAMP/PKA-dependent manner and functions as an alternative proton pump for lysosomal acidification when v-ATPase is inhibited. This function requires ZnT3, which interacts with H+/K+-ATPase; absence of ZnT3 nullifies cAMP-mediated lysosomal pH reversal. Pharmacological inhibitors and siRNA knockdown of H+/K+-ATPase shift lysosomal pH toward alkaline values under these conditions. | PMID:33314298 | Glia |

## Citations

- PMID:10966921
- PMID:11880279
- PMID:12055100
- PMID:12372765
- PMID:16525125
- PMID:30333310
- PMID:33314298
- PMID:7485470
- PMID:8838794
- PMID:8853415
- PMID:9600998
- PMID:9774385
- PMID:9872395

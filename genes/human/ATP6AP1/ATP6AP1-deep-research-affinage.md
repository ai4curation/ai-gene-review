---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP6AP1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q15904
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 16
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP6AP1 (human)

## Current model (mechanistic narrative)

ATP6AP1 (Ac45) is a type I transmembrane accessory subunit of the vacuolar H+-ATPase (V-ATPase) that functions as a V-ATPase assembly factor and regulator of organellar acidification across the secretory and endolysosomal pathways [PMID:27231034, PMID:22044156]. It is the functional human ortholog of the yeast V-ATPase assembly factor Voa1: processed wild-type Ac45, but not disease-associated missense mutants, restores V-ATPase-dependent growth in Voa1-deficient yeast [PMID:27231034]. The newly synthesized protein is N-glycosylated and then proteolytically cleaved in the early secretory pathway — cleavage by furin separates an N-terminal fragment from a C-terminal fragment, and glycosylation is required for proper folding and cleavage [PMID:11952786, PMID:18713856]; the intact N-terminal domain confers ER retention, while the cleaved C-tail is required to recruit V-ATPase into the secretory pathway and to support Ca2+-dependent regulated exocytosis, and the cytoplasmic tail also carries autonomous signals for retrieval from the cell surface to vacuolar compartments [PMID:22736765, PMID:9739073]. Through these activities Ac45 controls intragranular pH and prohormone processing in neuroendocrine cells [PMID:20702583, PMID:18657579] and drives RANKL-induced osteoclast differentiation, extracellular acidification, lysosomal trafficking to the ruffled border, and cathepsin K exocytosis required for bone resorption [PMID:22467241, PMID:25952706]. Loss-of-function mutations impair vesicle acidification, cause endosomal redistribution and intracytoplasmic granule accumulation, and confer oncogenic properties [PMID:30166553]. Independent of its V-ATPase role, the conserved C-tail binds Rheb through its last 12 amino acids and uses a tri-aspartate motif to enhance Rheb GTP loading, acting as an unconventional GEF that promotes cancer cell proliferation and migration [PMID:38448650]. ATP6AP1 is a target of viral subversion: SARS-CoV-2 NSP6 binds ATP6AP1 and blocks its cleavage-mediated activation, impairing lysosomal acidification and autophagic flux to trigger NLRP3/ASC-dependent caspase-1 activation and pyroptosis [PMID:34997207].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0005215 transporter activity
- **localization:** GO:0005783 endoplasmic reticulum, GO:0031410 cytoplasmic vesicle, GO:0005764 lysosome, GO:0005768 endosome, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-5653656 Vesicle-mediated transport, R-HSA-162582 Signal Transduction, R-HSA-9612973 Autophagy, R-HSA-392499 Metabolism of proteins
- **partners:** RHEB, FURIN, NSP6 (SARS-COV-2)
- **complexes:** V-ATPase (V0 sector)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2024 | High | ATP6AP1 directly binds Rheb through its last 12 amino acids and utilizes a tri-aspartate motif in its highly conserved C-tail to enhance Rheb GTP loading, functioning as an unconventional guanine nucleotide exchange factor (GEF) for Rheb; targeting the ATP6AP1 C-tail blocks Rheb activation and inhibits cancer cell proliferation and migration. | PMID:38448650 | Cell research |
| 2022 | High | SARS-CoV-2 NSP6 directly interacts with ATP6AP1 (a V-ATPase proton pump component) and inhibits its cleavage-mediated activation, thereby impairing lysosome acidification and autophagic flux, which triggers NLRP3/ASC-dependent caspase-1 activation and pyroptosis in lung epithelial cells. | PMID:34997207 | Cell death and differentiation |
| 2016 | High | ATP6AP1 (Ac45) is the functional human ortholog of yeast V-ATPase assembly factor Voa1; processed wild-type Ac45, but not disease-associated missense mutants, restores V-ATPase-dependent growth in Voa1 mutant yeast, establishing its role in V-ATPase assembly. Tissue-specific isoforms (40-kDa in brain, 62-kDa in liver, 50-kDa in B-cells) are present, linking V-ATPase assembly to immunoglobulin production and cognitive function. | PMID:27231034 | Nature communications |
| 2012 | High | ATP6AP1 (Ac45) is required for RANKL-induced osteoclast differentiation, extracellular acidification, lysosomal trafficking to the ruffled border, and cathepsin K exocytosis; Ac45 knockdown severely impairs bone resorption and reduces osteoclast precursor proliferation and fusion, partially via downregulation of ERK phosphorylation and c-fos/NFATc1/Tm7sf4 expression. The effect on exocytosis is specific to Ac45 deficiency, distinct from general V-ATPase defects, and may involve interaction with the small GTPase Rab7. | PMID:22467241 | Journal of bone and mineral research |
| 2010 | High | Transgenic overexpression of Ac45 (ATP6AP1) specifically in Xenopus melanotrope cells increases granular acidification, reduces sensitivity to V-ATPase inhibitor, enhances early POMC processing by PC1, but reduces PC2 maturation; establishing Ac45 as the first identified regulator of V-ATPase-mediated granular acidification required for prohormone processing. | PMID:20702583 | Molecular biology of the cell |
| 2008 | High | Transgenic expression of Ac45 (ATP6AP1) in Xenopus melanotrope cells causes accumulation of V-ATPase at the plasma membrane, increased abundance of secretory granules, plasma membrane protrusions, and increased Ca2+-dependent secretion efficiency, demonstrating that Ac45 guides V-ATPase through the secretory pathway and regulates Ca2+-dependent peptide secretion. | PMID:18657579 | Biochimica et biophysica acta |
| 2008 | High | Furin cleaves Ac45 (ATP6AP1) at a defined site in pancreatic beta cells; furin knockout reduces granule acidification, and Ac45 knockdown similarly reduces regulated secretion and proinsulin II processing, establishing a furin–Ac45–V-ATPase axis controlling intragranular acidification in the regulated secretory pathway. | PMID:18713856 | Proceedings of the National Academy of Sciences of the United States of America |
| 2012 | Medium | Ac45 (ATP6AP1) interacts with the V0 sector of the V-ATPase complex in neuroendocrine cells, regulating intragranular pH and Ca2+-dependent exocytotic membrane fusion. | PMID:22044156 | Current protein & peptide science |
| 2012 | High | The N-terminal domain of Ac45 (ATP6AP1) controls its retention in the endoplasmic reticulum when intact; proteolytic cleavage releasing the N-terminal domain enables transport through the secretory pathway. The C-tail of cleaved Ac45 is required for V-ATPase recruitment into the secretory pathway and for Ca2+-dependent regulated exocytosis, but not for plasma membrane targeting. | PMID:22736765 | The Journal of biological chemistry |
| 2002 | High | The cytoplasmic tail of Ac45 (ATP6AP1) contains autonomous internalization signal(s) in its membrane-distal region that mediate rapid retrieval from the cell surface and targeting to vacuolar compartments; multiple sites rather than a single short linear motif are responsible, and this routing is distinct from known tyrosine- or di-leucine-based sorting motifs. | PMID:9739073 | Journal of cell science |
| 2002 | High | Newly synthesized Ac45 (ATP6AP1) undergoes N-linked glycosylation (to ~62 kDa from ~46 kDa unglycosylated form), followed by slow proteolytic cleavage (half-life ~4–6 h) in the early secretory pathway producing an N-terminal (~22 kDa) and C-terminal (~42–44 kDa) fragment; N-linked glycosylation is required for proper folding and cleavage. The N-terminal fragment is rapidly degraded in a non-lysosomal, brefeldin A-sensitive manner. | PMID:11952786 | European journal of biochemistry |
| 1999 | High | Xenopus Ac45 (ATP6AP1 ortholog) is synthesized as an N-glycosylated ~60 kDa precursor that is intracellularly cleaved to an ~40 kDa product; expression is predominantly in neuroendocrine tissues. The protein is associated with V-ATPase and localizes to biosynthetically active melanotrope cells in pituitary. | PMID:10336633 | European journal of biochemistry |
| 2018 | High | Loss-of-function mutations in ATP6AP1 impair vesicle acidification, cause redistribution of endosomal compartments, and lead to accumulation of intracytoplasmic granules in granular cell tumors; ATP6AP1 depletion in vitro recapitulates these phenotypes and results in acquisition of oncogenic properties. | PMID:30166553 | Nature communications |
| 2015 | Medium | AAV-mediated Ac45 (ATP6AP1) knockdown in a mouse periodontitis model impairs osteoclast-mediated extracellular acidification and bone resorption in vivo, protects against bone erosion by >85%, and attenuates periodontal inflammation including reduced pro-inflammatory cytokine expression and immune cell infiltration. | PMID:25952706 | Journal of clinical periodontology |
| 2002 | Medium | Targeted disruption of the Ac45 (ATP6AP1) gene in mouse embryonic stem cells generates null mutant (−/Y) ES cells; injection into blastocysts produced chimeric mice with severely compromised development, suggesting an essential role in early embryonic development consistent with other V-ATPase subunit knockouts. | PMID:11989824 | Molecular membrane biology |
| 2020 | Medium | A novel hemizygous ATP6AP1 mutation (c.221T>C, p.L74P) causes increased reactive oxygen species in patient fibroblasts and striking hepatic copper accumulation, with tissue-specific differences in ATP6AP1 protein levels and post-translational modification pattern, demonstrating that ATP6AP1 deficiency leads to peroxisomal dysfunction and disrupted copper homeostasis. | PMID:32216104 | Journal of inherited metabolic disease |

## Citations

- PMID:10336633
- PMID:11952786
- PMID:11989824
- PMID:18657579
- PMID:18713856
- PMID:20702583
- PMID:22044156
- PMID:22467241
- PMID:22736765
- PMID:25952706
- PMID:27231034
- PMID:30166553
- PMID:32216104
- PMID:34997207
- PMID:38448650
- PMID:9739073

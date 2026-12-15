---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/RNF112
affinage_run_date: 2026-06-10T06:43:37
uniprot_accession: Q9ULX5
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 14
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for RNF112 (human)

## Current model (mechanistic narrative)

RNF112 (ZNF179/BFP) is a brain-enriched RING-domain E3 ubiquitin ligase that drives neuronal differentiation and acts as a tumor suppressor by directing substrates to proteasomal degradation [PMID:30404641, PMID:37288663, PMID:40178292]. Crystallographic analysis defines RNF112 as a dynamin-like large GTPase whose GTPase domain (GD) and three-helical middle domain (MD) adopt a self-restrained monomeric conformation in the apo state; at the GTP hydrolysis transition state the MD is released to form an intertwined homodimer, and ER-targeted chimeras reveal latent membrane-remodeling capacity [PMID:40198702]. As an E3 ligase, RNF112 autoubiquitinates and uses its catalytic RING cysteine (C97) to assemble K48-linked polyubiquitin chains on its targets: it polyubiquitinates TDP-43 to accelerate turnover and prevent insoluble cytosolic inclusions in brain [PMID:30404641], and degrades the oncogenic transcription factors FOXM1 and c-Myc as well as NAA40, thereby suppressing proliferation, invasion, and lipid synthesis across gastric, bladder, cervical, and colorectal cancers [PMID:37288663, PMID:40178292, PMID:39757327, PMID:42180965]. In neural development, RNF112 promotes cell-cycle exit required for differentiation, acting through p35/p27 in embryonal carcinoma and cerebellar granule cells and through p53/p21/p27 in glioblastoma cells [PMID:21566658, PMID:28684796]. RNF112 expression is transcriptionally induced by Purα and KLF4 [PMID:33333713, PMID:39757327], and its activity is tuned post-translationally by oxidative-stress-induced dissociation from an HDAC1/HDAC6 complex, leading to hyperacetylation and Sp1-dependent antioxidant gene expression [PMID:30121389].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016874 ligase activity, GO:0003924 GTPase activity
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-1643685 Disease, R-HSA-1266738 Developmental Biology
- **partners:** TDP-43, FOXM1, MYC, NAA40, PLZF, HDAC1, HDAC6, SP1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2025 | High | RNF112 (ZNF179) is a dynamin-like large GTPase with a crystal structure revealing a GTPase domain (GD) and three-helical middle domain (MD). In the nucleotide-free (apo) state, monomeric RNF112 adopts a self-restraint conformation where the proximal end of the MD docks to a groove in the GD. At the GTP hydrolysis transition state, the MD is released and the protein forms an intertwined homodimer. Engineered RNF112 fused with C-terminal elements of ATL1 or yeast Sac1p transmembrane domains relocates to the endoplasmic reticulum and mediates membrane remodeling, demonstrating latent membrane-remodeling capacity. | PMID:40198702 | Proceedings of the National Academy of Sciences of the United States of America |
| 2018 | High | RNF112 (Znf179) functions as a RING-domain E3 ubiquitin ligase that autoubiquitinates, regulates 26S proteasome activity by modulating 19S/20S proteasome subunit protein levels, directly interacts with TDP-43, and mediates polyubiquitination of TDP-43 both in vitro and in vivo, accelerating TDP-43 turnover and reducing insoluble TDP-43 aggregates. Knockout of Znf179 in mouse brain results in accumulation of insoluble TDP-43 and cytosolic TDP-43 inclusions in cortex, hippocampus, and midbrain. | PMID:30404641 | Journal of biomedical science |
| 2023 | High | RNF112 directly ubiquitinates FOXM1 in gastric cancer cells, leading to decreased FOXM1 protein levels and suppressed FOXM1 transcriptional network, thereby inhibiting gastric cancer cell proliferation and invasion. The small-molecule compound RCM-1 enhances the RNF112–FOXM1 interaction and promotes FOXM1 ubiquitination. | PMID:37288663 | JCI insight |
| 2025 | High | RNF112 directly interacts with the MB II domain of c-Myc through its N-terminal zinc finger motif, and its catalytic site C97 facilitates K48-linked polyubiquitination of K389 on c-Myc, targeting c-Myc for proteasomal degradation and thereby suppressing proliferation, migration, and lipid synthesis (via ACLY) in bladder cancer cells. | PMID:40178292 | Advanced science (Weinheim, Baden-Wurttemberg, Germany) |
| 2025 | Medium | RNF112 promotes ubiquitination and degradation of NAA40 through its E3 ubiquitin ligase activity in colorectal cancer. KLF4 acts as an upstream transcriptional regulator of RNF112 by binding its promoter. Overexpression of NAA40 reverses the anti-tumor effects of RNF112 overexpression, placing RNF112 upstream of NAA40 in CRC. | PMID:39757327 | Cell biology and toxicology |
| 2026 | Medium | RNF112 promotes ubiquitination and degradation of FOXM1 (Foxm1) in cervical cancer, reducing tumor proliferation and alleviating immunosuppression in the tumor microenvironment by protecting T lymphocytes from oxidative stress-induced mitochondrial dysfunction and ferroptosis. | PMID:42180965 | Translational cancer research |
| 2018 | Medium | Znf179 (RNF112) is acetylated on specific lysine residues; oxidative stress induces dissociation of a Znf179–HDAC1/HDAC6 complex, increasing Znf179 acetylation. Hyperacetylated Znf179 forms a transcriptional complex with Sp1 and promotes antioxidant gene expression. HDAC inhibition by SAHA further increases Znf179 acetylation and enhances this protective response. | PMID:30121389 | Redox biology |
| 2013 | Medium | Znf179 (RNF112) interacts with PLZF (promyelocytic leukemia zinc finger protein); the first two zinc fingers of PLZF are critical for this interaction. Co-expression of PLZF causes Znf179 to relocalize from cytoplasm to nucleus. Znf179 also increases PLZF protein abundance. | PMID:24359566 | Journal of biomedical science |
| 2011 | Medium | Znf179 (RNF112) is required for neuronal differentiation of P19 embryonal carcinoma cells and cerebellar granule cells. Znf179 knockdown reduces G0/G1 cell-cycle arrest, increases BrdU incorporation, and decreases levels of p35 (neuronal Cdk5 activator) and p27 (CDK inhibitor), linking Znf179 to cell cycle exit as a prerequisite for neuronal differentiation. | PMID:21566658 | Cell death and differentiation |
| 2017 | Medium | Znf179 (RNF112) overexpression induces differentiation of primary glioblastoma multiforme cells, accompanied by elevated GFAP expression and upregulation of p53, p21, and p27, causing G0/G1 cell-cycle arrest. | PMID:28684796 | Scientific reports |
| 2018 | Medium | Rnf112 knockout in mice exacerbates brain injury after intracerebral hemorrhage, associated with upregulation of TLR-4, MyD88, and phosphorylation of IKKα, IκBα, and NF-κB, indicating that Rnf112 suppresses the TLR-4/NF-κB inflammatory pathway. Conversely, Rnf112 overexpression attenuates ICH-induced brain injury by inhibiting this pathway. | PMID:30454900 | Biochemical and biophysical research communications |
| 2020 | Medium | Purα binds directly to the Znf179 (RNF112) promoter and is required for Znf179 transcriptional induction during neuronal differentiation. Overexpression of Purα increases Znf179 expression in neuronal-differentiated P19 cells, and concurrent expression of Purα and Znf179 occurs during neuronal differentiation. | PMID:33333713 | Biochemical and biophysical research communications |
| 1997 | Low | BFP (brain finger protein, RNF112/ZNF179) is a novel RING finger protein predominantly expressed in the brain and induced during retinoic acid-mediated neural differentiation of P19 embryonal carcinoma cells, indicating a role in neural cell regulation. | PMID:9367872 | Biochemical and biophysical research communications |
| 1998 | Low | Mouse Bfp (RNF112) protein is detected predominantly in the nucleus, with some cytoplasmic localization, in primary neonatal brain cultures containing both neurons and glial cells, as determined by immunohistochemistry. | PMID:9806830 | Genomics |

## Citations

- PMID:21566658
- PMID:24359566
- PMID:28684796
- PMID:30121389
- PMID:30404641
- PMID:30454900
- PMID:33333713
- PMID:37288663
- PMID:39757327
- PMID:40178292
- PMID:40198702
- PMID:42180965
- PMID:9367872
- PMID:9806830

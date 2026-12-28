---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SLC39A11
affinage_run_date: 2026-06-10T07:46:33
uniprot_accession: Q8N1S5
self_evaluation_pairwise: win
n_discoveries: 9
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for SLC39A11 (human)

## Current model (mechanistic narrative)

SLC39A11 (ZIP11) is a ZIP-family metal transporter that imports zinc into cells and maintains intracellular zinc distribution, with overexpression raising and knockdown lowering cellular zinc and metallothionein content [PMID:23643525]. Its transport activity depends on a defined metal-binding site, and mutation of this site phenocopies loss of function while functional SNP variants rescue it [PMID:38285610]. ZIP11 localizes to the nucleus of gastrointestinal epithelial cells, and its loss causes nuclear zinc accumulation accompanied by impaired proliferation, delayed cell cycle progression, senescence, reduced migration and invasion, and decreased mitochondrial potential, establishing a role in nuclear zinc homeostasis that supports proliferative and carcinogenic phenotypes [PMID:24089422, PMID:35898402]; consistent growth and survival requirements are seen in lung adenocarcinoma cells [PMID:36388803]. Beyond zinc, ZIP11 also transports manganese: loss in zebrafish and mouse models causes manganese accumulation and senescence-associated aging phenotypes [PMID:39114488]. Transcription of ZIP11 is regulated by MTF-1 acting through metal response elements [PMID:23643525] and, in oligodendroglial cells, by IL-4-activated STAT6, where ZIP11-mediated zinc uptake activates PPARγ to promote differentiation [PMID:41294810]. In mouse liver, ZIP11 exerts sex-specific, estrogen-dependent effects on cholestasis and injury through hepatic and intestinal activity linked to manganese metabolism [PMID:41966325].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140110 transcription regulator activity
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-1640170 Cell Cycle
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | Medium | ZIP11/SLC39A11 functions as a cellular zinc importer: overexpression of murine Zip11 increased cellular zinc content and metallothionein levels, while knockdown decreased them. Mutagenic analysis of metal response elements (MREs) upstream of the first exon showed several MREs regulate Zip11 promoter activity, and MTF-1 was shown to bind these MREs to regulate expression. | PMID:23643525 | The Journal of nutritional biochemistry |
| 2013 | Medium | ZIP11 protein localizes to the nucleus of gastric and colonic epithelial cells in mice, as determined by immunohistochemistry, suggesting a specialized nuclear role in zinc homeostasis within gastrointestinal tissues. | PMID:24089422, PMID:35898402 | The Journal of nutrition |
| 2013 | Medium | ZIP11 expression in the murine stomach is downregulated at both mRNA and protein levels during dietary zinc restriction, but is unaffected in the colon; conversely, colonic ZIP11 expression increases during zinc restriction, suggesting tissue-specific regulation by dietary zinc. | PMID:24089422 | The Journal of nutrition |
| 2022 | High | ZIP11 knockdown in HeLa cells caused nuclear accumulation of zinc, reduced cell proliferation, delayed cell cycle progression, enhanced cellular senescence, impaired cell migration and invasiveness, and decreased mitochondrial potential, establishing that ZIP11 is required for nuclear zinc homeostasis and maintenance of carcinogenic phenotypes. | PMID:35898402 | Frontiers in cell and developmental biology |
| 2022 | Medium | Knockdown of SLC39A11 in lung adenocarcinoma cell lines A549 and H1975 inhibited cell proliferation, suppressed colony formation, promoted apoptosis, slowed cell cycle progression, and reduced invasive ability, establishing a role for SLC39A11 in LUAD cell growth and survival. | PMID:36388803 | Annals of translational medicine |
| 2024 | Medium | A metal-binding site (MBS) in ZIP11 is essential for its transmembrane zinc transport activity: single MBS mutations introduced into KD HeLa cells mimicked the knockdown phenotype (impaired zinc levels, proliferation, migration, invasiveness), while certain SNP-encoding ZIP11 variants rescued these phenotypes, confirming the MBS is required for functional zinc transport. | PMID:38285610 | Metallomics : integrated biometal science |
| 2024 | High | SLC39A11/ZIP11 functions as a manganese transporter: slc39a11 mutant zebrafish and global or hepatocyte-specific Slc39a11 knockout mice showed significant manganese accumulation (measured by ICP-MS), and knockdown of SLC39A11 in human fibroblasts increased cellular senescence similarly to high extracellular manganese exposure. | PMID:39114488 | Research (Washington, D.C.) |
| 2025 | Medium | In oligodendroglial cells, STAT6 (activated downstream of interleukin-4 in a phosphorylation-dependent manner) transcriptionally upregulates ZIP11, which then mediates extracellular zinc uptake; this zinc increase in turn activates PPARγ to promote oligodendrocyte differentiation. siRNA knockdown of ZIP11 abolished IL-4-enhanced oligodendrocyte differentiation. | PMID:41294810 | Cells |
| 2026 | High | In mice, hepatic SLC39A11 overexpression worsens cholestasis and liver injury in females but not males on a methionine/choline-deficient diet; liver-specific knockout attenuates injury in females. Intestine-specific overexpression alleviates liver damage while intestine-specific KO exacerbates it in females only. Ovariectomy reversed these sex-specific phenotypes, implicating estrogen signaling. Manganese metabolism was also implicated as a mediator. | PMID:41966325 | Journal of genetics and genomics |

## Citations

- PMID:23643525
- PMID:24089422
- PMID:35898402
- PMID:36388803
- PMID:38285610
- PMID:39114488
- PMID:41294810
- PMID:41966325

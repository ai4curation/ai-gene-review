---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2C2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75185
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 13
citation_count: 13
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2C2 (human)

## Current model (mechanistic narrative)

ATP2C2 (SPCA2) is a secretory-pathway Ca2+/Mn2+-transporting P-type ATPase that doubles as a direct activator of plasma membrane Orai1 channels to drive store-independent Ca2+ entry (SICE), a constitutive Ca2+ influx pathway that operates independently of ER Ca2+ stores, STIM1/STIM2 sensors, and even SPCA2's own pump activity [PMID:20887894]. Mechanistically, the SPCA2 N-terminus binds Orai1 to allow the C-terminus to engage and gate the channel, forming a constitutively active Orai1-SPCA2 complex [PMID:20887894], and SPCA2 additionally promotes Orai1 plasma membrane trafficking [PMID:23840669]; domain-dissection studies separate these activities, with the C-terminus required for both SICE activation and Golgi Ca2+ transport while N-terminal regions govern targeting [PMID:27692665]. Direct enzymatic reconstitution confirms SPCA2 is a Ca2+-dependent ATPase with high Ca2+ affinity that is inhibited by thapsigargin and fatty-acid amides [PMID:27297103]. This SICE function supports several physiological and pathological programs: it is co-induced with Orai1 during mammary lactation and required for mammosphere differentiation [PMID:23840669], sustains mitochondrial respiration and membrane potential while restraining ROS-driven DNA damage, ATM/ATR-p53 activation, cell-cycle arrest and apoptosis [PMID:35063802], and reverses epithelial-to-mesenchymal transition in breast cancer via pump-independent non-canonical Wnt/Ca2+/CAMKII-β-catenin signaling [PMID:33445642]. SPCA2 also nucleates multiprotein channel assemblies, partnering with Kv10.1 and Orai1 in collagen/DDR1 pro-survival signaling [PMID:30718673, PMID:33520372] and forming an apical STIM1/ORAI1/adenylyl-cyclase/CFTR nanodomain that couples local Ca2+ influx to cAMP synthesis and basal CFTR activation in pancreas, airway and liver [PMID:41015040]. Tissue-specific transcriptional control by MIST1 [PMID:20599950] and a pancreas-specific C-terminal isoform SPCA2C — which localizes to the ER, raises cytosolic Ca2+, and interacts with STIM1 and CCDC47 to enhance store-operated Ca2+ entry [PMID:27017909, PMID:40783819] — extend the gene's regulatory repertoire. A rare missense variant altering SPCA2 ATPase activity associates with language impairment [PMID:33864365].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity, GO:0098772 molecular function regulator activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005794 Golgi apparatus, GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-382551 Transport of small molecules, R-HSA-8953897 Cellular responses to stimuli
- **partners:** ORAI1, STIM1, KCNH1, CFTR, CCDC47, MIST1
- **complexes:** Orai1-SPCA2 store-independent Ca2+ entry complex, SPCA2-Kv10.1-Orai1 complex, Apical STIM1-ORAI1-adenylyl cyclase-CFTR nanodomain

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | SPCA2 activates store-independent Ca2+ entry (SICE) through direct interaction with plasma membrane Orai1 channel, independent of ER Ca2+ stores, STIM1/STIM2 sensors, and the Ca2+-ATPase pump activity of SPCA2 itself. The SPCA2 amino terminus binds Orai1 to enable access of its carboxyl terminus to Orai1 and activation of Ca2+ influx, forming a constitutively active Orai1-SPCA2 complex. | PMID:20887894 | Cell |
| 2013 | High | SPCA2 is required for plasma membrane trafficking of Orai1 in mouse mammary epithelial cells; this trafficking function can be partially replaced by a membrane-anchored C-terminal domain of SPCA2. Co-induction and co-immunoprecipitation of SPCA2 and Orai1 occurs during lactation, and knockdown of either protein abolishes store-independent Ca2+ influx and disrupts mammosphere differentiation. | PMID:23840669 | PloS one |
| 2016 | Medium | The C-terminus of SPCA2 is required for both SICE activation and Golgi Ca2+ transport activity, while N-terminal truncations impair targeting and Ca2+ transport but leave SICE activation intact. Overexpression of SPCA2 increases Ca2+ content of non-ER (Golgi/secretory pathway) stores in an Orai1- and SPCA2-activity-dependent manner, suggesting a coupled Ca2+ microdomain between Orai1-mediated influx and SPCA2-mediated Golgi uptake. | PMID:27692665 | Tissue & cell |
| 2010 | Medium | The transcription factor MIST1 directly regulates expression of the Atp2c2 gene (SPCA2) in pancreatic acinar cells, salivary glands, and seminal vesicles. Mist1 knockout dramatically reduces Atp2c2 mRNA and SPCA2 protein, and inducible re-expression of MIST1 in knockout acinar cells restores normal Atp2c2 expression. An acinar-specific Atp2c2 mRNA is a novel transcript encoding the C-terminal portion of the protein localizing to the endoplasmic reticulum. | PMID:20599950 | Experimental cell research |
| 2016 | Medium | A pancreas-specific Atp2c2 transcript (Atp2c2c/SPCA2C) is transcribed from a unique transcriptional start site within the 24th exon, driven by a distinct promoter enriched for epigenetic activation marks and pancreatic transcription factor binding sites. The resulting C-terminally truncated protein localizes to the endoplasmic reticulum and increases cytosolic Ca2+, distinct from full-length SPCA2, and its expression decreases early in experimental pancreatitis. | PMID:27017909 | Journal of cellular physiology |
| 2016 | High | Recombinant human SPCA2 expressed in yeast catalyzes ATP hydrolysis in a Ca2+-dependent manner with a Ca2+ dissociation constant of 25 nM. ATPase activity is inhibited by thapsigargin, 2,2'-methylenebis(6-tert-butyl-p-cresol), 4-octylphenol, and primary fatty acid amides (oleamide IC50 7.5 µM; linoleamide IC50 3.8 µM). | PMID:27297103 | Biochemical and biophysical research communications |
| 2019 | Medium | SPCA2 forms a functional complex with Kv10.1 and Orai1 at the plasma membrane of MCF-7 breast cancer cells, enhancing membrane expression of both channels and mediating store-independent Ca2+ entry (SICE) in response to collagen 1 stimulation. Each component of this trio is necessary for pro-survival Ca2+ signaling mediated by the collagen receptor DDR1. | PMID:30718673 | Scientific reports |
| 2021 | Medium | The N-terminus of SPCA2 is required for regulation of Kv10.1 channel expression, trafficking to the plasma membrane, and channel activity; the C-terminus has a distinct role. SPCA2 knockdown reduces Kv10.1 surface expression and activity, and collagen 1-induced cell survival depends on SPCA2-mediated regulation of Kv10.1. | PMID:33520372 | American journal of cancer research |
| 2021 | Medium | SPCA2 mediates reversal of epithelial-to-mesenchymal transition (EMT) in triple-negative breast cancer cells by a non-canonical Wnt/Ca2+ signaling mechanism independent of its ATPase activity. SPCA2 elevates resting Ca2+ levels leading to phosphorylation of CAMKII and β-catenin; HDAC inhibitor (vorinostat, romidepsin)-induced EMT reversal requires SPCA2, and silencing SPCA2 abolishes this effect. | PMID:33445642 | Cancers |
| 2022 | Medium | SPCA2-mediated store-independent Ca2+ entry through Orai1 is required for optimal mitochondrial respiration and maintenance of mitochondrial membrane potential in mammary epithelial cells. Silencing SPCA2 or removing extracellular Ca2+ increases mitochondrial ROS, causes DNA damage, activates the ATM/ATR-p53 axis, and leads to G0/G1 arrest and apoptosis; SPCA2 knockdown also confers chemosensitivity to DNA-damaging agents. | PMID:35063802 | Redox biology |
| 2021 | Medium | A rare missense variant in ATP2C2 (chr16:84405221) influences the ATPase activity of SPCA2, as determined by functional characterization, and associates with language impairment phenotypes. | PMID:33864365 | Human molecular genetics |
| 2025 | High | SPCA2 forms an apical membrane nanodomain signaling complex with STIM1, ORAI1, adenylyl cyclases, and CFTR in secretory epithelial cells. Within this complex, SPCA2 facilitates constitutive, store-independent but STIM1-dependent ORAI1-mediated Ca2+ influx by activating ORAI1 and promoting STIM1/ORAI1 interaction; the resulting local Ca2+ elevation drives cAMP synthesis and basal CFTR activation. This mechanism operates in pancreas, airways, and liver. | PMID:41015040 | Current biology : CB |
| 2025 | Medium | The pancreas-specific isoform SPCA2C interacts with STIM1 and CCDC47 (confirmed by co-immunoprecipitation); co-expression of SPCA2C and CCDC47 increases store-operated Ca2+ entry (SOCE) and resting cytosolic Ca2+ levels beyond either protein alone. CCDC47 co-localizes with SPCA2C, STIM1, and Orai1 but does not interact with the long SPCA2 isoform; interactions depend on CCDC47 coiled-coil or accessible transmembrane domains. | PMID:40783819 | The FEBS journal |

## Citations

- PMID:20599950
- PMID:20887894
- PMID:23840669
- PMID:27017909
- PMID:27297103
- PMID:27692665
- PMID:30718673
- PMID:33445642
- PMID:33520372
- PMID:33864365
- PMID:35063802
- PMID:40783819
- PMID:41015040

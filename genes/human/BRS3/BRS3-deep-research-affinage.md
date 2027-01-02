---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BRS3
affinage_run_date: 2026-06-09T22:02:45
uniprot_accession: P32247
self_evaluation_pairwise: win
n_discoveries: 22
citation_count: 20
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BRS3 (human)

## Current model (mechanistic narrative)

BRS3 is an X-linked, bombesin-receptor-family G protein-coupled receptor that couples to phospholipase C to generate inositol phosphates and mobilize intracellular Ca2+, additionally activating phospholipase D and FAK tyrosine phosphorylation while remaining uncoupled from adenylate cyclase [PMID:8383682, PMID:9593699, PMID:9765358]. Its agonist-binding site lies at the interface of transmembrane domains III, VI, and VII, with Leu123, Tyr291, and Arg316 essential for activation, while extracellular loop residues govern species- and antagonist-selectivity; cryo-EM of the BRS3-Gq complex resolves distinct ligand-recognition modes within this orthosteric pocket [PMID:20065020, PMID:12102638, PMID:27346274, PMID:41132856]. In placental mammals BRS3 is an orphan receptor that lost affinity for NMB/GRP through key residue substitutions and signals constitutively via Gs/Gq/G12, whereas non-placental orthologs such as chicken BRS3 retain robust activation by GRP and NMB [PMID:30840614, PMID:28500250]. Downstream, BRS3 activation engages PI3K/AKT, MAPK, and mTOR signaling and modulates the Hippo-YAP and EP3-dimer-dependent cAMP/P38 axes, driving glucose uptake and glycogen synthesis in skeletal muscle, proliferation, and cancer-cell migration [PMID:24220502, PMID:32091899, PMID:37368948, PMID:41466974]. Physiologically, BRS3 acts in glutamatergic neurons across multiple hypothalamic and brainstem nuclei: preoptic and dorsomedial hypothalamic BRS3 neurons projecting to the raphe pallidus drive body temperature, energy expenditure, heart rate, and blood pressure via the sympathetic nervous system, paraventricular and SIM1/MC4R neurons control food intake and adiposity, and BRS3 also regulates glucose-stimulated insulin secretion in pancreatic islets [PMID:29107299, PMID:30349101, PMID:34038711, PMID:32229422, PMID:21878513].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1430728 Metabolism
- **partners:** EP3, BRAP, GNAQ
- **complexes:** BRS3-EP3 heterodimer, BRS3-Gq complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1993 | High | BRS-3 is a functional G protein-coupled receptor subtype expressed from genomic/cDNA clones; expression in Xenopus oocytes produces a receptor specifically activated by bombesin-like peptides. The BRS-3 gene is located on human chromosome X. | PMID:8383682 | The Journal of biological chemistry |
| 1998 | High | Activation of hBRS-3 stimulates phospholipase C (inositol phosphate generation, IP1/IP2/IP3), increases intracellular Ca2+ (primarily from intracellular stores), stimulates phospholipase D, and causes tyrosine phosphorylation of p125FAK, but is NOT coupled to adenylate cyclase (no change in cAMP). FAK phosphorylation is independent of PKC or the PLC cascade. | PMID:9593699 | The Journal of biological chemistry |
| 1998 | High | Native hBRS-3 receptors in lung cancer cells (NCI-N417, NCI-H720) couple to phospholipases C and D but not to adenylate cyclase; receptor activation stimulates mobilization of intracellular calcium and increases cellular metabolism but not proliferation ([3H]-thymidine incorporation unchanged). | PMID:9765358 | The Journal of pharmacology and experimental therapeutics |
| 2002 | High | The third extracellular loop (E3) of BRS-3 is responsible for species differences in ligand binding between rat and human BRS-3; multiple residues in E3 (including positions 298-300 and 306-308) contribute to agonist interactions, identified by chimeric receptor and point mutagenesis studies. | PMID:12102638 | Biochemistry |
| 2010 | High | The agonist epitope of BRS-3 (BB3 receptor) maps to the interface of transmembrane domains III, VI, and VII in the main ligand-binding pocket; key residues LeuIII:04 (Leu123), TyrVI:16 (Tyr291), and ArgVII:06 (Arg316) are essential for agonist function. The receptor exhibits ~12% constitutive (ligand-independent) signaling activity, modulated by mutations throughout the binding pocket. | PMID:20065020 | The Journal of pharmacology and experimental therapeutics |
| 2011 | High | BRS-3 directly regulates glucose-stimulated insulin secretion (GSIS) in pancreatic islets via a phospholipase C-dependent mechanism; BRS-3 agonist (Bag-1) increased GSIS in mouse, rat, and human islets, and this effect was abolished by the PLC inhibitor U73122 and absent in Brs3 knockout mouse islets. | PMID:21878513 | Endocrinology |
| 2011 | Low | A novel protein, BRAP (Bombesin Receptor Activated Protein), interacts with BRS-3 and localizes to the membrane and cytoplasm; overexpression of BRAP increases S+G2 phase of the cell cycle by 25% and promotes wound repair in human bronchial epithelial cells by ~20%. | PMID:21857995 | PLoS one |
| 2013 | Medium | BRS-3 agonist stimulation in human skeletal muscle myocytes activates MAPK, p90RSK1, PKB/AKT, p70s6K, and PI3K signaling, stimulates glycogen synthase activity and glycogen synthesis; glucose transport stimulation by BRS-3 agonist is blocked by wortmannin (PI3K inhibitor) and PD98059 (MEK inhibitor) but not rapamycin (mTOR inhibitor). BRS-3 also enhances GLUT-4 translocation to the plasma membrane. | PMID:24220502 | Peptides |
| 2015 | Medium | Parabiosis experiments failed to detect a circulating endogenous BRS-3 ligand: Brs3-null mice paired with wild-type mice showed greater adiposity than WT mice in WT-WT pairs, but the WT parabiotic partners did not lose weight, indicating any circulating BRS-3 ligand is not sufficient to reduce adiposity in parabiotic partners. | PMID:26562312 | PLoS one |
| 2016 | High | High affinity and selectivity of antagonist Bantag-1 for BRS-3 is determined primarily by the first extracellular loop (EC1), especially His107 in EC1 (aromatic interactions, not hydrogen bonding or charge-charge) and Arg127 in TM3 (both hydrogen-bonding and charge-charge interactions contribute). | PMID:27346274 | Biochemical pharmacology |
| 2017 | High | BRS-3 expression in glutamatergic (Vglut2+) neurons is both necessary and sufficient for full BRS-3 function in energy metabolism regulation (food intake, metabolic rate, body temperature, adiposity, insulin resistance); deletion or re-expression specifically in GABAergic (Vgat+) neurons produced no detectable metabolic phenotype. | PMID:29107299 | Molecular metabolism |
| 2017 | Medium | Chicken BRS3 (orthologous to mouse BRS3) is potently activated by both GRP and NMB, providing evidence that these peptides are endogenous ligands for non-placental vertebrate BRS3 (in contrast to placental mammalian BRS3 which lacks this activation). | PMID:28500250 | Journal of molecular endocrinology |
| 2018 | High | Acute activation of BRS3-expressing neurons in the dorsomedial hypothalamus (DMHBrs3) increases body temperature, brown adipose tissue temperature, energy expenditure, heart rate, and blood pressure, but has no effect on food intake or physical activity. DMHBrs3 neurons projecting to the raphe pallidus mediate these thermoregulatory and cardiovascular effects via the sympathetic nervous system. BRS3 neurons in the paraventricular nucleus of the hypothalamus regulate food intake but not body temperature. | PMID:30349101 | Nature neuroscience |
| 2019 | Medium | Placental mammalian BRS3 is constitutively active and genuinely orphan: it lost binding affinity for NMB/GRP due to three key residue changes (Q127R, P205S, R294H) originally involved in ligand binding/activation, and constitutively activates Gs/Gq/G12 signaling in a ligand-independent manner. The N-terminus of placental mammalian BRS3 underwent positive selection and plays an important role in constitutive activity. | PMID:30840614 | PLoS biology |
| 2020 | Medium | BRS-3 in SIM1-expressing neurons contributes to regulation of body weight/adiposity and food intake; BRS-3 in both MC4R- and SIM1-expressing neurons regulates body temperature, with re-expression in either population restoring the null thermoregulatory phenotype and the response to BRS-3 agonist MK-5046. | PMID:32229422 | Molecular metabolism |
| 2020 | Medium | BRS3 activation promotes cell proliferation through the mTOR signaling pathway; quantitative proteomics identified 21 mTOR pathway proteins altered upon BRS3 activation, and rapamycin (mTOR inhibitor) reversed the proliferation-promoting effect. | PMID:32091899 | Journal of proteome research |
| 2021 | High | Preoptic area BRS3 neurons (POABRS3) increase body temperature, heart rate, and blood pressure when activated; inhibition reduces body temperature. POABRS3 neurons projecting to either the paraventricular nucleus of the hypothalamus or the dorsomedial hypothalamus mediate these effects via the sympathetic nervous system. Long-term inactivation causes increased body temperature variability. | PMID:34038711 | Cell metabolism |
| 2021 | Medium | Parabrachial nucleus BRS3-expressing neurons are a distinct glutamatergic subpopulation involved in inflammatory heat pain processing; chemogenetic activation of PBN Brs3 neurons induces pain-like behaviors; inhibition reduces heat hypersensitivity but does not reverse mechanical allodynia in inflammation. PBN Brs3 neurons show heightened activity (Fos, in vivo Ca2+ imaging) following inflammatory insult. | *(none)* | bioRxiv |
| 2023 | Medium | BRS3 activation downregulates the Hippo signaling pathway, causing dephosphorylation and nuclear translocation of YAP (Yes-associated protein), which promotes cell migration in lung cancer cells. | PMID:37368948 | Journal of proteome research |
| 2024 | Medium | BRS3 and EP3 (E-prostanoid 3 receptor) form dimers in the plasma membrane of living cells; BRS3-EP3 dimers switch coupling from Gαq/Gαi to Gαs upon PGE2 stimulation, leading to cAMP accumulation and P38 phosphorylation, which inhibits F-actin rearrangement and suppresses melanoma cell migration. | PMID:41466974 | Fundamental research |
| 2024 | Medium | AgRP neurons in the arcuate nucleus directly inhibit BRS3-expressing neurons in the medial preoptic area (MPOA); selective activation of the AgRP→MPOA-BRS3 circuit shifts behavior from parenting to food-seeking, identifying BRS3 neurons as a node integrating satiety and parenting behaviors. | *(none)* | bioRxiv |
| 2025 | High | Cryo-EM structures of human BRS3-Gq complex (unliganded and bound by two herb-derived agonists DSO-5a and oridonin) at 2.8-2.9 Å resolution reveal distinct ligand recognition patterns in the orthosteric pocket; mutagenesis confirmed differential engagement of the BRS3 interaction network by the two compounds, assessed by calcium mobilization and IP1 accumulation. | PMID:41132856 | Acta pharmaceutica Sinica. B |

## Citations

- PMID:12102638
- PMID:20065020
- PMID:21857995
- PMID:21878513
- PMID:24220502
- PMID:26562312
- PMID:27346274
- PMID:28500250
- PMID:29107299
- PMID:30349101
- PMID:30840614
- PMID:32091899
- PMID:32229422
- PMID:34038711
- PMID:37368948
- PMID:41132856
- PMID:41466974
- PMID:8383682
- PMID:9593699
- PMID:9765358

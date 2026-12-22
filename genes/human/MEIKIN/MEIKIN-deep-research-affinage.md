---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/MEIKIN
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: A0A087WXM9
self_evaluation_pairwise: win
n_discoveries: 15
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for MEIKIN (human)

## Current model (mechanistic narrative)

MEIKIN (Spo13 in budding yeast, Moa1 in fission yeast) is a conserved meiosis-I-specific kinetochore protein that orchestrates the two hallmark adaptations of the first meiotic division: sister kinetochore mono-orientation and protection of centromeric cohesin [PMID:25533956, PMID:15620644, PMID:15620645]. It localizes to kinetochores through stable association with CENP-C and promotes mono-orientation by recruiting the monopolin complex (Mam1, Lrs4) and preventing its premature dissociation during meiosis I [PMID:15620644, PMID:15620645, PMID:28497540, PMID:29196561]. In parallel, MEIKIN recruits polo-like kinase (PLK1/Plo1/Cdc5) to kinetochores; the recruited kinase phosphorylates KNL1/Spc7 to drive persistent Bub1 accumulation, which—cooperating with heterochromatin protein Swi6—reinforces shugoshin (Sgo1) localization at centromeres [PMID:25533956, PMID:28497540, PMID:29196561]. MEIKIN-associated kinase additionally phosphorylates Rec8 cohesin at S450, potentiating Sgo1-associated PP2A to dephosphorylate Rec8 at a site whose phosphorylation would otherwise license separase cleavage, thereby protecting centromeric cohesion through meiosis I [PMID:33888556, PMID:bio_10.1101_2025.09.19.677360]; consistent with this, Spo13 confers substrate-specific protection of Rec8 from separase and the absence of Spo13 leads to genome-wide cohesin loss dependent on Rec8 phosphorylation [PMID:15620644, PMID:15620645, PMID:12101124, PMID:12101125, PMID:30906881]. MEIKIN function is restricted to meiosis I by tightly regulated turnover: it is an APC/C substrate degraded at anaphase I via a defined LxExxxN destruction motif, and at the meiosis I/II transition separase cleaves MEIKIN into a C-terminal fragment that retains kinetochore localization and PLK1 binding required for proper meiosis II chromosome alignment [PMID:17493939, PMID:34331869]. In budding yeast, Spo13 bound to Cdc5 also restrains premature APC/C-Ama1 activation and times meiotic exit and spore-plaque assembly, linking MEIKIN destruction to irreversible progression into meiosis II [PMID:37728253, PMID:35023198].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005694 chromosome, GO:0005730 nucleolus
- **pathway (Reactome):** R-HSA-1640170 Cell Cycle, R-HSA-1474165 Reproduction
- **partners:** PLK1, CENP-C, CDC5, PLO1, REC8, SGO1
- **complexes:** kinetochore

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | High | Overexpressed Spo13 inhibits separase (Esp1)-mediated cleavage of cohesin subunits Scc1/Mcd1 and Rec8, but does not prevent cleavage of another separase substrate Slk19, indicating substrate-specific protection from separase activity. Spo13 also causes a transient delay in Pds1 (securin) degradation. | PMID:12101125 | Genes & development |
| 2002 | Medium | Spo13 protects meiotic cohesin at centromeres in meiosis I; co-overexpression of Spo13 and meiosis-specific cohesin Rec8 (but not mitotic cohesin Scc1/Mcd1) in mitotic cells prevents sister chromatid separation despite securin destruction and separase activation. | PMID:12101124 | Genes & development |
| 2004 | High | Budding yeast Spo13 (MEIKIN ortholog) promotes sister kinetochore mono-orientation by facilitating recruitment of the monopolin complex (Mam1, Lrs4) to kinetochores, and prevents premature dissociation of monopolin during pro-metaphase I and metaphase I. | PMID:15620644, PMID:15620645 | Current biology : CB |
| 2004 | High | Budding yeast Spo13 is required for protection of centromeric cohesin (Rec8) during meiosis I; in spo13Δ cells, cohesin is lost along entire chromosome lengths rather than being retained at centromeres. | PMID:15620644, PMID:15620645, PMID:12101124 | Current biology : CB |
| 2007 | High | Spo13 is a substrate of the APC/C ubiquitin ligase and is degraded during anaphase I. APC/C-dependent ubiquitination of Spo13 depends on a novel LxExxxN destruction sequence (residues 26–32); mutation of leucine 26 prevents ubiquitination in vitro and stabilizes Spo13 through the meiotic divisions. | PMID:17493939 | The Journal of biological chemistry |
| 2010 | Medium | In mitotic cells, Spo13 is phosphorylated and stabilized at G2/M in a Cdk/Clb (cyclin B)-dependent manner. Overexpressed Spo13 causes G2/M arrest by retaining Cdc14 phosphatase in the nucleolus and preventing cyclin B degradation; Spo13 is itself primarily nucleolar at onset of arrest. Overexpression of separase (Esp1) suppresses Spo13 effects, placing Spo13 upstream or parallel to Esp1. | PMID:20407133 | Genetics |
| 2014 | High | MEIKIN (mouse) is a meiosis-specific kinetochore factor required for both sister kinetochore mono-orientation and centromeric cohesion protection during meiosis I. It functions by stabilizing shugoshin localization at centromeres and by recruiting PLK1 kinase to kinetochores in a MEIKIN-dependent manner. | PMID:25533956 | Nature |
| 2017 | High | Fission yeast Moa1 (meikin) associates stably with CENP-C at kinetochores during meiosis I and recruits Plo1 (polo-like kinase) to kinetochores, which phosphorylates Spc7 (KNL1) to drive persistent accumulation of Bub1 at kinetochores. This meiosis-specific Bub1 pool, cooperating with heterochromatin protein Swi6, ensures robust Sgo1 (shugoshin) localization and centromeric cohesion protection. | PMID:28497540, PMID:29196561 | Genes to cells : devoted to molecular & cellular mechanisms |
| 2019 | Medium | In budding yeast, Spo13 prevents premature separase-dependent cleavage of phosphorylated Rec8 at centromeres during meiosis I. Forcible tethering of the PP2A regulatory subunit Rts1 to Rec8 blocks cohesin loss in spo13Δ anaphase I cells, indicating that phosphorylation of Rec8 is required for its premature cleavage in the absence of Spo13. | PMID:30906881 | Wellcome open research |
| 2021 | High | Fission yeast Moa1 (meikin)-associated Plo1 phosphorylates Rec8 cohesin at S450; this phosphorylation potentiates the dephosphorylating activity of PP2A associated with Sgo1, leading to dephosphorylation of Rec8 at another site that prevents separase cleavage, thereby protecting centromeric cohesion. | PMID:33888556 | Genes & development |
| 2021 | High | Separase cleaves MEIKIN at the meiosis I/II transition in mouse oocytes. Both full-length MEIKIN and the C-terminal cleavage product localize to kinetochores, bind PLK1, and promote Rec8 cleavage. Prevention of MEIKIN cleavage (cleavage-resistant mutant) or conditional inactivation at anaphase I causes defective meiosis II chromosome alignment. C-terminal MEIKIN is subsequently eliminated by APC/C-mediated degradation before the first mitotic division. | PMID:34331869 | Developmental cell |
| 2022 | Medium | In budding yeast, degradation of Spo13/MEIKIN upon APC/C activation at anaphase I unleashes the polo-like kinase Cdc5 and Ime2-dependent pathway that removes Spc72 from centrosomes, enabling assembly of the meiotic plaque (spore differentiation structure) specifically at meiosis II. | PMID:35023198 | The EMBO journal |
| 2023 | Medium | In budding yeast, Spo13 bound to polo-like kinase Cdc5 prevents premature activation of APC/C-Ama1 at meiosis I by two mechanisms: (1) stabilizing the translational repressor Rim4 to suppress Ama1 synthesis, and (2) converting the B-type cyclin Clb1 from an APC/C-Ama1 substrate into an inhibitor of Ama1. Degradation of Spo13 by Cdc20 at anaphase I unleashes a feedback loop increasing Ama1 synthesis and activity, driving irreversible meiotic exit at meiosis II. | PMID:37728253 | The EMBO journal |
| 2024 | Medium | MEIKIN undergoes phosphorylation by PLK1 at its C-terminal region in mouse oocytes after germinal vesicle breakdown. Suppression of MEIKIN degradation by exogenous expression causes chromosome misalignment, failure of cyclin B1 and Securin degradation, and MI arrest via a spindle assembly checkpoint (SAC)-independent mechanism, demonstrating that proper MEIKIN levels and C-terminal PLK1 phosphorylation are required for the metaphase-to-anaphase transition in meiotic oocytes. | PMID:39093409 | Histochemistry and cell biology |
| 2025 | Medium | Fission yeast Moa1 (meikin) and Sgo1 are degraded during anaphase I by the APC/C-Slp1 pathway. Non-degradable Moa1 expressed in meiosis II, together with Sgo1 localization and Rec8 phosphorylation at S449/S450, is sufficient to protect Rec8 cohesin during meiosis II, demonstrating that Sgo1 localization and Moa1-dependent Rec8 phosphorylation at these sites are the necessary and sufficient events for cohesin protection. | PMID:bio_10.1101_2025.09.19.677360 | bioRxiv |

## Citations

- PMID:12101124
- PMID:12101125
- PMID:15620644
- PMID:15620645
- PMID:17493939
- PMID:20407133
- PMID:25533956
- PMID:28497540
- PMID:29196561
- PMID:30906881
- PMID:33888556
- PMID:34331869
- PMID:35023198
- PMID:37728253
- PMID:39093409
- PMID:bio_10.1101_2025.09.19.677360

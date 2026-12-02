---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARSK
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q6UWY0
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 5
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARSK (human)

## Current model (mechanistic narrative)

ARSK is a lysosomal sulfatase that participates in the catabolism of sulfated glycosaminoglycans [PMID:23986440, PMID:32856704]. Like all members of the sulfatase family, its catalytic activity depends on SUMF1-mediated posttranslational conversion of an active-site cysteine (Cys80) to Cα-formylglycine [PMID:23986440, PMID:16174644]. ARSK acts as a glucuronate-2-sulfatase, removing 2-O-sulfate from 2-sulfoglucuronate residues at the non-reducing ends of heparan sulfate, chondroitin sulfate, and dermatan sulfate, and it is sorted to lysosomes via mannose 6-phosphate receptors where it colocalizes with LAMP1 at acidic pH [PMID:23986440, PMID:32856704]. Loss of ARSK function causes a novel mild mucopolysaccharidosis: constitutive Arsk-knockout mice accumulate 2-O-sulfated glucuronate-bearing HS/CS metabolites [PMID:32856704], and homozygous loss-of-function ARSK variants in patients (p.Arg84Cys reducing enzyme activity; p.Leu187Ter abolishing protein) cause MPS type X with elevated dermatan sulfate [PMID:34916232]. Beyond its canonical GAG-degradation role, ARSK physically interacts with Parkin and promotes PRKN Ser65 phosphorylation to drive mitophagy and attenuate cigarette smoke-induced senescence in airway epithelial cells, with the androgen receptor identified as a transcriptional regulator of ARSK expression [PMID:40763656].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016787 hydrolase activity, GO:0140098 catalytic activity, acting on RNA
- **localization:** GO:0005764 lysosome
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-9612973 Autophagy
- **partners:** PRKN, AR, SUMF1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | High | ARSK is a lysosomal sulfatase that hydrolyzes sulfate esters from arylsulfate pseudosubstrates (p-nitrocatechol and p-nitrophenyl sulfate). Its catalytic activity depends on cysteine 80, which undergoes posttranslational conversion to formylglycine (FGly). ARSK is expressed as a 68-kDa glycoprotein carrying at least four N-glycans (both complex and high-mannose type), carries mannose 6-phosphate for lysosomal sorting via mannose 6-phosphate receptors, and colocalizes with LAMP1, confirming lysosomal localization. Kinetic parameters are similar to other lysosomal sulfatases involved in glycosaminoglycan degradation, with an acidic pH optimum (~4.6). | PMID:23986440 | The Journal of biological chemistry |
| 2020 | High | ARSK (arylsulfatase K) functions as a glucuronate-2-sulfatase required for lysosomal degradation of heparan sulfate (HS), chondroitin sulfate (CS), and dermatan sulfate (DS). Constitutive Arsk knockout mice show complete loss of glucuronate desulfation activity (demonstrated by specific enzyme activity assay) and organ-specific moderate accumulation of HS and CS metabolites bearing 2-O-sulfated glucuronate moieties at their non-reducing ends, establishing a novel mild form of mucopolysaccharidosis (designated MPS type IIB). | PMID:32856704 | The Biochemical journal |
| 2005 | Medium | ARSK was identified bioinformatically as a member of the complete human sulfatase family (17 members total). It contains the conserved sulfatase signature sequence that directs posttranslational conversion of a cysteine residue to C(alpha)-formylglycine (FGly) at the active site by SUMF1, a modification required for catalytic activity of all sulfatases. | PMID:16174644 | Human molecular genetics |
| 2021 | High | In human patients, homozygous loss-of-function variants in ARSK (p.Arg84Cys and p.Leu187Ter) cause a novel mucopolysaccharidosis (MPS type X). Functional assays in HT1080 cells showed: the Leu187Ter variant results in absent ARSK protein (by western blot), while the Arg84Cys variant results in markedly reduced ARSK enzyme activity against 2-O-sulfoglucuronate-containing disaccharides. Mild elevation of dermatan sulfate was detected in affected individuals by LC-MS/MS. | PMID:34916232 | Journal of medical genetics |
| 2025 | Medium | ARSK physically interacts with Parkin (PRKN) and regulates phosphorylation of PRKN at serine 65, thereby promoting mitophagy and attenuating cigarette smoke-induced cellular senescence in airway epithelial cells. ARSK overexpression alleviated CS-induced senescence and improved mitophagy and mitochondrial function; ARSK knockdown had the opposite effect. In vivo, airway-specific Arsk knockout aggravated lung senescence and impaired lung function upon CS exposure, while Arsk-AAV administration was protective. The androgen receptor (AR) was identified as a transcription factor that binds the ARSK promoter to modulate ARSK expression. | PMID:40763656 | Redox biology |

## Citations

- PMID:16174644
- PMID:23986440
- PMID:32856704
- PMID:34916232
- PMID:40763656

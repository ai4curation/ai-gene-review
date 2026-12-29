---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TCIRG1
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: Q13488
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 26
citation_count: 26
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TCIRG1 (human)

## Current model (mechanistic narrative)

TCIRG1 encodes the osteoclast-specific 116-kDa a3 subunit of the vacuolar H+-ATPase (V-ATPase), and is uniquely required for osteoclast-mediated extracellular acidification at the bone-resorption surface while being dispensable for intracellular lysosomal proton-pump activity in other tissues [PMID:10581033]. Loss of TCIRG1 causes severe autosomal recessive osteopetrosis in humans: osteoclasts are present in normal or elevated numbers and attach to bone with intact actin rings and podosomes, but lack ruffled borders, fail to acidify their attachment sites, and excavate only shallow pits — establishing the defect as functional rather than developmental [PMID:10888887, PMID:15231021, PMID:12507890]. The a3 N-terminal cytoplasmic domain (encoded by exons 5–6) is required for V-ATPase function, as the corresponding truncation fails to complement vacuolar acidification in yeast [PMID:31111556]. Beyond proton transport per se, TCIRG1-dependent acidification drives downstream osteoclast biology: it controls lysosome acidification and peripheral lysosome accumulation needed for cell fusion and resorption [PMID:40995561], supports NFATc1 nuclear translocation through IP3R2-dependent calcium signaling during RANKL-induced osteoclastogenesis [PMID:32790690], enables release of matrix TGF-β1 that drives odontoblast differentiation and tooth-root formation via Smad2/3 signaling [PMID:37599332], and is required for matrix mineralization, with TCIRG1 mutation producing osteoid accumulation not seen with CLCN7 or TNFRSF11A defects [PMID:24108692]. Restoration of TCIRG1 by lentiviral, transgenic, or CRISPR-corrected approaches rescues resorptive function and downstream enzyme expression (cathepsin K, TRAP) in patient-derived osteoclasts [PMID:23907031, PMID:31567691]. The same locus produces an alternative transcript, TIRC7, expressed in activated lymphocytes rather than the osteoclast OC116 form [PMID:10329006]; TIRC7 acts as a negative regulator of T and B cell activation, functioning upstream of CTLA-4 to induce its expression and transducing inhibitory signals upon engagement by HLA-DR alpha2 via SHP-1 recruitment and reduced STAT4/ZAP70/TCR-zeta phosphorylation [PMID:15294947, PMID:17082597, PMID:18270567]. TCIRG1 mutations also cause severe congenital neutropenia through impaired neutrophil/granulopoiesis function [PMID:24753205, PMID:40964614], and TCIRG1 protein in cancer cells is stabilized by VMA21, which blocks its ubiquitination-mediated degradation [PMID:39267677].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane, GO:0005764 lysosome, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-168256 Immune System, R-HSA-1474244 Extracellular matrix organization
- **partners:** VMA21, CTLA4, HLA-DRA, SHP-1, IP3R2
- **complexes:** vacuolar H+-ATPase (V-ATPase)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | Targeted disruption of Atp6i (TCIRG1/a3 subunit of vacuolar proton pump) in mice results in severe osteopetrosis. Atp6i-/- osteoclast-like cells lose extracellular acidification function but retain intracellular lysosomal proton pump activity. pH in Atp6i-/- liver lysosomes and proton transport in microsomes of Atp6i-/- kidney are identical to wild-type, demonstrating that Atp6i is uniquely and specifically required for osteoclast-mediated extracellular acidification. | PMID:10581033 | Nature genetics |
| 2000 | High | TCIRG1, encoding the osteoclast-specific 116-kDa subunit (a3) of the vacuolar proton pump, is mutated in human autosomal recessive osteopetrosis patients. Osteoclasts are present in normal or elevated numbers, indicating the defect is in functional capacity (acidification) rather than osteoclast differentiation. | PMID:10888887 | Nature genetics |
| 2003 | High | In vitro-differentiated osteoclasts from TCIRG1 compound heterozygous patients attach to bone and undergo cell fusion but fail to acidify attachment sites, consistent with TCIRG1 being essential for H+-ATPase assembly at the ruffled border. CLCN7-deficient osteoclasts, by contrast, do secrete acid but have defective organic matrix removal, distinguishing the two proteins' roles. | PMID:15231021 | Journal of bone and mineral research |
| 2003 | High | Bone biopsies from TCIRG1-mutant osteopetrosis patients show osteoclasts that are morphologically normal (actin rings, clear zones, podosomes, normal alphavbeta3, c-Src, PYK2) and TRAP-positive, but are a3-subunit-negative and excavate only faint, shallow pits, indicating inefficient bone resorption due to absent proton pump subunit. Post-bone marrow transplant osteoclasts rescue a3 subunit immunoreactivity. | PMID:12507890 | The American journal of pathology |
| 2003 | Medium | Electron microscopy of bone biopsies from a TCIRG1-mutant osteopetrosis infant showed osteoclasts lacking ruffled borders. Post-transplant donor osteoclasts had ruffled borders and intracytoplasmic mineral crystals, demonstrating active bone resorption restored by donor TCIRG1-expressing osteoclasts. | PMID:12687885 | Pediatric pathology & molecular medicine |
| 1998 | High | TIRC7 (an alternative transcript product of the TCIRG1 locus) functions as a membrane protein essential for T cell activation. Anti-TIRC7 antibodies prevent human T cell proliferation and IL-2 secretion in vitro, specifically inhibit IFN-gamma (Th1) but not IL-4 (Th2) expression, and prolong kidney allograft survival in vivo via inhibition of rat alloimmune response. | PMID:9806637 | Immunity |
| 1999 | High | TIRC7 and OC116 (TCIRG1) are alternative transcripts of the same gene on chromosome 11q13.4-q13.5, with TIRC7 consisting of 15 exons and OC116 of 20 exons sharing the last 14 introns and exons. In human alloactivated T lymphocytes, only TIRC7 (not OC116) mRNA is expressed, indicating transcript-specific expression patterns. | PMID:10329006 | Genomics |
| 2004 | High | TIRC7-deficient (knockout) mice exhibit increased T and B cell proliferation, elevated IL-2, IFN-gamma, and IL-4, expansion of memory/effector T cells (decreased CD62L, increased CD11a/CD44), decreased CTLA-4 expression in activated T cells, B cell hyperreactivity, and augmented delayed-type hypersensitivity. This establishes TIRC7 as a negative regulator of both T and B cell responses. | PMID:15294947 | Journal of immunology |
| 2006 | High | Anti-TIRC7 antibody targeting induces early cell surface expression of CTLA-4. TIRC7 co-localizes with CTLA-4 and both accumulate at the site of antigen adhesion upon T cell activation. Both are associated with clathrin-coated vesicles, indicating shared intracellular transport. Anti-TIRC7-mediated inhibition of T cell proliferation is abolished by anti-CTLA-4 antibody blockade, and CTLA-4-deficient mouse splenocytes are not responsive to TIRC7 antibody. Thus TIRC7 acts upstream of CTLA-4. | PMID:17082597 | Journal of immunology |
| 2008 | High | HLA-DR alpha2 domain (sHLA-DRalpha2) binds TIRC7 on lymphocytes, inducing negative signaling: inhibition of proliferation, apoptosis of CD4+ and CD8+ T cells via intrinsic pathway, SHP-1 recruitment by TIRC7, decreased phosphorylation of STAT4, TCR-zeta chain and ZAP70, inhibition of IFN-gamma and FasL. HLA-DRalpha2 and TIRC7 co-localize at the APC-T cell interaction site. | PMID:18270567 | PloS one |
| 2010 | Medium | In Tcirg1-/- (a3-deficient) mice, the a3 subunit accumulates in the choriocapillary meshwork in uveal tissues, while a4 subunit expression is increased in the choriocapillary meshwork of mutant mice (compensatory upregulation). Narrowed foramina in the skull (demonstrated by X-ray microtomography) cause optic nerve compression with increased retinal apoptosis, despite normal retinal architecture. | PMID:20711468 | PloS one |
| 2012 | Medium | Murine maturation-stage ameloblasts are immunonegative for Tcirg1 (a3 subunit), despite expressing V-ATPase subunit b (brain isoform). In Tcirg1 null (oc/oc) mice, enamel formation is normal and ameloblasts are unaffected, demonstrating that the a3 subunit is not required for ameloblast proton pump activity and that a different V-ATPase isoform functions there. | PMID:22245629 | Bone |
| 2013 | High | Lentiviral gene transfer of TCIRG1 into peripheral blood CD34+ cells from TCIRG1-deficient osteopetrosis patients restored osteoclast resorptive function in vitro, as measured by increased Ca2+ release, CTX-I bone degradation product, and resorption pit formation on bone slices. Non-corrected patient osteoclasts failed to resorb bone. | PMID:23907031 | Bone |
| 2013 | High | AAV-mediated RNAi knockdown of Atp6i/TIRC7 in periodontal tissues impairs extracellular acidification and osteoclast-mediated bone resorption, protecting mice from P. gingivalis infection-stimulated bone loss (>85% reduction) and decreasing T-cell infiltration. Atp6i haploinsufficient mice (Atp6i+/-) show similar protection from bone resorption and inflammation. | PMID:23577057 | PloS one |
| 2013 | High | AAV-mediated Atp6i RNAi knockdown in periapical tissues inhibits osteoclast function in vitro and in vivo, reduces T-cell numbers in periapical lesions, and reduces bacterial infection-stimulated periapical bone resorption by ~80%. Atp6i+/- haploinsufficient mice show similar protection. | PMID:23166162 | Infection and immunity |
| 2014 | Medium | TCIRG1 mutations cause severe osteoid accumulation (osteomalacia) in osteopetrosis patients, whereas CLCN7 and TNFRSF11A mutations do not. Undecalcified bone biopsies from TCIRG1-mutant patients show pathological osteoid increase and decreased calcium content in mineralized matrix, revealing a specific role of TCIRG1/a3-mediated acidification in bone matrix mineralization. | PMID:24108692 | Journal of bone and mineral research |
| 2014 | Medium | TCIRG1 heterozygous mutations (including R736S, identified in a large pedigree) cause severe congenital neutropenia with reduced TCIRG1 protein levels in affected individuals (western blot). This establishes that TCIRG1 dysfunction impairs not only osteoclast but also neutrophil function. | PMID:24753205 | Human mutation |
| 2016 | Medium | Lentiviral vector-mediated TCIRG1 expression in osteoclasts is post-transcriptionally regulated, being detected only in mature osteoclasts (not precursors or macrophages) despite GFP being expressed in all cell types from the same bicistronic vector. Codon optimization increases mRNA but decreases protein levels and functional rescue. Addition of 30% wild-type CD34+ cells to TCIRG1-deficient cells is sufficient to completely normalize resorptive function in vitro. | PMID:27541021 | Calcified tissue international |
| 2019 | High | A novel TCIRG1 mutation (c.G630A) causes aberrant splicing producing exon 5-6 deletion (ΔE56). The ΔE56-truncated protein (lacking part of the cytoplasmic N-terminal domain) fails to complement V-ATPase function in yeast (fails to grow on Zn2+-containing plates requiring vacuolar acidification), while the full-length protein does. This demonstrates the N-terminal cytoplasmic domain (encoded by exons 5-6) is required for V-ATPase function. | PMID:31111556 | Journal of cellular biochemistry |
| 2019 | Medium | TCIRG1 transgenic expression in iPSC-derived osteoclasts from a compound heterozygous TCIRG1 patient restored bone-resorbing function (pit formation), and also rescued reduced expression of cathepsin K (CTSK) and tartrate-resistant acid phosphatase (TRAP). This demonstrates that TCIRG1 loss reduces not only proton pump activity but also expression of downstream bone remodeling enzymes. | PMID:31567691 | The Journal of bone and joint surgery. American volume |
| 2020 | Medium | Knockdown of Tcirg1 in mouse bone marrow-derived monocytes inhibits large osteoclast (>100 μm) generation by decreasing expression of NFATc1 and IP3R2. Reduced IP3R2 lowers intracellular calcium levels, which limits nuclear translocation of NFATc1 in RANKL-induced osteoclastogenesis. | PMID:32790690 | PloS one |
| 2023 | High | Atp6i-/- (TCIRG1-deficient) mice exhibit arrested tooth root formation with truncated Hertwig's epithelial root sheath progression and reduced odontoblast differentiation. Conditioned medium from wild-type osteoclasts (but not Atp6i-/- osteoclasts) promotes odontoblast differentiation via TGF-β1/Smad2/3 signaling. Anti-TGF-β1 neutralization blocks this effect. Ectopic TGF-β1 partially rescues root development in Atp6i-/- tooth germ transplants, establishing TGF-β1 release from bone matrix (dependent on TCIRG1-mediated osteoclast acidification) as a key pathway for odontoblast differentiation and tooth root formation. | PMID:37599332 | International journal of oral science |
| 2025 | Medium | Tcirg1 deficiency in osteoclasts impairs lysosome acidification and peripheral (plasma membrane) accumulation of lysosomes, thereby inhibiting osteoclast fusion and bone resorption. Tcirg1-knockout mice show delayed OA progression with reduced subchondral bone loss and cartilage damage. | PMID:40995561 | Frontiers in cell and developmental biology |
| 2025 | Medium | CRISPR/Cas9-mediated correction of the R736C TCIRG1 mutation in patient-derived iPSCs restored normal neutrophil differentiation. Mutant iPSC lines showed reduced TCIRG1 protein expression and altered intracellular localization (more diffuse cytosolic distribution), suggesting structural and functional disruption of the V-ATPase complex underlies impaired granulopoiesis. | PMID:40964614 | Journal of cellular immunology |
| 2024 | Medium | VMA21 binds TCIRG1 protein and inhibits its ubiquitination-mediated degradation, thereby stabilizing TCIRG1 protein expression in triple-negative breast cancer cells. VMA21 knockdown reduces TCIRG1 protein levels and impairs TNBC cell proliferation, invasion, and immune evasion. | PMID:39267677 | American journal of cancer research |
| 2012 | Low | The C-terminal extracellular peptide of Tirc7 (the T-cell-expressed TCIRG1 transcript) induces differentiation of RAW264.7 cells and mouse bone marrow CD11b+ cells into osteoclast-like multinucleated TRACP-positive cells, and induces an autocrine/paracrine regulatory loop in osteoclast precursors. Primary monocytes treated with Tirc7-Cter peptide form small multinucleated cells with dendritic cell marker modulation but lacking resorbing activity. | PMID:22015593 | Journal of cellular physiology |

## Citations

- PMID:10329006
- PMID:10581033
- PMID:10888887
- PMID:12507890
- PMID:12687885
- PMID:15231021
- PMID:15294947
- PMID:17082597
- PMID:18270567
- PMID:20711468
- PMID:22015593
- PMID:22245629
- PMID:23166162
- PMID:23577057
- PMID:23907031
- PMID:24108692
- PMID:24753205
- PMID:27541021
- PMID:31111556
- PMID:31567691
- PMID:32790690
- PMID:37599332
- PMID:39267677
- PMID:40964614
- PMID:40995561
- PMID:9806637

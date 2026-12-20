---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/EPHA3
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: P29320
self_evaluation_pairwise: tie
faith_pct: 100.0
n_discoveries: 26
citation_count: 25
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for EPHA3 (human)

## Current model (mechanistic narrative)

EphA3 is a receptor tyrosine kinase that converts ephrin-A ligand engagement into cytoskeletal remodeling, controlling cell adhesion, migration, axon guidance, and tissue morphogenesis [PMID:11870224, PMID:18814179]. It binds GPI-anchored ephrin-A ligands with high affinity through an N-terminal ligand-binding region encoded by exon III, while a separate C-terminal domain drives ligand-independent receptor oligomerization, defining a two-step activation mechanism [PMID:9685371, PMID:7838529]; assembly of signaling-competent oligomers depends on three distinct surface interfaces of the receptor [PMID:14660665], and unliganded receptor dimers are additionally stabilized by the cytoplasmic SAM domain [PMID:26232493]. Kinase activity is held in check by the unphosphorylated juxtamembrane segment, which engages the active site until autophosphorylation of two juxtamembrane tyrosines relieves autoinhibition through a coupled network of residues linking the juxtamembrane region to the activation loop [PMID:18547520]. Activated EphA3 recruits the adaptors CrkII and Nck1 — the latter via its SH2 domain binding phosphotyrosine Y602 — and signals through Y602 together with Y779 to activate RhoA and suppress adhesion to fibronectin, cell migration, neurite outgrowth, and growth cone collapse [PMID:11870224, PMID:19505147, PMID:20697431, PMID:18814179]. A cis-interaction with ephrinA5 on the same cell surface, independent of the canonical ligand-binding domain, silences receptor phosphorylation and converts uniform EphA3 expression into a functional sensitivity gradient in retinal axons [PMID:16491080], and presenilin-1/γ-secretase cleavage of EphA3 generates an intracellular domain that binds non-muscle myosin IIA and increases its Ser1943 phosphorylation to promote axon elongation while inhibiting RhoA [PMID:31577226]. EphA3 is required for atrioventricular endocardial cushion development and epithelial-to-mesenchymal transformation in the heart [PMID:17046737]. In cancer, EphA3 has kinase- and ephrin-dependent tumor-suppressing activity that is disrupted by somatic mutations impairing kinase activity, ligand binding, or surface localization — some acting as dominant negatives — and wild-type re-expression promotes apoptosis by suppressing AKT [PMID:22242939, PMID:22829656, PMID:27101199]. Its expression is controlled by DNA methylation, HIF-1α, and an androgen receptor/SP1 complex binding the core promoter [PMID:10498621, PMID:25420155, PMID:29917167], and at the cell surface neurocan blocks NCAM/EphA3 complex formation and clustering to inhibit ephrin-A5-induced growth cone collapse [PMID:29670169].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0001618 virus receptor activity, GO:0060089 molecular transducer activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease
- **partners:** EFNA5, CRK, NCK1, MYH9, NCAM1, PSEN1, EFNA1
- **complexes:** NCAM/EphA3 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | EphA3 extracellular region contains distinct functional subdomains: ligand binding is restricted to the N-terminal region encoded by exon III, while an independent C-terminal domain mediates receptor dimerization/oligomerization. A two-step activation mechanism was proposed involving sequential ligand binding and ligand-independent receptor-receptor oligomerization. | PMID:9685371 | The Journal of biological chemistry |
| 1995 | High | EphA3 (hek) binds GPI-anchored membrane proteins (ephrin-A ligands) with high affinity (Kd ~2×10^8 M^-1); two related ephrin ligands were isolated from a human T-lymphoma line that bind both EphA3 and the related ELK receptor tyrosine kinase. | PMID:7838529 | Oncogene |
| 2002 | High | Ephrin-A5 stimulation of EphA3 causes rapid RhoA activation, leading to actin/myosin cytoskeleton reorganization, membrane blebbing, retraction of cellular protrusions, and cell detachment. Receptor clustering (polymeric ephrin-A5) is required. The adaptor CrkII associates with tyrosine-phosphorylated EphA3 in vitro and is recruited in vivo upon ephrin-A5 stimulation; expression of SH3-domain-mutated CrkII abolishes cell rounding, blebbing, and detachment. | PMID:11870224 | Journal of cell science |
| 2003 | High | Three distinct surface areas of EphA3 are essential for ephrin-A5 binding and assembly of signaling-competent oligomeric receptor-ligand complexes: two map to interfaces identified in the EphB2-ephrin-B2 crystal structure, and a third falls outside the structurally characterized interaction domains. | PMID:14660665 | The Journal of biological chemistry |
| 2006 | High | EphA3 forms a cis-interaction with ephrinA5 (on the same cell surface) that is independent of the established ligand-binding domain of EphA3. This cis-complex abolishes ephrinA5-induced tyrosine phosphorylation of EphA3 and renders retinal axons insensitive to ephrinA in trans, thereby converting uniform EphA3 expression into a functional gradient. | PMID:16491080 | Nature neuroscience |
| 2006 | High | EphA3 signaling is required for atrioventricular endocardial cushion development and epithelial-to-mesenchymal transformation (EMT) in the developing heart. EphA3 knockout mice show hypoplastic endocardial cushions and reduced mesenchymal cell migration from cushion explants; EphA3 and its ligand ephrin-A1 are expressed in adjacent cells in the developing endocardial cushions. | PMID:17046737 | Developmental biology |
| 2008 | High | The unphosphorylated juxtamembrane (JM) region of EphA3 inhibits kinase activity through an autoinhibitory mechanism: two tyrosines in the JM region are sites of autophosphorylation and interact with the kinase active site to modulate catalysis. Crystal structures of multiple states (with/without JM segment, wild-type and mutants) revealed a conserved pathway of coupled residues connecting the JM segment to the activation loop and catalytic residues. | PMID:18547520 | Structure |
| 2009 | High | Adaptor protein Nck1 interacts with activated EphA3 through binding of the Nck1 SH2 domain to phosphotyrosine Y602 of EphA3. This interaction mediates EphA3-induced inhibition of cell migration and process retraction; dominant-negative Nck1 mutants lacking functional SH2 or SH3 domains partially alleviate the EphA3-mediated inhibitory effects. | PMID:19505147 | Biochemistry |
| 2010 | High | EphA3-mediated inhibition of cell migration, neurite outgrowth, and growth cone collapse requires collaboration between phosphotyrosine residues Y602 and Y779 in the cytoplasmic domain. Mutation of either residue alone partially decreases EphA3-induced responses; full abrogation requires mutation of both Y602 and Y779 together. | PMID:20697431 | Cell research |
| 2012 | High | Somatic cancer mutations in EphA3 impair kinase activity and/or ephrin ligand binding and/or decrease receptor cell surface localization through multiple distinct mechanisms, consistent with EphA3 having ephrin- and kinase-dependent tumor-suppressing activities disrupted by cancer mutations. | PMID:22242939 | Biochemistry |
| 2012 | High | At least two cancer-associated EphA3 somatic mutations function as dominant inhibitors (dominant negative) of wild-type EphA3 protein. Wild-type EphA3 re-expression in lung cancer lines increases apoptosis by suppressing AKT activation in vitro and inhibits tumor xenograft growth in vivo; dominant-negative mutations override these tumor-suppressive effects in trans. | PMID:22829656 | Journal of the National Cancer Institute |
| 2013 | Medium | EphA3 maintains glioblastoma tumor-initiating cells in a less differentiated state by modulating MAPK signaling. EphA3 knockdown or depletion of EphA3-positive cells reduces tumorigenic potential. | PMID:23410976 | Cancer cell |
| 2005 | High | The anti-EphA3 monoclonal antibody IIIA4 binds a conformation-specific epitope within the ephrin-binding domain adjacent to the ephrin-A5 heterotetramerization site. Preclustered IIIA4 triggers EphA3 activation and cytoskeletal contraction similarly to ephrin-A5. Unclustered IIIA4 and ephrin-A5 Fc in combination initiate greatly enhanced EphA3 signaling through allosteric permissive conformational effects. | PMID:16061656 | Cancer research |
| 2015 | High | EphA3 forms dimers in the absence of ligand binding on the surface of live cells, and these unliganded dimers are stabilized by interactions involving the EphA3 SAM (sterile α-motif) domain, establishing a new role for the SAM domain in promoting Eph receptor lateral interactions. | PMID:26232493 | The Biochemical journal |
| 2019 | High | Presenilin-1 (PS1)/γ-secretase cleaves EphA3 independently of ligand binding to generate an intracellular domain (ICD) fragment. EphA3 ICD promotes axon elongation by binding to non-muscle myosin IIA (NMIIA) and increasing its phosphorylation at Ser1943, promoting NMIIA filament disassembly and cytoskeletal rearrangement. This PS/EphA3-dependent cleavage also inhibits RhoA signaling to promote axon growth. | PMID:31577226 | eLife |
| 2009 | High | Stimulation of EphA3 with ephrin-A5 inhibits cell migration and process outgrowth; these effects are partially mediated through the Nck1 SH2-SH3 adaptor protein binding phosphoY602. Dominant-negative Nck1 (lacking functional SH2 or SH3) partially rescues the inhibitory effects, indicating Nck1 is a downstream effector of EphA3-mediated cytoskeletal responses. | PMID:19505147 | Biochemistry |
| 2004 | Medium | EphA3 stimulation by ephrin-A5 in Jurkat and RMS cells causes loss of cell adhesion to fibronectin and recruitment of CrkII to EphA3. EphA3 expression is transcriptionally upregulated by CD28 co-stimulation and by IGF-1/IGF-1R signaling; anti-IGF-1R blocking antibodies suppress this upregulation. | PMID:14697337 | Experimental cell research |
| 2008 | Medium | EphA3 stimulation with ephrin-A5 increases EphA3 phosphorylation and Rho GTPase activity in rhabdomyosarcoma cells, resulting in suppression of cell adhesion to fibronectin and decreased migration toward SDF-1. EphA3 siRNA knockdown increases SDF-1-mediated motility, confirming a suppressive role in cell motility. | PMID:18814179 | Journal of cellular biochemistry |
| 2018 | High | Neurocan (a perineuronal net proteoglycan) binds NCAM at the EphA3-binding site within the immunoglobulin-2 domain of NCAM, inhibiting NCAM/EphA3 association, membrane clustering of NCAM/EphA3, EphA3 kinase activation, and ephrin-A5-induced growth cone collapse in cortical interneuron axons. | PMID:29670169 | Scientific reports |
| 1999 | High | EphA3 expression in hematopoietic tumor cell lines is regulated by DNA methylation of CpG sites downstream of the basal promoter; these methylation sites are absent in normal tissues but present in leukemia patient samples, indicating epigenetic regulation of EphA3 transcription. | PMID:10498621 | Blood |
| 2014 | Medium | EphA3 is highly expressed on bone marrow-derived mesenchymal/stromal cells (CD90+/Sca1+) and myeloid cells within the tumor microenvironment. Activation of EphA3+ mesenchymal/stromal cells with an agonistic EphA3 antibody leads to cell contraction, cell-cell segregation, and apoptosis, disrupting newly formed tumor stroma and microvasculature and inhibiting tumor growth in vivo. | PMID:25125683 | Cancer research |
| 2014 | Medium | HIF-1α controls EphA3 expression on human endometrial multipotent mesenchymal stromal cells (eMSCs) under hypoxic conditions. EphA3 silencing significantly inhibits the ability of transplanted eMSCs to support neovascularisation in immunocompromised mice, placing EphA3 downstream of HIF-1α in stromal cell-mediated vascular support. | PMID:25420155 | PloS one |
| 2016 | Medium | EPHA3 overexpression in small cell lung cancer cells decreases chemoresistance by increasing apoptosis and inducing G0/G1 arrest, accompanied by reduced phosphorylation of the PI3K/BMX/STAT3 signaling pathway. Conversely, EPHA3 knockdown generates a resistant phenotype with increased PI3K/BMX/STAT3 phosphorylation; PI3K inhibitor (LY294002) and BMX inhibitor (LFM-A13) both reverse the EPHA3-deficiency-induced resistance. | PMID:27101199 | Tumour biology |
| 2021 | Low | EPHA3 regulates PTEN expression epigenetically in radioresistant head and neck cancer cells via two mechanisms downstream of EPHA3/c-Myc signaling: DNMT1-mediated DNA methylation and EZH2-mediated histone H3K27 trimethylation of the PTEN promoter. | PMID:33919657 | Biomolecules |
| 2018 | High | Androgen receptor (AR) induces EPHA3 expression in prostate cancer cells by forming a transcription factor complex with SP1 that binds SP1 binding sites (−295 to −261) in the EPHA3 core promoter region, as required for androgen-stimulated EPHA3 transcription. | PMID:29917167 | Oncology reports |
| 2003 | High | EphA3(-/-) null mice do not show defects in motor axon guidance to axial muscle targets, contrary to prior prediction based on EphA3 expression in the medial motor column; retrograde labeling studies confirm motor axons reach correct targets without EphA3. | PMID:14585969 | Molecular and cellular biology |

## Citations

- PMID:10498621
- PMID:11870224
- PMID:14585969
- PMID:14660665
- PMID:14697337
- PMID:16061656
- PMID:16491080
- PMID:17046737
- PMID:18547520
- PMID:18814179
- PMID:19505147
- PMID:20697431
- PMID:22242939
- PMID:22829656
- PMID:23410976
- PMID:25125683
- PMID:25420155
- PMID:26232493
- PMID:27101199
- PMID:29670169
- PMID:29917167
- PMID:31577226
- PMID:33919657
- PMID:7838529
- PMID:9685371

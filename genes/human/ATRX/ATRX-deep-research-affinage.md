---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATRX
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P46100
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 28
citation_count: 28
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATRX (human)

## Current model (mechanistic narrative)

ATRX is an ATP-dependent SWI/SNF-family chromatin regulator that maintains heterochromatin integrity at repetitive and structurally challenging genomic loci, with loss of its activities driving genomic instability [PMID:18227278, PMID:34162889]. Through its zinc-finger domain it binds double-stranded DNA, and disease-causing ATR-X mutations in this domain abolish DNA binding and impair nuclear localization [PMID:11015451]. Acting with its partner DAXX, ATRX deposits histone variant H3.3 to establish and maintain repressed chromatin states at rDNA repeats, p53 response elements, and viral genomes, where it restricts chromatin accessibility rather than initiating histone deposition [PMID:29669917, PMID:33909709, PMID:36028493]. ATRX is also a high-affinity RNA-binding protein with RNA-binding regions distinct from its PHD and helicase domains; it directly binds RepA/Xist RNA to load PRC2 in cis and is antagonized at telomeres by TERRA RNA, which competes for ATRX binding and modulates its genome-wide occupancy [PMID:25417162, PMID:32376827, PMID:28666128]. A central activity is the resolution of G-quadruplex structures: ATRX associates with the MCM replication complex and uses its helicase and H3.3-chaperone functions to suppress G4 accumulation at newly synthesized DNA upstream of ESET-mediated heterochromatin formation, and recruits DNA methyltransferases to G4-containing CpG islands to silence target genes [PMID:34162889, PMID:29785027]. In DNA repair, ATRX promotes a crossover-prone homologous-recombination subpathway downstream of Rad51 removal, interacting with PCNA and RFC-1 to drive repair synthesis that outcompetes RECQ5-dependent SDSA and generates sister-chromatid exchanges resolved by MUS81/GEN1 [PMID:29937341, PMID:33431668]. ATRX additionally ensures accurate mitotic and meiotic chromosome segregation [PMID:18227278, PMID:22918800], suppresses alternative lengthening of telomeres [PMID:26001292], and regulates checkpoint and immune gene expression including CHEK1 and the cGAS/STING pathway [PMID:35021084, PMID:37200088]. Mutations in the ATRX DNA-binding domain underlie the ATR-X intellectual disability syndrome [PMID:11015451].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003677 DNA binding, GO:0003723 RNA binding, GO:0140657 ATP-dependent activity, GO:0042393 histone binding, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005634 nucleus, GO:0005694 chromosome, GO:0005730 nucleolus
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-73894 DNA Repair, R-HSA-1640170 Cell Cycle, R-HSA-74160 Gene expression (Transcription)
- **partners:** DAXX, EZH2, HP1A, PCNA, RFC1, MCM
- **complexes:** ATRX/DAXX H3.3 chaperone complex, PRC2 (functional association)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | Low | The XNP/ATRX protein interacts specifically with the SET domain of human EZH2, as demonstrated by yeast two-hybrid analysis, suggesting ATRX regulates gene transcription through chromatin remodeling in association with PRC2 components. | PMID:9499421 | Human molecular genetics |
| 2000 | Medium | The zinc finger domain of XNP/ATRX mediates double-stranded DNA binding in vitro, and disease-causing mutations in this domain severely reduce DNA binding capacity; additionally, ATR-X patient cells show altered or absent XNP/ATRX protein expression and impaired nuclear localization. | PMID:11015451 | Journal of medical genetics |
| 2008 | High | ATRX is required for normal mitotic progression in human cultured cells and mouse neuroprogenitors; loss of ATRX causes defective sister chromatid cohesion and chromosome congression at the metaphase plate, as shown by live cell imaging and analysis of embryonic mouse brain neuroprogenitors. | PMID:18227278 | The Journal of cell biology |
| 2009 | Medium | Drosophila XNP (ATRX ortholog) localizes to active genes and a decondensed satellite DNA focus near heterochromatin on the X chromosome, corresponding to sites of ongoing nucleosome replacement; XNP modulates nucleosome dynamics at these sites to limit chromatin accessibility and contributes to heterochromatic gene silencing. | PMID:19706533 | Proceedings of the National Academy of Sciences of the United States of America |
| 2010 | High | Drosophila ATRX forms a complex with HP1a; the ATRX185 isoform but not ATRX125 is concentrated in pericentric beta-heterochromatin of the X chromosome, HP1a strongly stimulates ATRX185 biochemical activities in vitro, and ATRX185 is required for HP1a deposition in pericentric heterochromatin. Loss-of-function ATRX alleles suppress position effect variegation. | PMID:20154359 | The Journal of biological chemistry |
| 2011 | Medium | C. elegans xnp-1 (ATRX ortholog) functions together with lin-35/Rb, hpl-2/HP1, and the NuRD complex during development; double mutants show larval arrest with cessation of growth; xnp-1 and lin-35 jointly control transgene silencing via chromatin remodeling. | PMID:15649460 | Developmental biology |
| 2012 | Medium | ATRX and DAXX are required for transcriptional repression and chromatin assembly at a CMV-promoter transgene array; the array is refractory to activation in ATRX/DAXX-expressing cells but can be robustly activated in ATRX-negative U2OS cells. HSV-1 ICP0 depletes ATRX and DAXX from the array upon activation, and histone H3.3 is recruited but not incorporated into chromatin during activation, indicating ATRX/DAXX maintain a repressed chromatin environment through H3.3 deposition. | PMID:22976303 | Journal of cell science |
| 2014 | High | ATRX functions as a high-affinity RNA-binding protein that directly interacts with RepA/Xist RNA to promote loading of PRC2 in vivo. Without ATRX, PRC2 cannot load onto Xist RNA or spread in cis along the X chromosome. Genome-wide, loss of ATRX leads to spatial redistribution of PRC2 and derepression of Polycomb-responsive genes. | PMID:25417162 | Cell |
| 2015 | High | Transient ATRX expression in ALT-positive/ATRX-negative cells directly represses ALT activity, providing functional evidence that ATRX represses the ALT mechanism. ATRX loss alone in mortal or telomerase-positive cells is insufficient to activate ALT; it requires cooperation with additional genetic/epigenetic alterations. | PMID:26001292 | Oncotarget |
| 2016 | Medium | ATRX deficiency impairs nonhomologous end joining (NHEJ) DNA repair in glioma cells and increases sensitivity to DNA-damaging agents that induce double-strand breaks, establishing a role for ATRX in NHEJ. | PMID:26936505 | Science translational medicine |
| 2017 | High | TERRA RNA competes with telomeric DNA for ATRX binding, suppresses ATRX localization to telomeres, and ensures telomeric stability. TERRA and ATRX are functionally antagonistic at shared target genes: TERRA activates while ATRX represses gene expression at these loci. | PMID:28666128 | Cell |
| 2017 | High | ATRX accumulates in nuclear foci during therapy-induced senescence in a manner dependent on its ability to interact with H3K9me3 histone and HP1; ATRX is required for therapy-induced senescence across multiple transformed cell types, and loss of ATRX in senescent cells destabilizes senescence-associated heterochromatic foci. Additionally, ATRX binds to and suppresses expression from the HRAS locus, and repression of HRAS is sufficient to promote quiescent-to-senescent transition. | PMID:28855512 | Nature communications |
| 2018 | High | ATRX operates downstream of the Rad51 removal step in homologous recombination and interacts with PCNA and RFC-1 to promote DNA repair synthesis during HR. ATRX depletion abolishes DNA repair synthesis and sister chromatid exchange at exogenously induced DSBs. ATRX and DAXX together deposit histone H3.3 during DNA repair synthesis, indicating ATRX facilitates chromatin reconstitution required for extended repair synthesis. | PMID:29937341 | Molecular cell |
| 2018 | Medium | ATRX forms a complex with EZH2, and this ATRX/EZH2 complex epigenetically regulates FADD/PARP1 axis in glioma: ATRX downregulates FADD expression via H3K27me3 enrichment at the FADD locus in an EZH2-dependent manner, which stabilizes PARP1 protein, contributing to TMZ resistance. | PMID:32194873 | Theranostics |
| 2018 | Medium | ATRX depletion in mouse ES cells leads to loss of rDNA copy number through disruption of H3.3 deposition and failure of heterochromatin formation at rDNA repeats; ATRX-depleted cells show reduced ribosomal RNA transcription and increased sensitivity to Pol I inhibitor CX5461. | PMID:29669917 | Proceedings of the National Academy of Sciences of the United States of America |
| 2018 | Medium | ATRX binds to G-quadruplexes in CpG islands of the imprinted Xlr3b gene in mouse brain and regulates its expression by recruiting DNA methyltransferases; ATRX mutation leads to aberrant upregulation of Xlr3b, which inhibits dendritic mRNA transport and impairs synaptic function. | PMID:29785027 | Nature medicine |
| 2018 | Medium | The EBV tegument protein BNRF1 interacts with host Daxx at PML nuclear bodies and disrupts the Daxx-ATRX chromatin remodeling complex; knockdown of DAXX and ATRX induces EBV reactivation from latency, demonstrating that the Daxx-ATRX complex regulates viral chromatin and suppresses EBV lytic reactivation. | PMID:22102817 | PLoS pathogens |
| 2018 | High | ATRX colocalizes with herpes simplex virus DNA within 15 minutes of nuclear entry, and although initial viral heterochromatin formation is ATRX-independent, ATRX is specifically required for maintaining viral heterochromatin stability from 4 to 8 hours post-infection during transcriptional stress. | PMID:30465651 | eLife |
| 2020 | Medium | TERRA modulates ATRX occupancy on repetitive sequences and over genes, and maintains DNA G-quadruplex structures at TERRA target and non-target sites. TERRA prevents ATRX from binding to subtelomeric regions and represses H3K9me3 formation; knockdown of TERRA reduces DNA G4 signals whereas ATRX silencing elevates G4 formation, indicating ATRX and TERRA oppositely regulate G4 structures. | PMID:36440760 | Nucleic acids research |
| 2020 | High | ATRX has RNA binding regions (RBRs) distinct from its PHD and helicase domains; deletion of the major ATRX RBR in the N-terminal region disrupts ATRX interactions with RNA in vitro and in vivo, alters its chromatin binding properties, results in redistribution of ATRX on chromatin, and affects PRC2 localization at a subset of polycomb target genes. | PMID:32376827 | Nature communications |
| 2021 | High | ATRX associates with MCM replication complex subunits; loss of ATRX leads to G-quadruplex structure accumulation at newly synthesized DNA. Both the helicase domain and H3.3 chaperone function of ATRX are required to protect cells from G4-induced replicative stress, and these activities are upstream of heterochromatin formation mediated by ESET histone methyltransferase. | PMID:34162889 | Nature communications |
| 2021 | High | ATRX limits accessibility of histone H3-loaded HSV genomes to reduce viral DNA accessibility for transcription; ATRX/DAXX complex is unique among nuclear H3 chaperones in restricting ICP0-null HSV infection. ATRX is not required for initial H3 deposition on viral DNA but reduces viral DNA accessibility as shown by ATAC-seq and enhanced nucleosome-like structure accumulation. | PMID:33909709 | PLoS pathogens |
| 2021 | High | ATRX-dependent HR outcompetes RECQ5-dependent SDSA for the repair of most two-ended DSBs in human cells, frequently forming sister chromatid exchanges (crossovers). Subpathway choice depends on interaction of both ATRX and RECQ5 with PCNA. ATRX-pathway HR intermediates require MUS81 and GEN1 (but not BLM) for resolution, suggesting formation of joint molecules distinct from classical Holliday junctions. | PMID:33431668 | Proceedings of the National Academy of Sciences of the United States of America |
| 2022 | Medium | Loss of ATRX or DAXX leads to genome-wide reduction in p53 DNA binding and loss of chromatin accessibility at p53 response elements, associated with depletion of histone H3.3 and accumulation of γH2AX at p53 sites including subtelomeres, indicating ATRX/DAXX-dependent H3.3 deposition is required for p53 chromatin access and DNA damage response. | PMID:36028493 | Nature communications |
| 2022 | Medium | ATRX binds regulatory elements of cell-cycle phase transition genes in GBM cells; ATRX loss leads to marked reduction in CHEK1 (Checkpoint Kinase 1) expression, causing early release of G2/M entry after irradiation and enhanced ATM activation. | PMID:35021084 | Cell reports |
| 2023 | Medium | Atrx deletion results in downregulation of the cGAS/STING innate immune signaling pathway at multiple points without transcriptional downregulation or mutations in pathway components; Atrx-deleted sarcomas show reduced adaptive immune response and impaired cGAS/STING signaling. | PMID:37200088 | The Journal of clinical investigation |
| 2004 | Medium | C. elegans xnp-1 (ATRX ortholog) and lin-35/Rb function redundantly in somatic gonad development; xnp-1;lin-35 double mutants are sterile with severe defects in sheath and spermatheca lineages, establishing a functional genetic interaction between ATRX and Rb family members. | PMID:15328017 | Developmental biology |
| 2012 | Medium | In mammalian oocytes, ATRX binds to centromeric heterochromatin and is required for accurate chromosome segregation during meiosis; loss of ATRX induces abnormal meiotic chromosome morphology, reduces histone H3 phosphorylation at centromeres, and promotes high-incidence aneuploidy associated with severely reduced fertility. | PMID:22918800 | Results and problems in cell differentiation |

## Citations

- PMID:11015451
- PMID:15328017
- PMID:15649460
- PMID:18227278
- PMID:19706533
- PMID:20154359
- PMID:22102817
- PMID:22918800
- PMID:22976303
- PMID:25417162
- PMID:26001292
- PMID:26936505
- PMID:28666128
- PMID:28855512
- PMID:29669917
- PMID:29785027
- PMID:29937341
- PMID:30465651
- PMID:32194873
- PMID:32376827
- PMID:33431668
- PMID:33909709
- PMID:34162889
- PMID:35021084
- PMID:36028493
- PMID:36440760
- PMID:37200088
- PMID:9499421

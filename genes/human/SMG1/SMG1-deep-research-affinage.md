---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SMG1
affinage_run_date: 2026-06-10T07:46:35
uniprot_accession: Q96Q15
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 21
citation_count: 21
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for SMG1 (human)

## Current model (mechanistic narrative)

SMG1 is a PI3K-related serine/threonine protein kinase that serves as the central initiating kinase of nonsense-mediated mRNA decay (NMD), an mRNA surveillance pathway that degrades transcripts bearing premature termination codons [PMID:11331269, PMID:20566848]. It exhibits intrinsic kinase activity, autophosphorylating and directly phosphorylating the NMD effector UPF1 at SQ motifs—activity that is abolished by active-site mutation [PMID:11331269]; cryo-EM of a substrate-bound active site explains the specificity for SQ motifs requiring a glutamine at +1 and a hydrophobic residue at -1 [PMID:32469312]. This function is deeply conserved, present from plants to mammals and traceable to the last common eukaryotic ancestor, and in mice SMG1 is essential for embryogenesis and governs the transcriptome through NMD-coupled clearance of PTC-containing splice variants [PMID:20566848, PMID:24103012]. SMG1 operates within the SMG1-SMG8-SMG9 (SMG1C) complex, whose kinase activity is held in check by two layers of autoinhibition—the SMG8 C-terminal kinase inhibitory domain capping the catalytic pocket, relieved by SMG9 GTP hydrolysis, and the SMG1 insertion domain that blocks substrate access—and is potentiated by an InsP6 cofactor bound at a site shared with mTOR [PMID:31792449, PMID:31729466, PMID:34698635]. Substrate handoff is organized by recruitment of UPF1 and UPF2 to sites near the kinase domain, with UPF2 engaging the SMG1 FRB domain, and by the RNA helicase DHX34, which scaffolds SMG1-mediated UPF1 phosphorylation through a C-terminal domain that binds SMG1 [PMID:25002321, PMID:26841701]. SMG1 stability itself is maintained by CK2-phosphorylated TEL2 recruiting the R2TP chaperone complex, coupling chaperone availability to NMD efficiency [PMID:20864032, PMID:23831331]. Beyond NMD, SMG1 phosphorylates p53 on Ser15 in response to DNA double-strand breaks independently of UPF1/UPF2, participates in Staufen1-mediated mRNA decay and adipogenesis, and sustains c-FLIP levels to suppress caspase-8-dependent apoptosis [PMID:21701263, PMID:24185201, PMID:21490678].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0140657 ATP-dependent activity
- **localization:** GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-8953854 Metabolism of RNA, R-HSA-73894 DNA Repair, R-HSA-5357801 Programmed Cell Death
- **partners:** UPF1, UPF2, SMG8, SMG9, DHX34, TEL2, STAU1
- **complexes:** SMG1C (SMG1-SMG8-SMG9)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2001 | High | Human SMG1 (hSMG-1) is a PI3K-related kinase that exhibits intrinsic protein kinase activity, including autophosphorylation and phosphorylation of the generic PIKK substrate PHAS-1. Mutation of conserved residues within the kinase domain abolishes both autophosphorylation and substrate phosphorylation. hSMG-1 directly phosphorylates hUpf1 at sites that are also phosphorylated in whole cells, establishing hSMG-1 as the human ortholog of C. elegans SMG-1 functioning in NMD. | PMID:11331269 | The Journal of biological chemistry |
| 2004 | High | C. elegans SMG-1 encodes a PI3K-superfamily protein kinase required for NMD in vivo. Null alleles of smg-1 abolish NMD and SMG-2 (UPF1 ortholog) phosphorylation in vitro. SMG-1 and SMG-2 co-immunoprecipitate from crude extracts, and this interaction is maintained in smg-3 and smg-4 mutants, demonstrating direct complex formation. SMG-2 cytoplasmic localization is unaltered in smg-1 mutants. | PMID:15314158 | Molecular and cellular biology |
| 2010 | High | Mouse Smg1 is essential for embryogenesis; homozygous knockout is lethal at embryonic day 8.5. Smg1 deficiency leads to pronounced accumulation of premature termination codon (PTC)-containing splice variant transcripts from ~9% of genes predicted to undergo AS-coupled NMD, linking SMG1 kinase activity to regulation of the mammalian transcriptome via NMD. | PMID:20566848 | Proceedings of the National Academy of Sciences of the United States of America |
| 2010 | High | TEL2 is constitutively phosphorylated on serines 487/491 by CK2, and this phospho-TEL2 binds the PIH1D1 subunit of the R2TP/prefoldin-like chaperone complex. Failure of TEL2 to interact with R2TP (via CK2 phosphosite mutation) results in instability of the PIKKs, principally mTOR and SMG1, establishing that the R2TP complex is required for SMG1 stability. | PMID:20864032 | Molecular cell |
| 2013 | Medium | SMG1 is not animal-specific; it is conserved across eukaryotes including plants. Homologous recombination knockout of SMG1 in the moss Physcomitrella patens reveals that SMG1 has a conserved role in the NMD pathway, establishing it as an ancient NMD effector present in the last common eukaryotic ancestor. | PMID:24103012 | The Plant journal : for cell and molecular biology |
| 2014 | High | SMG1C (a complex of SMG1, SMG8, and SMG9) recruits UPF1 and UPF2 to distinct sites near the kinase domain. UPF2 binds SMG1 independently of UPF1 in vivo, recognizing the FRB domain of SMG1. UPF2 can be transferred to UPF1 within SMG1C, inducing conformational changes required to activate UPF1 within an SMG1C-UPF1-UPF2 complex. | PMID:25002321 | Structure (London, England : 1993) |
| 2016 | High | The RNA helicase DHX34 functions as a scaffold for SMG1-mediated UPF1 phosphorylation. DHX34 has two structural units: a core that binds UPF1 and a C-terminal domain (CTD) that binds SMG1. Truncation of the DHX34 CTD compromises DHX34 binding to SMG1, impairs UPF1 phosphorylation, and abrogates NMD, without affecting UPF1 binding. | PMID:26841701 | Nature communications |
| 2019 | High | Cryo-EM structure of human SMG1-SMG8-SMG9 at 3.45 Å reveals the presence of inositol hexaphosphate (InsP6) bound to SMG1. The InsP6-binding site is conserved in mTOR and potentially other PIKKs, and is required for optimal in vitro phosphorylation of both SMG1 and mTOR substrates. | PMID:31792449 | Nature structural & molecular biology |
| 2019 | High | Cryo-EM structures of human SMG1 alone (3.6 Å) and the SMG1-SMG8-SMG9 complex (3.4 Å) reveal that SMG8 has a C-terminal kinase inhibitory domain (KID) that covers the catalytic pocket and inhibits SMG1 kinase activity. GTP hydrolysis of SMG9 is predicted to cause conformational change of SMG8-SMG9, moving the KID away from the active site to restore kinase activity. | PMID:31729466 | Cell research |
| 2020 | High | Cryo-EM structure of human SMG1-8-9 bound to a UPF1 phosphorylation site (SQ motif) at 2.9 Å provides the first snapshot of a human PIKK with a substrate-bound active site. Together with biochemical assays, this structure explains how SMG1 specifically recognizes SQ motifs with a glutamine at +1 and a hydrophobic residue at -1. | PMID:32469312 | eLife |
| 2021 | High | Cryo-EM structures of SMG1-9 and SMG1-8-9 bound to a SMG1-specific inhibitor or non-hydrolyzable ATP analog (2.8–3.6 Å) reveal: (1) the molecular basis for selective inhibition of SMG1 over other PIKKs; (2) the SMG1 insertion domain can exert an autoinhibitory function by directly blocking the substrate-binding path and access to the active site; (3) SMG8 stabilizes this autoinhibitory conformation. | PMID:34698635 | eLife |
| 2012 | High | Smg1 haploinsufficiency in mice leads to predisposition to cancer (particularly lung and hematopoietic malignancies) and chronic inflammation, with elevated basal tissue and serum cytokine levels and evidence of oxidative damage, without deficiencies in NMD. Smg1 homozygous KO mice are early embryonic lethal. | PMID:23277562 | Proceedings of the National Academy of Sciences of the United States of America |
| 2011 | Medium | SMG1 activates p53 (Ser15 phosphorylation) in response to DNA double-strand breaks independently of the RNA surveillance proteins UPF1 and UPF2. In contrast, UPF1 and UPF2 (but not SMG1 alone) are required for p53 activation during persistent oxidative stress. Exogenously oxidized mRNA does not stimulate p53 activation, indicating SMG1's role is through DNA damage sensing, not RNA damage. | PMID:21701263 | Cell cycle (Georgetown, Tex.) |
| 2013 | Medium | SMG1 is involved in staufen1-mediated mRNA decay (SMD). SMG1 co-immunoprecipitates with Stau1, UPF1, and Dcp1a. Downregulation of SMG1 or expression of a kinase-inactive mutant inhibits SMD efficiency and impairs rapid degradation triggered by tethered Stau1 or Upf1. Stau1 and Upf1 colocalize in P-bodies in an SMG1-dependent manner. SMG1 levels increase during adipogenesis and SMG1 knockdown delays adipogenesis by reducing UPF1 phosphorylation. | PMID:24185201 | Biochimica et biophysica acta |
| 2013 | Medium | CK2-mediated phosphorylation of TEL2 increases SMG1 stability, which in turn increases UPF1 phosphorylation and augments NMD. Inhibition of CK2 or TEL2 downregulation impairs NMD and reduces SMG1-UPF1 complex formation and UPF1-bound PTC-containing mRNA. | PMID:23831331 | Biochimica et biophysica acta |
| 2011 | Medium | SMG1 and NIK prevent Smac mimetic compound (SMC)-mediated apoptosis by maintaining c-FLIP levels to suppress caspase-8 activation. SMG1 in SMC-resistant cells represses SMC-mediated TNFα-induced JNK activation, sustaining c-FLIP levels. Depletion of SMG1 overcomes SMC-resistance by facilitating c-FLIP downregulation, leading to caspase-8-dependent apoptosis. | PMID:21490678 | Cell death & disease |
| 2013 | Medium | MiRNA-125a and miRNA-125b are negative regulators of SMG1. They bind a microRNA response element in the 3'UTR of SMG1 mRNA, leading to SMG1 mRNA degradation. Overexpression of miR-125 suppresses endogenous SMG1 protein and represses the NMD pathway; knockdown of miR-125 upregulates NMD. | PMID:23583196 | Biochemical and biophysical research communications |
| 2018 | Medium | In Physcomitrella patens, SMG1 knockout reveals roles beyond mRNA quality control: smg1 knockout plants have increased susceptibility to DNA damage but increased tolerance to unfolded protein-inducing agents, suggesting SMG1 is involved in DNA repair and the unfolded protein response in addition to NMD. Analysis indicates splice junctions downstream of stop codons are the major determinant of NMD targeting. | PMID:29596649 | Nucleic acids research |
| 2013 | Low | SMG1 knockdown via siRNA screen results in significant increases in pS129-phosphorylated α-synuclein, identifying SMG1 as a regulator of α-synuclein S129 phosphorylation. SMG1 protein levels are reduced in brain regions with high pS129 α-synuclein in dementia with Lewy bodies and Parkinson's disease with dementia. | PMID:24204929 | PloS one |
| 2022 | Medium | IL-6/STAT3 signaling in tumor cells induces SMG1 expression, which limits the expression of frameshift neoantigen-encoding mRNAs under NMD control, thereby compromising anti-tumor immune responses. This was demonstrated using an in vivo NMD luciferase reporter and functional immunotherapy assays. | PMID:36443756 | Molecular cancer |
| 2022 | Medium | Loss-of-function mutations in SMG8 or SMG9 cause resistance to ATR inhibitors (ATRi) through an SMG1-mediated mechanism. SMG8/9-defective cells exhibit reduced ATRi-induced transcription/replication conflicts (TRCs), and characteristic ATRi responses (ATM/CHK2, γH2AX, phospho-RPA, 53BP1) are absent, establishing SMG8/9 as regulators of SMG1 activity in a DNA damage context. | PMID:36273494 | Cancer research |

## Citations

- PMID:11331269
- PMID:15314158
- PMID:20566848
- PMID:20864032
- PMID:21490678
- PMID:21701263
- PMID:23277562
- PMID:23583196
- PMID:23831331
- PMID:24103012
- PMID:24185201
- PMID:24204929
- PMID:25002321
- PMID:26841701
- PMID:29596649
- PMID:31729466
- PMID:31792449
- PMID:32469312
- PMID:34698635
- PMID:36273494
- PMID:36443756

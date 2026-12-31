---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ADAM2
affinage_run_date: 2026-06-09T22:02:41
uniprot_accession: Q99965
self_evaluation_pairwise: win
n_discoveries: 16
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ADAM2 (human)

## Current model (mechanistic narrative)

ADAM2 (fertilin beta) is a sperm-surface ADAM-family protein whose principal characterized role is to assemble and chaperone the surface presentation of partner ADAM proteins on testicular germ cells and sperm [PMID:15194697, PMID:16014818]. ADAM2 forms a heterodimeric fertilin complex with ADAM1 isoforms (ADAM1a, ADAM1b) in testicular germ cells [PMID:15194697, PMID:16407235], and this complex—together with the chaperone calnexin—is required for post-Golgi trafficking and surface stabilization of ADAM3 (cyritestin): in Adam2-null sperm ADAM3 is synthesized and traverses the Golgi but fails to reach the surface, and ADAM2/ADAM3 partition into a Triton X-100-insoluble, lipid-raft-like compartment that collapses without ADAM2 [PMID:16014818, PMID:17439939]. The fertilin complex itself is dispensable for sperm-egg fusion, its primary function being surface presentation rather than the fusion step [PMID:16407235]. Independently, the ADAM2 disintegrin domain mediates cell-cell adhesion: its QDECD loop, and specifically the terminal aspartate, is the critical determinant for sperm-egg binding [PMID:7593287, PMID:10713078], engaging egg-surface alpha4/alpha9- and ITGB1-containing integrins [PMID:11906941, PMID:21060781]. This same disintegrin-loop activity drives neuroblast migration in the rostral migratory stream, where ADAM2 loss reduces migration speed and directionality and a disintegrin-loop peptide phenocopies the knockout [PMID:18380661]. ADAM2 membrane behavior is modulated during sperm maturation and capacitation: cAMP increases lateral diffusion of the fertilin complex in mature but not testicular sperm [PMID:18667756], and cholesterol efflux during capacitation drives proteolytic processing of ADAM2 [PMID:19342015]. In mouse lung cancer models ADAM2 acts as an oncogene that restrains interferon and TNF signaling, dampening tumor antigen presentation and immune checkpoint expression [PMID:37258521].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098631 cell adhesion mediator activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005886 plasma membrane, GO:0005794 Golgi apparatus
- **pathway (Reactome):** R-HSA-1474165 Reproduction, R-HSA-9609507 Protein localization
- **partners:** ADAM1A, ADAM1B, ADAM3, CANX, ITGB1, ITGA9, ITGB7, ITGA4
- **complexes:** fertilin complex (ADAM1/ADAM2), ADAM2-ADAM3-calnexin complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1994 | Medium | A synthetic peptide corresponding to the putative fusion domain of ADAM2 alpha-subunit (PH-30 alpha residues 90-111) binds lipid membranes, undergoes a conformational transition to beta-structure upon membrane binding, and induces fusion of large unilamellar vesicles, supporting its role as a fusogenic peptide. | PMID:8161498 | Biochemistry |
| 1995 | Medium | The disintegrin domain of mouse ADAM2 (mPH-30 beta) contains a QDE tripeptide (instead of RGD) in its cell recognition region; peptides containing this QDE sequence decrease sperm-egg binding and fusion by approximately 70%, indicating that the ADAM2 disintegrin domain participates in sperm-egg membrane interaction. | PMID:7593287 | Journal of cell science |
| 1997 | Medium | The Pro-Pro sequence within the fusogenic region of PH-30 alpha (ADAM2 alpha subunit, residues 89-111) is critical for maintaining the beta-structure required for membrane fusogenic activity; replacement with Ala-Ala shifts to alpha-helical structure and reduces membrane fusion activity. | PMID:9266484 | The journal of peptide research |
| 2000 | High | Within the mouse ADAM2 disintegrin loop (QDECD sequence), the terminal aspartic acid residue is the critical functional amino acid for sperm-egg cell adhesion; substitutions at the terminal D dramatically reduce activity, while substitutions at the first D have virtually no effect. | PMID:10713078 | The Journal of biological chemistry |
| 2002 | Medium | The ADAM2 disintegrin domain binds to egg plasma membrane via MLDG-sensitive alpha4/alpha9 integrins (suggesting a role for this integrin subfamily as ADAM2 receptor); RGD-binding integrins contribute partially; anti-alpha6 antibody has little effect; CD9 antibody inhibits multivalent but not soluble ADAM2 binding. | PMID:11906941 | Biology of reproduction |
| 2004 | High | ADAM2 forms a protein complex with ADAM1a in testicular germ cells (the fertilin complex), and this complex is required for the appearance of ADAM3 (cyritestin) on the sperm surface; loss of ADAM1a results in loss of ADAM3 from sperm despite no direct interaction detected between the fertilin complex and ADAM3. | PMID:15194697 | The Journal of biological chemistry |
| 2005 | High | In Adam2-null mice, ADAM3 (cyritestin) is synthesized at normal levels and acquires endoglycosidase H resistance (passes through Golgi) but fails to reach the cell surface, indicating ADAM2 is required for post-Golgi trafficking/sorting of ADAM3 to the sperm surface. ADAM2 and ADAM3 are found in a Triton X-100-insoluble (lipid raft-like) compartment on testicular sperm, and this insoluble compartment is disrupted in Adam2-knockout cells. | PMID:16014818 | Biology of reproduction |
| 2006 | High | ADAM1b/ADAM2 fertilin complex on sperm is not required for sperm-egg fusion; ADAM1b-null sperm (which also lose surface ADAM2) can still fuse with zona pellucida-free eggs normally, indicating the primary role of ADAM1b/ADAM2 is in surface presentation of these proteins rather than in mediating fusion per se. | PMID:16407235 | The Journal of biological chemistry |
| 2007 | High | ADAM2 and ADAM3 form a protein complex on the surface of testicular germ cells and cauda epididymal sperm; the intracellular chaperone calnexin is a component of the testicular ADAM2-ADAM3 complex. In Adam2-null TGCs, surface ADAM3 shows increased endoglycosidase H-resistant forms suggesting instability, indicating ADAM2 association stabilizes ADAM3. | PMID:17439939 | The Journal of biological chemistry |
| 2008 | High | ADAM2 is expressed in migrating neuroblasts of the rostral migratory stream (RMS) and is required for their migration to the olfactory bulb; ADAM2 knockout mice show reduced olfactory bulb size, thinner rostral RMS, decreased neuroblast migration speed, and loss of directionality. A peptide mimicking the ADAM2 disintegrin loop phenocopies the KO, suggesting ADAM2 promotes migration through cell-cell interactions mediated by its disintegrin domain. | PMID:18380661 | The European journal of neuroscience |
| 2008 | Medium | Cyclic AMP (via membrane-permeable db-cAMP) causes a ~12-fold increase in lateral diffusion mobility of the ADAM1/ADAM2 (fertilin) complex within the guinea pig sperm plasma membrane, mimicking the mobilization observed during capacitation. This cAMP-induced mobilization is not observed in testicular sperm, indicating the responsiveness is acquired during epididymal maturation. | PMID:18667756 | Biology of reproduction |
| 2009 | Low | The cysteine-rich domain of Macaca fascicularis ADAM2 mediates protein-protein interactions, as demonstrated by Far-Western blot analysis, suggesting it contributes to formation of the fertilin complex. | PMID:19443142 | Animal reproduction science |
| 2009 | Medium | During in vitro capacitation, PCSK4-null sperm exhibit enhanced proteolytic processing of ADAM2 from a 46-kDa form to a 27-kDa form, and this processing is dependent on cholesterol efflux, linking membrane lipid changes during capacitation to ADAM2 proteolytic maturation. | PMID:19342015 | Fertility and sterility |
| 2010 | Medium | ADAM2 binds to mouse eggs via ITGB1-containing integrins; an anti-ITGB1 function-blocking antibody significantly inhibits ADAM2 binding. A novel integrin heterodimer ITGA9-ITGB7 (alpha9beta7) in RPMI 8866 cells functions as an ADAM2 binding partner, as demonstrated by anti-ITGA9 antibody and ITGB7 siRNA inhibition of cell adhesion to ADAM2. | PMID:21060781 | PloS one |
| 2015 | Low | The cytoplasmic domain of mouse ADAM2 may enable differential association with other ADAMs; monkey ADAM2 associates with chaperone proteins in testis; in humans, ADAM2 is expressed as a ~100 kDa protein in testis but is absent from sperm, unlike in mice and monkeys. | PMID:27341348 | PloS one |
| 2023 | Medium | In mouse lung cancer models, ADAM2 functions as an oncogene that restrains interferon and TNF cytokine signaling, causing reduced presentation of tumor-associated antigens; ADAM2 also restricts expression of immune checkpoint molecules PDL1, LAG3, TIGIT, and TIM3 in the tumor microenvironment, as shown by loss- and gain-of-function CRISPR experiments. | PMID:37258521 | Nature communications |

## Citations

- PMID:10713078
- PMID:11906941
- PMID:15194697
- PMID:16014818
- PMID:16407235
- PMID:17439939
- PMID:18380661
- PMID:18667756
- PMID:19342015
- PMID:19443142
- PMID:21060781
- PMID:27341348
- PMID:37258521
- PMID:7593287
- PMID:8161498
- PMID:9266484

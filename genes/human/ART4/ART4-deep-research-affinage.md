---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ART4
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9ULX3
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 17
citation_count: 16
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ART4 (human)

## Current model (mechanistic narrative)

ART4 (CD297/Dombrock glycoprotein) is a GPI-anchored erythrocyte cell-surface protein that carries the Dombrock blood group antigens and serves as an entry factor for malaria parasite invasion [PMID:16168396, PMID:16086795, PMID:34880413]. It is anchored via a GPI linkage, confirmed by loss of surface staining after PI-PLC treatment, and is expressed prominently on erythrocytes and weakly on monocytes, macrophages and endothelial cells [PMID:16168396], with monocyte expression inducible by LPS [PMID:11879200]. Although ART4 was cloned as a member of the mono-ADP-ribosyltransferase family, the human protein lacks enzymatic activity; the chicken orthologue retains an intact R-S-EXE active-site motif and arginine-specific transferase activity, demonstrating that mammalian inactivity stems from degeneration of this catalytic motif [PMID:9119374, PMID:18854029]. Proper folding and surface delivery depend on the FDDQY motif, where a single Phe62Ser substitution abolishes surface expression through loss of a critical aromatic interaction with His160 [PMID:17655578]. On erythrocytes, ART4 partitions into cholesterol-rich membrane microdomains clustered with CD55, is recruited to the Plasmodium falciparum entry site and internalized into the parasitophorous vacuole membrane, and its genetic loss reduces parasite invasion efficiency [PMID:34880413]. The yeast orthologue Rod1/Art4 is mechanistically unrelated to the human surface antigen function and instead acts as an α-arrestin trafficking adaptor that recruits the ubiquitin ligase Rsp5 to plasma membrane cargo, driving cargo ubiquitination and endocytic degradation under nutrient and stress control [PMID:22249293, PMID:24820415, PMID:35770973].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-1643685 Disease
- **partners:** RSP5, HXT6, STE2, BMH2, UBP2, UBP15, CD55
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | Medium | ART4 encodes a predicted GPI-anchored cell surface protein with signal peptide sequences characteristic of GPI anchorage, containing conserved motifs and amino acid residues consistent with mono-ADP-ribosyltransferase (mART) ancestry, though enzymatic activity was not directly demonstrated for the human protein at this time. | PMID:9119374 | Genomics |
| 2005 | High | ART4 (CD297) is anchored in the cell membrane via glycosylphosphatidylinositol (GPI) linkage, as confirmed by reduction of surface staining after PI-PLC treatment of transfected cells. ART4 is expressed prominently on erythrocytes and weakly on peripheral blood monocytes, splenic macrophages, umbilical vein endothelial cells, and the basophilic leukemia KU-812 cell line, but not on B- or T-lymphocytes. | PMID:16168396 | Cellular immunology |
| 2005 | Medium | ART4 is the carrier of the Dombrock blood group alloantigens (Do). No enzymatic ADP-ribosyltransferase activity on red blood cells has been demonstrated for human ART4. | PMID:16086795 | Transfusion |
| 2007 | High | A single Phe62Ser substitution in the FDDQY motif of ART4 abolishes cell surface expression of the Dombrock glycoprotein; transfection of mutant cDNA into HEK 293T cells showed no surface expression by flow cytometry and immunoblot, while protein modeling suggests Phe62 makes critical aromatic side-chain interactions with His160 necessary for proper folding. | PMID:17655578 | Transfusion |
| 2008 | High | The chicken orthologue of ART4, unlike all known mammalian ART4 orthologues, retains an intact R-S-EXE catalytic motif and displays arginine-specific mono-ADP-ribosyltransferase activity (apparent Km for etheno-NAD+ ~1.0 µM) when expressed as a GPI-anchored, highly glycosylated protein at the cell surface of C-33A cells. This demonstrates that the loss of enzymatic activity in mammalian ART4 is due to changes in the active-site R-S-EXE motif. | PMID:18854029 | BMC molecular biology |
| 2002 | Medium | ART4 mRNA is induced in human monocytes after 16 h stimulation with LPS, but is not expressed in unstimulated monocytes. Cell-surface ADP-ribosyltransferase activity on monocytes primarily modifies cysteine residues (label resistant to NH2OH but sensitive to HgCl2). | PMID:11879200 | The Biochemical journal |
| 2021 | High | ART4 is recruited to the site of Plasmodium falciparum parasite entry on erythrocytes and is then internalized into the newly formed parasitophorous vacuole membrane. Genetic knockout of ART4 in erythroid cell lines reduces P. falciparum invasion efficiency, establishing a functional role for ART4 in malaria parasite invasion. | PMID:34880413 | Communications biology |
| 2021 | Medium | ART4 localizes within cholesterol-rich erythrocyte membrane microdomains in the same cluster as CD55, as determined by membrane fractionation based on floating properties. | PMID:34880413 | Communications biology |
| 2012 | High | The yeast α-arrestin Rod1/Art4 is activated by glucose addition through dephosphorylation by the PP1 phosphatase Glc7/Reg1, which releases Rod1 from a phospho-dependent interaction with 14-3-3 proteins; dephosphorylated Rod1 is then ubiquitylated by Rsp5, and this ubiquitylation is required for Rod1-mediated endocytosis of glucose transporters (e.g., Jen1). | PMID:22249293 | The Journal of cell biology |
| 2014 | High | Yeast α-arrestin Rod1/Art4 recruits the ubiquitin ligase Rsp5 to the GPCR Ste2 via PPXY motifs in its C-terminal region, promoting ubiquitinylation and endocytosis of the receptor. Rod1 function in Ste2 down-regulation requires calcineurin-dependent dephosphorylation. | PMID:24820415 | Molecular and cellular biology |
| 2014 | High | Yeast Rod1/Art4 and Rog3/Art7 are required for 2-deoxyglucose-stimulated endocytosis and vacuolar degradation of glucose transporters Hxt1 and Hxt3. PPXY motif mutations in Rod1 that block Rsp5 binding abolish this trafficking. Snf1 kinase phosphorylates Rod1 in response to 2-DG, negatively regulating Rod1 function. | PMID:25547292 | Molecular and cellular biology |
| 2016 | High | Rod1/Art4 is phosphorylated at inhibitory sites by two stress-activated kinases, Snf1/AMPK and Ypk1/SGK1, both in vitro and in vivo, impairing its ability to promote Ste2 GPCR desensitization. Calcineurin (phosphatase 2B) dephosphorylates Rod1, activating it for Rsp5-mediated Ste2 ubiquitinylation and endocytosis. In the absence of phosphorylation, Rod1 can also promote adaptation independently of Rsp5 binding, via a third mechanism involving the mating pathway. | PMID:26920760 | Genetics |
| 2016 | Medium | Rod1/Art4 interacts with the high-affinity glucose transporter Hxt6 at the plasma membrane, as shown by co-immunoprecipitation and bimolecular fluorescence complementation (BiFC). The Rod1-Hxt6 complex at the plasma membrane is reduced by overexpression of SNF1 or BMH2, and is modulated by carbon source. The 14-3-3 protein Bmh2 and the Snf1 regulatory domain both interact with the N-terminal arrestin-like domain of Rod1 (amino acids 1-395). | PMID:27261460 | The Journal of biological chemistry |
| 2017 | High | Deubiquitinating enzymes Ubp2 and Ubp15 counteract Rsp5-mediated ubiquitination of the α-arrestin Art4/Rod1, preventing its hyperubiquitination and proteasomal degradation. Loss of both Ubp2 and Ubp15 causes Art4 instability and consequent defects in Hxt6 endocytosis. | PMID:28298493 | Molecular biology of the cell |
| 2016 | Medium | At the plasma membrane, yeast Chs3 is ubiquitinated at its N-terminus by Rsp5/Art4, and this ubiquitin mark enables recognition by the ESCRT machinery for vacuolar degradation and regulates retromer-mediated recycling. | PMID:27798229 | Molecular biology of the cell |
| 2019 | Medium | The yeast arsenite transporter Acr3 endocytic degradation depends on the α-arrestin Art4/Rod1 (and Art3/Aly2), which enable recruitment of Rsp5 to Acr3 for its polyubiquitination via K63-linked ubiquitin chains at multiple lysine residues. | PMID:30776335 | Biochimica et biophysica acta. Biomembranes |
| 2022 | High | Art4/Rod1 undergoes K63-linked di-ubiquitination by the E3 ligase Rsp5. This K63 di-ubiquitin modification is protected from cleavage by Ubp2 via the HECT domain exosite of Rsp5. The K63 di-ubiquitin on Art4 enhances Rsp5 plasma membrane recruitment for cargo ubiquitination. | PMID:35770973 | eLife |

## Citations

- PMID:11879200
- PMID:16086795
- PMID:16168396
- PMID:17655578
- PMID:18854029
- PMID:22249293
- PMID:24820415
- PMID:25547292
- PMID:26920760
- PMID:27261460
- PMID:27798229
- PMID:28298493
- PMID:30776335
- PMID:34880413
- PMID:35770973
- PMID:9119374

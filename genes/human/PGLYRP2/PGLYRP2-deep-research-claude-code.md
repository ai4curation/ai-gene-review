---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:13:10.943934'
end_time: '2026-12-24T23:16:44.167277'
duration_seconds: 213.22
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: PGLYRP2
  gene_symbol: PGLYRP2
  uniprot_accession: Q96PD5
  protein_description: 'RecName: Full=N-acetylmuramoyl-L-alanine amidase; EC=3.5.1.28;
    AltName: Full=Peptidoglycan recognition protein 2; AltName: Full=Peptidoglycan
    recognition protein long; Short=PGRP-L; Flags: Precursor;'
  gene_info: Name=PGLYRP2; Synonyms=PGLYRPL, PGRPL; ORFNames=UNQ3103/PRO10102;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the N-acetylmuramoyl-L-alanine amidase 2 family.
  protein_domains: Amidase/PGRP_sf. (IPR036505); Amidase_domain. (IPR002502); PGRP.
    (IPR015510); PGRP_domain_met/bac. (IPR006619); Amidase_2 (PF01510)
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-haiku-5-5
  - claude-opus-5-6
  web_search_requests: 15
  num_turns: 37
  total_cost_usd: 1.799666395
  session_id: 35929905-95dd-4ef5-b7c6-53f8bb513c31
  stop_reason: end_turn
  permission_denials: 8
  denied_tools:
  - Bash
  - Write
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 24
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q96PD5
- **Protein Description:** RecName: Full=N-acetylmuramoyl-L-alanine amidase; EC=3.5.1.28; AltName: Full=Peptidoglycan recognition protein 2; AltName: Full=Peptidoglycan recognition protein long; Short=PGRP-L; Flags: Precursor;
- **Gene Information:** Name=PGLYRP2; Synonyms=PGLYRPL, PGRPL; ORFNames=UNQ3103/PRO10102;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the N-acetylmuramoyl-L-alanine amidase 2 family.
- **Key Domains:** Amidase/PGRP_sf. (IPR036505); Amidase_domain. (IPR002502); PGRP. (IPR015510); PGRP_domain_met/bac. (IPR006619); Amidase_2 (PF01510)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "PGLYRP2" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'PGLYRP2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **PGLYRP2** (gene ID: PGLYRP2, UniProt: Q96PD5) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I've covered the core biochemistry; next I'm running a few targeted searches on in vivo phenotypes, the 2024–2025 papers, structure and localization, then writing the report.

# PGLYRP2 (UniProt Q96PD5, human): functional research report

## Summary

- **Identity:** PGLYRP2 (PGRP-L) is a secreted, Zn²⁺-dependent N-acetylmuramoyl-L-alanine amidase (EC 3.5.1.28), made mainly by hepatocytes and circulating in plasma.
- **Reaction:** it cuts the amide bond between N-acetylmuramic acid (MurNAc) and L-alanine in bacterial peptidoglycan, separating the stem peptide from the sugar.
- **Specificity:** it needs at least a MurNAc-tripeptide. Muramyl dipeptide (MDP) is not a substrate.
- **Role:** the best-supported role is extracellular breakdown of peptidoglycan fragments, which removes NOD2-activating structure. It has no direct bacteriolytic activity.
- **Complication:** mouse phenotypes are not uniformly anti-inflammatory. *Pglyrp2* loss worsens some models and protects against peptidoglycan-induced arthritis.
- **Less settled:** recent papers propose non-enzymatic roles (nuclear HBV DNA binding, CCL5 promoter binding, NOD2 ligand). I found no independent replication of these.

**Evidence access.** PubMed, PMC and Nature pages mostly blocked automated retrieval. I read four abstracts and most of the results of one full paper (Li et al. 2025) from local copies. Claims marked † rest on search-result excerpts of the abstract or paper, not on a full reading.

## 1. Identity check

The symbol, organism and family all match the target.

- The 2001 cloning paper describes human PGRP-L as a 576-residue protein encoded on chromosome 19 [1]. UniProt Q96PD5 is also 576 residues.
- The 2003 enzymology paper names human PGRP-L as an N-acetylmuramoyl-L-alanine amidase [2].
- Serum amidase and liver PGLYRP2 were shown to be the same protein, by mass, gel mobility and antibody reactivity [3]†.

Older names in the literature include PGRP-L, PGLYRPL, TagL (mouse) and NAMLAA (the serum enzyme).

## 2. Enzymatic function

### Reaction and substrate specificity

Wang et al. (2003) showed that human PGRP-L is a Zn²⁺-dependent amidase that "hydrolyzes the amide bond between MurNAc and l-Ala of bacterial PGN" [2]. The other three human family members (PGLYRP1, 3 and 4) lack this activity [2].

| Substrate | Cleaved? | Source |
|---|---|---|
| Polymeric peptidoglycan | Yes | [2] |
| MurNAc-tripeptide | Yes (minimum fragment) | [2] |
| MurNAc-L-Ala-γ-D-Glu-meso-DAP | Yes; called the "main substrate" of the serum enzyme | [4] |
| Disaccharide tetrapeptide and pentapeptide | Yes, good substrates | [5]† |
| Anhydro-disaccharide tetrapeptide | Yes, good substrate | [5]† |
| Muramyl dipeptide (MDP) | No | [5]† |
| Disaccharide dipeptide | No | [5]† |

Two independent lines, the recombinant protein and the purified plasma enzyme, therefore agree that a stem of about three residues is required.

This matters for pathway interpretation. PGLYRP2 cannot be described as degrading free MDP. It can prevent larger fragments from presenting or yielding the MDP motif that NOD2 recognises.

An early study of partially purified human and mouse serum enzyme reported maximal activity at pH 9.0 and a Mg²⁺ requirement [6]†. This sits awkwardly with the later Zn²⁺ assignment and probably reflects assay conditions or a crude preparation. I found no reliable Km or kcat value.

### Catalytic residues

The Zn²⁺-binding residues conserved with T7 amidase, plus Cys419, are required for activity [2]. UniProt residue annotations add detail:

| Residue | Role or mutant effect |
|---|---|
| His410, His522, Cys530 | Zn²⁺ ligands, assigned by similarity |
| Cys530 | C530S abolishes activity |
| Tyr447 | Y447A abolishes activity |
| Cys419 | C419A abolishes activity; disulfide with Cys425 |
| Trp442 | W442A reduces activity |
| His411, His436 | Alanine mutants have no effect |

- **His411 versus His410.** Some secondary sources list His411 as a key residue. UniProt records no effect for H411A and assigns the zinc ligand to His410.
- **Disulfide numbering.** The 2005 paper reports the disulfide as C398–C404 [3]†. That is mature-protein numbering. Adding the 21-residue signal peptide gives C419–C425.
- **Not sufficient alone.** Introducing the "active" residues into PGLYRP1 did not make it an amidase [2], so other structural features contribute.

### Domain requirements

The C-terminal PGRP/Amidase_2 domain (residues 406–532) is "required and sufficient" for activity. A Δ1–343 deletion mutant is active, but less so than the full-length protein [2]. The function of the long N-terminal region is not established.

## 3. Not a directly lytic protein

PGRP-L "has no direct bacteriolytic activity" [2]. A family review likewise separates PGLYRP2, the amidase, from the bactericidal PGLYRP1, 3 and 4 [7]†.

One 2016 study reported activity of recombinant PGLYRP1, 2 and 4 against *B. subtilis* and *E. coli*. Effects on *Chlamydia trachomatis* needed roughly 20-fold higher concentrations [8]†. The two findings can coexist, since growth inhibition is not the same as lysis, but physiological relevance is unproven.

Direct binding is supported: all four human PGRPs bind peptidoglycan and Gram-positive bacteria [1].

## 4. Localization and expression

### Extracellular, in plasma

This is the best-supported site of action.

- The enzyme was purified to homogeneity from human serum [4] and separately from plasma [5]†.
- N-terminal sequencing of the serum protein starts at residue 22, consistent with signal peptide cleavage (UniProt, citing [4]).
- It is N-glycosylated with sialylated complex-type glycans [4], as expected for a secreted liver glycoprotein.
- It runs at about 74 kDa denatured and 135 kDa native, suggesting a dimer [4].

A plasma concentration of 100–200 µg/mL is quoted in secondary sources. I could not verify it against the primary paper.

### Membrane: weakly supported

The 2001 paper inferred two transmembrane domains from sequence prediction [1]. A cleaved N-terminal signal peptide and a soluble serum form argue against an integral membrane protein. A later review states that all mammalian PGRPs are secreted [9]†.

### Nuclear: contested

Two studies report nuclear PGLYRP2 in hepatocytes or liver tumour cells [10, 11]. This is unusual for a protein with a cleaved signal peptide. Much of the mechanistic work used overexpressed protein, although Li et al. also report interactions of the endogenous protein in liver tissue [11]. How a secretory protein would reach the nucleus is not explained.

### Tissue expression and regulation

- **Liver:** the major site, with constitutive expression [1, 3†]. Hepatocyte expression uses the proximal promoter with c-Jun and ATF2 [12]†.
- **Keratinocytes:** not expressed at rest, but strongly induced by bacteria through p38 MAPK, independently of TLR2 and TLR4 [13]†. Induction uses the distal promoter with NF-κB and Sp1 [12]†.
- **Oral epithelium:** induced by IL-36γ through IRAK1 and p38, but not by IL-17 or IL-22. *P. gingivalis* gingipains antagonise expression [14]†.
- **Granulocytes:** the amidase was detected in granulocytes but not monocytes [5]†.

## 5. Pathway role

### Core model: control of peptidoglycan signalling

NOD2 detects a MurNAc-L-Ala-D-isoGln motif. Cutting the MurNAc–L-Ala bond destroys that motif, which is the proposed basis for lowering peptidoglycan's inflammatory activity.

The clearest recent human evidence is McCausland et al. (2025) [15]†:

- Human amidase activity "abrogates the NOD2-dependent response" to peptidoglycan from lysed *Borrelia burgdorferi*.
- That activity is low in joint fluid relative to serum. The authors suggest this could influence where peptidoglycan-driven inflammation occurs.

UniProt summarises the role cautiously, saying the protein "may play a scavenger role".

NOD1 is a less certain case. Its ligands centre on the DAP-containing stem peptide, which amidase cleavage releases and does not destroy. A blanket claim that PGLYRP2 inactivates NOD1 ligands should be treated with caution (my inference).

### In vivo evidence from mice

| Model | Effect of *Pglyrp2* loss | Direction | Source |
|---|---|---|---|
| Peptidoglycan-induced arthritis | Resistant | Pro-inflammatory role | [16]† |
| DSS colitis | More severe; transferable by stool | Protective role | [17]† |
| TPA psoriasis-like skin inflammation | More severe; fewer Treg, more Th17 | Protective role | [18]† |
| *S. pneumoniae* lung infection | Higher bacterial load, lower lung cytokines | Supports host defence | [19]† |
| Social behaviour | Increased sociability, stronger in males | Developmental effect | [20]† |

In the arthritis model, peptidoglycan activates Nod2, which induces local PGLYRP2, which then raises chemokine production [16]†. This contradicts a purely anti-inflammatory view. Possible explanations include context, local versus serum enzyme, and non-enzymatic activity.

These phenotypes show the gene matters but do not show that amidase activity is responsible. That would need a catalytically dead knock-in, and I found none.

## 6. Recent developments (2020–2025)

**Hepatitis B virus (2025).** Li et al. report that PGLYRP2 binds HBV cccDNA and promoter DNA [11].
- Residues 209–377 bind the DNA, and a disordered region (164–208) drives condensate formation.
- The PGRP domain binds assembled viral capsid, which is then secreted in complex with PGLYRP2.
- *Pglyrp2*⁻/⁻ mice cleared HBV DNA more slowly, and human PGLYRP2 restored control.
- Caveats: the condensate data come from purified DsRed-tagged fragments, and several cell assays use overexpression.

**Coronary artery disease (2024).** Basu et al. report higher plasma PGLYRP2 in patients, correlating with severity. They propose that its N-terminal domain binds NOD2 and activates RIP2–NF-κB in macrophages [21]†. This is opposite in direction to the scavenger model. It also requires an extracellular protein to reach a cytosolic receptor.

**Hepatocellular carcinoma (2020).** PGLYRP2 is silenced by DNMT3A-mediated promoter methylation, and low expression tracks with poor prognosis. The protein was reported to bind the *CCL5* promoter and increase CCL5 [10]†.

**Biomarkers and variants.** PGLYRP2 appears in many plasma proteomics studies, including tuberculosis, lupus and rheumatoid arthritis. For an abundant liver plasma protein, such changes may reflect hepatic output and not a specific mechanism. The common variant M270K (rs892145) has been associated with Parkinson's disease and reduced HBV DNA binding in one study [11]. It lies outside the catalytic domain.

I found no approved therapy or established clinical test based on PGLYRP2.

## 7. Evolution and structure

- Amidase function is conserved in prokaryotes, insects and mammals [2]. Amidase PGRPs are considered evolutionarily older than the mammalian bactericidal ones [7]†.
- In the PANTHER 19.0 family alignment, PGLYRP2 retains the full zinc triad (H410, H522, C530).
- Zebrafish co-orthologs with experimental amidase annotation share about 48–49% identity over the aligned region.
- I did not find an experimental structure of human PGLYRP2. UniProt lists only a predicted model.

## 8. Confidence and annotation implications

| Claim | Confidence | Basis |
|---|---|---|
| N-acetylmuramoyl-L-alanine amidase activity | Very high | Recombinant enzyme, mutants, purified serum enzyme |
| Zn²⁺ dependence | High | Biochemistry, mutants, conservation |
| Secreted, extracellular/plasma | Very high | Purification, N-terminal sequencing |
| Peptidoglycan binding | High | Direct binding, substrate turnover |
| Peptidoglycan catabolism | High | Follows from the reaction |
| Dampening of NOD2 signalling | Moderate to high | Human enzyme data; mixed mouse results |
| Direct bactericidal function | Low | Conflicting reports |
| Integral membrane protein | Low | Prediction only, contradicted by the soluble form |
| Nuclear DNA binding, condensate scaffold | Low to moderate | One main study for HBV |
| Secreted PGLYRP2 as a NOD2 ligand | Low | Single study |

Points for GO curation:

- **Core terms:** GO:0008745 (amidase activity), GO:0009253 (peptidoglycan catabolic process) and GO:0005576 (extracellular region) best capture the function.
- **GO:0001519 (peptide amidation) looks wrong.** The enzyme hydrolyses an amide bond and does not add an amide group to a peptide. The cited paper [4] describes the amidase, so the term may come from confusing "amidase" with "amidation".
- **GO:0016020 (membrane)** traces to a 2001 sequence prediction.
- **GO:0016019 (peptidoglycan immune receptor activity)** deserves scrutiny. Binding is shown, but the cited abstract does not demonstrate signal transduction. The full text should be read before any change.
- **GO:0140693 (condensate scaffold activity)** rests on the HBV study and is unlikely to be a core function.

## 9. Open questions

1. Do the mouse phenotypes depend on catalysis?
2. How does loss of PGLYRP2 change circulating peptidoglycan fragments in humans or mice?
3. What does the N-terminal region (residues 22–405) do?
4. Is there a true nuclear pool of endogenous PGLYRP2, and how does it get there?
5. Why does PGLYRP2 promote inflammation in arthritis but limit it in skin and gut?

## References

Items marked † were seen only as search excerpts.

1. Liu C et al. 2001. *J Biol Chem* 276:34686–94. [doi:10.1074/jbc.M105566200](https://doi.org/10.1074/jbc.M105566200). PMID 11461926 (abstract)
2. Wang ZM et al. 2003. *J Biol Chem* 278:49044–52. [doi:10.1074/jbc.M307758200](https://doi.org/10.1074/jbc.M307758200). PMID 14506276 (abstract)
3. † Zhang Y et al. 2005. *Biochim Biophys Acta* 1752:34–46. [Erasmus repository](https://repub.eur.nl/pub/66552). PMID 16054449
4. De Pauw P et al. 1995. *Protein Expr Purif* 6:371–8. [doi:10.1006/prep.1995.1049](https://doi.org/10.1006/prep.1995.1049). PMID 7663175 (abstract)
5. † Hoijer MA et al. 1996. *Biochim Biophys Acta*. [PubMed 8605233](https://pubmed.ncbi.nlm.nih.gov/8605233)
6. † Valinger Z et al. 1982. *Biochim Biophys Acta*. [PubMed 6120007](https://pubmed.ncbi.nlm.nih.gov/6120007/)
7. † Dziarski R, Gupta D. 2006. *Genome Biol* 7:232. [Article](https://genomebiology.biomedcentral.com/articles/10.1186/gb-2006-7-8-232). PMID 16930467
8. † Bobrovsky P et al. 2016. *Infect Immun*. [PMC4936355](https://pmc.ncbi.nlm.nih.gov/articles/PMC4936355); concentration detail from [ScienceDaily](https://www.sciencedaily.com/releases/2016/07/160728105621.htm)
9. † Dziarski R, Gupta D. 2006. Mammalian PGRPs: novel antibacterial proteins. *Cell Microbiol*. [PubMed 16819960](https://pubmed.ncbi.nlm.nih.gov/16819960/)
10. † Yang Z et al. 2020. *Hepatology*. [doi:10.1002/hep.30924](https://journals.lww.com/10.1002/hep.30924). PMID 31479523
11. Li Y et al. 2025. *J Clin Invest* 135(8):e188083. [doi:10.1172/JCI188083](https://doi.org/10.1172/JCI188083). PMID 39946201 (most of the results and part of the methods read; discussion not read)
12. † Li X et al. 2006. *J Biol Chem*. [PubMed 16714290](https://pubmed.ncbi.nlm.nih.gov/16714290/)
13. † Wang H et al. 2005. *Infect Immun*. [PMC1273900](https://pmc.ncbi.nlm.nih.gov/articles/PMC1273900). PMID 16239516
14. † Scholz GM et al. 2018. *Infect Immun*. [PMC6105881](https://pmc.ncbi.nlm.nih.gov/articles/PMC6105881). PMID 29914927
15. † McCausland JW et al. 2025 (7 July). *PLoS Pathog*. [PMC12279116](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12279116/). PMID 40623106
16. † Saha S et al. 2009. *Cell Host Microbe*. [PMC2671207](https://pmc.ncbi.nlm.nih.gov/articles/PMC2671207). PMID 19218085
17. † Saha S et al. 2010. *Cell Host Microbe*. [PubMed 20709292](https://pubmed.ncbi.nlm.nih.gov/20709292/). Stool-transfer finding also described in [PMC4699708](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4699708/)
18. † Park SY et al. 2011. *J Immunol*. [PMC3221838](https://pmc.ncbi.nlm.nih.gov/articles/PMC3221838). PMID 22048773
19. † Dabrowski AN et al. 2019. *Front Microbiol*. [PMC6389715](https://pmc.ncbi.nlm.nih.gov/articles/PMC6389715). PMID 30837960
20. † Arentsen T et al. 2017. *Mol Psychiatry*. [Article](https://www.nature.com/articles/mp2016182). PMID 27843150
21. † Basu P et al. 2024. *Atherosclerosis* 389:117436. [PubMed 38277990](https://www.pubmed.gov/38277990/)

**Databases:** UniProtKB [Q96PD5](https://www.uniprot.org/uniprotkb/Q96PD5) (entry version 193, 4 November 2026) and the PANTHER 19.0 family PTHR11022 extract, both read from local copies.

## Citations

1. https://doi.org/10.1074/jbc.M105566200
2. https://doi.org/10.1074/jbc.M307758200
3. https://repub.eur.nl/pub/66552
4. https://doi.org/10.1006/prep.1995.1049
5. https://pubmed.ncbi.nlm.nih.gov/8605233
6. https://pubmed.ncbi.nlm.nih.gov/6120007/
7. https://genomebiology.biomedcentral.com/articles/10.1186/gb-2006-7-8-232
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC4936355
9. https://www.sciencedaily.com/releases/2016/07/160728105621.htm
10. https://pubmed.ncbi.nlm.nih.gov/16819960/
11. https://journals.lww.com/10.1002/hep.30924
12. https://doi.org/10.1172/JCI188083
13. https://pubmed.ncbi.nlm.nih.gov/16714290/
14. https://pmc.ncbi.nlm.nih.gov/articles/PMC1273900
15. https://pmc.ncbi.nlm.nih.gov/articles/PMC6105881
16. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12279116/
17. https://pmc.ncbi.nlm.nih.gov/articles/PMC2671207
18. https://pubmed.ncbi.nlm.nih.gov/20709292/
19. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4699708/
20. https://pmc.ncbi.nlm.nih.gov/articles/PMC3221838
21. https://pmc.ncbi.nlm.nih.gov/articles/PMC6389715
22. https://www.nature.com/articles/mp2016182
23. https://www.pubmed.gov/38277990/
24. https://www.uniprot.org/uniprotkb/Q96PD5
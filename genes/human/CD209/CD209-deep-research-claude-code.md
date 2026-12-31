---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:12:10.805717'
end_time: '2026-12-24T23:15:01.031155'
duration_seconds: 170.23
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: CD209
  gene_symbol: CD209
  uniprot_accession: Q9NNX6
  protein_description: 'RecName: Full=CD209 antigen {ECO:0000305}; AltName: Full=C-type
    lectin domain family 4 member L; AltName: Full=Dendritic cell-specific ICAM-3-grabbing
    non-integrin 1 {ECO:0000305|PubMed:11257134}; Short=DC-SIGN {ECO:0000303|PubMed:10975799};
    Short=DC-SIGN1 {ECO:0000303|PubMed:11337487}; AltName: CD_antigen=CD209 {ECO:0000303|PubMed:12682107};'
  gene_info: Name=CD209 {ECO:0000312|HGNC:HGNC:1641}; Synonyms=CLEC4L;
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: C-type_lectin-like. (IPR001304); C-type_lectin-like/link_sf. (IPR016186);
    C-type_lectin/snaclec_domain. (IPR050111); C-type_lectin_CS. (IPR018378); CD209-like_CTLD.
    (IPR033989)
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
  web_search_requests: 18
  num_turns: 47
  total_cost_usd: 1.8804891000000001
  session_id: 276c8eb2-49d8-4e58-880a-1da3bf86da07
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 49
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9NNX6
- **Protein Description:** RecName: Full=CD209 antigen {ECO:0000305}; AltName: Full=C-type lectin domain family 4 member L; AltName: Full=Dendritic cell-specific ICAM-3-grabbing non-integrin 1 {ECO:0000305|PubMed:11257134}; Short=DC-SIGN {ECO:0000303|PubMed:10975799}; Short=DC-SIGN1 {ECO:0000303|PubMed:11337487}; AltName: CD_antigen=CD209 {ECO:0000303|PubMed:12682107};
- **Gene Information:** Name=CD209 {ECO:0000312|HGNC:HGNC:1641}; Synonyms=CLEC4L;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** C-type_lectin-like. (IPR001304); C-type_lectin-like/link_sf. (IPR016186); C-type_lectin/snaclec_domain. (IPR050111); C-type_lectin_CS. (IPR018378); CD209-like_CTLD. (IPR033989)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "CD209" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'CD209' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **CD209** (gene ID: CD209, UniProt: Q9NNX6) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I've got the core structure, adhesion, uptake and signalling evidence; next I'm running a last round of searches on recent work and open disputes, then I'll write the report.

# CD209 (DC-SIGN) in human: functional annotation report

**Target:** UniProt [Q9NNX6](https://www.uniprot.org/uniprotkb/Q9NNX6/entry), *Homo sapiens*, HGNC:1641, 404 aa, synonym CLEC4L.

## 1. Identity check

The symbol, organism and domains all match the literature on DC-SIGN (dendritic cell-specific ICAM-3-grabbing non-integrin). Three naming hazards matter:

- **CLEC4M (L-SIGN, DC-SIGNR, DC-SIGN2, CD209L)** is a separate neighbouring gene. It shares about 77% amino acid identity with DC-SIGN [1]. Both genes cluster with CD23 on 19p13.3 [2].
- **Mouse has several CD209 homologues, not one equivalent gene.** Mouse results need care when transferred to human (section 7).
- **DCAL-1** is a different dendritic cell lectin, encoded on chromosome 12 [3]. It appears to be behind a questionable GO annotation (section 8).

**Evidence depth.** I read the abstracts, and in some cases parts of the full text, of papers cached in the project repository. For other papers I relied on search summaries or database records; these are marked † in the reference list. Two searches on viral attachment and one on vaccine targeting returned no results, so coverage of recent work in those areas is limited.

## 2. Summary

CD209 is not an enzyme or a transporter. It is a **calcium-dependent, glycan-binding cell-surface receptor** of myeloid cells. It is a tetrameric type II membrane protein that binds high-mannose and fucose-containing (Lewis-type) glycans.

That one binding activity supports three core roles:

1. **Pathogen recognition and antigen uptake.** It captures glycosylated microbes and antigens, internalises them, and feeds them into MHC class II presentation.
2. **Cell adhesion.** It binds glycans on ICAM-3 (T cells), ICAM-2 (endothelium), and CEACAM1 and Mac-1 (neutrophils).
3. **Signal modulation.** It adjusts cytokine output triggered by Toll-like receptors (TLRs), through Raf-1 or LSP1 depending on the sugar.

Many viruses exploit the receptor for attachment. That is best viewed as pathogen subversion, not evolved function.

## 3. Molecular function

### 3.1 Domain architecture

| Region (UniProt numbering) | Feature | Role |
|---|---|---|
| 1–37 | Cytoplasmic tail | Endocytosis signals at 14–15 (LL), 16–18 and 31–34 |
| 38–58 | Transmembrane signal-anchor | Type II topology |
| 96–257 | Neck, seven approximate 23-residue repeats | Oligomerisation |
| 263–378 | C-type lectin domain (CRD) | Ca²⁺-dependent sugar binding |

Source: UniProt [4].

### 3.2 Glycan recognition

- **Structure.** Crystal structures of the DC-SIGN and DC-SIGNR CRDs with bound oligosaccharide, together with binding studies, show selective recognition of high-mannose oligosaccharides [5]†. PDB entry 1K9I is the DC-SIGN complex with GlcNAc2Man3 at 2.50 Å [6]†.
- **Two Ca²⁺ ions.** One supports tertiary structure and the other coordinates the ligand [7].
- **Specificity motif.** The CRD carries an EPN (Glu-Pro-Asn) motif, which is associated with mannose-type specificity [8]†. The repository's PANTHER alignment places it at E347-P348-N349. The galactose-type receptor ASGR1 has QPD at the same positions [9]. This independently supports mannose-type rather than galactose-type binding.
- **Mutagenesis.** Substitutions at D320, E324, E347, N349, N350, D355, N365 or D366 each abolish binding to ICAM-3 and HIV-1 gp120 [4,10].
- **Difference from the paralogue.** Glycan array, structural and mutagenesis data show that both receptors bind high-mannose glycans, but only DC-SIGN binds blood group antigens, including those on microbes [11]†.

### 3.3 Avidity from tetramerisation

The extracellular domain is a tetramer stabilised by an α-helical stalk [12]†. Multivalency matters functionally:

- Distant monomeric CRDs showed no detectable binding to hepatitis C virus E2.
- Closely seeded CRDs bound with Kd = 48 nM.
- The oligomeric extracellular domain bound with Kd = 30 nM [13].

A full experimental structure of the tetramer was described as lacking in the older review literature [14]†. I did not find one in my searches, though they were not exhaustive.

## 4. Cellular location and expression

### 4.1 Where it acts

- **Plasma membrane, external face.** This is the main site of ligand binding.
- **Membrane microdomains.** On monocyte-derived dendritic cells, DC-SIGN forms clusters averaging 200 nm in diameter that reside in lipid rafts. This organisation is important for binding and internalising virus particles [15].
- **Endosomal system.** DC-SIGN is described as a recycling receptor that releases ligand at endosomal pH. DC-SIGNR does neither [11]†.
- **Soluble forms.** Alternative splicing is predicted to generate both membrane-bound and soluble isoforms [2]. UniProt lists 12 isoforms, with isoforms 6–12 labelled secreted by curator inference [4]. The function of soluble protein is not established by the sources I reviewed.

### 4.2 Which cells express it

- **Dendritic cells.** It is abundant on dendritic cells in vitro and in vivo [16]. It is also reported on blood precursors and on immature and mature cells in peripheral and lymphoid tissue [17].
- **Placenta and blood.** Immunostaining shows it on villous endothelial cells and CCR5-positive macrophage-like cells. mRNA is found in THP-1 cells and peripheral blood mononuclear cells [2].
- **Macrophages.** "Dendritic cell-specific" is now misleading. In normal human skin, CD209 was reported to be more abundant on macrophages than on dendritic cells [18]†. M-CSF induces it on anti-inflammatory macrophages, dependent on JNK and STAT3 [19]†. IL-4 also induces it in monocytes [19]†.

## 5. Biological processes

### 5.1 Antigen capture and presentation

- DC-SIGN is rapidly internalised after binding soluble ligand, and the cargo is processed and presented to CD4⁺ T cells [20]†.
- Mutating the dileucine motif (LL14–15AA) causes loss of antigen internalisation [4,20].
- Independent support comes from antibody targeting. Anti-DC-SIGN antibodies were 10- to 1000-fold more potent than control antibodies at stimulating a specific human CD4⁺ T cell clone. They were rapidly internalised into intracellular vesicles [21].

CD209 therefore supplies cargo to the presentation pathway. It does not itself bind peptide for presentation.

### 5.2 Cell adhesion

| Partner | Cell | Reported outcome |
|---|---|---|
| ICAM-3 | Resting T cell | High-affinity, transient adhesion; anti-DC-SIGN antibodies inhibit dendritic cell-induced proliferation of resting T cells [16] |
| ICAM-2 | Endothelium | Tethering and rolling under shear flow; regulates chemokine-induced transmigration [17] |
| CEACAM1, Mac-1 | Neutrophil | Lewis X-dependent contact, needed for neutrophil–dendritic cell interaction [22,23] |
| BTN2A1 | Various | Binding depends on high-mannose glycosylation of BTN2A1 [24] |

The T cell proliferation result reflects stabilised cell contact. The authors "predict" that DC-SIGN enables T cell receptor engagement by stabilising that contact [16]. A soluble DC-SIGN fusion protein had no effect on CD4⁺ T cell proliferation in a separate study [3]. CD209 is thus better described as an adhesion receptor than as a classical costimulatory ligand.

### 5.3 Pathogen recognition

UniProt curates direct ligands or attachment roles for a wide range of microbes [4]:

- **Bacteria and parasites:** *Mycobacterium tuberculosis* ManLAM, *Helicobacter pylori* Lewis X lipopolysaccharide, *Klebsiella pneumoniae* lipopolysaccharide, *Leishmania* lipophosphoglycan, and *Schistosoma mansoni* egg antigens.
- **Viruses:** HIV-1 and HIV-2, dengue, Ebola, Marburg, cytomegalovirus, hepatitis C, measles, West Nile, Japanese encephalitis, Lassa, respiratory syncytial virus and SARS-CoV, among others.

The outcome can favour the microbe. ManLAM binding to DC-SIGN blocks dendritic cell maturation and promotes IL-10 production, and blocking antibodies reverse this suppression [25]†.

## 6. Signalling pathways

CD209 mainly **modulates** signals from other receptors, particularly TLRs. The best-supported model comes largely from one research group, so independent replication carries extra weight.

### 6.1 Resting signalosome

In resting dendritic cells, DC-SIGN is associated with the scaffold LSP1, together with KSR1, CNKSR1 and Raf-1 [26]†.

### 6.2 Mannose branch (Raf-1 dependent)

1. Mannosylated ligands such as ManLAM recruit additional proteins that activate Raf-1 [26]†.
2. ManLAM activates Ras. Raf-1 is phosphorylated at S338, which involves p21-activated kinases and Rho GTPases, and at Y340/341, which involves Src-family kinases [27].
3. Raf-1 signalling leads to phosphorylation of NF-κB p65 at Ser276 and its acetylation. The intermediate step was described as unknown [28]†.
4. Acetylated p65 prolongs and increases *IL10* transcription. This occurs only after TLR-induced NF-κB activation [28]†.

LYN and SYK co-precipitate with DC-SIGN from lipid rafts, suggesting they take part in proximal signalling [27].

### 6.3 Fucose branch (LSP1 dependent, Raf-1 independent)

1. Fucosylated ligands cause KSR1, CNKSR1 and Raf-1 to dissociate, while LSP1 remains [26]†.
2. With concurrent TLR signalling, MK2 phosphorylates LSP1, which recruits IKKε and CYLD [29]†.
3. IKKε inhibits CYLD, allowing Bcl3 to accumulate in the nucleus [29]†.
4. The result is lower pro-inflammatory cytokines, higher IL-10 and TH2-attracting chemokines, and a TH2-skewed response [29]†.

### 6.4 Other reported outputs

- The tick salivary protein Salp15 binds DC-SIGN and activates Raf-1 and MEK. This destabilises *IL6* and *TNF* mRNA and impairs nucleosome remodelling at the IL-12p35 promoter [30].
- Respiratory syncytial virus glycoprotein G induces ERK1/2 phosphorylation through DC-SIGN and L-SIGN [31].
- A C1q–gC1qR–DC-SIGN complex has been described on immature dendritic cells [4].

## 7. Points of dispute

- **HIV-1 trans-infection versus degradation.** DC-SIGN binding classically leads to transfer of virus to T cells without dendritic cell infection [32]†. However, virus displaying only oligomannose glycans showed enhanced capture but *reduced* trans-infection, because degradation increased [33]†. Whether endocytosis is needed for transfer is also contested [32]†.
- **Sialylated IgG.** Mouse work proposed DC-SIGN as a receptor for anti-inflammatory sialylated IgG Fc. Later studies found that neither recombinant Fc nor sialylated Fc bound the DC-SIGN tetramer [34]†. A 2019 study found no evidence that DC-SIGN is a bona fide human IgG receptor [35]†. I would not annotate this function.
- **Mouse models.** Among mouse homologues, only SIGNR3 was found to share binding to both high-mannose and fucose-terminated glycans, together with endocytosis [36]†.
- **Genetic association.** The promoter variant −336 (rs4804803) has been linked to dengue severity and tuberculosis. Tuberculosis studies disagree on which allele is protective [37]†. This does not define molecular function.

## 8. Implications for GO annotation

These are suggestions based on the current GOA rows and the evidence above.

**Well supported as core**

- D-mannose binding or a broader carbohydrate-binding term. Fucose-containing ligands are also bound.
- Pattern recognition receptor activity.
- Cell adhesion receptor activity.
- Leukocyte cell-cell adhesion.
- External side of plasma membrane, and membrane raft.
- Endocytic antigen uptake, with endosome membrane as a trafficking location.

**Needs scrutiny**

| Annotation | Concern |
|---|---|
| B cell adhesion, positive regulation of T cell proliferation, and plasma membrane (IDA, PMID:12421943) | The abstract is about **DCAL-1**. CD209 fusion protein was the *negative control* and had no effect on CD4⁺ T cell proliferation [3]. The proliferation row is contradicted by the abstract. The other two appear to describe DCAL-1, but I saw only the abstract. |
| Peptide antigen binding (NAS, PMID:11337487) | CD209 binds glycans. I found no evidence of peptide-antigen binding in the MHC sense. |
| Viral genome replication (NAS, same paper) | The receptor aids attachment and transfer, not genome replication. |
| Immature T cell proliferation (PMID:10721994) | The assay concerned *resting* T cells, and the effect is indirect, through adhesion [16]. |
| Virus receptor activity | Experimentally supported in cell assays, for example with Lassa [38] and Japanese encephalitis virus [1]. It is best treated as non-core, because it reflects pathogen exploitation. |

**Phylogenetic note.** The D-mannose binding IBA sits at a recent eutherian node, and all five seeds are mouse orthologues with 72% identity for the nearest. The pattern recognition receptor IBA sits near the family root, and its five seeds are all paralogues in a clade that excludes CD209 [9]. That term is still well supported, but by direct literature on CD209 more than by the tree.

## 9. Recent developments

- **SARS-CoV-2 (2021).** CD209 and CD209L bound the spike receptor-binding domain and were reported to mediate entry in human cells. Most of the tissue and endothelial evidence concerned CD209L [39].
- **Follicular lymphoma (2015–2025).** Tumour B cells carry unusual oligomannose glycans on surface immunoglobulin. DC-SIGN on M2 macrophages triggers adhesion and B cell receptor activation [40]†. A 2025 study reports increased adhesion to VCAM-1 and a survival advantage, both lost when the interaction is blocked [41]†. I accessed it as a preprint; Nature Index lists a *Blood* version.
- **Tumour-associated macrophages (2025).** DC-SIGN⁺ macrophages in colorectal cancer were linked to immune evasion through BCL-3-mediated PD-L1 expression [42]†. This is notable because Bcl3 is also the endpoint of the fucose branch.
- **Transplant tolerance (2015, mouse).** IL-10 production by DC-SIGN⁺ macrophages required both fucosylated ligand and TLR4 signalling [43]†. This is consistent with the co-signalling model in vivo.
- **Ligand chemistry (2023–2025).** Multivalent rod-core dendrimers have been designed to span two binding sites of the tetramer [44]†, and aryl α-L-fucosides have been tested as ligands [45]†.

My searches found few 2023–2024 mechanistic studies, so most functional claims here rest on work from 2000–2014.

## 10. Confidence and open questions

| Claim | Confidence |
|---|---|
| Ca²⁺-dependent binding of mannose and fucose-type glycans | High: structures, mutagenesis, arrays |
| Tetramer-based avidity | High |
| Endocytosis for MHC class II presentation | High |
| Adhesion to ICAM-2 and ICAM-3 | Moderate to high: strong initial studies, mostly one group |
| Raf-1 and LSP1 signalling branches | Moderate: detailed, but concentrated in one group |
| Function of soluble isoforms | Low |
| Receptor for sialylated IgG | Not supported in human |

**Open questions**

- How does binding of mannose versus fucose produce different signalosome changes? A conformational change has been proposed but not demonstrated [26]†.
- What do soluble isoforms do in vivo?
- How do functions differ between dendritic cells and tissue macrophages?

## References

† = drawn from a search summary, partial abstract or database citation; I did not read the paper itself.

1. Shimojima M et al. *Arch Virol* 2014. [PMID:24623090](https://pubmed.ncbi.nlm.nih.gov/24623090/)
2. Mummidi S et al. *J Biol Chem* 2001. [PMID:11337487](https://pubmed.ncbi.nlm.nih.gov/11337487/)
3. Ryan EJ et al. *J Immunol* 2002 (abstract only). [PMID:12421943](https://pubmed.ncbi.nlm.nih.gov/12421943/)
4. UniProt Q9NNX6, entry version 211, 4 Nov 2026. [Link](https://www.uniprot.org/uniprotkb/Q9NNX6/entry)
5. Feinberg H et al. *Science* 2001;294:2163–2166.† [DOI](https://doi.org/10.1126/science.1066371)
6. RCSB PDB 1K9I.† [Link](https://rcsb.org/structure/1k9i)
7. Reactome R-HSA-5621615, CD209 binds ICAM3. [Link](https://reactome.org/content/detail/R-HSA-5621615)
8. Review of DC-SIGN and immunoregulation.† [PMC7127357](https://pmc.ncbi.nlm.nih.gov/articles/PMC7127357) (the search summary pooled several reviews, so confirm the source of the EPN statement)
9. Project file `genes/human/CD209/CD209-phylo.yaml` (PANTHER 19.0, PTHR22802).
10. Geijtenbeek TB et al. *J Biol Chem* 2002; mutagenesis data taken from UniProt.† [PMID:11799126](https://pubmed.ncbi.nlm.nih.gov/11799126/)
11. Guo Y et al. *Nat Struct Mol Biol* 2004;11:591–598.† [PMID:15195147](https://pubmed.ncbi.nlm.nih.gov/15195147/)
12. Mitchell DA et al. *J Biol Chem* 2001.† [PMID:11384997](https://pubmed.ncbi.nlm.nih.gov/11384997/)
13. Lozach PY et al. *J Biol Chem* 2003;278:20358–20366. [PMID:12609975](https://pubmed.ncbi.nlm.nih.gov/12609975/)
14. DC-SIGN tetramer structural literature.† [PMC2755846](https://pmc.ncbi.nlm.nih.gov/articles/PMC2755846)
15. Cambi A et al. *J Cell Biol* 2004;164:145–155. [PMID:14709546](https://pubmed.ncbi.nlm.nih.gov/14709546/)
16. Geijtenbeek TB et al. *Cell* 2000;100:575–585. [PMID:10721994](https://pubmed.ncbi.nlm.nih.gov/10721994/)
17. Geijtenbeek TB et al. *Nat Immunol* 2000;1:353–357. [PMID:11017109](https://pubmed.ncbi.nlm.nih.gov/11017109/)
18. Human skin macrophage studies.† [PMC1957542](https://pmc.ncbi.nlm.nih.gov/articles/PMC1957542), [PMC2553280](https://pmc.ncbi.nlm.nih.gov/articles/PMC2553280) (the search summary did not state which paper made which claim)
19. Dominguez-Soto A et al. and related work on DC-SIGN induction.† Article link not confirmed; from the same search results as reference 18.
20. Engering A et al. *J Immunol* 2002;168:2118–2126.† [PMID:11859097](https://pubmed.ncbi.nlm.nih.gov/11859097/)
21. Schjetne KW et al. *Int Immunol* 2002;14:1423–1430. [PMID:12456590](https://pubmed.ncbi.nlm.nih.gov/12456590/)
22. van Gisbergen KP et al. *FEBS Lett* 2005;579:6159–6168. [PMID:16246332](https://pubmed.ncbi.nlm.nih.gov/16246332/)
23. CEACAM1 fucosylation by fucosyltransferase IX and DC-SIGN binding. [PMID:16282604](https://pubmed.ncbi.nlm.nih.gov/16282604/)
24. Reactome R-HSA-8851018, BTN2A1 binds DC-SIGN. [Link](https://reactome.org/content/detail/R-HSA-8851018)
25. Geijtenbeek TB et al. *J Exp Med* 2003;197:7–17.† [PMC2193797](https://pmc.ncbi.nlm.nih.gov/articles/PMC2193797)
26. Gringhuis SI et al. *Nat Immunol* 2009;10:1081–1088.† [Link](https://www.nature.com/articles/ni.1778)
27. Reactome CD209 signalling events. [R-HSA-5621575](https://www.reactome.org/content/detail/R-HSA-5621575), [R-HSA-5624492](https://reactome.org/content/detail/R-HSA-5624492), [R-HSA-5624486](https://reactome.org/content/detail/R-HSA-5624486)
28. Gringhuis SI et al. *Immunity* 2007.† [PMID:17462920](https://pubmed.ncbi.nlm.nih.gov/17462920/); the Ser276 step is from a review, [nri2569](https://www.nature.com/articles/nri2569/)
29. Gringhuis SI et al. *Nat Commun* 2014;5:3898.† [PMID:24867235](https://pubmed.ncbi.nlm.nih.gov/24867235/)
30. Hovius JW et al. *PLoS Pathog* 2008;4:e31. [PMID:18282094](https://pubmed.ncbi.nlm.nih.gov/18282094/)
31. Reactome R-HSA-9837376, citing Johnson et al. 2012. [Link](https://reactome.org/content/detail/R-HSA-9837376)
32. HIV-1 trans-infection literature.† [PMC3233575](https://pmc.ncbi.nlm.nih.gov/articles/PMC3233575), [PMC4356592](https://pmc.ncbi.nlm.nih.gov/articles/PMC4356592) (the search summary did not state which paper made which claim)
33. Oligomannose Env study, 2019.† [PMC6889591](https://pmc.ncbi.nlm.nih.gov/articles/PMC6889591)
34. Yu X et al. *J Mol Biol* 2013.† Article link not confirmed; identified through a University of Southampton repository listing.
35. "Human DC-SIGN and CD23 do not interact with human IgG." *Sci Rep* 2019.† [PMC6620288](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6620288/)
36. Powlesland AS et al. 2006.† [PMID:16682406](https://pubmed.ncbi.nlm.nih.gov/16682406/)
37. CD209 promoter studies.† [Dengue, *Nat Genet* 2005](https://doi.org/10.1038/ng1550); [Tuberculosis, *PLoS Med* 2006](https://doi.org/10.1371/journal.pmed.0030020); [Tuberculosis, sub-Saharan Africa](https://pmc.ncbi.nlm.nih.gov/articles/PMC2148105)
38. Lassa virus receptor study (Axl, Tyro3, DC-SIGN, LSECtin). [PMID:22156524](https://pubmed.ncbi.nlm.nih.gov/22156524/)
39. "CD209L/L-SIGN and CD209/DC-SIGN Act as Receptors for SARS-CoV-2." *ACS Cent Sci* 2021. [PMID:34341769](https://pubmed.ncbi.nlm.nih.gov/34341769/)
40. DC-SIGN-expressing macrophages and mannosylated IgM in follicular lymphoma. *Blood* 2015.† [HAL](https://hal.archives-ouvertes.fr/hal-01187301)
41. DC-SIGN and follicular lymphoma adhesion and survival. bioRxiv, July 2025.† [Preprint](https://www.biorxiv.org/content/10.1101/2025.07.11.664379v1.full)
42. DC-SIGN⁺ tumour-associated macrophages in colorectal cancer, 2025.† [PMC12702786](https://pmc.ncbi.nlm.nih.gov/articles/PMC12702786/)
43. Conde P et al. *Immunity* 2015;42:1143–1158.† [PMID:26070485](https://pubmed.ncbi.nlm.nih.gov/26070485/)
44. Rod-core glycodendrimer study (file name suggests Porkolab, 2023).† [PDF](https://cris.unibo.it/retrieve/5d6b5c8b-0cac-4e2a-b1b1-9681808dee67/porkolab23.pdf)
45. Aryl α-L-fucosides as DC-SIGN ligands. *Org Biomol Chem* 2025.† [Link](https://pubs.rsc.org/en/content/articlepdf/2025/ob/d5ob00472a)

## Citations

1. https://www.uniprot.org/uniprotkb/Q9NNX6/entry
2. https://pubmed.ncbi.nlm.nih.gov/24623090/
3. https://pubmed.ncbi.nlm.nih.gov/11337487/
4. https://pubmed.ncbi.nlm.nih.gov/12421943/
5. https://doi.org/10.1126/science.1066371
6. https://rcsb.org/structure/1k9i
7. https://reactome.org/content/detail/R-HSA-5621615
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC7127357
9. https://pubmed.ncbi.nlm.nih.gov/11799126/
10. https://pubmed.ncbi.nlm.nih.gov/15195147/
11. https://pubmed.ncbi.nlm.nih.gov/11384997/
12. https://pubmed.ncbi.nlm.nih.gov/12609975/
13. https://pmc.ncbi.nlm.nih.gov/articles/PMC2755846
14. https://pubmed.ncbi.nlm.nih.gov/14709546/
15. https://pubmed.ncbi.nlm.nih.gov/10721994/
16. https://pubmed.ncbi.nlm.nih.gov/11017109/
17. https://pmc.ncbi.nlm.nih.gov/articles/PMC1957542
18. https://pmc.ncbi.nlm.nih.gov/articles/PMC2553280
19. https://pubmed.ncbi.nlm.nih.gov/11859097/
20. https://pubmed.ncbi.nlm.nih.gov/12456590/
21. https://pubmed.ncbi.nlm.nih.gov/16246332/
22. https://pubmed.ncbi.nlm.nih.gov/16282604/
23. https://reactome.org/content/detail/R-HSA-8851018
24. https://pmc.ncbi.nlm.nih.gov/articles/PMC2193797
25. https://www.nature.com/articles/ni.1778
26. https://www.reactome.org/content/detail/R-HSA-5621575
27. https://reactome.org/content/detail/R-HSA-5624492
28. https://reactome.org/content/detail/R-HSA-5624486
29. https://pubmed.ncbi.nlm.nih.gov/17462920/
30. https://www.nature.com/articles/nri2569/
31. https://pubmed.ncbi.nlm.nih.gov/24867235/
32. https://pubmed.ncbi.nlm.nih.gov/18282094/
33. https://reactome.org/content/detail/R-HSA-9837376
34. https://pmc.ncbi.nlm.nih.gov/articles/PMC3233575
35. https://pmc.ncbi.nlm.nih.gov/articles/PMC4356592
36. https://pmc.ncbi.nlm.nih.gov/articles/PMC6889591
37. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6620288/
38. https://pubmed.ncbi.nlm.nih.gov/16682406/
39. https://doi.org/10.1038/ng1550
40. https://doi.org/10.1371/journal.pmed.0030020
41. https://pmc.ncbi.nlm.nih.gov/articles/PMC2148105
42. https://pubmed.ncbi.nlm.nih.gov/22156524/
43. https://pubmed.ncbi.nlm.nih.gov/34341769/
44. https://hal.archives-ouvertes.fr/hal-01187301
45. https://www.biorxiv.org/content/10.1101/2025.07.11.664379v1.full
46. https://pmc.ncbi.nlm.nih.gov/articles/PMC12702786/
47. https://pubmed.ncbi.nlm.nih.gov/26070485/
48. https://cris.unibo.it/retrieve/5d6b5c8b-0cac-4e2a-b1b1-9681808dee67/porkolab23.pdf
49. https://pubs.rsc.org/en/content/articlepdf/2025/ob/d5ob00472a
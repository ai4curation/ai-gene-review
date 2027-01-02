---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:09:10.984329'
end_time: '2026-12-24T23:15:16.674523'
duration_seconds: 365.69
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: CARD9
  gene_symbol: CARD9
  uniprot_accession: Q9H257
  protein_description: 'RecName: Full=Caspase recruitment domain-containing protein
    9 {ECO:0000303|PubMed:11053425}; Short=hCARD9 {ECO:0000303|PubMed:11053425};'
  gene_info: Name=CARD9 {ECO:0000303|PubMed:11053425, ECO:0000312|HGNC:HGNC:16391};
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: CARD. (IPR001315); CARD_CARD9. (IPR042142); DEATH-like_dom_sf.
    (IPR011029); CARD (PF00619)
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
  web_search_requests: 22
  num_turns: 54
  total_cost_usd: 2.502847379999999
  session_id: f38c02c7-76b9-494e-b9c4-21122a50664e
  stop_reason: end_turn
  permission_denials: 9
  denied_tools:
  - Bash
  - Write
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 3
citation_count: 44
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9H257
- **Protein Description:** RecName: Full=Caspase recruitment domain-containing protein 9 {ECO:0000303|PubMed:11053425}; Short=hCARD9 {ECO:0000303|PubMed:11053425};
- **Gene Information:** Name=CARD9 {ECO:0000303|PubMed:11053425, ECO:0000312|HGNC:HGNC:16391};
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** CARD. (IPR001315); CARD_CARD9. (IPR042142); DEATH-like_dom_sf. (IPR011029); CARD (PF00619)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "CARD9" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'CARD9' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **CARD9** (gene ID: CARD9, UniProt: Q9H257) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

Simplifying these into plain scripts.

I have the core mechanism, localisation and genetics evidence. I'm pulling one last batch of abstracts, mostly 2024–2026 papers, and then I'll write the report.

# CARD9 (human, UniProt Q9H257): functional research report

## Identity check and evidence basis

**The target is confirmed.** The symbol CARD9, the UniProt description, the organism and the N-terminal CARD domain all match the literature. The protein was named in 2000 as a CARD-containing protein that binds BCL10 and activates NF-κB [1]. I found no competing gene with this symbol. CARD9's closest functional relative is its paralog CARD11 (CARMA1).

**How I read the sources:**
- Full text or long extracts: refs 2, 3, 4, 5 and 6. Refs 4 and 5 were read through a page-reading tool, and ref 5 only in part.
- Abstract, database record or search extract only: all others.
- Mouse and human evidence are labelled, because much of the pathway was worked out in mice.

## Summary

- **What it is:** CARD9 is a non-enzymatic signalling adaptor and scaffold. It catalyses no reaction and transports nothing.
- **What it does:** It couples Syk-linked C-type lectin receptors (Dectin-1, Dectin-2, Mincle) in myeloid cells to BCL10 and MALT1. Its CARD forms a helical template that nucleates BCL10 filaments, which leads to NF-κB and MAPK activation and cytokine production.
- **Where it acts:** It is diffuse in the cytosol at rest and is recruited to forming phagosomes during Dectin-1 signalling.
- **Why it matters:** Biallelic loss of function in humans causes a selective susceptibility to fungal disease.

## 1. Protein architecture

| Region (Q9H257 numbering) | Feature | Role |
|---|---|---|
| 6–98 | CARD | Self-assembly and BCL10 nucleation; Zn²⁺ site includes Cys10 and His73 |
| 99–116 | Linker | Part of the autoinhibitory interface |
| 117–277, 332–419 | Coiled coils | Dimerisation and autoinhibition |
| 427–536 | Predicted disordered C-terminus | Regulatory region; residues 416–536 are sufficient to bind TRIM62 |

Boundaries are from the UniProt record [7]. The TRIM62-binding fragment is from ref 3. Unlike CARD11, CARD9 lacks a C-terminal MAGUK domain [2].

UniProt lists three isoforms. Isoforms 2 and 3 have altered or shortened C-termini [7]. A 2026 paper describes another transcript, CARD9-N, that lacks the CARD. The authors expect this to impair canonical function, but its physiological role is not established [8].

## 2. Primary molecular function: a regulated nucleator of BCL10 assembly

**BCL10 binding.** The founding study used a mammalian two-hybrid screen. It found that CARD9 binds the BCL10 CARD selectively, self-associates and activates NF-κB when expressed in cells. Endogenous CARD9 was also found associated with BCL10 [1].

**Autoinhibition.** NMR of the N-terminal region (residues 2–142) shows a dimer with an extensive CARD–linker–coiled-coil interface. Disrupting this interface, for example with I107E, has three effects [2]:
- it causes hyperactive signalling in cells;
- it allows filaments to form in vitro;
- it allows direct templating of BCL10 polymerisation.

The wild-type construct did not form filaments under the conditions tested [2].

**The active form.** A roughly 4 Å cryo-EM structure shows the CARD9 CARD as a helical filament. Electron microscopy showed BCL10 filaments growing directly from CARD9 filaments [2]. Mutations at the CARD assembly surfaces (E15R, R35E, D43R, K58D, D66R) abolish filament formation [2, 7]. This is the strongest direct evidence that CARD9 acts as a nucleating scaffold and not simply as a passive bridge.

**Zinc.** The CARD binds Zn²⁺ with picomolar affinity. Zinc stabilises the domain and inhibits its polymerisation [9]. This is well supported biophysically, but I found no evidence that zinc regulates CARD9 in living cells.

## 3. Pathway position

```
Fungal glucans / mannans, mycobacterial TDM
      ↓
Dectin-1, or Dectin-2 / Mincle with FcRγ
      ↓
Syk → PKCδ → CARD9 (pT231; K125 ubiquitination by TRIM62)
      ↓
BCL10 filament + MALT1 (CBM complex)
      ↓
NF-κB, p38/JNK → TNF, IL-6, IL-1β and others → Th17 support, neutrophil recruitment

Parallel branch: CARD9–RASGRF1–H-Ras → ERK
```

### Main branch: C-type lectin receptors to NF-κB

- **Dectin-1 to BCL10–MALT1 (mouse).** Card9 controls BCL10–MALT1-mediated NF-κB activation by zymosan. It is dispensable for TLR/MyD88-induced responses and for antigen-receptor signalling through CARMA1 [10].
- **Myeloid counterpart of CARD11 (mouse).** *Card9*-/- and *Bcl10*-/- myeloid cells have similar defects downstream of several ITAM-associated receptors. *Card11*-/- myeloid cells respond normally, and *Card9*-/- lymphocytes have no antigen-receptor defect [11].
- **PKCδ is the upstream kinase (mouse).** PKCδ phosphorylates Card9 at Thr231, which is needed for Card9–Bcl10 assembly and canonical NF-κB control. *Prkcd*-/- dendritic cells respond poorly to Dectin-1, Dectin-2 and Mincle stimulation [12].

### ERK branch

In one study, CARD9 linked phosphorylated RASGRF1 to H-Ras to activate ERK downstream of Dectin-1. That study found CARD9 *dispensable* for Dectin-1-induced NF-κB activation [13].

The human Y91H variant supports the importance of this branch. It impairs RASGRF1 binding, NF-κB and ERK activation, and GM-CSF responses, but leaves BCL10 and MALT1 binding intact [14].

### Other inputs, mostly from mouse

- **NOD2.** CARD9 associates inducibly with NOD2 and RIPK2 (RICK). It is required for p38 and JNK activation, but not NF-κB activation, after bacterial or viral infection. *Card9*-/- mice failed to clear *Listeria* [15]. NOD2 contacts CARD9 through its NACHT domain and the CARD–NACHT linker, not through CARD–CARD pairing [16].
- **Cytosolic DNA.** Rad50 and CARD9 interact directly. They form DNA-induced complexes that drive NF-κB activation and pro-IL-1β production [17].
- **TLRs.** CARD9 was reported to be required for TLR-induced MAPK activation in dendritic cells [11].

Human genetics suggests these additional inputs are largely redundant in people. CARD9 deficiency has been described as producing fungal susceptibility without general bacterial, viral or parasitic susceptibility [6]. Recent case reports do describe *Mycobacterium intracellulare* co-infection in CARD9-deficient patients [18], so this selectivity may not be absolute.

### Points of disagreement

1. **Is CARD9 needed for Dectin-1-induced NF-κB?** Refs 10–12 say yes and ref 13 says no. Cell type is a plausible explanation, since a separate study reported that Dectin-1 uses CARD9 differently in macrophages and dendritic cells [4]. The question is not fully settled.
2. **What do TLRs require?** Ref 10 reports CARD9 is dispensable for TLR/MyD88 responses, while ref 11 reports a MAPK requirement. TLR signalling is best treated as a secondary role.

## 4. Regulation

| Regulator | Effect on CARD9 | Evidence |
|---|---|---|
| PKCδ, pThr231 | Activating | Mouse genetics and biochemistry [12] |
| TRIM62, K27-linked ubiquitin at Lys125 | Activating | Purified proteins, human THP-1 cells, *Trim62*-/- mice [3] |
| USP15 | Inhibitory; removes TRIM62-deposited ubiquitin | Mouse and human immune cells [19] |
| OTUD1 | Cleaves polyubiquitin from CARD9; reported to support antifungal immunity | *Otud1*-/- mice [20] |
| Rubicon | Inhibitory; displaces BCL10 about 30–60 min after stimulation | Cell studies [5] |
| CK2, C-terminal sites | Inhibitory for signalling, but stabilises the protein | See below |

**TRIM62.** K125R abolished CARD9-dependent cytokine production, yet the mutant still co-localised with BCL10. Ubiquitination therefore appears to make the complex productive and not simply to recruit BCL10 [3]. In vitro, ubiquitin conjugated at Lys125 disrupts the autoinhibitory CARD–coiled-coil interface, which offers a structural explanation [2]. How Thr231 phosphorylation and Lys125 ubiquitination combine is unclear. The authors of the 2019 structure paper knew of no single study that had examined both together [2].

**CK2.** Two effects have been reported:
- *Inhibition of signalling.* pVHL acts as an adaptor for inhibitory CK2 phosphorylation of the CARD9 C-terminus [21]. A December 2026 study reports that CK2 phosphorylates Ser498 through a Dectin-2–Syk axis. This impairs CBM assembly, and S498A knock-in mice show amplified NF-κB transcription [22].
- *Protein stability.* CK2 inhibition depletes CARD9 in cells and in mice, so CK2 also maintains CARD9 protein levels [23].

One review extract I retrieved described CK2 phosphorylation as promoting CARD9–BCL10 assembly. That contradicts the primary paper [21], so I followed the primary paper.

## 5. Localisation and expression

**Subcellular location**
- Tagged CARD9 in RAW264.7 mouse macrophages was diffuse in the cytosol before stimulation. It was strongly recruited to phagosomes after zymosan, and the signal was reduced or lost after internalisation [4].
- CARD9 was not required for phagocytosis itself [4].
- Human CARD9 variants expressed in HeLa cells were diffusely cytoplasmic. In mouse dendritic cells, endogenous CARD9 co-localised with TRIM62 in a zymosan-dependent manner [3].
- UniProt lists the location as cytoplasm [7].

The best-supported description is a **cytosolic protein transiently recruited to the cytoplasmic face of forming phagosomes**. The "cytoplasmic face" part is my inference from its being a soluble protein that acts below transmembrane receptors. The phagosome imaging relied on an overexpressed, tagged protein.

**Tissue and cell type**
- UniProt records expression restricted to phagocytes such as macrophages, monocytes and dendritic cells. mRNA is high in spleen, with detection in liver, placenta, lung, blood leukocytes and brain [7].
- In infected mouse brain, all sorted populations expressed *Card9*, with the highest levels in resident microglia [24].

## 6. Biological processes

**Antifungal innate immunity.** This is the core role, supported by mouse knockouts and human genetics.

**Neutrophil recruitment to the brain.** A CARD9-deficient patient with CNS candidiasis lacked neutrophil-recruiting chemokines in the cerebrospinal fluid. *Card9*-/- mice reproduced the defect, while neutrophil-intrinsic chemotaxis was CARD9-independent [24]. Deleting *Card9* in microglia alone reduced IL-1β, CXCL1 and neutrophil recruitment, and increased fungal growth [25].

**Th17 immunity.** The original Q295X family had low Th17 cell numbers [26]. A 2026 study of a patient homozygous for K225* found fewer Th17-like memory cells. Differentiation of naive CD4⁺ T cells into IL-17-secreting cells was also greatly impaired. The authors propose a T-cell-intrinsic component [27], which would extend the classic myeloid-only model. This rests mainly on one patient.

**Antifungal antibodies.** Antifungal IgG induced by gut fungi depends on CARD9 and on CARD9⁺CX3CR1⁺ macrophages. Patients with loss-of-function mutations have impaired antifungal IgG responses [6].

**Gut homeostasis.** These effects are more indirect:
- Microbiota from *Card9*-/- mice metabolise tryptophan poorly into AHR ligands and increase colitis susceptibility when transferred [28].
- CARD9 in neutrophils, but not in epithelial or CD11c⁺ cells, protects mice from DSS colitis and limits mitochondrial dysfunction and early cell death [29].

## 7. Human genetics

### Loss of function: autosomal recessive CARD9 deficiency (IMD103)

- **First description (2009):** a consanguineous family with homozygous Q295X [26].
- **2018 review:** 58 patients from 39 kindreds in 14 countries, carrying 22 mutations. Invasive disease recurred in 44 of 45 patients who had responded to treatment, and 10 died of it [30].
- **2026 literature review:** 102 patients and 43 alterations. Infections were candidiasis (34.3%), dermatophytosis (27.5%) and phaeohyphomycosis (23.5%) [31].
- **Founder effect:** East Asian patients with c.820dup share a 10 kb haplotype [32].
- **Penetrance:** described as complete overall but incomplete for each individual fungus [30]. Two asymptomatic siblings aged 8 and 10 had the same cellular defect as their affected brother or sister, so onset can be delayed [33].

These variants separate the protein's functions:

| Variant | Reported effect | What it shows |
|---|---|---|
| R35Q | Abolishes filament formation [7] | Polymerisation is required |
| R70W | Blocks BCL10/MALT1 recruitment and filament assembly [34] | CBM assembly is required |
| Y91H | Spares CBM binding, impairs RASGRF1 binding [14] | The ERK–GM-CSF branch matters |

### Common and protective variants

- **S12N (rs4077515)** is a common IBD-predisposing variant. It increased TNF and IL-6 output in reconstituted mouse dendritic cells [3]. In knock-in mice it promoted RelB activation and IL-5 production by alveolar macrophages, and it was found in patients with allergic bronchopulmonary aspergillosis [35].
- **The exon 11 splice variant (Δ11)** strongly protects against IBD, with an odds ratio of about 0.29 [36]. The truncated protein cannot bind TRIM62, and it acts as a dominant negative by associating with full-length CARD9 [3].

## 8. Recent developments and applications

- **Drug discovery.** A 2017 study found small molecules that bind CARD9, block TRIM62 recruitment and mimic the protective variant [37]. A 2026 *Cell* paper identified a ligandable site by DNA-encoded library screening and crystallography. The resulting inhibitors prevent scaffold assembly and suppress cytokines in dendritic cells and in a humanised CARD9 mouse model [38]. I found no evidence of clinical trials. Fungal susceptibility is the obvious on-target risk, given the human deficiency.
- **Macrophage state.** CARD9 deficiency promoted TREM2-high monocyte-derived macrophages with impaired antifungal function. Targeting TREM2 improved immunity in models [39].
- **Better disease models.** A Y91H knock-in mouse reproduces chronic, CNS-predominant candidiasis [40].
- ***Candida auris*.** *Card9*-/- mice succumb to systemic infection with severe renal lesions and high fungal load [41].
- **Clinical use.** Reviewers recommend testing for CARD9 deficiency in previously healthy people with unexplained invasive fungal infection [30]. Stem cell transplantation has produced remission in a small number of patients [42].

## 9. Implications for functional annotation

| Aspect | Best-supported statement | Confidence |
|---|---|---|
| Molecular function | Signalling adaptor/scaffold that nucleates BCL10 polymerisation through CARD–CARD contacts | High |
| Molecular function | Homodimerisation/self-association; Zn²⁺ binding | High in vitro; cellular role of zinc unproven |
| Complex | CARD9–BCL10–MALT1 (CBM) complex | High |
| Process | Antifungal innate immunity; Syk-coupled C-type lectin receptor signalling | High |
| Process | Positive regulation of canonical NF-κB signalling and of cytokine production | High |
| Process | p38/JNK and ERK activation | Moderate to high; depends on receptor and cell type |
| Process | NOD2 and Rad50–DNA responses | Moderate; mainly mouse, appear non-core in humans |
| Process | Colitis protection, microbiota effects, antifungal IgG, neutrophil recruitment | Real but downstream consequences |
| Location | Cytosol; transient phagosome recruitment | High; moderate |

**Cautions**
- Most of the many partners UniProt lists from IntAct [7] have little functional support. They should not be used to infer function.
- CARD9's name does not imply a role in caspase activation or apoptosis. I found no evidence that either is a core function.

## 10. Open questions

1. How do Thr231 phosphorylation and Lys125 ubiquitination cooperate to release autoinhibition?
2. What is the structure of full-length CARD9, including the disordered C-terminus?
3. Does zinc regulate CARD9 in cells?
4. Why are the CNS and skin so selectively vulnerable in CARD9 deficiency?
5. Is there a genuine T-cell-intrinsic role in humans?

## References

1. Bertin J et al. *J Biol Chem* 2000. PMID 11053425. https://doi.org/10.1074/jbc.C000726200
2. Holliday MJ et al. *Nat Commun* 2019;10:3070. PMID 31296852. https://doi.org/10.1038/s41467-019-10953-z (structures: [6N2M](https://www.rcsb.org/structure/6N2M), [6N2P](https://rcsb.org/structure/6n2p))
3. Cao Z et al. *Immunity* 2015;43:715–26. PMID 26488816. https://pmc.ncbi.nlm.nih.gov/articles/PMC4672733
4. Goodridge HS et al. *J Immunol* 2009;182:1146–54. https://pmc.ncbi.nlm.nih.gov/articles/PMC2718573/
5. Yang CS et al. *Cell Host Microbe* 2012;11:277–89. https://pmc.ncbi.nlm.nih.gov/articles/PMC3615900
6. Human gut mycobiota and CARD9-dependent antifungal IgG. *Cell* 2021. PMID 33548172. https://doi.org/10.1016/j.cell.2021.01.016
7. UniProtKB Q9H257, CARD9_HUMAN. https://www.uniprot.org/uniprotkb/Q9H257
8. Juneja P et al. *Biochimie* 2026. PMID 41905735. https://doi.org/10.1016/j.biochi.2026.03.013
9. Holliday MJ et al. *J Biol Chem* 2018;293:16803–17. PMID 30206119. https://pmc.ncbi.nlm.nih.gov/articles/PMC6204897
10. Gross O et al. *Nature* 2006;442:651–6. PMID 16862125. https://www.nature.com/articles/nature04926
11. Hara H et al. *Nat Immunol* 2007;8:619–29. PMID 17486093. https://doi.org/10.1038/ni1466
12. Strasser D et al. *Immunity* 2012;36:32–42. PMID 22265677. https://pmc.ncbi.nlm.nih.gov/articles/PMC3477316
13. Jia XM et al. *J Exp Med* 2014;211:2307–21. PMID 25267792. https://pmc.ncbi.nlm.nih.gov/articles/PMC4203953
14. Gavino C et al. *J Allergy Clin Immunol* 2016 (online 2015). PMID 26521038. https://doi.org/10.1016/j.jaci.2015.09.016
15. Hsu YM et al. *Nat Immunol* 2007;8:198–205. PMID 17187069. https://doi.org/10.1038/ni1426
16. Parkhouse R et al. *FEBS Lett* 2014;588:2830–6. PMID 24960071. https://doi.org/10.1016/j.febslet.2014.06.035
17. Roth S et al. *Nat Immunol* 2014;15:538–45. PMID 24777530. https://doi.org/10.1038/ni.2888
18. Shigemura T et al. *Clin Exp Immunol* 2026, PMID 42068233; Tang C et al. *Front Immunol* 2025, PMID 41041311 (titles only read)
19. Xu W et al. *ImmunoHorizons* 2020. PMID 33093067. https://doi.org/10.4049/immunohorizons.2000036
20. OTUD1 regulates antifungal innate immunity through deubiquitination of CARD9 (record extract only). https://thebiogrid.org/232227/publication/otud1-regulates-antifungal-innate-immunity-through-deubiquitination-of-card9.html
21. Yang H et al. *Mol Cell* 2007. PMID 17936701. https://pmc.ncbi.nlm.nih.gov/articles/PMC2128776
22. Ma HH et al. *EMBO Rep* 2026 (21 Dec). PMID 43224103. https://doi.org/10.1038/s44319-026-01037-3
23. Kelly AM et al. *ACS Chem Biol* 2026;21:1451–63. PMID 42142016. https://doi.org/10.1021/acschembio.6c00199
24. CARD9-dependent neutrophil recruitment and the CNS. *PLoS Pathog* 2015. PMID 26679537. https://doi.org/10.1371/journal.ppat.1005293
25. Drummond RA et al. *Nat Immunol* 2019;20. https://www.nature.com/articles/s41590-019-0377-2
26. Glocker EO et al. *N Engl J Med* 2009;361:1727–35. PMID 19864672. https://pubmed.ncbi.nlm.nih.gov/19864672/
27. Della Mina E et al. *JCI Insight* 2026;11:e190875. PMID 42018653. https://doi.org/10.1172/jci.insight.190875
28. Lamas B et al. *Nat Med* 2016. PMID 27158904. https://doi.org/10.1038/nm.4102
29. Danne C et al. *Gut* 2023 (online 2022). PMID 36167663. https://doi.org/10.1136/gutjnl-2022-326917
30. Corvilain E et al. *J Clin Immunol* 2018. PMID 30136218. https://doi.org/10.1007/s10875-018-0539-2
31. Shi L et al. *Mycopathologia* 2026;191:32. PMID 41688856. https://doi.org/10.1007/s11046-026-01056-7
32. Tomomasa D et al. *J Clin Immunol* 2024;44:121. PMID 38758287. https://doi.org/10.1007/s10875-024-01724-7
33. Inherited CARD9 deficiency with *Exophiala dermatitidis*. *J Clin Immunol* 2021. PMID 33558980. https://doi.org/10.1007/s10875-021-00988-7
34. De Bruyne M et al. *Front Immunol* 2018. PMID 30429846. https://doi.org/10.3389/fimmu.2018.02366
35. Xu X et al. *Nat Immunol* 2018. PMID 29777223. https://doi.org/10.1038/s41590-018-0112-4
36. Rivas MA et al. *Nat Genet* 2011;43:1066–73. https://doi.org/10.1038/ng.952
37. Leshchiner ES et al. *PNAS* 2017;114:11392–7. PMID 29073062. https://doi.org/10.1073/pnas.1705748114
38. Rush JS et al. *Cell* 2026;189:1356–70. PMID 41547356. https://doi.org/10.1016/j.cell.2025.12.013
39. Zhang L et al. *J Clin Invest* 2026;136(3) (online Dec 2025). PMID 41329515. https://doi.org/10.1172/jci188827
40. Landekic M et al. *JCI Insight* 2025. PMID 40424070. https://doi.org/10.1172/jci.insight.176676
41. Toyonaga K et al. *iScience* 2025. PMID 41362778. https://doi.org/10.1016/j.isci.2025.113864
42. Allogeneic stem cell transplantation in CARD9 deficiency. *J Clin Immunol* 2019. https://link.springer.com/article/10.1007/s10875-019-00662-z and https://link.springer.com/article/10.1007/s10875-019-00660-1

## Citations

1. https://doi.org/10.1074/jbc.C000726200
2. https://doi.org/10.1038/s41467-019-10953-z
3. https://www.rcsb.org/structure/6N2M
4. https://rcsb.org/structure/6n2p
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC4672733
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC2718573/
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC3615900
8. https://doi.org/10.1016/j.cell.2021.01.016
9. https://www.uniprot.org/uniprotkb/Q9H257
10. https://doi.org/10.1016/j.biochi.2026.03.013
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC6204897
12. https://www.nature.com/articles/nature04926
13. https://doi.org/10.1038/ni1466
14. https://pmc.ncbi.nlm.nih.gov/articles/PMC3477316
15. https://pmc.ncbi.nlm.nih.gov/articles/PMC4203953
16. https://doi.org/10.1016/j.jaci.2015.09.016
17. https://doi.org/10.1038/ni1426
18. https://doi.org/10.1016/j.febslet.2014.06.035
19. https://doi.org/10.1038/ni.2888
20. https://doi.org/10.4049/immunohorizons.2000036
21. https://thebiogrid.org/232227/publication/otud1-regulates-antifungal-innate-immunity-through-deubiquitination-of-card9.html
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC2128776
23. https://doi.org/10.1038/s44319-026-01037-3
24. https://doi.org/10.1021/acschembio.6c00199
25. https://doi.org/10.1371/journal.ppat.1005293
26. https://www.nature.com/articles/s41590-019-0377-2
27. https://pubmed.ncbi.nlm.nih.gov/19864672/
28. https://doi.org/10.1172/jci.insight.190875
29. https://doi.org/10.1038/nm.4102
30. https://doi.org/10.1136/gutjnl-2022-326917
31. https://doi.org/10.1007/s10875-018-0539-2
32. https://doi.org/10.1007/s11046-026-01056-7
33. https://doi.org/10.1007/s10875-024-01724-7
34. https://doi.org/10.1007/s10875-021-00988-7
35. https://doi.org/10.3389/fimmu.2018.02366
36. https://doi.org/10.1038/s41590-018-0112-4
37. https://doi.org/10.1038/ng.952
38. https://doi.org/10.1073/pnas.1705748114
39. https://doi.org/10.1016/j.cell.2025.12.013
40. https://doi.org/10.1172/jci188827
41. https://doi.org/10.1172/jci.insight.176676
42. https://doi.org/10.1016/j.isci.2025.113864
43. https://link.springer.com/article/10.1007/s10875-019-00662-z
44. https://link.springer.com/article/10.1007/s10875-019-00660-1
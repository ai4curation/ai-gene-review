---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:14:30.651725'
end_time: '2026-12-24T23:16:56.601945'
duration_seconds: 145.95
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: DEFB4A
  gene_symbol: DEFB4A
  uniprot_accession: O15263
  protein_description: 'RecName: Full=Defensin beta 4A {ECO:0000312|HGNC:HGNC:2767};
    AltName: Full=Beta-defensin 2 {ECO:0000303|PubMed:9202117}; Short=BD-2 {ECO:0000303|PubMed:9202117};
    Short=hBD-2 {ECO:0000303|PubMed:9202117}; AltName: Full=Defensin, beta 2; AltName:
    Full=Skin-antimicrobial peptide 1; Short=SAP1; Flags: Precursor;'
  gene_info: Name=DEFB4A; Synonyms=DEFB102, DEFB2, DEFB4; and Name=DEFB4B;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the beta-defensin family. LAP/TAP subfamily.
  protein_domains: Beta/alpha-defensin_C. (IPR006080); Defensin_beta-like. (IPR001855);
    Defensin_beta (PF00711)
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
  num_turns: 40
  total_cost_usd: 1.8421044999999998
  session_id: 7df139d0-a406-4671-b31f-2d5c4348c9fe
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 33
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** O15263
- **Protein Description:** RecName: Full=Defensin beta 4A {ECO:0000312|HGNC:HGNC:2767}; AltName: Full=Beta-defensin 2 {ECO:0000303|PubMed:9202117}; Short=BD-2 {ECO:0000303|PubMed:9202117}; Short=hBD-2 {ECO:0000303|PubMed:9202117}; AltName: Full=Defensin, beta 2; AltName: Full=Skin-antimicrobial peptide 1; Short=SAP1; Flags: Precursor;
- **Gene Information:** Name=DEFB4A; Synonyms=DEFB102, DEFB2, DEFB4; and Name=DEFB4B;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the beta-defensin family. LAP/TAP subfamily.
- **Key Domains:** Beta/alpha-defensin_C. (IPR006080); Defensin_beta-like. (IPR001855); Defensin_beta (PF00711)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "DEFB4A" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'DEFB4A' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **DEFB4A** (gene ID: DEFB4A, UniProt: O15263) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I have the core papers on structure, PIP2 and receptors. I'm running one last round of searches on conflicting receptor evidence, regulation and recent work, then I'll write the report.

# DEFB4A (human β-defensin 2, hBD-2; UniProt O15263): function, processes and localization

## Summary

- **Identity.** DEFB4A encodes a 64-residue secreted precursor. The mature 41-residue cationic peptide is human β-defensin 2 (hBD-2). It is neither an enzyme nor a transporter.
- **Primary function.** hBD-2 is an inducible epithelial antimicrobial peptide. It acts directly on microbes, most strongly on Gram-negative bacteria and *Candida*.
- **Best-resolved mechanism.** hBD-2 binds phosphatidylinositol 4,5-bisphosphate (PIP2) and permeabilizes *Candida albicans*. This is supported by a co-crystal structure and mutagenesis [1].
- **Second function.** hBD-2 is a chemoattractant for leukocytes. CCR6 and CCR2 are the reported receptors, but one study directly contradicts the CCR6 role [2–5].
- **Site of action.** It acts outside the cell: airway surface fluid, the intercellular space of the epidermis, and microbial surfaces and membranes.
- **Pathway position.** It is an output of NF-κB/AP-1 and IL-17A/IκBζ signalling in epithelia.

**Evidence depth.** I read the full text of reference 1. References 2, 3, 6, 7, 8 and 9 were read as abstracts. The UniProt record and the PANTHER tree extract were read directly. All other sources were seen only as search-result abstracts or excerpts, and are marked †.

## 1. Identity check

The symbol, organism and family all match the target.

- **Synonyms:** DEFB4, DEFB2, DEFB102, SAP1, hBD-2 [10].
- **Two genes, one protein.** O15263 covers both DEFB4A (HGNC:2767) and DEFB4B (HGNC:30193) [10]. Most studies cannot tell which gene produced the peptide.
- **Nomenclature trap.** Mouse "mBD4" is described as the functional orthologue of hBD-2 [3], while another paper calls mBD-3 an orthologue [9]. In the PANTHER 19 tree, the mouse genes used as PAINT seeds are co-orthologues separated by later duplications, with about 37–48% identity. None is one-to-one [11].

## 2. Structure

| Feature | Evidence |
|---|---|
| Signal peptide 1–23, mature peptide 24–64 | UniProt; the signal boundary is a sequence prediction [10] |
| Disulfides 31–60, 38–53, 43–61 | Crystal and NMR structures [10] |
| Octamer in two crystal forms | X-ray, 1FD3 and 1FD4 [12†] |
| Monomer at ≤2.4 mM, with an N-terminal α-helical segment | NMR, 1FQQ [13†] |
| About 70:30 monomer:dimer at 5 mg/ml, pH 7.5 | SEC-SAXS [1] |
| Dimer with two PIP2 sites, 1.85 Å | X-ray, 6CS9 [1] |

hBD-2 is probably mostly monomeric in dilute fluid and assembles at high concentration or on a lipid surface. The second part is an inference from these structures.

The fold matters for activity. Reduced and alkylated hBD-2 did not permeabilize *C. albicans* and had little activity on PIP2 liposomes [1].

## 3. Primary function: direct antimicrobial activity

### Spectrum

- hBD-2 was discovered in human skin as an inducible antimicrobial peptide [14†]. UniProt summarizes its activity as strongest against Gram-negative bacteria, with activity against Gram-positive bacteria and *C. albicans* [10].
- It was independently purified as a major bactericidal compound released by A549 lung epithelial cells exposed to *Pseudomonas aeruginosa* [6].
- The processed peptide has broad antibacterial activity that is salt-sensitive and synergistic with lysozyme and lactoferrin [7].
- hBD-2 is weaker against *Staphylococcus aureus*. hBD-3 is reported to kill *S. aureus* 4–8 times more efficiently, with equal activity against *E. coli* [15†].
- Synthetic, correctly folded hBD-2 was tested in minimum inhibitory concentration assays. The near-inactivity of hBD-27 in the same study was attributed to its low positive charge, which is higher in hBD-2 [8].

### Mechanism in fungi

The *Candida* study gives the most detailed mechanism [1]:

- The IC50 for growth inhibition was 2.2 ± 0.2 µM.
- About 40% of cells took up propidium iodide within 2.5 minutes, followed by cell fragmentation.
- hBD-2 bound and lysed liposomes containing PIP2, but not phosphatidylcholine-only liposomes.

| Mutant (mature numbering) | UniProt position | PIP2 binding | Antifungal IC50 |
|---|---|---|---|
| Wild type | – | Yes | 2.2 µM |
| K10A | K33 | Lost | 3.0 µM |
| R22A | R45 | Lost | 5.5 µM |
| R23A | R46 | Contact is through the backbone | 3.0 µM |
| Y24A (control) | Y47 | No side-chain contact | 2.1 µM |
| K25A | K48 | Lost | 4.0 µM |
| K36A | K59 | Retained | >10 µM |

There are two caveats:

- K36A keeps PIP2 binding and liposome lysis but loses fungal killing. PIP2 binding is therefore not sufficient.
- Fungal PIP2 lies on the inner leaflet of the plasma membrane. hBD-2 must first cross or disrupt the envelope, and the authors only speculate about how.

### Mechanism in bacteria

No single mechanism explains the bacterial data:

- **Charge-based permeabilization.** The octamer structure was interpreted as favouring electrostatic disruption over bilayer-spanning pores [12†].
- **Focal targeting.** In *Enterococcus faecalis*, β-defensins act at discrete sites and mislocalize sortase and associated secretion machinery. The resistance factor MprF, which adds positive charge to lipids, limits this [16†].
- **Killing without membrane damage.** In *Neisseria meningitidis*, killing was evident after 2 hours without a change in membrane integrity. The peptide bound meningococcal DNA [17†].
- **Sublethal biofilm inhibition.** At nanomolar concentrations, hBD-2 reduced *P. aeruginosa* biofilm without reducing metabolic activity. It also altered the outer-membrane protein profile and surface topology [18†].

PIP2 is a eukaryotic lipid, so the fungal mechanism should not be extended to bacteria without separate evidence.

### Evidence from loss of function

- In human corneal epithelial multilayers, siRNA knockdown of any one of four antimicrobial peptides increased *P. aeruginosa* traversal more than 3-fold. Combined knockdown raised it about 8-fold [9].
- Mice lacking mBD-3 cleared *P. aeruginosa* from the eye less well [9]. This supports a conserved role but is not direct evidence for the human gene.

### Antiviral activity

Purified hBD-2 inhibited respiratory syncytial virus by blocking entry, possibly by destabilizing the viral envelope. Silencing hBD-2 abolished the antiviral effect of TNF [19†]. I found no independent replication, so this is best treated as secondary.

## 4. Second function: leukocyte chemoattraction

**Evidence for CCR6**

- hBD-2 was reported to attract immature dendritic cells and memory T cells. Human β-defensin selectively attracted CCR6-transfected cells [2].
- The response was blocked by pertussis toxin, which indicates Gαi coupling, and by anti-CCR6 antibodies [2].
- β-defensin displaced radiolabelled CCL20 (LARC) from CCR6-transfected cells [2].
- An hBD2:Ig fusion bound cells expressing human or mouse CCR6 and competed with CCL20 [3].

**Evidence for CCR2**

- hBD-2 and hBD-3 fusion proteins bound CCR2-transfected cells and attracted human monocytes [4†].
- Pre-treatment with CCL2 abolished monocyte migration. Peritoneal cells from CCR2-deficient mice did not respond [4†].

**Contradictory evidence**

- Soruri et al. (2007) found that hBD-1 to hBD-4 attracted macrophages and mast cells, but not memory lymphocytes or dendritic cells. CCR6-expressing cells did not respond to hBD-2 or hBD-3 [5†].
- The CCR6-supporting group also saw CCR6-independent chemotaxis of peripheral blood mononuclear cells [3].

**Assessment.** Chemoattractant activity is well supported. CCR6 binding has direct experimental support, but its importance for the native peptide is contested. Differences in peptide preparation (synthetic versus Ig-fused) may contribute, though this has not been resolved. I found no evidence that hBD-2 is the dominant physiological CCR6 ligand; that role is usually assigned to CCL20.

**Immunomodulation.** Systemic recombinant hBD-2 reduced inflammation in several mouse colitis models, comparably to anti-TNF-α and steroids. Its suppression of LPS-induced inflammation depended on CCR2 [20†]. This is a pharmacological effect and does not establish the endogenous role.

## 5. Localization

| Location | Evidence | Interpretation |
|---|---|---|
| Extracellular | Purified from A549 supernatants [6]; detected in human airway surface fluid [7] | Main site of action |
| Lamellar bodies of spinous-layer keratinocytes | Immunogold labelling of stimulated cultured epidermis [21†] | Regulated storage and secretion route |
| Epidermal intercellular space | Immunogold labelling [21†]; staining pattern in psoriatic horny layer [22†] | Site of action in skin |
| Golgi lumen | Reactome statement and electronic annotation only | Secretory transit, not a site of function |
| Microbial membranes | PIP2 binding and permeabilization [1] | Site of molecular action on the target |

**Tissues.** Expression is reported in foreskin, lung, trachea and tonsil, with lower levels in kidney, uterus and salivary gland [10]. In the lung it is found in surface epithelia and in serous cells of submucosal glands [7].

## 6. Regulation and pathway context

hBD-2 is strongly inducible, unlike a constitutive barrier peptide.

- **Triggers.** TNF-α, IL-1β and mucoid *P. aeruginosa* induce it in airway epithelia. IL-6 and two non-mucoid strains did not [6].
- **Promoter.** It contains putative NF-κB, AP-1, AP-2 and NF-IL-6 sites [6].
- **TLR2.** Bacterial induction can run through TLR2. In middle-ear epithelium the route is MyD88–IRAK1–TRAF6–p38 [23†].
- **TNF-α plus IL-17A.** In keratinocytes, synergistic induction integrates OCT1, NF-κB and AP-1 [24†].
- **IκBζ.** This cofactor is needed for IL-17A induction in airway cells [25†]. Its knockdown reduces DEFB4 expression in keratinocytes stimulated with TNF-α and IL-17A [26†].
- **PI3K–Rac1.** IL-17A-driven expression in HaCaT keratinocytes also depends on this axis [27†].

```
Microbial ligands → TLR2 → MyD88 ─┐
TNF-α / IL-1β ────────────────────┼→ NF-κB, AP-1 (+OCT1, IκBζ) → DEFB4A/B
IL-17A → IκBζ, PI3K–Rac1 ─────────┘              │
                                    secretion (lamellar bodies in skin)
                                                 │
              ┌──────────────────────────────────┴─────────────┐
     microbial killing                         leukocyte recruitment
     (PIP2 / envelope damage)                  (CCR2; CCR6 disputed)
```

## 7. Genetics, disease and applications

**Copy number**

- The β-defensin cluster at 8p23.1 varies between individuals, with 2–12 copies reported [28†].
- DEFB4 mRNA correlated with copy number (rs = 0.77), yet varied up to about 50-fold at the same copy number [28†].
- Higher copy number was associated with psoriasis [29†], with only partial replication [30†].
- Crohn's disease associations conflict. A UK study of more than 1,000 cases found none. (I saw this result in a search summary that did not clearly identify the paper.)
- Neighbouring defensin genes vary together, so these associations cannot be assigned to DEFB4 alone.

**Psoriasis biomarker**

- Serum hBD-2 was 5,746 pg/mL in psoriasis versus 82 pg/mL in healthy subjects, in a small study of 8 per group. The authors identified it as a marker of IL-17A-driven skin pathology [31†].
- With secukinumab, median serum levels fell from 5,850 to 407 ng/L by week 16 [32†].
- A 2024 study (71 psoriasis, 53 controls) confirmed the association and the fall after biologic therapy. It found no link to subclinical atherosclerosis [27†].

**Recent work and therapeutics**

- A 2025 study found raised hBD-2 in chronic rhinosinusitis with nasal polyps. hBD-2 restrained MRSA growth and partly reversed infection-driven barrier loss in nasal epithelial cells [33†].
- An albumin fusion carrying two hBD-2 units (DF2-HSA) reduced mortality in a mouse cytokine-storm model [34†].
- A Phase I trial of recombinant hBD-2 cream in atopic dermatitis was registered (ACTRN12610000438055) [35†]. I found no posted results.

## 8. Evolutionary evidence

- hBD-2 belongs to PANTHER family PTHR20515, subfamily SF2. The family root is placed at Amniota, with 128 members in 13 species [11].
- **Defense response to bacterium** is well supported at the root. Its 11 experimental seeds span both major branches, and hBD-2 is one of them [11].
- **CCR6 binding** is also placed at the root, but its two seeds (hBD-2 and mouse Defb4) both sit in one Euarchontoglires clade. hBD-2 is inside that clade, so the inference holds for this gene. Extending it to the whole family is weaker [11].
- **Chemoattractant activity** rests on a single paralogous mouse seed (MGI:2675345) [11]. For hBD-2 the direct studies in section 4 are stronger evidence.

## 9. Implications for functional annotation

| Aspect | Best-supported statement | Confidence |
|---|---|---|
| Molecular function | PIP2 binding | High in vitro; relevance shown for fungi |
| Molecular function | Chemoattractant activity | High for activity |
| Molecular function | CCR6 binding | Moderate; contested |
| Molecular function | CCR2 binding | Moderate; I saw no such term in the current annotations |
| Process | Antimicrobial peptide-mediated humoral response; killing of other organisms' cells | High |
| Process | Defense against Gram-negative bacteria and fungi | High |
| Process | Defense against Gram-positive bacteria | Moderate to high; weaker for *S. aureus* |
| Process | Leukocyte chemotaxis | Moderate to high |
| Component | Extracellular region | High |
| Component | Golgi lumen | Transit only |

The interaction with ZMPSTE24 rests on two references cited for generic protein binding [10]. I found no functional follow-up, and it should not be read as a function.

## 10. Open questions

1. What is the main lethal target in Gram-negative bacteria?
2. How does hBD-2 reach PIP2 on the inner leaflet of fungal membranes?
3. Does native, untagged hBD-2 signal through CCR6 or CCR2 at tissue concentrations?
4. How much direct killing occurs in vivo at physiological salt?
5. Do DEFB4A and DEFB4B differ in regulation?

## References

† = seen only as a search-result abstract or excerpt.

1. Järvå M et al. (2018) *Sci Adv* 4:eaat0979. PMID 30050988. https://pmc.ncbi.nlm.nih.gov/articles/PMC6059731
2. Yang D et al. (1999) *Science* 286:525–528. PMID 10521347. https://doi.org/10.1126/science.286.5439.525
3. Röhrl J et al. (2010) *J Biol Chem* 285:7028–7034. PMID 20068036. https://pmc.ncbi.nlm.nih.gov/articles/PMC2844152
4. † Röhrl J et al. (2010) *J Immunol* 184:6688–6694. PMID 20483750. https://epub.uni-regensburg.de/66016
5. † Soruri A et al. (2007) *Eur J Immunol* 37:2474–2486. PMID 17705135. https://pesquisa.bvsalud.org/portal/resource/es/mdl-17705135
6. Harder J et al. (2000) *Am J Respir Cell Mol Biol* 22:714–721. PMID 10837369. https://doi.org/10.1165/ajrcmb.22.6.4023
7. Bals R et al. (1998) *J Clin Invest* 102:874–880. PMID 9727055. https://pmc.ncbi.nlm.nih.gov/articles/PMC508952/
8. Schulz A et al. (2005) *Biopolymers* 80:34–49. PMID 15625724. https://doi.org/10.1002/bip.20193
9. Augustin DK et al. (2011) *Infect Immun* 79:595–605. PMID 21115716. https://pmc.ncbi.nlm.nih.gov/articles/PMC3028852/
10. UniProtKB O15263, entry version 209 (4 Nov 2026), and associated GO annotations. https://www.uniprot.org/uniprotkb/O15263
11. PANTHER 19.0 family PTHR20515, tree and PAINT data; local extract `genes/human/DEFB4A/DEFB4A-phylo.yaml`.
12. † Hoover DM et al. (2000) *J Biol Chem* 275:32911–32918. PMID 10906336. https://www.rcsb.org/structure/1FD3
13. † Sawai MV et al. (2001) *Biochemistry* 40:3810–3816. PMID 11300761. https://www.rcsb.org/structure/1FQQ
14. † Harder J et al. (1997) *Nature* 387:861. PMID 9202117. https://doi.org/10.1038/43088
15. † Article comparing HBD3 and HBD2 killing; authors and title not shown in the search result. https://pmc.ncbi.nlm.nih.gov/articles/PMC3067091
16. † Kandaswamy K et al. (2013) *PNAS* 110:20230–20235. PMID 24191013. https://doi.org/10.1073/pnas.1319066110
17. † hBD2 and *Neisseria meningitidis* (2021) *Front Microbiol* 12:697232. https://doi.org/10.3389/fmicb.2021.697232
18. † Parducho KR et al. (2020) *Front Immunol* 11:805. PMID 32457749. https://pmc.ncbi.nlm.nih.gov/articles/PMC7225314
19. † Kota S et al. (2008) *J Biol Chem* 283:22417–22429. PMID 18567888. https://pmc.ncbi.nlm.nih.gov/articles/PMC2504899
20. † Human β-Defensin 2 Mediated Immune Modulation as Treatment for Experimental Colitis (2020) *Front Immunol* 11:93. PMID 32076420. https://pmc.ncbi.nlm.nih.gov/articles/PMC7006816
21. † Oren A et al. (2003) *Exp Mol Pathol*. "In human epidermis, β-defensin 2 is packaged in lamellar bodies." https://www.mattek.com/reference_library/in-human-epidermis-beta-defensin-2-is-packaged-in-lamellar-bodies/
22. † Study of hBD-2 in psoriatic skin (2002) *J Mol Med*. https://link.springer.com/article/10.1007/s00109-002-0373-z
23. † HBD-2 induction by nontypeable *H. influenzae* via TLR2 (2008) *BMC Infect Dis* 8:87. https://link.springer.com/article/10.1186/1471-2334-8-87
24. † OCT1, NF-κB and AP-1 in hBD2 induction by TNF-α and IL-17A, *J Invest Dermatol* record. The search summary did not state which returned link held this abstract; the likely one is https://pesquisa.bvsalud.org/perinatal/resource/es/mdl-27117051
25. † IκB-ζ in IL-17A-induced hBD-2 expression in airway epithelium. Exact citation not confirmed from the search result.
26. † IκBζ as a key driver of IL-17A effects in psoriasis (2015). https://pmc.ncbi.nlm.nih.gov/articles/PMC4629387
27. † Pantoja C et al. (2024) *JEADV Clin Pract* 3:150–159. PMID 38646149. https://pmc.ncbi.nlm.nih.gov/articles/PMC11031204
28. † Groth M et al. (2010) *Genes Immun*. https://www.nature.com/articles/gene201019
29. † Hollox EJ et al. (2008) *Nat Genet*. https://pmc.ncbi.nlm.nih.gov/articles/PMC2447885
30. † Replication study in Erlangen and Michigan cohorts. https://pmc.ncbi.nlm.nih.gov/articles/PMC3447111
31. † Kolbinger F et al. (2017) *J Allergy Clin Immunol* 139(3). PMID 27502297. https://www.pubmed.gov/27502297/
32. † Morita A et al. (2020) *J Dermatol*. PMID 32173900. https://pmc.ncbi.nlm.nih.gov/articles/PMC7318330
33. † hBD-2 in MRSA infection and nasal polyps (9 May 2025) *Front Cell Infect Microbiol* 15:1551080. https://pmc.ncbi.nlm.nih.gov/articles/PMC12098561/
34. † DF2-HSA recombinant protein in cytokine storm, *Cells* 15:202. https://doi.org/10.3390/cells15020202
35. † ACTRN12610000438055, Australian New Zealand Clinical Trials Registry. https://anzctr.org.au/ACTRN12610000438055.aspx

## Citations

1. https://pmc.ncbi.nlm.nih.gov/articles/PMC6059731
2. https://doi.org/10.1126/science.286.5439.525
3. https://pmc.ncbi.nlm.nih.gov/articles/PMC2844152
4. https://epub.uni-regensburg.de/66016
5. https://pesquisa.bvsalud.org/portal/resource/es/mdl-17705135
6. https://doi.org/10.1165/ajrcmb.22.6.4023
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC508952/
8. https://doi.org/10.1002/bip.20193
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC3028852/
10. https://www.uniprot.org/uniprotkb/O15263
11. https://www.rcsb.org/structure/1FD3
12. https://www.rcsb.org/structure/1FQQ
13. https://doi.org/10.1038/43088
14. https://pmc.ncbi.nlm.nih.gov/articles/PMC3067091
15. https://doi.org/10.1073/pnas.1319066110
16. https://doi.org/10.3389/fmicb.2021.697232
17. https://pmc.ncbi.nlm.nih.gov/articles/PMC7225314
18. https://pmc.ncbi.nlm.nih.gov/articles/PMC2504899
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC7006816
20. https://www.mattek.com/reference_library/in-human-epidermis-beta-defensin-2-is-packaged-in-lamellar-bodies/
21. https://link.springer.com/article/10.1007/s00109-002-0373-z
22. https://link.springer.com/article/10.1186/1471-2334-8-87
23. https://pesquisa.bvsalud.org/perinatal/resource/es/mdl-27117051
24. https://pmc.ncbi.nlm.nih.gov/articles/PMC4629387
25. https://pmc.ncbi.nlm.nih.gov/articles/PMC11031204
26. https://www.nature.com/articles/gene201019
27. https://pmc.ncbi.nlm.nih.gov/articles/PMC2447885
28. https://pmc.ncbi.nlm.nih.gov/articles/PMC3447111
29. https://www.pubmed.gov/27502297/
30. https://pmc.ncbi.nlm.nih.gov/articles/PMC7318330
31. https://pmc.ncbi.nlm.nih.gov/articles/PMC12098561/
32. https://doi.org/10.3390/cells15020202
33. https://anzctr.org.au/ACTRN12610000438055.aspx
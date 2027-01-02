---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T22:59:39.350862'
end_time: '2026-12-24T23:02:48.851009'
duration_seconds: 189.5
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: LYZ
  gene_symbol: LYZ
  uniprot_accession: P61626
  protein_description: 'RecName: Full=Lysozyme C; EC=3.2.1.17; AltName: Full=1,4-beta-N-acetylmuramidase
    C; Flags: Precursor;'
  gene_info: Name=LYZ; Synonyms=LZM;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the glycosyl hydrolase 22 family.
  protein_domains: Glyco_hydro_22. (IPR001916); Glyco_hydro_22_CS. (IPR019799); Glyco_hydro_22_lys.
    (IPR000974); Lysozyme-like_dom_sf. (IPR023346); Lys (PF00062)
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
  web_search_requests: 26
  num_turns: 41
  total_cost_usd: 1.7509676800000005
  session_id: b47594d7-ac81-4d6e-ba5d-d13efd12626c
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 1
citation_count: 36
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P61626
- **Protein Description:** RecName: Full=Lysozyme C; EC=3.2.1.17; AltName: Full=1,4-beta-N-acetylmuramidase C; Flags: Precursor;
- **Gene Information:** Name=LYZ; Synonyms=LZM;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the glycosyl hydrolase 22 family.
- **Key Domains:** Glyco_hydro_22. (IPR001916); Glyco_hydro_22_CS. (IPR019799); Glyco_hydro_22_lys. (IPR000974); Lysozyme-like_dom_sf. (IPR023346); Lys (PF00062)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "LYZ" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'LYZ' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **LYZ** (gene ID: LYZ, UniProt: P61626) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I've finished the source searches and am writing up the report now.

# LYZ (Lysozyme C, UniProt P61626), *Homo sapiens*: functional research report

## Summary

LYZ encodes lysozyme C, a small, secreted, cationic glycoside hydrolase of family GH22 (EC 3.2.1.17).

- **Function:** it cleaves the β-1,4 bond between N-acetylmuramic acid (MurNAc) and N-acetylglucosamine (GlcNAc) in bacterial peptidoglycan. It cleaves chitin-type GlcNAc oligomers more slowly [1].
- **Site of action:** it works outside the cell in tears, saliva, milk, and airway and gut secretions. It also works inside phagocytes, where it is stored in granules and digests engulfed bacteria.
- **Two roles in defence:** it damages or kills bacteria directly, and it processes peptidoglycan into fragments that innate sensors detect. The second role is supported mainly by mouse genetics.
- **Disease:** dominant missense variants cause systemic amyloidosis through protein misfolding.

**Evidence base.** I read the local UniProt record, the PANTHER tree extract and cached abstracts, plus three web pages directly: the 2024 cryo-EM paper, the *Listeria* paper and the M-CSA entry. I also read the RCSB 1JKA abstract. Most other papers were seen only as abstracts or search excerpts, because PubMed Central blocked automated reading. These are marked † in the reference list.

## 1. Identity check

The symbol, organism, family and domains all agree. P61626 is human LYZ, "Belongs to the glycosyl hydrolase 22 family" [1]. Three sources of confusion matter when reading the literature:

| Potential confusion | Why it matters |
|---|---|
| **Hen egg-white lysozyme** | Most mechanistic work used this ortholog. It is 57% identical to LYZ over the aligned columns [2]. |
| **Mouse Lyz1 (P) and Lyz2 (M)** | Mice have two genes, both orthologous to the single human LYZ across later duplications (about 75–76% identity) [2]. Mouse knockouts therefore model human LYZ imperfectly. |
| **Human g-type lysozymes (e.g. HLysG2)** | These are different proteins. HLysG2 was explicitly compared with "human c-type lysozyme (HLysC)" [3]. |

**Residue numbering.** Papers usually number the mature protein, while UniProt numbers the precursor. Add 18 to convert.

| Mature protein | Precursor (UniProt) | Role |
|---|---|---|
| Glu35 | Glu53 | Catalytic acid/base |
| Asp53 (Asp52 in hen) | Asp71 | Catalytic nucleophile |
| Ile56Thr | Ile74Thr | Amyloidosis variant |
| Asp67His | Asp85His | Amyloidosis variant |

## 2. Gene and protein structure

- The gene spans 5,856 bp with four exons and three introns. Its organisation matches the chicken lysozyme and human α-lactalbumin genes [4].
- The 148-residue precursor has an 18-residue signal peptide, giving a 130-residue mature enzyme [1]. Yeast expressing the cDNA secreted "an active and correctly processed human lysozyme" [5].
- The mature protein is a monomer with four disulfide bonds [1].
- The native fold has an α-helical domain and a β-sheet domain, with the active-site cleft between them.

## 3. Primary function: enzyme activity

### Reaction and specificity

UniProt describes the reaction as hydrolysis of (1→4)-β-linkages between MurNAc and GlcNAc in peptidoglycan, and between GlcNAc residues in chitodextrins. It adds that the enzyme [1]:

- acts "rapidly on both peptide-substituted and unsubstituted peptidoglycan, and slowly on chitin oligosaccharides"
- can also carry out transglycosylation
- shows slight esterase activity

A 2025 side-by-side study compared human lysozyme with the two human chitinases, chitotriosidase and acidic mammalian chitinase [6]:

- Lysozyme behaved as an endo-acting enzyme with negligible processivity.
- It preferred acetylated sugars at subsites −2, −1 and +1.
- It needed substrates of at least five units for efficient hydrolysis.

Chitin cleavage is therefore a real but secondary activity. Dedicated GH18 chitinases exist in humans. Conversely, chitotriosidase showed no significant activity on *Micrococcus* cell walls [7].

### Catalytic mechanism

- **Glu35, tested in the human enzyme.** Replacing Glu35 with Ala "completely abolished the lytic activity", while the Asp mutant kept weak activity. Contact between Glu35 and Trp109 was also essential for normal catalysis [8].
- **Asp53, inferred largely from hen lysozyme.** In the preferred mechanism, the equivalent Asp52 attacks the sugar C1 to form a covalent glycosyl-enzyme intermediate. Glu35 acts first as an acid, then as a base that activates water [9,10].
- **Remaining debate.** The covalent intermediate was trapped using a mutant enzyme and a fluorinated substrate [10]. A later paper argues that natural hydrolysis may not proceed mainly through this route [11]. I found no direct trapping experiment in human lysozyme.

### Evolutionary support

PANTHER places lysozyme activity at the root of family PTHR11407. Supporting experimental evidence comes from fly, mouse, rat and chicken proteins, and human LYZ sits inside the clade they define [2]. The same family contains α-lactalbumin and a sperm acrosome protein [2], so family membership alone does not prove muramidase activity. For LYZ, direct mutagenesis settles the point.

## 4. Antibacterial action

### Enzymatic killing

Cleaving peptidoglycan weakens the wall and can lyse bacteria, especially Gram-positive species with exposed walls.

Bacterial countermeasures support the importance of this activity. In *Staphylococcus aureus*, OatA adds an O-acetyl group to MurNAc, and deleting *oatA* increases lysozyme sensitivity [12]. Transferring *oatA* into the non-pathogenic *S. carnosus* made it resistant [13].

### Non-enzymatic killing

Lysozyme is also strongly cationic, and several experiments separate killing from catalysis:

- Catalytically inactive hen lysozyme (D52S) killed *S. aureus* and *Bacillus subtilis* as effectively as the wild type [14].
- Mouse lysozyme M carrying D53S lost muramidase activity but still killed Gram-positive and Gram-negative bacteria [15].
- In staphylococci, OatA protects against the muramidase activity, while the Dlt pathway protects against the cationic activity [16].

The two inactive-mutant experiments used hen and mouse proteins. I did not find an equivalent test of catalytically dead human LYZ.

### Gram-negative bacteria

The outer membrane shields peptidoglycan, so lysozyme usually needs help:

- Lactoferrin and lysozyme are each bacteriostatic alone but can be bactericidal together against strains of *Vibrio cholerae*, *Salmonella* Typhimurium and *Escherichia coli*. Lactoferrin damages the outer membrane [17].
- Human β-defensin 2 activity is "synergistic with lysozyme and lactoferrin" [18].

### In vivo evidence

- Mice overexpressing rat lysozyme in the distal airway killed *Pseudomonas aeruginosa* 5- to 30-fold better than wild type and survived better [19].
- Mice lacking lysozyme M clear *P. aeruginosa* and *Klebsiella pneumoniae* poorly. Lysozyme P compensates only partly [20].
- In airway xenografts made with ferret cells, submucosal glands improved bacterial clearance. Immunodepletion identified lysozyme as a major antibacterial component of the secretions [21].

## 5. Where LYZ acts

### Cell sources

An immunohistochemical review found lysozyme in granulocytes, which make it in the bone marrow, and in mononuclear phagocytes, which synthesise it continuously. It was also found in various exocrine glands and in cartilage. Kidney lysozyme was derived from serum rather than made locally [22].

Human Protein Atlas data agree. RNA is enhanced in monocytes, dendritic cells, Paneth cells, and lacrimal, salivary and submucosal gland cells. Protein staining is strong in bone marrow cells, Paneth cells and some salivary gland cells [23].

In transgenic mice, the human LYZ promoter directs expression to activated myelomonocytic cells [24].

### Compartments

| Location | Evidence | Interpretation |
|---|---|---|
| **Extracellular fluids** | Signal peptide, secreted active enzyme, detection in body fluids [1,5] | Main site of action |
| **Neutrophil azurophil and specific granules** | Fractionation found about half the total lysozyme in each class [25] | Regulated storage. The original study may predate the separate definition of gelatinase granules. |
| **Neutrophil gelatinase (tertiary) granules** | A later review states that all granules contain lysozyme [26] | Consistent with the row above, but not quantified here |
| **Phagosomes** | Mouse macrophages need lysozyme-dependent wall digestion for downstream signalling [27] | Second major site of action |
| **ER and Golgi** | Expected for a secreted protein | Transit, not a functional site |

One mouse-cell study suggests that extracellular lysozyme can reach the macrophage cytosol and act on *Listeria* there. The authors called this a "surprising observation" [28]. It should not be treated as an established location for human LYZ.

### Abundance

One source puts tear lysozyme at about 1.7–2.1 mg/mL, or around 30% of tear protein. Saliva values were far lower and depended on the assay: 2.2 µg/mL by turbidimetry and 5.9 µg/mL by lysoplate in the same subjects. These figures came from search excerpts, so check the primary papers before quoting them.

### Paneth cell secretion

During *Salmonella* infection in mice, bacterially induced ER stress disrupts normal secretion, and lysozyme is rerouted through secretory autophagy. The process depends on signals from innate lymphoid cells. It fails in mice carrying the Crohn's-associated *Atg16l1* T300A variant [29].

## 6. Role in innate immune pathways

LYZ is best described as an effector enzyme that also **processes ligands**. It is not a receptor or a classical signalling protein.

- **NOD2.** Heat-killed *Streptococcus pneumoniae* digested with **human** lysozyme activated NOD2-expressing HEK293T cells, while undigested bacteria did not. In mice, CCL2 production and macrophage recruitment were deficient without lysozyme M or Nod2 [30].
- **NLRP3 inflammasome.** In macrophages infected with *S. aureus*, phagocytosis and lysozyme-based wall degradation were needed for IL-1β secretion. OatA suppressed this response [27].
- **Limiting inflammation.** Mice lacking lysozyme M developed more severe lesions after *Micrococcus luteus* challenge. The authors attributed this to failure to inactivate peptidoglycan [31].
- **Gut balance.** *Lyz1*-deficient mice were protected from experimental colitis and had more lysozyme-sensitive mucolytic bacteria, including *Ruminococcus gnavus*. Ectopic lysozyme in the colon worsened colitis [32].

These results are not contradictory. Partial digestion can release stimulatory fragments, while complete digestion removes the stimulus. The outcome depends on the site, the bacterium and the amount of enzyme.

## 7. Disease and clinical relevance

### Hereditary lysozyme amyloidosis (AMYLD5, MIM 620658)

- The first causal variants reported were Ile56Thr and Asp67His [33]. Inheritance is autosomal dominant, with kidney dysfunction and intra-abdominal bleeding prominent [1].
- Both variants are unstable and aggregate, converting from a mainly helical fold to cross-β fibrils [34].
- A 2024 cryo-EM study solved a patient-derived Asp87Gly fibril at 2.8 Å. All 130 residues form an all-β core and the four native disulfides are kept, which implies that the native protein must unfold [35].
- The same paper lists other variants, including Y54N, F57I, W64R, D67G and L84S. It estimates that the disease accounts for under 1% of non-neuronal amyloidosis [35].

The mechanism is **toxic misfolding**, not loss of antibacterial function. Self-association in fibrils should not be read as a normal LYZ function.

### Lysozyme-induced nephropathy

Filtered lysozyme is normally reabsorbed in the proximal tubule by megalin/cubilin-mediated endocytosis. Heavy overproduction can overwhelm this and injure the tubule. In a 2023 series of 37 patients, 15 (41%) had chronic myelomonocytic leukaemia [36].

### Applications

Recombinant human lysozyme is under study as a nutritional and antimicrobial agent. A 2025 study in neonatal mice reported better weight gain and intestinal maturity than with hen lysozyme [37]. This is preclinical evidence.

## 8. Implications for functional annotation

| Aspect | Best-supported conclusion | Confidence |
|---|---|---|
| **Molecular function** | Lysozyme (peptidoglycan muramidase) activity | Very high; human mutagenesis |
| **Secondary activity** | Slow endo-hydrolysis of chitin oligomers | High in vitro; physiological role unclear |
| **Biological process** | Defence against Gram-positive bacteria | High |
| **Biological process** | Defence against Gram-negative bacteria | Moderate to high; often needs cofactors, and in vivo data are from mice |
| **Location** | Extracellular region/space | Very high |
| **Location** | Azurophil, specific and tertiary granule lumens | High |
| **Location** | Phagosome or phagolysosome | Moderate for human LYZ; mostly mouse functional data |

Three existing GOA references need care:

- **PMID:21093056** (defence response to bacterium) is mainly about HLysG2, a different human lysozyme. Its abstract does mention HLysC as a comparator, so the full text may support the LYZ annotation. The full text should be checked before the annotation is challenged.
- **PMID:9727055** (killing of cells of another organism) is mainly about β-defensin 2. The abstract reports synergy with lysozyme, which is relevant but indirect.
- **PMID:23353684** (identical protein binding) concerns amyloid formation by I59T lysozyme, as the abstract writes it. This reflects variant aggregation, while UniProt lists the normal protein as a monomer.

## 9. Open questions

1. How much of human LYZ's killing in vivo is enzymatic and how much is cationic?
2. Does human LYZ, encoded by one gene, combine the roles that mice divide between Lyz1 and Lyz2?
3. Is lysozyme digestion required for NOD2 or NLRP3 activation in primary human cells?
4. Does chitin cleavage by LYZ matter physiologically?
5. Why do different amyloid variants affect different organs?

**Search gaps.** A search on *Neisseria gonorrhoeae* resistance to human lysozyme in neutrophils failed, so that topic is not covered. I also found no strong source on the transcription factors that control human LYZ.

## References

† = seen only as an abstract, database record or search excerpt.

1. UniProtKB P61626, LYZ_HUMAN. https://www.uniprot.org/uniprotkb/P61626 (local project copy read)
2. PANTHER 19.0, family PTHR11407 (local extract `LYZ-phylo.yaml`).
3. † Huang P et al. Characterization and expression of HLysG2. *Mol Immunol* 2011;48:524–531. PMID 21093056. https://doi.org/10.1016/j.molimm.2010.10.008
4. † Peters CW et al. The human lysozyme gene. *Eur J Biochem* 1989. PMID 2546758. https://doi.org/10.1111/j.1432-1033.1989.tb14857.x
5. † Yoshimura K et al. Human lysozyme: sequencing of a cDNA, and expression and secretion by *S. cerevisiae*. *Biochem Biophys Res Commun* 1988;150:794–801. PMID 2829884. https://doi.org/10.1016/0006-291x(88)90461-5
6. † Hellmann et al. Comparison of human chitotriosidase, acidic mammalian chitinase and lysozyme. *Int J Biol Macromol* 2025. https://doi.org/10.1016/j.ijbiomac.2025.139789
7. † Human chitinase patent, US 5,928,928. https://patents.google.com/patent/US5928928 (the search excerpt did not separate this from related patents in the same family)
8. † Muraki M et al. Importance of van der Waals contact between Glu 35 and Trp 109 to the catalytic action of human lysozyme. *Protein Sci* 1997;6:473–476. PMID 9041653. https://doi.org/10.1002/pro.5560060227 (abstract read at https://rcsb.org/structure/1JKA)
9. M-CSA entry 203, lysozyme (hen). https://www.ebi.ac.uk/thornton-srv/m-csa/entry/203
10. † Vocadlo DJ et al. Catalysis by hen egg-white lysozyme proceeds via a covalent intermediate. *Nature* 2001;412:835–838. PMID 11518970. https://doi.org/10.1038/35090602
11. † Article questioning the dominance of the covalent route, citing Abe et al. 2016. https://pmc.ncbi.nlm.nih.gov/articles/PMC7919404 (source link inferred from the search results; confirm before citing)
12. † Bera A et al. Why are pathogenic staphylococci so lysozyme resistant? *Mol Microbiol* 2005;55:778–787. https://eprints.ncl.ac.uk/20779
13. † Bera A et al. Peptidoglycan O-acetyltransferase in staphylococcal species. *Infect Immun* 2006. https://pmc.ncbi.nlm.nih.gov/articles/PMC1539615
14. † Genetic evidence that antibacterial activity of lysozyme is independent of its catalytic function (hen D52S). https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/85055745
15. † The peptidoglycan-degrading property of lysozyme is not required for bactericidal activity in vivo. *J Immunol* 2006. https://ouci.dntb.gov.ua/works/4KOweLN4
16. † Herbert S et al. Molecular basis of resistance to muramidase and cationic antimicrobial peptide activity of lysozyme in staphylococci. *PLoS Pathog* 2007. https://pmc.ncbi.nlm.nih.gov/articles/PMC1933452
17. † Ellison RT, Giehl TJ. Killing of gram-negative bacteria by lactoferrin and lysozyme. *J Clin Invest* 1991;88:1080–1091. PMID 1918365. https://www.jci.org/articles/view/115407
18. † Bals R et al. Human β-defensin 2 is a salt-sensitive peptide antibiotic expressed in human lung. *J Clin Invest* 1998;102:874–880. PMID 9727055. https://doi.org/10.1172/JCI2410
19. † Akinbi HT et al. Bacterial killing is enhanced by expression of lysozyme in the lungs of transgenic mice. *J Immunol* 2000. https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/77088405
20. † Comparison of the microbicidal and muramidase activities of mouse lysozyme M and P. https://pmc.ncbi.nlm.nih.gov/articles/PMC1224176
21. † Dajani R et al. Lysozyme secretion by submucosal glands protects the airway from bacterial infection. *Am J Respir Cell Mol Biol* 2005;32(6). https://pmc.ncbi.nlm.nih.gov/articles/PMC2715323
22. † Reitamo S et al. Human lysozyme (origin and distribution in health and disease). *Ric Clin Lab* 1978;8:211–231. PMID 366724.
23. † Human Protein Atlas, LYZ. https://www.proteinatlas.org/ENSG00000090382-LYZ/single+cell
24. † Clarke S et al. The human lysozyme promoter directs reporter gene expression to activated myelomonocytic cells in transgenic mice. *PNAS* 1996. https://pmc.ncbi.nlm.nih.gov/articles/PMC39956
25. † Bretz U, Baggiolini M. Fractionation of human neutrophil azurophil and specific granules. https://pmc.ncbi.nlm.nih.gov/articles/PMC2109343
26. † Borregaard N, Cowland JB. Review of human neutrophil granules (link not captured in the search output).
27. † Shimada T et al. *S. aureus* evades lysozyme-based peptidoglycan digestion. *Cell Host Microbe* 2010;7:38–49. PMID 20114027. https://doi.org/10.1016/j.chom.2009.12.008
28. Rae CS et al. Mutations of the *Listeria monocytogenes* peptidoglycan N-deacetylase and O-acetylase. *Infect Immun* 2011;79:3596–3606. PMID 21768286. https://pmc.ncbi.nlm.nih.gov/articles/PMC3165460
29. † Bel S et al. Paneth cells secrete lysozyme via secretory autophagy during bacterial infection of the intestine. *Science* 2017;357:1047–1052. PMID 28751470. https://pmc.ncbi.nlm.nih.gov/articles/PMC5702267
30. † Davis KM, Nakamura S, Weiser JN. Nod2 sensing of lysozyme-digested peptidoglycan. *J Clin Invest*. https://www.jci.org/articles/view/57761/figure/2
31. † Ganz T et al. Increased inflammation in lysozyme M–deficient mice in response to *Micrococcus luteus* and its peptidoglycan. *Blood* 2003;101:2388–2392. https://scilit.net/publications/17379dffa75653931c7a829ca4c0eb97
32. † Yu S et al. Paneth cell-derived lysozyme defines the composition of mucolytic microbiota and the inflammatory tone of the intestine. *Immunity* 2020;53:398–416. PMID 32814028. https://pubmed.ncbi.nlm.nih.gov/32814028/
33. † Pepys MB et al. Human lysozyme gene mutations cause hereditary systemic amyloidosis. *Nature* 1993;362:553. PMID 8464497. https://doi.org/10.1038/362553a0
34. † Booth DR et al. Instability, unfolding and aggregation of human lysozyme variants underlying amyloid fibrillogenesis. *Nature* 1997;385:787–793. https://doi.org/10.1038/385787a0
35. Karimi-Farsijani S et al. Cryo-EM structure of a lysozyme-derived amyloid fibril from hereditary amyloidosis. *Nat Commun* 2024;15:9648 (7 Nov 2024). PMID 39511224. https://doi.org/10.1038/s41467-024-54091-7
36. † Lysozyme-induced nephropathy, multi-institutional series. *Kidney Int Rep* 2023. https://doi.org/10.1016/j.ekir.2023.05.007
37. † Physicochemical properties determination of recombinant human lysozyme and its effects on intestinal development in mice. *Nutrients* 2025;17(23):3730. https://doi.org/10.3390/nu17233730

**Further reading (full text not accessed):** Ragland SA, Criss AK. From bacterial killing to immune modulation: recent insights into the functions of lysozyme. *PLoS Pathog* 2017;13(9):e1006512. PMID 28934357. https://doi.org/10.1371/journal.ppat.1006512

## Citations

1. https://www.uniprot.org/uniprotkb/P61626
2. https://doi.org/10.1016/j.molimm.2010.10.008
3. https://doi.org/10.1111/j.1432-1033.1989.tb14857.x
4. https://doi.org/10.1016/0006-291x(88
5. https://doi.org/10.1016/j.ijbiomac.2025.139789
6. https://patents.google.com/patent/US5928928
7. https://doi.org/10.1002/pro.5560060227
8. https://rcsb.org/structure/1JKA
9. https://www.ebi.ac.uk/thornton-srv/m-csa/entry/203
10. https://doi.org/10.1038/35090602
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC7919404
12. https://eprints.ncl.ac.uk/20779
13. https://pmc.ncbi.nlm.nih.gov/articles/PMC1539615
14. https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/85055745
15. https://ouci.dntb.gov.ua/works/4KOweLN4
16. https://pmc.ncbi.nlm.nih.gov/articles/PMC1933452
17. https://www.jci.org/articles/view/115407
18. https://doi.org/10.1172/JCI2410
19. https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/77088405
20. https://pmc.ncbi.nlm.nih.gov/articles/PMC1224176
21. https://pmc.ncbi.nlm.nih.gov/articles/PMC2715323
22. https://www.proteinatlas.org/ENSG00000090382-LYZ/single+cell
23. https://pmc.ncbi.nlm.nih.gov/articles/PMC39956
24. https://pmc.ncbi.nlm.nih.gov/articles/PMC2109343
25. https://doi.org/10.1016/j.chom.2009.12.008
26. https://pmc.ncbi.nlm.nih.gov/articles/PMC3165460
27. https://pmc.ncbi.nlm.nih.gov/articles/PMC5702267
28. https://www.jci.org/articles/view/57761/figure/2
29. https://scilit.net/publications/17379dffa75653931c7a829ca4c0eb97
30. https://pubmed.ncbi.nlm.nih.gov/32814028/
31. https://doi.org/10.1038/362553a0
32. https://doi.org/10.1038/385787a0
33. https://doi.org/10.1038/s41467-024-54091-7
34. https://doi.org/10.1016/j.ekir.2023.05.007
35. https://doi.org/10.3390/nu17233730
36. https://doi.org/10.1371/journal.ppat.1006512
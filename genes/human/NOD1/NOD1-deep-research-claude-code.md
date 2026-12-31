---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:03:17.285901'
end_time: '2026-12-24T23:07:41.461475'
duration_seconds: 264.18
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: NOD1
  gene_symbol: NOD1
  uniprot_accession: Q9Y239
  protein_description: 'RecName: Full=Nucleotide-binding oligomerization domain-containing
    protein 1 {ECO:0000303|PubMed:10329646}; Short=hNod1 {ECO:0000303|PubMed:16211083};
    AltName: Full=Caspase recruitment domain-containing protein 4 {ECO:0000303|PubMed:10224040};'
  gene_info: Name=NOD1 {ECO:0000303|PubMed:10329646, ECO:0000312|HGNC:HGNC:16390};
    Synonyms=CARD4 {ECO:0000303|PubMed:10224040};
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the NOD1-NOD2 family. .
  protein_domains: CARD. (IPR001315); DEATH-like_dom_sf. (IPR011029); Leu-rich_rpt.
    (IPR001611); LRR_dom_sf. (IPR032675); NACHT_NTPase. (IPR007111)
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
  num_turns: 47
  total_cost_usd: 2.3202303500000006
  session_id: 675e1401-dac0-49e5-8b68-2e29ac56a42d
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 48
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9Y239
- **Protein Description:** RecName: Full=Nucleotide-binding oligomerization domain-containing protein 1 {ECO:0000303|PubMed:10329646}; Short=hNod1 {ECO:0000303|PubMed:16211083}; AltName: Full=Caspase recruitment domain-containing protein 4 {ECO:0000303|PubMed:10224040};
- **Gene Information:** Name=NOD1 {ECO:0000303|PubMed:10329646, ECO:0000312|HGNC:HGNC:16390}; Synonyms=CARD4 {ECO:0000303|PubMed:10224040};
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the NOD1-NOD2 family. .
- **Key Domains:** CARD. (IPR001315); DEATH-like_dom_sf. (IPR011029); Leu-rich_rpt. (IPR001611); LRR_dom_sf. (IPR032675); NACHT_NTPase. (IPR007111)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "NOD1" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'NOD1' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **NOD1** (gene ID: NOD1, UniProt: Q9Y239) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I have the search results for NOD1's ligand binding, ER stress role and localisation, and I'm now reading the cached abstracts of the key primary papers before writing the report.

# NOD1 (human, UniProt Q9Y239): functional research report

## Summary

NOD1 (synonym CARD4) is an intracellular pattern-recognition receptor of the NLR family. It is a sensor and signalling scaffold, not an enzyme acting on a metabolic substrate or a transporter.

- **Ligand:** peptidoglycan fragments containing γ-D-glutamyl-meso-diaminopimelic acid (iE-DAP). Human NOD1 prefers the tripeptide form (TriDAP).
- **Output:** ligand-activated NOD1 oligomerises and recruits the kinase RIPK2 through a CARD–CARD contact. RIPK2 then drives NF-κB and MAP kinase signalling, and so chemokine and cytokine production.
- **Location:** NOD1 is made as a cytosolic protein. It signals from the cytosolic face of membranes, namely the plasma membrane at bacterial entry sites and endosomes. This depends on S-palmitoylation.

**Identity check.** The symbol, the organism and the CARD–NACHT–LRR architecture all match the literature cited here. Older papers call the gene CARD4, and RIPK2 also appears as RIP2 or RICK.

**Evidence depth.** I read many primary papers only as abstracts, and some only through search-result summaries. These are marked † in the reference list. UniProt mutagenesis notes are cited as UniProt.

## 1. Domain architecture

| Region (UniProt numbering) | Role | Key evidence |
|---|---|---|
| CARD, 15–105 | Recruits RIPK2 | NMR structure and mutagenesis [1]; 1.9 Å crystal structure [2] |
| NACHT, 196–531 (predicted ATP site 202–209) | Nucleotide-dependent switch and oligomerisation | ATP binding [3]; mutagenesis [4,5] |
| LRRs, about 632–946 | Ligand recognition | Direct binding [6]; mutagenesis [7,8] |
| Cys558, Cys567, Cys952 | S-palmitoylation | [8,9] |

I found no experimental structure of full-length NOD1 or of its LRR domain bound to ligand. The PDB entries listed by UniProt cover only the CARD [8].

**CARD.**
- RIPK2 binding depends on acidic NOD1 residues pairing with basic RIPK2 residues [1].
- UniProt records that V41A, E53K, D54K, E56K and R69E abolish RIPK2 interaction [8].
- Individual residues are less settled. A later study confirmed E53 and D54 as critical, but found that E56A still signalled [10].
- The CARD crystallises as a helix-swapped, disulfide-linked dimer [2]. Its relevance in cells is unproven.

**Isoforms.** Isoform 3 lacks residues 819–846 and does not efficiently recognise iE-DAP [8]. The deleted segment includes Trp820, whose mutation reduces ligand binding, so the two observations are consistent.

## 2. Primary function: sensing DAP-type peptidoglycan

### Ligand specificity

- Human NOD1 detects a DAP-containing GlcNAc-MurNAc tripeptide found in Gram-negative peptidoglycan. In epithelial cells it was reported as indispensable for sensing intracellular Gram-negative bacteria [11].
- The minimal core is the dipeptide iE-DAP. Nod1-deficient mouse macrophages did not secrete cytokines in response to synthetic iE-DAP [12].
- NOD2 instead senses the GlcNAc-MurNAc dipeptide, so the two receptors read different parts of peptidoglycan [13].
- **Species difference:** human NOD1 needs a tripeptide, whereas mouse Nod1 detects a tetrapeptide. Human NOD1 therefore responds poorly to tracheal cytotoxin, which mouse Nod1 detects efficiently [14]. Mouse ligand data should not be transferred to human NOD1 without checking.

**An early claim that was superseded.** The 2001 report that NOD1 confers responsiveness to lipopolysaccharide [15] predates the identification of the peptidoglycan ligand. It is best read as evidence of cytosolic bacterial sensing, not of LPS recognition. Contaminating peptidoglycan is the likely explanation, though that is my inference.

### Evidence for direct binding

- Surface plasmon resonance and atomic force microscopy showed Tri-DAP binding NOD1 with a Kd of 34.5 µM. Deleting the LRRs abolished binding, and muramyl dipeptide did not bind significantly [6].
- Mutations at His788, Lys790, Gly792, Glu816, Gly818, Trp820 and Trp874 reduce iE-DAP recognition. These map to the concave LRR surface [7,8,10].
- E816D increases recognition of tetrapeptide ligands, which links this position to the human–mouse difference [8].

The measured affinity is modest. A 2023 review notes that it is still undetermined whether cofactors or accessory proteins take part in ligand binding [16].

### Nucleotide dependence

- Purified NOD1 binds ATP with an apparent Kd of 25 nM and ADP about 10-fold more weakly. It does not detectably bind AMP or dATP [3].
- It is mainly monomeric, and shifts to larger species with γ-Tri-DAP plus Mg/ATP [3].
- Mutational analysis indicates that an intact Walker A box and the Mg-coordinating aspartate are needed for activation, which suggests a hydrolysis step [4].
- E288K, in the extended Walker B motif, inactivates NOD1, whereas the equivalent NOD2 change is hyperactivating. Other changes near the NOD1 ATP/Mg²⁺ site (R237Q, D287E) are hyperactive [5].

I found no direct measurement of ATP hydrolysis by purified human NOD1. ATP binding is well supported, but ATPase activity is inferred from mutants. Any hydrolysis would serve the conformational switch rather than a metabolic reaction.

## 3. Signalling pathway

**1. Ligand delivery.** Ligands reach the cytosol by several routes:
- a bacterial type IV secretion system, as with *Helicobacter pylori cag* [17];
- invasive bacteria such as *Shigella* [18] and *Chlamydophila pneumoniae* [19];
- outer membrane vesicles [20];
- clathrin-dependent endocytosis, with SLC15A4 proposed as the endosomal exporter in HEK293T cells [21];
- SLC46A2, reported to deliver DAP-muropeptides in keratinocytes, mainly from mouse data [22].

**2. Receptor maturation.** HSP90 is needed to keep NOD1 stable. SGT1 is needed for its activation but not its stability [23].

**3. RIPK2 polymerisation.** The NOD1 CARD stimulates the RIPK2 CARD to form filaments called RIPosomes, resolved by cryo-EM at 4.1 Å [24]. A 2026 modelling study proposes that NOD1 CARDs form a scaffold accommodating RIPK2 rings at the filament ends [25]. That study is purely computational.

**4. Ubiquitin scaffold.**
- XIAP binds RIPK2 through its BIR2 domain. XIAP-deficient cells show markedly reduced NF-κB activation by NOD1 and NOD2 [26].
- RIPK2 polyubiquitination recruits TAK1, which is essential for NOD1-induced signalling [27].
- RIPK2 kinase activity appears dispensable in NOD2 signalling, where its scaffolding role matters [28]. Applying this to NOD1 is reasonable but less directly tested.
- The ubiquitination site is disputed. Lys209 was reported as essential [27], but a later study could not detect ubiquitination there [29].

**5. Output.**
- NF-κB and JNK are activated during *Shigella* infection [18].
- Silencing NOD1 in human endothelial cells markedly reduced IL-8 release induced by *C. pneumoniae* [19].
- In mice, Nod1 ligands induced chemokines and recruited inflammatory cells. They did not induce TNFα, IL-12 or IFNγ, which suggests leukocyte recruitment is the main role [30].

**Interferon branch.** In epithelial cells, NOD1 can signal through RIPK2, TRAF3, TBK1/IKKε and IRF7 to type I interferon. Nod1-deficient mice are more susceptible to *H. pylori* [31].

### Negative regulation

- Ubiquitin competes with RIPK2 for the NOD1 CARD. Mutants that cannot bind ubiquitin signal more strongly [32].
- IRGM and p62/SQSTM1 direct NOD1/2, RIPK2 and RIPosomes to selective autophagy [33].
- RNF34 adds Lys48-linked chains that promote proteasomal degradation of NOD1 [8].
- OLFM4 associates with NOD1 and NOD2 and dampens NF-κB activation during *H. pylori* infection [34].

## 4. Where NOD1 acts

- **Cytosol and plasma membrane.** In human epithelial cells NOD1 is found in both. Membrane association requires signalling competence and intact actin. During *Shigella* infection NOD1 is recruited to the entry site, where it colocalises with NEMO [35].
- **Palmitoylation.** ZDHHC5-mediated S-palmitoylation is required for membrane recruitment and for signalling [9]. NOD1 is therefore a lipid-anchored peripheral protein, not a transmembrane one.
- **Early endosomes.** Peptidoglycan from outer membrane vesicles colocalises with NOD1 and RIPK2 in EEA1-positive endosomes [20].
- **Polarised epithelium.** Apical and basolateral recruitment is recorded [8], in a study linking NOD1 to GEF-H1 [36].

**Interpretation.** The cytosol is the resting location. The cytosolic face of the plasma membrane and endosomes is the best-supported site of active signalling.

**Expression.** Transcripts are highest in heart, skeletal muscle, pancreas, spleen and ovary, with detection in many other tissues [8].

## 5. Additional roles, by strength of evidence

### Reasonably supported

- **Sensing effector-driven Rho GTPase activation.** *Salmonella* SopE activates RAC1 and CDC42, which triggers NOD1–RIPK2–NF-κB signalling. SopE, RAC1, CDC42, NOD1 and HSP90 were reported in one complex [37]. GEF-H1 binds NOD1 and is needed for responses to γTriDAP and to the *Shigella* effectors IpgB2 and OspB [36]. The cofilin phosphatase SSH1 also links NOD1 to actin [38].
- **Autophagy at entry sites.** NOD1 and NOD2 recruit ATG16L1 to the plasma membrane independently of RIPK2 and NF-κB [39]. The NOD1 CARD binds ATG16L1 directly [32].

### Emerging or contested

- **ER and cellular stress.** NOD1/2 are needed for IL-6 induction by ER stressors, through IRE1α and TRAF2 [40]. A later study proposes that cytosolic sphingosine-1-phosphate binds the nucleotide-binding domain directly, unlike peptidoglycan, which is sensed by the LRRs [41]. A 2023 review still considers the mechanism of ER stress sensing unclear [16].
- **Antiviral signalling.** NOD1 promotes MDA5–MAVS complex formation. Most of this work is in zebrafish, although the NOD1–MDA5 and NOD1–TRAF3 interactions were confirmed in human [42].
- **Insulin trafficking.** In mouse beta cells, Nod1 moves to insulin granules and recruits Rip2 and Rab1a [43]. I found no human confirmation.

### Weak as a core function

- **Apoptosis.** The founding paper showed that NOD1 promotes caspase-9-induced apoptosis [44]. This predates ligand discovery, and later work centres on RIPK2 and NF-κB. Caspase activation should not be treated as the primary function.

## 6. Recent developments and caveats

**NOD1 is one of several cytosolic sensors of Gram-negative bacteria.** The ALPK1–TIFA pathway senses bacterial heptose metabolites. In *H. pylori* infection a TIFA response precedes NOD1 activation, and NOD1 knockout did not abolish the early *cag*-dependent IL-8 response [45]. Older studies that credited all such NF-κB activation to NOD1 need re-reading in this light.

**Difference from NOD2 in disease.** NOD2 gain-of-function variants cause Blau syndrome. Equivalent NOD1 mutations do not reproduce the NOD2 phenotype, which indicates distinct regulation [5]. Reviews describe associations of NOD1 variants with ulcerative colitis, asthma and other inflammatory conditions, but not as direct genetic markers of disease [16].

**Applications.**
- iE-DAP derivatives are standard research agonists.
- Nodinitib-1 (ML130) is a selective inhibitor of NOD1-induced NF-κB activation. It appears to alter NOD1 conformation and subcellular targeting [46]. A vendor lists an IC50 of 0.56 µM and 36-fold selectivity over NOD2, which I did not check against the primary paper.
- A 2025 review covers metabolic roles in adipose tissue, liver and beta cells [47].
- I found no reported clinical trial of a NOD1-specific drug, though I did not search trial registries.

## 7. Evolutionary evidence

In the PANTHER tree held in this repository, the curated ancestral node for NOD1 is at Euteleostomi (bony vertebrates). It has 14 descendants in 14 species, and no duplications lie on the path to human NOD1. Mouse Nod1 is a one-to-one ortholog with 80% identity over 651 aligned columns [48]. This supports conservation of the core function: pattern recognition, NF-κB activation and antibacterial defence. Fine ligand specificity has diverged, as the tripeptide–tetrapeptide difference shows [14].

## 8. Implications for functional annotation

| Aspect | Best-supported description | Confidence |
|---|---|---|
| Molecular function | Pattern recognition receptor activity | High |
| Molecular function | Binding of DAP-type muropeptides | High; affinity modest |
| Molecular function | CARD-mediated RIPK2 recruitment | High |
| Molecular function | ATP binding | High |
| Molecular function | ATP hydrolysis | Inferred from mutants |
| Biological process | NOD1 signalling pathway; positive regulation of canonical NF-κB signalling | High |
| Biological process | Defence response to Gram-negative bacteria | High |
| Biological process | ER stress response, antiviral signalling | Moderate to low |
| Biological process | Apoptosis | Low as a core role |
| Cellular component | Cytosol; plasma membrane (cytosolic face) | High |
| Cellular component | Early endosome | Moderate |

Two annotation cautions follow:
- "Peptidoglycan binding" is true but broad, because NOD1 recognises small soluble DAP-muropeptides rather than polymeric cell wall.
- NOD1 is specific for DAP-type ligands. "Cellular response to muramyl dipeptide" describes NOD2 biology. The repository's GOA file cites PMID 25093298 [5] for this term on NOD1. That paper's NOD1 assays, in the sections I read, used iE-DAP, so the annotation deserves checking.

## 9. Open questions

1. What does ligand-bound, full-length NOD1 look like?
2. Does NOD1 hydrolyse ATP, and does hydrolysis activate or reset the receptor?
3. Do Rho GTPase and ER stress signals act on NOD1 directly, or do they increase its access to peptidoglycan traces?
4. Is sphingosine-1-phosphate a physiological ligand in human tissue?
5. How much does NOD1 contribute relative to ALPK1–TIFA in human infection?

## References

† = read only as a search-result summary or abstract excerpt, or known only through a secondary source. Other primary papers were read as cached abstracts unless noted.

1. Manon F et al. *J Mol Biol* 2007;365:160–74. [doi:10.1016/j.jmb.2006.09.067](https://doi.org/10.1016/j.jmb.2006.09.067)
2. Srimathi T et al. *Biochemistry* 2008;47:1319–25. [doi:10.1021/bi7016602](https://doi.org/10.1021/bi7016602)
3. Askari N et al. *J Biotechnol* 2011;157:75–81 (article read in part). [PMC3249515](https://pmc.ncbi.nlm.nih.gov/articles/PMC3249515/)
4. † Zurek B et al. *Innate Immun* 2012;18:100–11. [PMID 21310790](https://pubmed.ncbi.nlm.nih.gov/21310790/)
5. Parkhouse R et al. *FEBS Lett* 2014;588:3382–9 (full-text excerpts read). [PMC4158908](https://pmc.ncbi.nlm.nih.gov/articles/PMC4158908)
6. † Laroui H et al. *J Biol Chem* 2011. [PMID 21757725](https://pubmed.ncbi.nlm.nih.gov/21757725/)
7. † "Identification of the critical residues involved in peptidoglycan detection by Nod1", 2005. [PMID 16172124](https://pubmed.ncbi.nlm.nih.gov/16172124/)
8. UniProt Q9Y239, NOD1_HUMAN. [Entry](https://www.uniprot.org/uniprotkb/Q9Y239/entry)
9. Lu Y et al. *Science* 2019;366:460–7. [doi:10.1126/science.aau6391](https://doi.org/10.1126/science.aau6391)
10. Boyle JP et al. *Front Immunol* 2013;4:317 (article read in part). [Link](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2013.00317/full)
11. Girardin SE et al. *Science* 2003;300:1584–7. [doi:10.1126/science.1084677](https://doi.org/10.1126/science.1084677)
12. Chamaillard M et al. *Nat Immunol* 2003;4:702–7. [doi:10.1038/ni945](https://doi.org/10.1038/ni945)
13. Girardin SE et al. *J Biol Chem* 2003;278:41702–8. [doi:10.1074/jbc.M307198200](https://doi.org/10.1074/jbc.M307198200)
14. Magalhaes JG et al. *EMBO Rep* 2005;6:1201–7. [PMC1369207](https://pmc.ncbi.nlm.nih.gov/articles/PMC1369207)
15. Inohara N et al. *J Biol Chem* 2001;276:2551–4. [doi:10.1074/jbc.M009728200](https://doi.org/10.1074/jbc.M009728200)
16. Dixon CL, Wu A, Fairn GD. *Front Immunol* 5 Oct 2023;14:1242659 (review, read in part). [Link](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2023.1242659/full)
17. † Viala J et al. *Nat Immunol* 2004;5:1166–74. [doi:10.1038/ni1131](https://www.doi.org/10.1038/NI1131)
18. † Girardin SE et al. *EMBO Rep* 2001;2:736–42. [PMID 11463746](https://pubmed.ncbi.nlm.nih.gov/11463746/)
19. Opitz B et al. *Circ Res* 2005;96:319–26. [doi:10.1161/01.RES.0000155721.83594.2c](https://doi.org/10.1161/01.RES.0000155721.83594.2c)
20. † Irving AT et al. *Cell Host Microbe* 2014;15:623–36. [doi:10.1016/j.chom.2014.04.001](https://doi.org/10.1016/j.chom.2014.04.001)
21. † Lee J et al. *J Biol Chem* 2009;284:23818–29. [PMC2749154](https://pmc.ncbi.nlm.nih.gov/articles/PMC2749154)
22. † Bharadwaj R et al. *Immunity* 2023. [PMC10195032](https://pmc.ncbi.nlm.nih.gov/articles/PMC10195032)
23. da Silva Correia J et al. *PNAS* 2007;104:6764–9. [doi:10.1073/pnas.0610926104](https://doi.org/10.1073/pnas.0610926104)
24. Gong Q et al. *Nat Commun* 2018;9:4993. [doi:10.1038/s41467-018-07447-9](https://doi.org/10.1038/s41467-018-07447-9)
25. Maharana J et al. *PLoS Comput Biol* 29 May 2026;22:e1014311 (article read in part). [Link](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1014311)
26. Krieg A et al. *PNAS* 2009;106:14524–9. [doi:10.1073/pnas.0907131106](https://doi.org/10.1073/pnas.0907131106)
27. † "A critical role of RICK/RIP2 polyubiquitination in Nod-induced NF-κB activation." *EMBO J* 2008;27. [PMC2234345](https://pmc.ncbi.nlm.nih.gov/articles/PMC2234345)
28. † Hrdinka M et al. *EMBO J* 2018;37:e99372. [doi:10.15252/embj.201899372](https://doi.org/10.15252/embj.201899372)
29. † *EMBO Rep* 2020, RIPK2 kinase C-lobe regulatory region and XIAP binding. [PMC7645253](https://pmc.ncbi.nlm.nih.gov/articles/PMC7645253) (link matched from search results; article not opened)
30. † Masumoto J et al. *J Exp Med* 2006;203:203–13. [PMC2118074](https://pmc.ncbi.nlm.nih.gov/articles/PMC2118074)
31. † Watanabe T et al. *J Clin Invest* 2010;120:1645–62. [PMC2860924](https://pmc.ncbi.nlm.nih.gov/articles/PMC2860924)
32. Ver Heul AM et al. *J Biol Chem* 2013;288:6890–902. [doi:10.1074/jbc.M112.413781](https://doi.org/10.1074/jbc.M112.413781)
33. Mehto S et al. *EMBO J* 2022;41:e111289. [doi:10.15252/embj.2022111289](https://doi.org/10.15252/embj.2022111289)
34. Liu W et al. *PNAS* 2010;107:11056–61. [doi:10.1073/pnas.1001269107](https://doi.org/10.1073/pnas.1001269107)
35. Kufer TA et al. *Cell Microbiol* 2008;10:477–86. [doi:10.1111/j.1462-5822.2007.01062.x](https://doi.org/10.1111/j.1462-5822.2007.01062.x)
36. Fukazawa A et al. *PLoS Pathog* 2008;4:e1000228. [doi:10.1371/journal.ppat.1000228](https://doi.org/10.1371/journal.ppat.1000228)
37. † Keestra AM et al. *Nature* 2013. [doi:10.1038/nature12025](https://dx.doi.org/10.1038/nature12025)
38. † "The cofilin phosphatase Slingshot homolog 1 (SSH1) links NOD1 signaling to actin remodeling." *PLoS Pathog* 2014. [PMC4154870](https://pmc.ncbi.nlm.nih.gov/articles/PMC4154870)
39. † Travassos LH et al. *Nat Immunol* 2010;11:55–62. [doi:10.1038/ni.1823](https://www.doi.org/10.1038/NI.1823)
40. † Keestra-Gounder AM et al. *Nature* 2016. [PMC4869892](https://pmc.ncbi.nlm.nih.gov/articles/PMC4869892)
41. Pei G et al. *EMBO J* 2021;40:e106272. [doi:10.15252/embj.2020106272](https://doi.org/10.15252/embj.2020106272)
42. Wu XM et al. *J Immunol* 2020;204:2216–31. [doi:10.4049/jimmunol.1900667](https://doi.org/10.4049/jimmunol.1900667)
43. † Zhang et al. *Cell Res* 2019;29. [PMC6796897](https://pmc.ncbi.nlm.nih.gov/articles/PMC6796897)
44. Inohara N et al. *J Biol Chem* 1999;274:14560–7. [doi:10.1074/jbc.274.21.14560](https://doi.org/10.1074/jbc.274.21.14560)
45. † Gall A et al. 2017, TIFA signalling in *H. pylori* infection. [PMC5559637](https://pmc.ncbi.nlm.nih.gov/articles/PMC5559637) (link matched from search results; article not opened)
46. † "Discovery and characterization of 2-aminobenzimidazole derivatives as selective NOD1 inhibitors." *Chem Biol* 2011. [PMID 21802003](https://pubmed.ncbi.nlm.nih.gov/21802003/); vendor data: [Selleck](https://www.selleckchem.com/products/ml130.html)
47. † "NOD1: a metabolic modulator." *Front Endocrinol* 2025. [PMID 39906040](https://pubmed.ncbi.nlm.nih.gov/39906040/)
48. PANTHER/PAINT node PTN002789231, from the repository file `genes/human/NOD1/NOD1-phylo.yaml`.

## Citations

1. https://doi.org/10.1016/j.jmb.2006.09.067
2. https://doi.org/10.1021/bi7016602
3. https://pmc.ncbi.nlm.nih.gov/articles/PMC3249515/
4. https://pubmed.ncbi.nlm.nih.gov/21310790/
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC4158908
6. https://pubmed.ncbi.nlm.nih.gov/21757725/
7. https://pubmed.ncbi.nlm.nih.gov/16172124/
8. https://www.uniprot.org/uniprotkb/Q9Y239/entry
9. https://doi.org/10.1126/science.aau6391
10. https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2013.00317/full
11. https://doi.org/10.1126/science.1084677
12. https://doi.org/10.1038/ni945
13. https://doi.org/10.1074/jbc.M307198200
14. https://pmc.ncbi.nlm.nih.gov/articles/PMC1369207
15. https://doi.org/10.1074/jbc.M009728200
16. https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2023.1242659/full
17. https://www.doi.org/10.1038/NI1131
18. https://pubmed.ncbi.nlm.nih.gov/11463746/
19. https://doi.org/10.1161/01.RES.0000155721.83594.2c
20. https://doi.org/10.1016/j.chom.2014.04.001
21. https://pmc.ncbi.nlm.nih.gov/articles/PMC2749154
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC10195032
23. https://doi.org/10.1073/pnas.0610926104
24. https://doi.org/10.1038/s41467-018-07447-9
25. https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1014311
26. https://doi.org/10.1073/pnas.0907131106
27. https://pmc.ncbi.nlm.nih.gov/articles/PMC2234345
28. https://doi.org/10.15252/embj.201899372
29. https://pmc.ncbi.nlm.nih.gov/articles/PMC7645253
30. https://pmc.ncbi.nlm.nih.gov/articles/PMC2118074
31. https://pmc.ncbi.nlm.nih.gov/articles/PMC2860924
32. https://doi.org/10.1074/jbc.M112.413781
33. https://doi.org/10.15252/embj.2022111289
34. https://doi.org/10.1073/pnas.1001269107
35. https://doi.org/10.1111/j.1462-5822.2007.01062.x
36. https://doi.org/10.1371/journal.ppat.1000228
37. https://dx.doi.org/10.1038/nature12025
38. https://pmc.ncbi.nlm.nih.gov/articles/PMC4154870
39. https://www.doi.org/10.1038/NI.1823
40. https://pmc.ncbi.nlm.nih.gov/articles/PMC4869892
41. https://doi.org/10.15252/embj.2020106272
42. https://doi.org/10.4049/jimmunol.1900667
43. https://pmc.ncbi.nlm.nih.gov/articles/PMC6796897
44. https://doi.org/10.1074/jbc.274.21.14560
45. https://pmc.ncbi.nlm.nih.gov/articles/PMC5559637
46. https://pubmed.ncbi.nlm.nih.gov/21802003/
47. https://www.selleckchem.com/products/ml130.html
48. https://pubmed.ncbi.nlm.nih.gov/39906040/
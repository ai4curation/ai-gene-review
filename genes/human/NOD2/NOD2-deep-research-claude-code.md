---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:03:17.360440'
end_time: '2026-12-24T23:05:50.771533'
duration_seconds: 153.41
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: NOD2
  gene_symbol: NOD2
  uniprot_accession: Q9HC29
  protein_description: 'RecName: Full=Nucleotide-binding oligomerization domain-containing
    protein 2 {ECO:0000303|PubMed:11087742}; AltName: Full=Caspase recruitment domain-containing
    protein 15 {ECO:0000303|PubMed:11528384}; AltName: Full=Inflammatory bowel disease
    protein 1;'
  gene_info: Name=NOD2 {ECO:0000303|PubMed:11087742, ECO:0000312|HGNC:HGNC:5331};
    Synonyms=CARD15 {ECO:0000303|PubMed:11528384};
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
  web_search_requests: 21
  num_turns: 35
  total_cost_usd: 1.7351035
  session_id: 1729d279-cdd3-4862-b2bd-61dac04712b4
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 1
citation_count: 41
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9HC29
- **Protein Description:** RecName: Full=Nucleotide-binding oligomerization domain-containing protein 2 {ECO:0000303|PubMed:11087742}; AltName: Full=Caspase recruitment domain-containing protein 15 {ECO:0000303|PubMed:11528384}; AltName: Full=Inflammatory bowel disease protein 1;
- **Gene Information:** Name=NOD2 {ECO:0000303|PubMed:11087742, ECO:0000312|HGNC:HGNC:5331}; Synonyms=CARD15 {ECO:0000303|PubMed:11528384};
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the NOD1-NOD2 family. .
- **Key Domains:** CARD. (IPR001315); DEATH-like_dom_sf. (IPR011029); Leu-rich_rpt. (IPR001611); LRR_dom_sf. (IPR032675); NACHT_NTPase. (IPR007111)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "NOD2" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'NOD2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **NOD2** (gene ID: NOD2, UniProt: Q9HC29) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# NOD2 (UniProt Q9HC29): functional research report

## 1. Identity check and evidence base

**Identity is confirmed.** The literature on human *NOD2* (synonym *CARD15*) matches the UniProt entry. The founding paper describes two N-terminal CARDs, a nucleotide-binding domain and C-terminal leucine-rich repeats (LRRs) [1]. I found no symbol ambiguity. "Nod2" often means the mouse protein, and I flag mouse evidence below.

**Depth of evidence.** Most primary papers were read as abstracts, several of them from the project's publication cache. Others were seen only as search extracts of abstracts, full texts or press material. Statements marked "UniProt" come from the curated Q9HC29 record, and I did not re-check the papers it cites.

## 2. Summary

- **Primary function:** NOD2 is an intracellular pattern-recognition receptor for muramyl dipeptide (MDP), a fragment of bacterial peptidoglycan [2,3]. The form that activates it in cells is 6-O-phospho-MDP, made by the host kinase NAGK [4].
- **Molecular role:** It is a ligand-gated signalling scaffold. Purified NOD2 binds and hydrolyses ATP [5], but this is best read as part of its conformational switch, not as a metabolic enzyme activity.
- **Core pathway:** NOD2 binds the adaptor kinase RIPK2 through CARD–CARD contacts. RIPK2 then polymerises and is ubiquitinated, which activates NF-κB and MAPK signalling [1,6–10].
- **Site of action:** It is a cytosolic protein that signals at the cytoplasmic face of the plasma membrane and of endosomes. S-palmitoylation supports this recruitment [11–14].
- **Disease:** Loss-of-function variants predispose to Crohn's disease. Gain-of-function variants cause Blau syndrome and early-onset sarcoidosis [2,15–17].

## 3. Domain architecture and activation

| Region | Role | Evidence |
|---|---|---|
| Tandem CARDs (N-terminal) | Bind the RIPK2 CARD and nucleate its filaments | Interaction assays [1]; reconstitution and cryo-EM of RIPK2 filaments [6,7] |
| NACHT/NOD | Binds nucleotide; controls autoinhibition and oligomerisation | ATP binding and hydrolysis [5]; rabbit crystal structure [16]; Blau variant mapping [17] |
| LRR (C-terminal) | Recognises MDP; contributes to regulation | Mutagenesis [18]; binding to the purified LRR domain [19] |

**Resting state.** The rabbit NOD2 crystal structure (CARDs deleted) shows a closed, ADP-bound, inactive conformation. Most Blau and early-onset sarcoidosis mutations map to interfaces between NOD subdomains, where they probably loosen the closed state. Crohn's-associated mutations are spread throughout the protein [16].

**Nucleotide cycle.** Purified NOD2 binds and hydrolyses ATP, and ATP binding enhances both MDP binding and self-association [5]. Blau variants cluster at the ATP/Mg²⁺ site and in helical domain 1. This suggests that they disturb ATP hydrolysis and autoinhibition, respectively [17].

**Structural gap.** I found no published structure of full-length, ligand-bound human NOD2. A Harvard thesis abstract reports a cryo-EM reconstruction of a monomeric core lacking the CARDs, but its activated assemblies were too heterogeneous to resolve [20]. This is not peer-reviewed journal evidence.

## 4. Ligand specificity

**MDP is the minimal cognate ligand.**
- NOD2 responds to MurNAc-L-Ala-D-isoGln. Swapping L-Ala for D-Ala, or D-isoGln for L-isoGln, abolishes activity [2].
- Because MDP is common to bacterial peptidoglycans, NOD2 acts as a general peptidoglycan sensor [3].
- NOD1 differs: it senses a diaminopimelate-containing muropeptide found mostly in Gram-negative bacteria [21].

**Binding is direct.**
- Human NOD2 from insect cells bound immobilised MDP with a K_D of 51 ± 18 nM [22].
- The isolated LRR domain bound with a K_D of 212 ± 24 nM, and both the peptide and sugar portions contributed [19].
- These are surface plasmon resonance values, so they may not equal solution affinities.
- The unnatural MDP-(L) isomer still bound (150 ± 24 nM) [22] even though such changes abolish signalling [2]. Binding alone therefore does not explain activation.

**NAGK licenses the ligand.** A genetic screen found NAGK to be essential for MDP sensing. NAGK phosphorylates the C6 hydroxyl of the MurNAc moiety. The authors conclude that phosphorylated MDP, and not unmodified MDP, is the NOD2 agonist. Macrophages from NAGK-deficient mice do not sense MDP at all [4].

*Unresolved point:* the earlier binding studies used unphosphorylated MDP and still measured nanomolar affinity. How those results fit with the NAGK requirement remains to be settled structurally.

**Proposed non-peptidoglycan ligands (weaker support as core functions)**

| Proposed input | Finding | Assessment |
|---|---|---|
| Viral ssRNA | NOD2 used MAVS to activate IRF3 and IFN-β; *Nod2*-deficient mice were more susceptible to virus [23] | Published experimental support; secondary to MDP sensing |
| Sphingosine-1-phosphate | Reported to bind the nucleotide-binding domains of NOD1/2 and activate NF-κB during cell stress [24] | Interesting; I found no independent replication |
| ER stress | NOD1/2 mediate inflammation downstream of IRE1α–TRAF2 [25] | Contested: a later paper attributes the response to trace peptidoglycan in serum [26] |

## 5. Signalling pathway

1. **Ligand delivery.** The endolysosomal transporters SLC15A3 and SLC15A4 export MDP from endosomes. They are selectively required for responses to endosomally derived MDP in dendritic cells [13].
2. **Licensing.** NAGK converts MDP to 6-O-phospho-MDP [4].
3. **Activation.** NOD2 opens and self-associates [5,16].
4. **RIPK2 nucleation.** The NOD2 tandem CARDs bind one end of the RIPK2 CARD filament, suggesting directional nucleation [6]. A 4.1 Å structure of the RIPK2 CARD filament supports a self-propagating "RIPosome" [7].
5. **Ubiquitination.** XIAP ubiquitinates RIPK2 and recruits the linear ubiquitin assembly complex, LUBAC [8]. XIAP mutations that cause the immunodeficiency XLP2 abolish XIAP–RIPK2 binding and impair signalling [9].
6. **Output.** NF-κB and MAPK activation drives cytokine production [10]. NOD2-induced NF-κB activation requires IKKγ [1].

**RIPK2 acts mainly as a scaffold here.** Two independent studies found its kinase activity dispensable for NOD2 signalling. RIPK2 inhibitors work instead by blocking XIAP binding [10,27].

**Autophagy branch.** NOD1 and NOD2 recruit ATG16L1 to the plasma membrane at bacterial entry sites, independently of RIPK2 and NF-κB. The Crohn's frameshift mutant fails to do this [28]. In human dendritic cells, MDP-induced autophagy supported bacterial handling and MHC class II presentation, but this effect did depend on RIPK2 [29]. The two studies therefore differ on RIPK2 dependence, possibly because of cell type or readout.

**Inflammasome link.** UniProt cites one study in which a NOD2–NLRP1 complex promotes caspase-1-dependent IL-1β release. The record itself words this tentatively ("may also be involved").

**Negative regulation (UniProt).** Reported mechanisms include:
- ERBIN, which inhibits activation, and MAPKBP1, which blocks oligomerisation.
- TRIM27-mediated ubiquitination and NLRP12-promoted proteasomal degradation.
- IRGM-directed autophagy of NOD2–RIPK2 complexes.
- MDP-induced degradation of NOD2, which produces tolerance.

## 6. Localization

- **Cytosol:** In ileal Paneth cells, endogenous NOD2 lies in the cytosol close to the antimicrobial granules [30].
- **Plasma membrane:** Wild-type NOD2, but not the 3020insC mutant, associates with the surface membranes of intestinal epithelial cells. This targeting is required for MDP-induced NF-κB activation [11]. UniProt also lists the basolateral membrane.
- **Endosomes:** NOD2 and RIPK2 are recruited to endosomal membranes, possibly in a complex with SLC15A3 or SLC15A4 [13].
- **Mitochondrion:** UniProt lists this location from the antiviral study. I consider it context-specific.

**Lipid switch.** ZDHHC5 S-palmitoylates NOD1 and NOD2. The modification is required for membrane recruitment and signalling, and several disease-associated variants are poorly palmitoylated [12]. Palmitoylation also protects NOD2 from p62-mediated autophagic degradation [31]. ABHD17 enzymes remove the lipid. Inhibiting them increased membrane localization and signalling of wild-type NOD2 and some Crohn's variants [14].

**Expression.** NOD2 was first described as highly restricted to monocytes [1]. It was later found in ileal Paneth cells, with minimal staining in villous or colonic epithelium [30]. UniProt also lists macrophages, dendritic cells and intestinal stem cells.

## 7. Physiological roles

These are mostly mouse findings downstream of the core sensing function.

- **Intestinal defence:** *Nod2*-deficient mice were susceptible to oral, but not intravenous or intraperitoneal, bacterial challenge. They also had reduced expression of some cryptdins [32]. A later study did not reproduce the defensin defect on a C57BL/6 background [33], so that link is uncertain.
- **Microbiota balance:** DL-endopeptidase gene abundance was reduced in Crohn's patients in a metagenomic analysis (n = 857). Supplying the active enzyme raised NOD2 ligand levels and eased mouse colitis through NOD2 [34].
- **Growth:** In undernourished mice, epithelial NOD2 was required for the growth and IGF-1 benefits of a *Lactiplantibacillus plantarum* strain [35].
- **Appetite and temperature:** Muropeptides reach the mouse brain and act on Nod2-expressing hypothalamic neurons. Effects were reported mainly in older females [36].

## 8. Disease genetics as functional evidence

**Crohn's disease (loss of function).** The 3020insC variant (L1007fs) truncates the protein and is associated with Crohn's disease [15]. Blood cells from homozygotes respond to lipopolysaccharide but not to MDP [2]. This is strong human evidence that NOD2 is needed for MDP sensing.

| Genotype | Reported odds ratio | Note |
|---|---|---|
| 3020insC homozygous | 17.6 | No control homozygotes; estimate relied on Hardy–Weinberg expectation [37] |
| Homozygous carriers, Hugot et al. | 42 (lower CI 1.7) | Very wide interval [37] |
| R702W homozygous (IBD) | about 4.0 (CI 2.17–7.45) | Larger 2021 cohort [38] |

**Blau syndrome and early-onset sarcoidosis (gain of function).** NACHT-domain variants cause receptor hyperactivation [16,17]. The opposite direction of effect supports NOD2 as a tightly gated switch.

**Isoforms.** NOD2-C2 contains only the two CARDs. It activates NF-κB without MDP, yet competes with MDP-driven signalling [39].

## 9. Recent developments (2022–2026)

- **Ligand identity:** The NAGK discovery redefined the active ligand [4].
- **Pharmacology:** ABHD17 inhibition is a possible way to rescue some Crohn's variants [14]. The MDP analogue mifamurtide reduced mouse colitis [34].
- **GIV/Girdin:** Katkar et al. report that GIV binds the terminal LRR of NOD2, which the 1007fs variant lacks. Myeloid GIV loss worsened colitis and removed the protective effect of MDP [40]. I found no independent confirmation.
- **RIPK2 targeting:** Blocking the XIAP–RIPK2 interface is a rational way to suppress excess NOD2 signalling [10,27].

## 10. Implications for functional annotation

This section is my own synthesis.

| Aspect | Best supported | Treat with caution |
|---|---|---|
| Molecular function | Muramyl dipeptide binding; pattern-recognition receptor activity; CARD-mediated RIPK2 binding; ATP and ADP binding | ATP hydrolysis as an end function; ssRNA or S1P sensing as core |
| Biological process | NOD2 signalling pathway; response to MDP; positive regulation of NF-κB and MAPK signalling; defence response to bacterium | Appetite, growth, T-cell regulation, ER stress response |
| Cellular component | Cytosol; cytoplasmic side of the plasma membrane; endosomal membrane | Mitochondrion |

**Main open questions**
- What is the structure of active, 6-O-phospho-MDP-bound human NOD2?
- Why does unphosphorylated MDP bind well in vitro but fail to activate cells lacking NAGK?
- Are S1P and ER stress genuine inputs, or partly artefacts of peptidoglycan contamination?
- How does losing a pro-inflammatory sensor lead to chronic inflammation? Impaired bacterial clearance, defective autophagy and dysbiosis are all plausible contributors.

## References

1. Ogura Y et al. *J Biol Chem* 2001. PMID 11087742. https://doi.org/10.1074/jbc.M008072200
2. Inohara N et al. *J Biol Chem* 2003. PMID 12514169. https://doi.org/10.1074/jbc.C200673200
3. Girardin SE et al. "Nod2 is a general sensor of peptidoglycan…" *J Biol Chem* 2003. PMID 12527755. https://doi.org/10.1074/jbc.C200651200 (title and UniProt summary only)
4. Stafford CA et al. *Nature* 2022;609:590–596. PMID 36002575. https://doi.org/10.1038/s41586-022-05125-x
5. Mo J et al. *J Biol Chem* 2012;287:23057–23067. https://pmc.ncbi.nlm.nih.gov/articles/PMC3391102
6. Pellegrini E et al. *Nat Commun* 2018;9:4043. PMID 30279485. https://doi.org/10.1038/s41467-018-06451-3
7. Gong Q et al. *Nat Commun* 2018;9:4993. PMID 30478312. https://doi.org/10.1038/s41467-018-07447-9
8. Damgaard RB et al. "The ubiquitin ligase XIAP recruits LUBAC for NOD2 signaling…" *Mol Cell* 2012. https://portal.fis.tum.de/en/publications/the-ubiquitin-ligase-xiap-recruits-lubac-for-nod2-signaling-in-in/
9. Damgaard RB et al. *EMBO Mol Med* 2013;5:1278–1295. PMID 23818254. https://doi.org/10.1002/emmm.201303090
10. Goncharov T et al. *Mol Cell* 2018;69:551–565. PMID 29452636. https://doi.org/10.1016/j.molcel.2018.01.016
11. Barnich N et al. *J Cell Biol* 2005;170:21–26. PMID 15998797. https://doi.org/10.1083/jcb.200502153
12. Lu Y et al. *Science* 2019;366:460–467. PMID 31649195. https://doi.org/10.1126/science.aau6391
13. Nakamura N et al. *Nature* 2014;509:240–244. PMID 24695226. https://doi.org/10.1038/nature13133
14. Dixon CL et al. *Cell Mol Gastroenterol Hepatol* 2025;19. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12005342/
15. Ogura Y et al. *Nature* 2001;411:603–606. PMID 11385577. https://doi.org/10.1038/35079114
16. Maekawa S et al. *Nat Commun* 2016;7:11813. PMID 27283905. https://doi.org/10.1038/ncomms11813
17. Parkhouse R et al. *FEBS Lett* 2014;588:3382–3389. PMID 25093298. https://doi.org/10.1016/j.febslet.2014.07.029
18. Tanabe T et al. *EMBO J* 2004;23:1587–1597. PMID 15044951. https://doi.org/10.1038/sj.emboj.7600175
19. Lauro ML et al. *ACS Infect Dis* 2017;3:264–270. PMID 27748583. https://doi.org/10.1021/acsinfecdis.6b00154
20. Harvard Medical School master's thesis, 2026 (abstract only). https://dash.harvard.edu/signposting/describedby/5f2b2fce-a2c9-42cb-871a-59360deeaf06
21. Girardin SE et al. *J Biol Chem* 2003;278:41702–41708. PMID 12871942. https://doi.org/10.1074/jbc.M307198200
22. Grimes CL et al. *J Am Chem Soc* 2012;134:13535–13537. PMID 22857257. https://pmc.ncbi.nlm.nih.gov/articles/PMC3424850
23. Sabbah A et al. *Nat Immunol* 2009;10:1073–1080. PMID 19701189 (erratum: 2010;11:969). https://doi.org/10.1038/ni.1782
24. Pei G et al. *EMBO J* 2021;40:e106272. PMID 33942347. https://doi.org/10.15252/embj.2020106272
25. Keestra-Gounder AM et al. *Nature* 2016. PMID 27007849. https://pubmed.ncbi.nlm.nih.gov/27007849/
26. Molinaro et al. "Trace levels of peptidoglycan in serum underlie the NOD-dependent cytokine response to endoplasmic reticulum stress." 2019 (title and introduction only). https://pmc.ncbi.nlm.nih.gov/articles/PMC6552437
27. Hrdinka M et al. *EMBO J* 2018;37:e99372. PMID 30026309. https://doi.org/10.15252/embj.201899372
28. Travassos LH et al. *Nat Immunol* 2010;11:55–62. PMID 19898471. https://www.doi.org/10.1038/NI.1823
29. Cooney R et al. *Nat Med* 2010;16:90–97. PMID 19966812. https://www.nature.com/articles/nm.2069.pdf
30. Ogura Y et al. *Gut* 2003;52:1591–1597. PMID 14570728. https://doi.org/10.1136/gut.52.11.1591
31. Zhou L et al. *Cell Death Differ* 2022;29:1541–1551. PMID 35066577. https://doi.org/10.1038/s41418-022-00942-z
32. Kobayashi KS et al. *Science* 2005;307:731–734. PMID 15692051. https://scinapse.io/papers/2043667001
33. 2013 study of *Nod2*⁻/⁻ mice on a C57BL/6 background. I saw this only as a search summary and could not confirm which returned source it came from, so locate the primary paper before citing it.
34. Gao J et al. *Cell Host Microbe* 2022. PMID 36049483. https://doi.org/10.1016/j.chom.2022.08.002
35. Schwarzer M et al. *Science* 2023;379:826–833. PMID 36821686. https://pubmed.ncbi.nlm.nih.gov/36821686/
36. Gabanyi I et al. *Science* 2022;376:eabj3986. PMID 35420957. https://doi.org/10.1126/science.abj3986 (sex and age details from commentary: https://pmc.ncbi.nlm.nih.gov/articles/PMC9376083)
37. CDC HuGENet case study, "NOD2 and Crohn Disease", reproducing the Hugot 2001 and Ogura 2001 data. https://archive.cdc.gov/www_cdc_gov/genomics/hugenet/casestudy/nod2/nodcase.htm
38. DiscovEHR cohort analysis, 2021. https://pmc.ncbi.nlm.nih.gov/articles/PMC7946957/table/Tab3
39. Kramer M et al. *BMC Res Notes* 2010;3:224. PMID 20698950. https://doi.org/10.1186/1756-0500-3-224
40. Katkar GD et al. *J Clin Invest*, 2025–2026 (search extracts disagree on the year). https://doi.org/10.1172/JCI190851

**Database record:** UniProtKB Q9HC29 (NOD2_HUMAN), project-cached copy. https://www.uniprot.org/uniprotkb/Q9HC29

## Citations

1. https://doi.org/10.1074/jbc.M008072200
2. https://doi.org/10.1074/jbc.C200673200
3. https://doi.org/10.1074/jbc.C200651200
4. https://doi.org/10.1038/s41586-022-05125-x
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC3391102
6. https://doi.org/10.1038/s41467-018-06451-3
7. https://doi.org/10.1038/s41467-018-07447-9
8. https://portal.fis.tum.de/en/publications/the-ubiquitin-ligase-xiap-recruits-lubac-for-nod2-signaling-in-in/
9. https://doi.org/10.1002/emmm.201303090
10. https://doi.org/10.1016/j.molcel.2018.01.016
11. https://doi.org/10.1083/jcb.200502153
12. https://doi.org/10.1126/science.aau6391
13. https://doi.org/10.1038/nature13133
14. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12005342/
15. https://doi.org/10.1038/35079114
16. https://doi.org/10.1038/ncomms11813
17. https://doi.org/10.1016/j.febslet.2014.07.029
18. https://doi.org/10.1038/sj.emboj.7600175
19. https://doi.org/10.1021/acsinfecdis.6b00154
20. https://dash.harvard.edu/signposting/describedby/5f2b2fce-a2c9-42cb-871a-59360deeaf06
21. https://doi.org/10.1074/jbc.M307198200
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC3424850
23. https://doi.org/10.1038/ni.1782
24. https://doi.org/10.15252/embj.2020106272
25. https://pubmed.ncbi.nlm.nih.gov/27007849/
26. https://pmc.ncbi.nlm.nih.gov/articles/PMC6552437
27. https://doi.org/10.15252/embj.201899372
28. https://www.doi.org/10.1038/NI.1823
29. https://www.nature.com/articles/nm.2069.pdf
30. https://doi.org/10.1136/gut.52.11.1591
31. https://doi.org/10.1038/s41418-022-00942-z
32. https://scinapse.io/papers/2043667001
33. https://doi.org/10.1016/j.chom.2022.08.002
34. https://pubmed.ncbi.nlm.nih.gov/36821686/
35. https://doi.org/10.1126/science.abj3986
36. https://pmc.ncbi.nlm.nih.gov/articles/PMC9376083
37. https://archive.cdc.gov/www_cdc_gov/genomics/hugenet/casestudy/nod2/nodcase.htm
38. https://pmc.ncbi.nlm.nih.gov/articles/PMC7946957/table/Tab3
39. https://doi.org/10.1186/1756-0500-3-224
40. https://doi.org/10.1172/JCI190851
41. https://www.uniprot.org/uniprotkb/Q9HC29
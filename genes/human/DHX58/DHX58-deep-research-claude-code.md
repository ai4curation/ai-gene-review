---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:09:11.281553'
end_time: '2026-12-24T23:14:29.308663'
duration_seconds: 318.03
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: DHX58
  gene_symbol: DHX58
  uniprot_accession: Q96C10
  protein_description: 'RecName: Full=ATP-dependent RNA helicase DHX58 {ECO:0000305|PubMed:19211564};
    EC=3.6.4.13 {ECO:0000269|PubMed:19211564, ECO:0000269|PubMed:19403670}; AltName:
    Full=ATP-dependent helicase LGP2 {ECO:0000305|PubMed:19211564}; AltName: Full=Protein
    D11Lgp2 homolog; AltName: Full=RIG-I-like receptor 3; Short=RLR-3; AltName: Full=RIG-I-like
    receptor LGP2; Short=RLR;'
  gene_info: Name=DHX58 {ECO:0000312|HGNC:HGNC:29517}; Synonyms=D11LGP2E, LGP2;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the helicase family. RLR subfamily.
  protein_domains: Helicase/UvrB_N. (IPR006935); Helicase_ATP-bd. (IPR014001); Helicase_C-like.
    (IPR001650); P-loop_NTPase. (IPR027417); RIG-I-like_C. (IPR041204)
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
  web_search_requests: 30
  num_turns: 54
  total_cost_usd: 2.35532678
  session_id: 47eca7a2-f163-4499-8434-18c44232e571
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 46
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q96C10
- **Protein Description:** RecName: Full=ATP-dependent RNA helicase DHX58 {ECO:0000305|PubMed:19211564}; EC=3.6.4.13 {ECO:0000269|PubMed:19211564, ECO:0000269|PubMed:19403670}; AltName: Full=ATP-dependent helicase LGP2 {ECO:0000305|PubMed:19211564}; AltName: Full=Protein D11Lgp2 homolog; AltName: Full=RIG-I-like receptor 3; Short=RLR-3; AltName: Full=RIG-I-like receptor LGP2; Short=RLR;
- **Gene Information:** Name=DHX58 {ECO:0000312|HGNC:HGNC:29517}; Synonyms=D11LGP2E, LGP2;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the helicase family. RLR subfamily.
- **Key Domains:** Helicase/UvrB_N. (IPR006935); Helicase_ATP-bd. (IPR014001); Helicase_C-like. (IPR001650); P-loop_NTPase. (IPR027417); RIG-I-like_C. (IPR041204)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "DHX58" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'DHX58' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **DHX58** (gene ID: DHX58, UniProt: Q96C10) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I have the core biochemistry, so I'm now checking the key primary papers, mainly the 2024–2026 mechanism studies, before writing the report.

# DHX58 / LGP2 (UniProt Q96C10, *Homo sapiens*): functional research report

## 1. Identity check and summary

**Identity: confirmed.** In the literature DHX58 is almost always called **LGP2**. The papers used here describe a human protein with a DExD/H-box helicase core and a zinc-binding C-terminal domain, belonging to the RIG-I-like receptor (RLR) family. This matches the UniProt entry, including its 678-residue length. An unrelated wheat gene also uses the symbol "LGP2" and was excluded.

**Summary**

- **What it is.** LGP2 is a cytoplasmic, RNA-stimulated ATPase that binds double-stranded RNA (dsRNA). It has no CARD signalling domains, so it cannot activate the adaptor MAVS itself.
- **Best-supported primary function.** It is a co-sensor for MDA5 (IFIH1). It binds dsRNA, nucleates MDA5 filaments and becomes part of them. This raises MDA5 signalling, and the effect needs LGP2's RNA binding and ATPase activity.
- **Second function.** It restrains RIG-I and MAVS/TRAF signalling, mostly through protein–protein contacts that do not need ATPase activity. Much of this evidence comes from overexpression.
- **"Helicase" is a family name.** ATP hydrolysis and movement along dsRNA have been shown. I found no report of LGP2 separating RNA strands.

**Source access.** Many PMC, PubMed and publisher pages blocked automated access. Each reference is marked:

| Mark | Meaning |
|---|---|
| [F] | Full text read, at least in the relevant part |
| [A] | Abstract read directly |
| [P] | Page partly read; some details come from a machine summary of the rest |
| [S] | Search-result extracts only; check before quoting |

## 2. Domain architecture and structure

| Region (UniProt) | Feature | Role |
|---|---|---|
| 11–188 | Helicase ATP-binding domain; Walker A at 24–31 (K30); DECH box at 131–134 | ATP binding and hydrolysis |
| Between the two helicase domains | Hel2i insertion | RNA contacts; also binds Ubc13/UBE2N [19] |
| 350–514 | Helicase C-terminal domain | Completes the ATPase; motifs IV–VI |
| 539–669 | C-terminal (regulatory) domain; Zn²⁺ ligands C556, C559, C612, C615 | dsRNA end recognition |
| C-terminal tail | Short extension | Contacts MDA5 [7,10] |
| Absent | Tandem CARDs | No direct MAVS activation |

- **Relationship to paralogs.** LGP2 is closest to MDA5. The two are 62% identical across helicase domain 2, compared with 43% for RIG-I and LGP2 [1].
- **C-terminal domain on RNA.** A 2.0 Å crystal structure of the human domain with an 8-bp dsRNA shows two molecules, one capping each end, with minimal contact between them [2].
- **Independent structures.** A 2.6 Å structure of the same domain shows a zinc site and a RIG-I-like fold [3]. NMR mapped dsRNA and 5′ppp-ssRNA binding to a basic surface next to an RNA-binding loop [4].
- **Longer constructs.** Crystal structures of chicken LGP2 with dsRNA show mainly end binding, with some less cooperative coating of the duplex [5].
- **Human complex.** PDB 9LOV is a 3.07 Å cryo-EM structure of a human LGP2:MDA5:dsRNA filament, released in January 2026 [6].

## 3. Molecular function

### 3.1 Reaction catalysed

**ATP + H₂O → ADP + phosphate + H⁺**, stimulated by dsRNA. UniProt assigns this under EC 3.6.4.13 (RNA helicase).

- **Direct assay.** Immunopurified human LGP2 hydrolysed ATP, and poly(I:C) increased the rate. Every helicase-motif mutation tested abolished hydrolysis [1].
- **Viral inhibition.** Paramyxovirus V proteins bind LGP2 and disrupt its ATPase activity [11].
- **Nucleotide selectivity.** It is loose. LGP2 can also hydrolyse GTP and CTP, and hydrolysis is non-cooperative, unlike MDA5 within filaments [7].

**Rates differ between studies:**

| Study | LGP2 rate | Comparison |
|---|---|---|
| Lee et al. 2024 [8] | About 0.8–1 s⁻¹ (machine summary) | 5–10 times slower than RIG-I (abstract) |
| Han et al. 2025 [9] | About 0.06 s⁻¹ (machine summary) | About 20 times slower than MDA5 |

Both studies agree that LGP2 is a slow ATPase. They also disagree with earlier work on RNA-independent activity: Bamming and Horvath saw significant basal hydrolysis [1], while Lee et al. reportedly saw none [8].

### 3.2 Is it a helicase?

**Strand unwinding is not established.**

- A review from about 2012 noted no reports of helicase activity for MDA5 or LGP2 [12].
- The later mechanistic papers I could read did not report an unwinding assay [8,9,10].
- PMID:19211564, cited by UniProt for the helicase EC number, measured ATP hydrolysis, RNA binding and signalling. It did not measure unwinding in the text I read. Its title calls these proteins "enzymatically inactive" in reference to the engineered mutants [1].

**Translocation is supported but disputed.**

- *For:* LGP2 used ATP to displace streptavidin from the end of a 27-bp dsRNA. A methylated patch, particularly on the 3′ strand, hindered this activity [8]. High-speed AFM and cryo-EM work describes LGP2 loading at dsRNA ends and moving inward [13].
- *Against:* Single-molecule imaging on 11.6-kb dsRNA detected no processive LGP2 movement, though short-range movement was not excluded [9].
- These results are compatible if LGP2 moves only short distances. That is my inference, not a published resolution.

**Annotation implication.** "ATP hydrolysis activity" and "double-stranded RNA binding" are directly supported. "RNA helicase activity" rests on family membership and ATPase data.

### 3.3 RNA substrate specificity

- **dsRNA over ssRNA.** LGP2 binds both, with higher affinity and cooperativity for dsRNA [14]. It was the strongest RNA binder of the three RLRs in side-by-side work [1].
- **Blunt ends preferred.** It forms 2:1 complexes on blunt dsRNA, and overhangs weaken binding [2]. Affinity for blunt ends is about 10 nM (machine summary) [8].
- **5′ chemistry is largely ignored.** 5′-triphosphate, Cap0 and Cap1 do not change affinity [8], in line with the earlier triphosphate-independent binding result [3]. This separates LGP2 from RIG-I. UniProt's statement that LGP2 prefers 5′-triphosphorylated RNA conflicts with these data.
- **Internal sites.** One study reports ATP-dependent internal binding [7]. ATP hydrolysis also widens the range of RNAs LGP2 can engage [15].
- **Key residues.** UniProt records that K634E and K651E abolish RNA binding.
- **Natural ligands.** LGP2 purified from picornavirus (EMCV)-infected cells carried antisense RNA from the viral L region, and this RNA stimulated MDA5 [16]. Reviewers noted that the exact activating structure remained undefined. In influenza infection, LGP2 and RIG-I both target M-segment vRNA [17].

## 4. Pathway role 1: positive co-receptor for MDA5

**Mechanism**

1. LGP2 binds dsRNA, usually at an end.
2. It speeds the initial MDA5–RNA interaction and nucleates filaments. The result is more numerous, shorter MDA5 filaments that signal at least as well as long ones [18].
3. It stays in the filament. AFM found LGP2 spaced about 32 nm apart along MDA5 fibres, and the authors call it an "MDA5 nucleator and requisite partner" [20].
4. The LGP2 C-terminal tail contacts MDA5 in a dsRNA-dependent way [7,10].
5. Short filaments cluster through CARD–CARD contacts and drive MAVS filament formation [13].

**Recent refinements (2024–2026)**

- **Arrest of MDA5 motors.** MDA5 alone moves along dsRNA using ATP, which suppresses spontaneous filament assembly. LGP2 "recognizes MDA5 motors and blocks their movement," so filaments assemble [9]. An interface mutant (E116A/E117A/D603A) reportedly failed to restore interferon signalling in LGP2-null A549 cells infected with EMCV (machine summary) [9].
- **Response to short dsRNA.** LGP2 lets MDA5 act on dsRNAs it handles poorly alone [13].
- **Filament stability.** A 2026 preprint reports that LGP2 roughly halves the MDA5 dissociation rate and lowers the number of MDA5 molecules needed for nucleation (machine summary) [10].

These models differ on whether nucleation starts at ends [13] or internal sites [7], and on whether LGP2 mainly recruits MDA5 or arrests it. They agree that LGP2 promotes MDA5 assembly.

**Genetic and cellular evidence**

- **Mouse knock-in.** *Lgp2*-null and ATPase-dead K30A mice both produced much less IFN-β in dendritic cells infected with several RNA viruses. Both were highly susceptible to EMCV, while responses to synthetic RNAs were unchanged. The authors place LGP2 upstream of RIG-I and MDA5 [21].
- **Independent knockout.** A separate *Lgp2*-null line was sensitive to EMCV (sensed by MDA5) but resistant to VSV (sensed by RIG-I) [22].
- **Human cells, self RNA.** LGP2 is essential for the interferon response when ADAR1 is lost. This requires RNA binding and ATP hydrolysis, and tumour-cell sensitivity to ADAR1 loss also requires LGP2 [23].
- **Human lung cells.** A screen of 16 sensors identified MDA5 and LGP2 as the main drivers of interferon induction by SARS-CoV-2 [24].
- **Dose dependence.** Low LGP2 enhances MDA5 signalling and high LGP2 inhibits it [18]. This probably explains part of the conflicting early literature.

## 5. Pathway role 2: restraint of RIG-I and downstream signalling

| Proposed mechanism | Evidence | Needs ATPase or RNA binding? |
|---|---|---|
| Repressor domain binds RIG-I and blocks its self-association | Interaction and reporter assays [25] | Not stated in abstract |
| Competes with IKKε for MAVS | Protein complex with MAVS [26] | RNA-independent |
| Blocks TRIM25-mediated K63 ubiquitination of RIG-I CARDs | Mass spectrometry and ubiquitination assays [27] | Not verified |
| Inhibits TRAF ubiquitin ligases downstream of MAVS | TRAF binding; TRAF6 assays [28] | Reported independent of both |
| Hel2i sequesters the E2 enzyme Ubc13/UBE2N | Affects TRAF6, TRIM25 and RNF125; TRAF6–Ubc13 interactions are prolonged without LGP2 [19] | Not verified |
| RNA sequestration ("sink") | Early hypothesis | Disfavoured |

- **Against the RNA-sink model.** LGP2 mutants that cannot bind dsRNA still inhibit RIG-I [2]. Some mutants lacking ATPase activity, or both ATPase activity and RNA binding, also remain inhibitory [1].
- **A possible unifying mechanism.** Ubc13 sequestration could explain both the TRIM25 and TRAF findings.
- **Main caveat.** Several of these assays used ectopic LGP2. The K30A and knockout mice argue against LGP2 being mainly a negative regulator of the response to RNA viruses [21].

**Working synthesis (my interpretation).** At low, early levels LGP2 acts catalytically on RNA to promote MDA5 sensing. As interferon raises its abundance, protein-level inhibition of RIG-I and TRAF signalling may provide negative feedback. How a single cell balances the two is unresolved.

## 6. Cofactors and regulation of LGP2

- **PACT (PRKRA).** Binds LGP2. A point mutation that disrupts binding abolishes LGP2's regulation of RIG-I and MDA5 [29].
- **TRBP and PACT.** A 2026 study reports that both stimulate LGP2 ATPase activity without dsRNA. With LGP2 present, both favour MDA5 signalling and restrain RIG-I [30].
- **PUM1 and PUM2.** Associate with LGP2 but not RIG-I or MDA5, and raise its dsRNA affinity without joining the final complex [31].
- **HOIL1.** Ubiquitinates LGP2 and supports MDA5 oligomerisation [32].
- **DDX60.** Binds all three RLRs [33].
- **Expression.** LGP2 is interferon-inducible. A substantial part of its induction is interferon-independent and can be driven by activated IRF3 [34].
- **Viral antagonism.** V proteins from several paramyxoviruses, including measles, mumps, Nipah and Hendra, target a region shared by MDA5 and LGP2 but not RIG-I [11].

## 7. Role in small-RNA pathways

- **Dicer.** LGP2 associates with Dicer and inhibits cleavage of long dsRNA into siRNAs, in vitro and in cells. This partly explains why antiviral RNAi is weak in interferon-competent mammalian cells [35].
- **TRBP.** In human HeLa cells, LGP2 occupies TRBP's dsRNA-binding sites and represses maturation of specific TRBP-bound miRNAs [36].

These appear to be real secondary roles, most relevant when interferon has raised LGP2 levels.

## 8. Subcellular location

- **Cytoplasm/cytosol: the main site of action.** This fits its cytosolic RNA ligands and partners, and UniProt lists cytoplasm.
- **ER-derived membranes.** In resting cells LGP2 associates with MAVS in microsomal fractions and blocks the RIG-I–MAVS interaction. After dsRNA or RNA virus exposure it is rapidly released and moves to mitochondria, coinciding with IRF3 activation [37].
- **Antiviral stress granules.** LGP2 is recruited to granules induced by Newcastle disease virus, with Pumilio proteins [31].
- **Golgi.** GOA carries an immunofluorescence-based Golgi annotation. I found no functional study supporting a role there.

LGP2 has no known transmembrane segment, so its membrane association is best read as recruitment through MAVS.

## 9. Physiology, variation and disease

- **CD8⁺ T cells (mouse).** LGP2 is needed within CD8⁺ T cells for survival and fitness during expansion, through control of CD95 death signalling [38]. This is a pleiotropic role whose biochemical basis is unknown.
- **Rabies (mouse).** LGP2-overexpressing mice had lower IFN-β and inflammatory gene expression in the nervous system, yet better viral clearance and lower morbidity [39].
- **Q425R variant.** This natural gain-of-function variant increases MDA5–RNA binding and interferon signalling, and suppresses hepatitis D virus. It is common in people of African ancestry and may contribute to milder disease [40].
- **Neurodevelopmental disorder.** A 2019 study of DDX/DHX genes raised DHX58 as a candidate only [41]. It should not be treated as an established disease gene.
- **Cancer.** Because ADAR1-loss sensitivity requires LGP2, its expression may matter for ADAR1-directed therapy [23]. In some cell lines, however, killing depends on PKR and not MDA5 [42].

## 10. Confidence and annotation guidance

| Claim | Confidence | Basis |
|---|---|---|
| dsRNA binding | High | Several structures and binding studies |
| RNA-stimulated ATP hydrolysis | High | Several laboratories, with mutants |
| Zinc binding | High | Crystal structures |
| Positive regulation of MDA5 signalling | High | Mouse genetics, human cells, structure |
| Cytosolic site of action | High | Consistent across studies |
| Negative regulation of RIG-I signalling | Moderate to high | Many assays, often overexpression; knockouts disagree |
| Positive regulation of RIG-I signalling | Moderate | Mouse dendritic cells; context-dependent |
| ssRNA binding | Moderate | Demonstrated, but weaker than dsRNA |
| ATP-driven translocation | Moderate | Two studies for, one finding no processive movement |
| Dicer/TRBP inhibition | Moderate | Biochemical and cell evidence |
| RNA strand unwinding | Low | No direct assay found |
| DNA binding | Low | Electronic annotation; one study reports only weak, salt-sensitive binding (machine summary) [8] |

**Open questions**

1. Does LGP2 unwind any duplex under defined conditions?
2. Does it load at dsRNA ends, internal sites or both during infection?
3. What switches it from MDA5 co-activator to RIG-I/TRAF inhibitor at endogenous levels?
4. Why do independent mouse knockouts differ in their RIG-I-dependent phenotypes?

## References

1. Bamming D, Horvath CM. *J Biol Chem* 2009;284:9700–12. PMID:19211564. [doi:10.1074/jbc.M807365200](https://doi.org/10.1074/jbc.M807365200) [F]
2. Li X et al. *J Biol Chem* 2009;284:13881–91. PMID:19278996. [doi:10.1074/jbc.M900818200](https://doi.org/10.1074/jbc.M900818200) [A]
3. Pippig DA et al. *Nucleic Acids Res* 2009;37:2014–25. PMID:19208642. [doi:10.1093/nar/gkp059](https://academic.oup.com/nar/article/37/6/2014/1033146) [S]
4. Takahasi K et al. *J Biol Chem* 2009;284:17465–74. PMID:19380577. [doi:10.1074/jbc.M109.007179](https://doi.org/10.1074/jbc.M109.007179) [A]
5. Uchikawa E et al. Structural analysis of dsRNA binding to LGP2 and MDA5. *Mol Cell* 2016. [PMC4885022](https://pmc.ncbi.nlm.nih.gov/articles/PMC4885022) [S]
6. Kurihara N et al. LGP2:MDA5:dsRNA filament. Released 28 Jan 2026. [PDB 9LOV](https://www.rcsb.org/structure/9LOV) [P]
7. Contrasting functions of ATP hydrolysis by MDA5 and LGP2 in viral RNA sensing. *J Biol Chem* 2024;300:105711. [PMC10909783](https://pmc.ncbi.nlm.nih.gov/articles/PMC10909783) [S]
8. Lee KY, Craig C, Patel SS. *Nucleic Acids Res* 2024;52:355–69 (online 28 Nov 2023). [doi:10.1093/nar/gkad1106](https://academic.oup.com/nar/article/52/1/355/7453256) [P]
9. Han XP et al. *Cell Res* 2025;35:900–12. PMID:40973847. [PMC12589613](https://pmc.ncbi.nlm.nih.gov/articles/PMC12589613/) [P]
10. Buchel G, Xu L, Sung YC, Pyle AM. Heteromeric LGP2-MDA5 receptor complexes drive antiviral signaling. bioRxiv 2026, preprint. [doi:10.64898/2026.08.20.745998](https://www.biorxiv.org/content/10.64898/2026.08.20.745998v2.full) [P]
11. Parisien JP et al. *J Virol* 2009;83:7252–60. PMID:19403670. [doi:10.1128/JVI.00153-09](https://doi.org/10.1128/JVI.00153-09) [A]
12. Activation of RIG-I-like receptor signal transduction (review, c. 2012). [PMC3288412](https://pmc.ncbi.nlm.nih.gov/articles/PMC3288412/) [S]
13. Kurihara N et al. Molecular mechanism of MDA5 nucleation and filament formation by LGP2. *Mol Cell* 2026;86:707–21. PMID:41558484. [doi:10.1016/j.molcel.2025.12.019](https://www.cell.com/molecular-cell/abstract/S1097-2765(25)01017-2); [press summary, 27 Feb 2026](https://phys.org/news/2026-02-immune-cells-viral-rna-fast.html) [S]
14. Murali A et al. *J Biol Chem* 2008;283:15825–33. PMID:18411269. [doi:10.1074/jbc.M800542200](https://doi.org/10.1074/jbc.M800542200) [A]
15. Bruns AM et al. ATP hydrolysis enhances RNA recognition by LGP2. *J Biol Chem* 2013;288. PMID:23184951. [PMC3543043](https://pmc.ncbi.nlm.nih.gov/articles/PMC3543043) [S]
16. Deddouche S et al. *eLife* 2014;3:e01535. [doi:10.7554/eLife.01535](https://elifesciences.org/articles/01535/figures) [S]
17. Viral and host RLR ligands and role of m5C modification in influenza. *Cell Rep* 2026. PMID:43077285. [Article](https://www.cell.com/cell-reports/fulltext/S2211-1247(26)01438-5?rss=yes) [S]
18. Bruns AM et al. *Mol Cell* 2014;55:771–81. PMID:25127512. [PMC4156907](https://pmc.ncbi.nlm.nih.gov/articles/PMC4156907) [S]
19. Lenoir JJ, Parisien JP, Horvath CM. *Cell Rep* 2021;37:110175. PMID:34965427. [PMC8787715](https://pmc.ncbi.nlm.nih.gov/articles/PMC8787715) [S]
20. Duic I et al. *Nucleic Acids Res* 2020;48:11664–74. [doi:10.1093/nar/gkaa935](https://academic.oup.com/nar/article/48/20/11664/5952201) [P]
21. Satoh T et al. *Proc Natl Acad Sci USA* 2010;107:1512–7. [PMC2824407](https://pmc.ncbi.nlm.nih.gov/articles/PMC2824407) [S]
22. Venkataraman T et al. Loss of LGP2 manifests disparate antiviral responses. *J Immunol* 2007. PMID:17475874. [PubMed](https://pubmed.ncbi.nlm.nih.gov/17475874/) [S]
23. Stok JE et al. *EMBO J* 2022. [doi:10.15252/embj.2021109760](https://www.embopress.org/doi/full/10.15252/embj.2021109760); [PMC8922249](https://pmc.ncbi.nlm.nih.gov/articles/PMC8922249) [S]
24. Yin X et al. *Cell Rep* 2021;108628. PMID:33440148. [PMC7832566](https://pmc.ncbi.nlm.nih.gov/articles/PMC7832566) [S]
25. Saito T et al. *Proc Natl Acad Sci USA* 2007;104:582–7. PMID:17190814. [doi:10.1073/pnas.0606699104](https://doi.org/10.1073/pnas.0606699104) [A]
26. Komuro A, Horvath CM. *J Virol* 2006;80:12332–42. PMID:17020950. [doi:10.1128/JVI.01325-06](https://journals.asm.org/doi/10.1128/jvi.01325-06) [S]
27. Quicke KM, Kim KY, Horvath CM, Suthar MS. *J Interferon Cytokine Res* 2019. [PMC6820871](https://pmc.ncbi.nlm.nih.gov/articles/PMC6820871) [S]
28. Parisien JP et al. *EMBO Rep* 2018. [doi:10.15252/embr.201745176](https://link.springer.com/article/10.15252/embr.201745176). ATPase and RNA independence is as cited by the [preprint of ref. 23](https://www.biorxiv.org/content/10.1101/2021.10.27.465188v1.full) [S]
29. LGP2 binds to PACT to regulate RIG-I– and MDA5-mediated antiviral responses. *Sci Signal* 2019;12:eaar3993. PMID:31575732. [doi:10.1126/scisignal.aar3993](https://www.science.org/doi/10.1126/scisignal.aar3993) [S]
30. Chunhaphinyokul et al. Regulation of RIG-I-like receptor assembly and signaling by TRBP and PACT. *Biochem Biophys Res Commun* 2026. [PMID:43205116](https://pubmed.ncbi.nlm.nih.gov/43205116) [S]
31. Narita R et al. *PLoS Pathog* 2014;10:e1004417. PMID:25340845. [doi:10.1371/journal.ppat.1004417](https://doi.org/10.1371/journal.ppat.1004417) [A]
32. Cheng D et al. HOIL1 mediates MDA5 activation through ubiquitination of LGP2. bioRxiv, 3 Apr 2024 ([PMC11014604](https://pmc.ncbi.nlm.nih.gov/articles/PMC11014604)); PubMed lists a 2026 *mBio* version, PMID:42910928 [S]
33. Miyashita M et al. *Mol Cell Biol* 2011;31:3802–19. PMID:21791617. [doi:10.1128/MCB.01368-10](https://doi.org/10.1128/MCB.01368-10) [A]
34. Cytokine-independent induction of LGP2/DHX58 in viral infection. *J Gen Virol* 2025. [PMC12578130](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12578130/) [S]
35. van der Veen AG et al. *EMBO J* 2018. PMID:29351913. [PMC5813259](https://pmc.ncbi.nlm.nih.gov/articles/PMC5813259) [S]
36. Takahashi T et al. *Nucleic Acids Res* 2018;46:9134–47. [doi:10.1093/nar/gky575](https://academic.oup.com/nar/article/46/17/9134/5042043) [P]
37. Esser-Nobis K, Hatfield LD, Gale M Jr. *Proc Natl Acad Sci USA* 2020;117:15778–88. PMID:32571931. [PubMed](https://pubmed.ncbi.nlm.nih.gov/32571931/) [S]
38. Suthar MS et al. *Immunity* 2012. PMID:22841161. [PMC3910444](https://pmc.ncbi.nlm.nih.gov/articles/PMC3910444) [S]
39. Chopy D et al. *J Virol* 2011;85:6657–68. PMID:21525357. [doi:10.1128/JVI.00302-11](https://doi.org/10.1128/JVI.00302-11) [A]
40. Gillich N et al. *J Hepatol* 2023. [Article](https://www.journal-of-hepatology.eu/article/S0168-8278(22)03113-0/fulltext) [S]
41. Paine I et al. *Am J Hum Genet* 2019. PMID:31256877. [doi:10.1016/j.ajhg.2019.06.001](https://pubmed.ncbi.nlm.nih.gov/31256877/) [S]
42. Identification of ADAR1 adenosine deaminase dependency in a subset of cancer cells. *Nat Commun* 2018. [Article](https://www.nature.com/articles/s41467-018-07824-4) [S]

**Database record:** UniProtKB [Q96C10](https://www.uniprot.org/uniprotkb/Q96C10), used for domain boundaries, zinc ligands, mutagenesis and location, together with the GOA annotations for the same accession.

## Citations

1. https://doi.org/10.1074/jbc.M807365200
2. https://doi.org/10.1074/jbc.M900818200
3. https://academic.oup.com/nar/article/37/6/2014/1033146
4. https://doi.org/10.1074/jbc.M109.007179
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC4885022
6. https://www.rcsb.org/structure/9LOV
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC10909783
8. https://academic.oup.com/nar/article/52/1/355/7453256
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC12589613/
10. https://www.biorxiv.org/content/10.64898/2026.08.20.745998v2.full
11. https://doi.org/10.1128/JVI.00153-09
12. https://pmc.ncbi.nlm.nih.gov/articles/PMC3288412/
13. https://www.cell.com/molecular-cell/abstract/S1097-2765(25
14. https://phys.org/news/2026-02-immune-cells-viral-rna-fast.html
15. https://doi.org/10.1074/jbc.M800542200
16. https://pmc.ncbi.nlm.nih.gov/articles/PMC3543043
17. https://elifesciences.org/articles/01535/figures
18. https://www.cell.com/cell-reports/fulltext/S2211-1247(26
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC4156907
20. https://pmc.ncbi.nlm.nih.gov/articles/PMC8787715
21. https://academic.oup.com/nar/article/48/20/11664/5952201
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC2824407
23. https://pubmed.ncbi.nlm.nih.gov/17475874/
24. https://www.embopress.org/doi/full/10.15252/embj.2021109760
25. https://pmc.ncbi.nlm.nih.gov/articles/PMC8922249
26. https://pmc.ncbi.nlm.nih.gov/articles/PMC7832566
27. https://doi.org/10.1073/pnas.0606699104
28. https://journals.asm.org/doi/10.1128/jvi.01325-06
29. https://pmc.ncbi.nlm.nih.gov/articles/PMC6820871
30. https://link.springer.com/article/10.15252/embr.201745176
31. https://www.biorxiv.org/content/10.1101/2021.10.27.465188v1.full
32. https://www.science.org/doi/10.1126/scisignal.aar3993
33. https://pubmed.ncbi.nlm.nih.gov/43205116
34. https://doi.org/10.1371/journal.ppat.1004417
35. https://pmc.ncbi.nlm.nih.gov/articles/PMC11014604
36. https://doi.org/10.1128/MCB.01368-10
37. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12578130/
38. https://pmc.ncbi.nlm.nih.gov/articles/PMC5813259
39. https://academic.oup.com/nar/article/46/17/9134/5042043
40. https://pubmed.ncbi.nlm.nih.gov/32571931/
41. https://pmc.ncbi.nlm.nih.gov/articles/PMC3910444
42. https://doi.org/10.1128/JVI.00302-11
43. https://www.journal-of-hepatology.eu/article/S0168-8278(22
44. https://pubmed.ncbi.nlm.nih.gov/31256877/
45. https://www.nature.com/articles/s41467-018-07824-4
46. https://www.uniprot.org/uniprotkb/Q96C10
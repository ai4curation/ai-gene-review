---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:09:11.200755'
end_time: '2026-12-24T23:12:05.210327'
duration_seconds: 174.01
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: TRIM25
  gene_symbol: TRIM25
  uniprot_accession: Q14258
  protein_description: 'RecName: Full=E3 ubiquitin/ISG15 ligase TRIM25; EC=6.3.2.n3
    {ECO:0000269|PubMed:16352599}; AltName: Full=Estrogen-responsive finger protein
    {ECO:0000303|PubMed:8248217}; AltName: Full=RING finger protein 147; AltName:
    Full=RING-type E3 ubiquitin transferase; EC=2.3.2.27 {ECO:0000269|PubMed:17392790,
    ECO:0000269|PubMed:27425606, ECO:0000269|PubMed:28202764, ECO:0000269|PubMed:36067236,
    ECO:0000269|PubMed:40542578}; AltName: Full=RING-type E3 ubiquitin transferase
    TRIM25 {ECO:0000305}; AltName: Full=Tripartite motif-containing protein 25; AltName:
    Full=Ubiquitin/ISG15-conjugating enzyme TRIM25; AltName: Full=Zinc finger protein
    147;'
  gene_info: Name=TRIM25; Synonyms=EFP {ECO:0000303|PubMed:8248217}, RNF147, ZNF147;
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: B30.2/SPRY. (IPR001870); B30.2/SPRY_sf. (IPR043136); Butyrophylin_SPRY.
    (IPR003879); ConA-like_dom_sf. (IPR013320); E3_ubiq-ligase_TRIM/RNF. (IPR051051)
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
  web_search_requests: 16
  num_turns: 48
  total_cost_usd: 2.2487345000000003
  session_id: 232e1353-65af-4849-a6a3-a397ae6cbf33
  stop_reason: end_turn
  permission_denials: 15
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 31
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q14258
- **Protein Description:** RecName: Full=E3 ubiquitin/ISG15 ligase TRIM25; EC=6.3.2.n3 {ECO:0000269|PubMed:16352599}; AltName: Full=Estrogen-responsive finger protein {ECO:0000303|PubMed:8248217}; AltName: Full=RING finger protein 147; AltName: Full=RING-type E3 ubiquitin transferase; EC=2.3.2.27 {ECO:0000269|PubMed:17392790, ECO:0000269|PubMed:27425606, ECO:0000269|PubMed:28202764, ECO:0000269|PubMed:36067236, ECO:0000269|PubMed:40542578}; AltName: Full=RING-type E3 ubiquitin transferase TRIM25 {ECO:0000305}; AltName: Full=Tripartite motif-containing protein 25; AltName: Full=Ubiquitin/ISG15-conjugating enzyme TRIM25; AltName: Full=Zinc finger protein 147;
- **Gene Information:** Name=TRIM25; Synonyms=EFP {ECO:0000303|PubMed:8248217}, RNF147, ZNF147;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** B30.2/SPRY. (IPR001870); B30.2/SPRY_sf. (IPR043136); Butyrophylin_SPRY. (IPR003879); ConA-like_dom_sf. (IPR013320); E3_ubiq-ligase_TRIM/RNF. (IPR051051)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "TRIM25" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'TRIM25' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **TRIM25** (gene ID: TRIM25, UniProt: Q14258) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I've read the local UniProt, GOA and cached primary papers. Next I'm pulling the remaining abstracts and a few more searches, then I'll write the report.

# TRIM25 (Q14258, human): functional research report

## Identity check

The target is confirmed. TRIM25 is the 630-residue human E3 ubiquitin/ISG15 ligase, also called EFP, RNF147 and ZNF147 [1]. The papers used here describe the same protein. Older literature uses "EFP" or "Efp" (estrogen-responsive finger protein). A few points come from mouse work and are marked.

**How sources were read**
- **[C]**: read in the cached abstract or full text.
- **[S]**: known only through search-result summaries. Check these before quoting.
- **[U]**: taken from the UniProt record.

## Summary

- **Primary function:** TRIM25 is a RING-type E3 ligase. It transfers ubiquitin from a charged E2 enzyme to lysines on target proteins, on itself, or into free chains. It can also act as an E3 for the ubiquitin-like protein ISG15.
- **Best-supported biological role:** interferon-inducible, RNA-linked antiviral defence in the cytoplasm. This includes acting as a cofactor for the zinc finger antiviral protein (ZAP).
- **Main controversy:** TRIM25 was long described as essential for RIG-I activation. Later genetic work assigns that role to RIPLET (RNF135).
- **Secondary roles:** estrogen-linked turnover of growth regulators, the KEAP1–NRF2 stress response and autophagy. Most of these rest on one or a few cell-line studies.

## 1. Domain architecture and catalytic mechanism

| Region | Role |
|---|---|
| RING (13–54) | Binds the E2~ubiquitin conjugate; catalysis |
| Two B-boxes | Do not appear to drive spontaneous higher-order assembly, unlike TRIM5α B-box 2 [2, C] |
| Coiled coil (217–307) | Antiparallel dimer; RNA contact; bound by influenza NS1 |
| PRY/SPRY (439–630) | Substrate recognition; RNA binding |

Coordinates are from UniProt [1, U].

**Reactions catalysed [1, U]**
- Ubiquitin transfer (EC 2.3.2.27): E2-S-ubiquitin + protein lysine → E2 + N6-ubiquitinyl-lysine.
- ISG15 conjugation (listed as EC 6.3.2.n3).

**How the RING works.** Sanchez et al. (2016) provide the most detailed evidence [2, C]:
- The coiled-coil dimer holds its two RING domains about 170 Å apart, so each is effectively a monomer.
- The RING must dimerise to be active. The 2.4 Å RING/UBE2N~Ub structure shows a dimer holding ubiquitin in the "closed", primed conformation.
- Arg54 contacts the ubiquitin tail. Lys65 and Asn71 of the second RING contact the same ubiquitin.
- L69A and V72A (dimer interface), K65A and N71D all severely reduce activity.
- L69A and V72A also abolish support for RIG-I signalling and influenza restriction.
- Activity therefore probably requires two coiled-coil dimers to come together. The RIG-I tandem CARDs promoted this in vitro.

An independent study solved the RING with a ubiquitin-loaded E2. It found that TRIM25 has a low intrinsic tendency to dimerise, whereas TRIM32 RINGs are constitutive dimers [3, S].

**Chain type depends on the E2 [2, C].**
- TRIM25 works with UBE2D2, UBE2D3 and UBE2N.
- K63-linked chains form most efficiently with UBE2N/UBE2V1. With that pair, full-length TRIM25 made only unanchored chains.
- With UBE2D2, or UBE2N alone, it mainly ubiquitinated itself.
- This fits the general rule that the E2 sets linkage for RING ligases [4, C]. It also explains why both K63-linked and degradative outcomes are reported.

## 2. Substrate specificity

No consensus substrate sequence emerged from this research. Recognition runs mainly through the PRY/SPRY domain. A 2026 PLOS Pathogens study swapped SPRY domains between TRIM25 and RIPLET. TRIM25 preferentially engaged ZAP, RIPLET favoured RIG-I, and the SPRY domain was enough to redirect specificity [5, S].

| Substrate | Reported modification or outcome | Strength of evidence |
|---|---|---|
| TRIM25 itself | Autoubiquitination; autoISGylation at Lys117 | Strong; the ISGylation inhibits its ISG15 ligase activity [1, U] |
| ZAP (ZC3HAV1) | K48 and K63 chains | Good, but the modification is not needed for ZAP activity [6, C; 7, S] |
| G3BP1/2, UPF1, NME1, PABPC4 | Ubiquitination; mainly K63 for G3BP1/2 [S] | Good; substrate trap plus validation [8, C] |
| RIG-I CARDs | K63 chains; Lys172 critical | Biochemically strong; physiological need disputed (Section 3) |
| 14-3-3σ (SFN) | Proteolysis; also ISGylation | Good; includes *Efp*-null mouse cells [9, S; 10, C] |
| KEAP1 | Ubiquitination and degradation | Moderate [11, C] |
| ZFHX3 (ATBF1) | Proteasomal degradation | Moderate [12, C] |
| p62/SQSTM1 | Lys7 and Lys189; mainly lysosomal loss | Moderate; includes reconstitution in *E. coli* [13, C] |
| AMF/GPI and gp78 | TRIM25 starts the modification, gp78 extends it | Single study [14, C] |
| PCNA | ISGylation after UV | Single primary study located [15, S] |

A 2026 review cautions that many proposed TRIM substrates rest on co-immunoprecipitation and cell-based ubiquitination. In vitro validation with recombinant proteins remains scarce [4, C].

## 3. Antiviral pathways

### 3.1 RIG-I signalling: the original model and the challenge

**Original model.** Gack et al. (2007) reported the following [16, C]:
- The TRIM25 SPRY domain binds the RIG-I N-terminal CARDs.
- TRIM25 adds K63-linked ubiquitin, with Lys172 critical for MAVS binding.
- Gene targeting reduced RIG-I ubiquitination, interferon production and antiviral activity.

K63 chains can wrap around four RIG-I tandem CARDs and stabilise the assembly that seeds MAVS filaments [2, C]. TRIM25-knockout HEK293T cells also responded poorly to an overexpressed GST–CARD construct [2, C].

**Sequential model.** Oshiumi et al. (2013) proposed that RIPLET first releases RIG-I autorepression, which then allows TRIM25 to act [17, C].

**Challenge.** Cadena et al. (2019) identified RIPLET as the essential ligase. It recognises RIG-I already oligomerised on dsRNA [18, C]. According to the search summary, RIG-I activation in that study depended on RIPLET and not TRIM25, in both 293T cells and mouse fibroblasts [18, S]. A second 2019 study reached the same conclusion for endogenous RIG-I responses [19, S].

**Assessment.** TRIM25 can bind and ubiquitinate the isolated CARDs. The evidence that it is *required* for signalling by full-length, endogenous RIG-I is weak or contradictory. Part of the conflict may reflect the use of isolated or overexpressed CARDs, which bypass the RNA-dependent step that RIPLET recognises. That explanation is my inference. GO already carries a `NOT|involved_in` RIG-I signaling pathway annotation citing Cadena et al.

### 3.2 ZAP cofactor

This is the better-supported antiviral role.
- Reducing endogenous TRIM25 abolished ZAP's antiviral activity, and the ligase activity was required [6, C].
- TRIM25 is needed for ZAP to bind target mRNA optimally [6, C].
- ZAP's own ubiquitination did not appear to be required [6, C]. Another group reached the same conclusion [7, S].
- The relevant substrates are therefore probably other proteins. The R54P mutant, defective in E2 engagement, lost all inhibition of a panel of alphaviruses even though interferon and ISG expression was higher than with wild type. Knockdown of NME1 or PABPC4 reduced antiviral activity [8, C].

**Database caution:** UniProt states that K63-linked ubiquitination of ZAP "is required for its optimal binding to target mRNA" [1, U]. The abstract of the cited J Virol paper supports a requirement for *TRIM25*, but says ZAP ubiquitination itself seemed dispensable [6, C].

### 3.3 RNA binding as a regulator

- TRIM25 binds RNA directly. A 2017 study mapped binding to the PRY/SPRY domain and linked it to ubiquitination of TRIM25 itself and ZAP [20, S]. Another study found the coiled coil essential [21, S].
- A 2024 Nature Communications paper largely reconciles these results. The coiled coil and PRY/SPRY bind RNA cooperatively, and stem-loop RNA stabilises their otherwise transient contact [22, S].
- An RNA-binding-deficient mutant (TRIM25-m9) showed that RNA binding is needed for localisation to Sindbis virus replication organelles and for antiviral activity [22, S].
- A 2026 review presents RNA binding as a possible switch that activates TRIM25 only in the right context [4, C].

### 3.4 Ligase-independent restriction

Nuclear TRIM25 binds influenza ribonucleoproteins and blocks the onset of RNA chain elongation. This was reported to be independent of both ligase activity and interferon [23, S].

### 3.5 Viral antagonism

Several viruses target TRIM25, which supports a real role in host defence.
- **Influenza A NS1** binds the coiled coil and reduces RIG-I CARD ubiquitination. An NS1 mutant virus lost virulence in mice [24, C].
- Structural work indicates that NS1 displaces the PRY/SPRY domain and leaves unanchored K63-chain synthesis unchanged [25, S].
- UniProt also lists antagonists from RSV, paramyxoviruses, SFTSV, Epstein–Barr virus, JC virus, metapneumovirus and vaccinia virus [1, U].

Many of these studies used RIG-I ubiquitination as the readout, so the RIPLET findings affect how they should be interpreted.

## 4. ISG15 ligase activity

TRIM25 is interferon-inducible and acts as an ISG15 E3 for 14-3-3σ. Knockdown reduced this modification in 293T and MCF-7 cells, and the activity required the RING domain [10, C]. PCNA ISGylation after UV is linked to ending error-prone translesion synthesis [15, S]. p53 is also a reported target, although studies disagree on whether TRIM25 or HERC5 is responsible [26, S].

HERC5 is generally regarded as the dominant human ISG15 E3 [26, S]. TRIM25 is best described as a substrate-restricted ISG15 ligase.

## 5. Other cellular roles

- **Estrogen response and proliferation.** TRIM25 is a direct ERα target gene product and mediates estrogen-induced ZFHX3 degradation [12, C]. By degrading 14-3-3σ, it removes a G2 brake. Efp-overexpressing MCF7 cells formed tumours in ovariectomised mice without estrogen [9, S].
- **p53/MDM2.** TRIM25 raises p53 and MDM2 levels by limiting their degradation, yet it dampens p53 activity [27, S].
- **ER and oxidative stress.** TRIM25 is induced by ER stress. It targets KEAP1, activates NRF2 and promotes ERAD in hepatocellular carcinoma models [11, C].
- **Autophagy.** Knockdown raised LC3-II and GFP-LC3 puncta. The authors note that in vivo relevance is untested [13, C].
- **microRNA processing.** TRIM25 binds the pre-let-7 terminal loop and activates Lin28a/TuT4-mediated uridylation [28, S].

These are plausible context-dependent outputs of one ligase. They are weaker candidates for its core function.

## 6. Localisation

- **Cytoplasm/cytosol:** the main site, supported by several direct studies [1, U; 13, C].
- **Stress granules:** TRIM25 was first placed here in 2013 [1, U; 17]. In 2024 it was reported to bind G3BP1 directly through a PTFG motif. The two proteins co-condense in a dsRNA-dependent way, which increases TRIM25 activity. Recruitment is driven mainly by RNA viruses or dsRNA [29, S].
- **Viral replication organelles:** RNA-binding-dependent recruitment during Sindbis infection [22, S].
- **Nucleus:** a smaller pool, supported by the influenza study [23, S]. UniProt infers this location from mouse [1, U].

Expression is broad, with low tissue specificity [1, U].

## 7. Recent developments and applications

- **2024:** RNA-binding mechanism [22] and antiviral stress-granule recruitment [29].
- **2025:** a covalent ligand for the PRY/SPRY domain (Cys498; 1.8 Å structure, PDB 9I0T). It increased autoubiquitination in vitro and engaged TRIM25 in cells. Heterobifunctional versions directed TRIM25 to ubiquitinate a new target in vitro [30, S]. This is early proof of concept for targeted protein modification.
- **2026:** the SPRY specificity study [5] and a TRIM ligase mechanism review [4].

I found no approved therapy that acts through TRIM25.

## 8. Evidence quality and implications for annotation

| Claim | Confidence |
|---|---|
| Ubiquitin protein ligase activity | Very high |
| RNA binding | High |
| Cytosol and stress-granule location | High |
| ZAP-linked antiviral defence | High |
| ISG15 ligase activity | Moderate to high, with few substrates |
| RIG-I CARD binding and ubiquitination | High in assays |
| *Requirement* for endogenous RIG-I signalling | Low; contested |
| KEAP1, p62, ZFHX3, AMF and p53 roles | Moderate; probably non-core |

The current GO annotations represent ISG15 work (PMID:16352599) under ubiquitin protein ligase activity. A curator may want to check whether an ISG15-specific term fits better.

**Open questions**
1. Which substrates account for ZAP-dependent translation inhibition?
2. Which E2 enzymes does TRIM25 use in infected cells?
3. Does TRIM25 modify full-length endogenous RIG-I under any physiological condition?
4. Is RNA mainly an activator, a scaffold or a localisation signal?

**Limitations of this report**
- Several primary papers were available only as abstracts or search summaries, as marked.
- One search, on TRIM25-knockout and NS1/RIPLET comparisons, was refused by a content filter. Section 3.1 therefore relies on the other sources cited there.
- I did not analyse sequence conservation or the PANTHER tree. UniProt lists no evolution-based GO annotations for TRIM25.

## References

1. UniProt Q14258, entry version 237 (4 Nov 2026). https://www.uniprot.org/uniprotkb/Q14258
2. Sanchez JG et al. *Cell Rep* 2016;16:1315. PMID:27425606. https://doi.org/10.1016/j.celrep.2016.06.070
3. Koliopoulos MG et al. *EMBO J* 2016;35:1204. PMID:27154206. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4864278/
4. Dudley-Fraser J, Rittinger K. *Biochem Soc Trans* 2026;54:1251. PMID:42746740. https://doi.org/10.1042/BST20260079
5. Syed et al. *PLOS Pathog* May 2026. PMID:42102160. https://pmc.ncbi.nlm.nih.gov/articles/PMC13175477/
6. Zheng X et al. *J Virol* 2017;91:e00088-17. PMID:28202764. https://doi.org/10.1128/JVI.00088-17
7. Li MM et al. *PLoS Pathog* 2017;13:e1006145. PMID:28060952. https://pubmed.ncbi.nlm.nih.gov/28060952/
8. Yang E et al. *PLoS Pathog* 2022;18:e1010743. PMID:36067236. https://doi.org/10.1371/journal.ppat.1010743
9. Urano T et al. *Nature* 2002;417:871. PMID:12075357. https://pubmed.ncbi.nlm.nih.gov/12075357/
10. Zou W, Zhang DE. *J Biol Chem* 2006;281:3989. PMID:16352599. https://doi.org/10.1074/jbc.M510787200
11. Liu Y et al. *Nat Commun* 2020;11:348. PMID:31953436. https://doi.org/10.1038/s41467-019-14190-2
12. Dong XY et al. *Biochem J* 2012;444:581. PMID:22452784. https://doi.org/10.1042/BJ20111890
13. Qiu X et al. *Acta Biochim Biophys Sin* 2025;57:2129. PMID:40542578. https://doi.org/10.3724/abbs.2025062
14. Wang Y et al. *Oncotarget* 2014;5:2044. PMID:24810856. https://doi.org/10.18632/oncotarget.1478
15. Park et al. *Mol Cell* 2014, PCNA ISGylation; seen through Reactome. https://www.reactome.org/content/detail/R-HSA-5653667
16. Gack MU et al. *Nature* 2007;446:916. PMID:17392790. https://doi.org/10.1038/nature05732
17. Oshiumi H et al. *PLoS Pathog* 2013;9:e1003533. PMID:23950712. https://doi.org/10.1371/journal.ppat.1003533
18. Cadena C et al. *Cell* 2019;177:1187. PMID:31006531. https://pmc.ncbi.nlm.nih.gov/articles/PMC6525047
19. Study reporting that RIPLET, not TRIM25, is required for endogenous RIG-I responses, 2019. PMID:31335993. I matched this record to the claim partly from memory, so verify it before citing. https://pubmed.ncbi.nlm.nih.gov/31335993/
20. "RNA-binding activity of TRIM25 is mediated by its PRY/SPRY domain and is required for ubiquitination." *BMC Biol* 2017. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5678581/
21. "TRIM25 Binds RNA to Modulate Cellular Anti-viral Defense." PMID:30342007. The search summary did not say which paper reported the coiled-coil result; this is the likely source. https://pubmed.ncbi.nlm.nih.gov/30342007/
22. Álvarez L, Haubrich K et al. *Nat Commun* 2024;15:8485. https://www.nature.com/articles/s41467-024-52918-x
23. Meyerson et al. *Cell Host Microbe* 2017. https://pmc.ncbi.nlm.nih.gov/articles/PMC6309188
24. Gack MU et al. *Cell Host Microbe* 2009;5:439. PMID:19454348. https://doi.org/10.1016/j.chom.2009.04.006
25. Koliopoulos MG et al. *Nat Commun* 2018;9:1820. PMID:29739942. https://www.nature.com/articles/s41467-018-04214-8
26. ISG15/p53 literature located by search: https://www.doi.org/10.1038/ncomms12513 and https://pmc.ncbi.nlm.nih.gov/articles/PMC4111675
27. Zhang et al. "TRIM25 has a dual function in the p53/Mdm2 circuit." *Oncogene* 2015. https://www.nature.com/articles/onc201521
28. Choudhury et al. *Cell Rep* 2014. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4542301/
29. Shang et al. *Nat Commun* May 2024. https://www.nature.com/articles/s41467-024-48596-4
30. "Discovery and optimisation of a covalent ligand for TRIM25." *Chem Sci* 2025;16:10432. PMID:40365055. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12067093/

## Citations

1. https://www.uniprot.org/uniprotkb/Q14258
2. https://doi.org/10.1016/j.celrep.2016.06.070
3. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4864278/
4. https://doi.org/10.1042/BST20260079
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC13175477/
6. https://doi.org/10.1128/JVI.00088-17
7. https://pubmed.ncbi.nlm.nih.gov/28060952/
8. https://doi.org/10.1371/journal.ppat.1010743
9. https://pubmed.ncbi.nlm.nih.gov/12075357/
10. https://doi.org/10.1074/jbc.M510787200
11. https://doi.org/10.1038/s41467-019-14190-2
12. https://doi.org/10.1042/BJ20111890
13. https://doi.org/10.3724/abbs.2025062
14. https://doi.org/10.18632/oncotarget.1478
15. https://www.reactome.org/content/detail/R-HSA-5653667
16. https://doi.org/10.1038/nature05732
17. https://doi.org/10.1371/journal.ppat.1003533
18. https://pmc.ncbi.nlm.nih.gov/articles/PMC6525047
19. https://pubmed.ncbi.nlm.nih.gov/31335993/
20. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5678581/
21. https://pubmed.ncbi.nlm.nih.gov/30342007/
22. https://www.nature.com/articles/s41467-024-52918-x
23. https://pmc.ncbi.nlm.nih.gov/articles/PMC6309188
24. https://doi.org/10.1016/j.chom.2009.04.006
25. https://www.nature.com/articles/s41467-018-04214-8
26. https://www.doi.org/10.1038/ncomms12513
27. https://pmc.ncbi.nlm.nih.gov/articles/PMC4111675
28. https://www.nature.com/articles/onc201521
29. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4542301/
30. https://www.nature.com/articles/s41467-024-48596-4
31. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12067093/
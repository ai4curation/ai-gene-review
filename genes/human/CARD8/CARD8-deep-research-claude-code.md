---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:03:17.499713'
end_time: '2026-12-24T23:06:25.319978'
duration_seconds: 187.82
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: CARD8
  gene_symbol: CARD8
  uniprot_accession: Q9Y2G2
  protein_description: 'RecName: Full=Caspase recruitment domain-containing protein
    8 {ECO:0000305}; EC=3.4.-.- {ECO:0000269|PubMed:22087307}; AltName: Full=CARD-inhibitor
    of NF-kappa-B-activating ligand {ECO:0000303|PubMed:11551959}; Short=CARDINAL
    {ECO:0000303|PubMed:11551959}; AltName: Full=Tumor up-regulated CARD-containing
    antagonist of CASP9 {ECO:0000303|PubMed:18212821}; Short=TUCAN {ECO:0000303|PubMed:18212821};
    Contains: RecName: Full=Caspase recruitment domain-containing protein 8, C-terminus
    {ECO:0000305}; Short=CARD8-CT {ECO:0000303|PubMed:33420033}; Contains: RecName:
    Full=Caspase recruitment domain-containing protein 8, N-terminus {ECO:0000305};
    Short=CARD8-NT {ECO:0000303|PubMed:33420033};'
  gene_info: Name=CARD8 {ECO:0000303|PubMed:11821383, ECO:0000312|HGNC:HGNC:17057};
    Synonyms=DACAR {ECO:0000303|Ref.4}, KIAA0955 {ECO:0000303|PubMed:10231032}, NDPP1
    {ECO:0000303|PubMed:11956601};
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: CARD. (IPR001315); DEATH-like_dom_sf. (IPR011029); FIIND_dom. (IPR025307);
    NLRP_Inflammasome. (IPR051249); CARD (PF00619)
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
  num_turns: 57
  total_cost_usd: 1.9835386000000002
  session_id: c6d64439-fa82-4de7-a7a4-8d0b792df33b
  stop_reason: end_turn
  permission_denials: 9
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 32
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9Y2G2
- **Protein Description:** RecName: Full=Caspase recruitment domain-containing protein 8 {ECO:0000305}; EC=3.4.-.- {ECO:0000269|PubMed:22087307}; AltName: Full=CARD-inhibitor of NF-kappa-B-activating ligand {ECO:0000303|PubMed:11551959}; Short=CARDINAL {ECO:0000303|PubMed:11551959}; AltName: Full=Tumor up-regulated CARD-containing antagonist of CASP9 {ECO:0000303|PubMed:18212821}; Short=TUCAN {ECO:0000303|PubMed:18212821}; Contains: RecName: Full=Caspase recruitment domain-containing protein 8, C-terminus {ECO:0000305}; Short=CARD8-CT {ECO:0000303|PubMed:33420033}; Contains: RecName: Full=Caspase recruitment domain-containing protein 8, N-terminus {ECO:0000305}; Short=CARD8-NT {ECO:0000303|PubMed:33420033};
- **Gene Information:** Name=CARD8 {ECO:0000303|PubMed:11821383, ECO:0000312|HGNC:HGNC:17057}; Synonyms=DACAR {ECO:0000303|Ref.4}, KIAA0955 {ECO:0000303|PubMed:10231032}, NDPP1 {ECO:0000303|PubMed:11956601};
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** CARD. (IPR001315); DEATH-like_dom_sf. (IPR011029); FIIND_dom. (IPR025307); NLRP_Inflammasome. (IPR051249); CARD (PF00619)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "CARD8" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'CARD8' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **CARD8** (gene ID: CARD8, UniProt: Q9Y2G2) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I've covered most of the inflammasome literature. I'm now checking key details in the cached full texts (isoforms, localization, NLRP3 evidence) before writing the report.

# CARD8 (human, UniProt Q9Y2G2): functional research report

## 1. Identity check and summary

**Identity.** The symbol matches the target. CARD8, also published as TUCAN, CARDINAL, NDPP1, DACAR and KIAA0955, is the human protein with a FIIND domain followed by a C-terminal CARD [1]. The alias "Cardinal" appears in the early NLRP3 literature and refers to the same protein [2,3].

**Primary function.** CARD8 is a cytosolic innate immune sensor that forms its own inflammasome.
- It cuts itself once and is then held inactive.
- When its N-terminal fragment is degraded by the proteasome, the C-terminal fragment (UPA-CARD) is released and polymerises.
- The filament recruits pro-caspase-1 directly, without the adaptor ASC. This leads to gasdermin D (GSDMD) cleavage, IL-1β/IL-18 maturation and pyroptosis [4–8].

**Not a conventional enzyme.** UniProt lists EC 3.4.-.- for CARD8, but the supporting data describe a single self-cleavage, not turnover of other substrates [1,9].

**Older roles are less certain.** Inhibition of NF-κB, caspase-9 and NLRP3 has been reported. These claims rest largely on overexpression, co-immunoprecipitation or knockdown, and are less well established than the inflammasome role (section 7).

## 2. Domain architecture

Numbering follows the displayed UniProt sequence, isoform 5 (T60, 537 aa) [1].

| Region | Residues | Role |
|---|---|---|
| Disordered N-terminus | ~1–160 | Degradation-sensitive "bait"; contains the HIV-1 protease site F59–F60 |
| ZU5 (FIIND) | 161–296 | Holds the C-terminal fragment in check; ends at the self-cleavage site |
| UPA (FIIND) | 297–446 | Promotes oligomerisation; contacts partners in the DPP9 complex |
| CARD | 446–536 | Forms the filament and recruits the caspase-1 CARD |

**Self-cleavage.**
- CARD8 and NLRP1 cleave at a conserved SF/S motif in the FIIND, and the second serine is required [9]. In CARD8 the cut falls between F296 and S297 [1].
- S297A abolishes cleavage. H252A, H270A and F296H severely impair it [1,9].
- The products, CARD8-NT and CARD8-CT, stay non-covalently associated [1,4].

**Relationship to NLRP1.** The two proteins share the FIIND-CARD module but differ at the N-terminus. CARD8 lacks the pyrin, NACHT and LRR domains of NLRP1 [4]. This argues against assuming that NLRP1 regulators also act on CARD8. For example, CARD8 does not bind oxidised thioredoxin-1, which restrains NLRP1 [10].

## 3. Activation mechanism: functional degradation

1. **Resting state.** CARD8-NT masks CARD8-CT, and DPP8/9 provide a second layer of restraint.
2. **Trigger.** The N-terminus is destabilised or cleaved, and the proteasome degrades it.
3. **Release.** Degradation stops at the pre-existing break in the chain, which frees CARD8-CT.
4. **Assembly.** CARD8-CT forms filaments that activate caspase-1.

**Evidence**
- DPP8/9 inhibition activates a proteasomal pathway for disordered and misfolded proteins. That pathway destroys the ~160-residue disordered region of CARD8 [4].
- The non-cleavable S297A mutant cannot restore signalling in CARD8-knockout cells. Proteasome inhibitors block IL-1β processing without blocking HIV-1 protease itself [5].

**Is ubiquitin needed?** This may depend on the trigger.
- For the DPP8/9 inhibitor Val-boroPro (VbP), Hsiao et al. (2022) implicate the core 20S proteasome acting without ubiquitin. In unstressed cells it trims only the disordered region, leaving an inhibitory ZU5-UPA-CARD form. Under VbP it removes the entire N-terminal fragment [11].
- For HIV-1 protease, bestatin methyl ester, an N-end-rule pathway inhibitor, blocked killing of infected macrophages [5]. This suggests an N-degron route, although the evidence is pharmacological.
- UniProt's general statement that CARD8-NT is ubiquitinated by the N-end-rule pathway is marked there as probable [1].

A 2026 *JBC* paper reports that proteasome composition affects activation, with DDI2-mediated remodelling sustaining it when the immunoproteasome is impaired [12]. I saw only a search summary of this paper.

## 4. Inflammasome assembly and specificity

- **Filament structure.** Two 2021 cryo-EM studies solved CARD8 CARD filaments, at 3.5 Å [7] and 3.7 Å [8]. The CARDs form a helical core. The UPA region is flexibly linked around it and lowers the threshold for assembly [1,7,8].
- **Functional support.** Interface mutations, including R459E, R464E, E485R, R495E and Y527A, abolish both filament formation and pyroptosis [1,7].
- **ASC independence.** CARD8 engages caspase-1 directly and does not use ASC, whereas human NLRP1 depends on ASC [6,7]. In THP-1 cells, deleting CARD8 or CASP1 blocked HIV-1 protease-driven pyroptosis, while deleting ASC or NLRP3 did not [5].
- **Caspase-1 processing.** Cleavage of the caspase-1 interdomain linker is still required for CARD8-driven pyroptosis [6].

In molecular terms, CARD8-CT is a nucleating scaffold and activator of caspase-1. The substrate specificity for IL-1β, IL-18 and GSDMD belongs to caspase-1, not to CARD8.

## 5. Regulation by DPP8 and DPP9

- **Structure.** A 3.3 Å cryo-EM structure shows DPP9 bound to full-length CARD8 together with a CARD8-CT fragment. DPP9 therefore sequesters CARD8-CT that has already been freed, which sets a threshold for activation [13].
- **Difference from NLRP1.** CARD8-CT does not insert into the DPP9 active site, and VbP does not directly displace it [13].
- **Catalysis also matters.** Wild-type DPP9, but not a catalytically dead mutant, rescued CARD8-mediated death in DPP9-knockout cells. The authors concluded that activity, rather than binding, is what restrains CARD8 [14]. The later structural work supports a contribution from binding too [13]. The two findings are compatible if DPP9 acts both on N-terminal degradation and on free CARD8-CT.
- **Selective activation.** CQ31 inhibits the M24B aminopeptidases PEPD and XPNPEP1. Proline-containing peptides then accumulate and inhibit DPP8/9, activating CARD8 but not NLRP1 [15].
- **Redox link.** A preprint reports that reductive stress accelerates N-terminal degradation of both NLRP1 and CARD8, and that it synergises with peptide accumulation [10].

The natural, non-infectious signal for CARD8 is unresolved. One proposal is that CARD8 acts as an alarm for activation of a disordered-protein degradation pathway [4].

## 6. Physiological triggers and cell types

### Viral proteases

**HIV-1**
- HIV-1 protease cleaves CARD8 at F59–F60. A second cleavage, probably in ZU5, is not sufficient for activation [5].
- The virus normally avoids detection because its protease stays inactive until budding. Efavirenz and rilpivirine cause premature protease activation, which kills infected macrophages and CD4+ T cells through CARD8 [5].
- In CD4+ T cells from patients on therapy, rilpivirine lowered the median infectious units per million cells from 2.61 to 0.16, a 93.9% reduction ex vivo [5].
- DPP9 inhibition sensitises this pathway and synergises with these drugs in vitro and in humanised mice [16].
- Protease carried in incoming virions also activates CARD8 soon after entry, killing quiescent CD4+ T cells without productive infection. Humanised mice with CARD8-deficient cells showed delayed CD4+ depletion despite high viraemia [17].
- Cell-to-cell spread from T cells to macrophages activates CARD8, largely independently of NLRP3 [18].

**Other viruses**
- Coxsackievirus B3 proteases activate CARD8 in endothelial cells. CARD8 knockout reduced cell death and viral replication in endothelial cells and stem-cell-derived cardiomyocytes [19].
- Coronavirus 3CL proteases, including that of SARS-CoV-2, cleave a rapidly evolving region of human CARD8 and trigger a response. Sensing varies with host and virus [20].

### Cell types

- **Myeloid cells.** CARD8 mediates DPP8/9 inhibitor-induced pyroptosis in human myeloid cells and in most acute myeloid leukaemia lines and primary samples tested [21].
- **Resting lymphocytes.** VbP kills resting CD4+ and CD8+ T cells through CARD8, caspase-1 and GSDMD, with DPP9 as the relevant restraint [22]. Related work extends the response to B and NK cells [23].
- **Activated T cells.** These resist DPP8/9 inhibitors even though they express the pathway components, for unknown reasons [22,23]. The HIV-1 data conflict: one study found both activated and unstimulated infected cells susceptible to drug-triggered killing [5], while a later one reported that activation abolishes CARD8 function [17]. Differences in trigger strength may explain this, but that is my inference.

## 7. Earlier proposed functions

| Proposed role | Evidence | Assessment |
|---|---|---|
| **NF-κB inhibition** | Overexpression suppressed NF-κB activation by several inducers; co-IP with IKKγ/NEMO [24] | Plausible but not shown to be a main physiological role |
| **Caspase-9/apoptosis inhibition** | Binds procaspase-9 and interferes with Apaf1 binding; high in some tumours [25] | Older, largely overexpression-based; I found no structural support |
| **Caspase-1 inhibition** | CARD-CARD binding; reduced IL-1β generation in THP-1 cells [26] | The binding is robust, but the direction conflicts with later genetic evidence for activation |
| **NLRP3 inflammasome component** | NLRP2/NLRP3 associate with ASC, Cardinal and caspase-1 [3] | CARD8's place in this complex has been disputed [2] |
| **NLRP3 inhibition** | Binds wild-type but not CAPS-mutant NLRP3; endogenous association in PBMCs; knockdown raised IL-1β in macrophages [2] | Best supported of this group, but still limited |

**A possible reconciliation.** Free CARD8-CT activates caspase-1, whereas intact CARD8 could bind and restrain partners. This is a hypothesis. The early studies predate knowledge of functional degradation, so they did not separate the two forms.

## 8. Localisation

- **Site of action: cytosol.** Inflammasomes assemble in the cytosol, and CARD8's known triggers, regulators and effector act there [1,4,6]. The CARD8-CT filament is the active assembly.
- **Nucleus.** UniProt and GOA record nuclear as well as cytoplasmic localisation, from immunostaining and early expression studies [1,27]. I found no demonstrated nuclear function, so the nucleus should not be treated as a core site of action.
- **Tissue expression.** Early surveys reported high expression in lung, ovary, testis and placenta, with expression also in spleen, lymph node and bone marrow [1].

## 9. Isoforms, evolution and disease

**Isoforms.** UniProt lists seven [1]. The points below are inferred from its sequence-variant features.
- Isoform 1 (T48, 431 aa) replaces residues 1–130, and isoform 7 replaces residues 1–116. Isoform 4 lacks residues 21–70. All three therefore lack the F59–F60 HIV-1 protease site.
- Isoforms 2 and 3 lack the CARD, and isoform 6 is truncated after residue 70. None of these should form a caspase-1-recruiting filament.
- Isoform 1 also self-cleaves less efficiently than isoform 5 [1,4].

Many older experiments, including the 2014 NLRP3 study, used T48 [2]. Their results may not transfer to T60.

**Evolution**
- Rodents have NLRP1 homologues but no CARD8, so standard mice cannot model it.
- The F59–F60 motif is human-specific relative to chimpanzee. SIVcpz protease cleaves human but not chimpanzee CARD8 [28].
- Loss-of-function CARD8 mutations occur in natural SIV hosts, which may help explain why their infections are non-pathogenic [17].
- Bats have either lost CARD8 or carry a form that coronavirus 3CL protease antagonises [20].

**Disease associations**
- **Crohn's disease, V44I.** One kindred with T60 V44I had raised IL-1β. The mutant failed to bind NLRP3 and acted in a dominant-negative manner [29]. UniProt lists the variant as of uncertain significance [1].
- **Crohn's disease, rs2043211.** A meta-analysis found no overall association (OR 0.93, 95% CI 0.87–1.01) [30]. The variant is a stop codon (C10X) in isoform 1 but only F102I in isoform 5, so calling it a CARD8 "null" is misleading [1].
- **PFAPA syndrome.** A frameshift variant was found in 13.9% of patients and 3.2% of controls (OR 4.96, 95% CI 1.33–18.47) among 82 patients [31]. The wide interval calls for replication.

## 10. Implications for functional annotation

**Well supported as core**
- Molecular function: pattern recognition receptor activity (viral protease sensing) and activation of a cysteine-type endopeptidase (caspase-1).
- Biological process: CARD8 inflammasome assembly, pyroptotic inflammatory response and antiviral innate immunity.
- Cellular component: CARD8 inflammasome complex and cytosol.

**Treat with caution**
- **NLRP3 inflammasome complex membership.** Later work favours a separate, ASC-independent CARD8 complex, with NLRP3 binding being inhibitory if physiological.
- **Negative regulation of IL-1β production, NF-κB signalling or apoptosis.** These are context-dependent and not core.
- **Nuclear localisation.** It has been observed, but no function is attached to it.
- **Peptidase activity.** Self-proteolysis is a maturation step, not a catalytic function on other substrates.

## 11. Open questions

1. What endogenous signal activates CARD8 without infection or drugs?
2. Why are activated T cells resistant to DPP8/9 inhibitors?
3. Does intact endogenous CARD8 restrain NLRP3 under physiological conditions, and which isoform does so?
4. Do viral triggers and DPP8/9 inhibitors use different proteasome routes?
5. Can CARD8 activation reduce HIV-1 reservoirs in people without harmful loss of resting lymphocytes?

## 12. Evidence limits

- **Read in the local full-text cache:** I read much of the text of [5], and the abstract, introduction and part of the methods of [2].
- **Read as abstracts:** [4], [6], [8], [14], [15], [22], [29] and [31].
- **Seen only as search summaries, snippets or database records:** the remaining papers. Check these against the originals before quoting them.
- **Failed search:** a targeted follow-up on coronavirus and picornavirus cleavage sites did not run, so that section stays general.

## References

1. UniProt Q9Y2G2, CARD8_HUMAN (local copy of the record). https://www.uniprot.org/uniprotkb/Q9Y2G2
2. Ito et al. *Arthritis Res Ther*, 12 Feb 2014. PMID 24517500. https://doi.org/10.1186/ar4483
3. Agostini et al. *Immunity*, 2004. PMID 15030775. https://pubmed.ncbi.nlm.nih.gov/15030775/
4. Chui et al. *Cell Rep*, 13 Oct 2020. PMID 33053349. https://doi.org/10.1016/j.celrep.2020.108264
5. Wang et al. *Science*, 19 Mar 2021. PMID 33542150. https://pmc.ncbi.nlm.nih.gov/articles/PMC8029496
6. Ball et al. *Life Sci Alliance*, 12 Feb 2020. PMID 32051255. https://doi.org/10.26508/lsa.202000664
7. Hollingsworth et al. *Nat Commun* 12:189, 8 Jan 2021. PMID 33420033. https://pmc.ncbi.nlm.nih.gov/articles/PMC7794386
8. Gong et al. *Nat Commun* 12:188, 8 Jan 2021. PMID 33420028. https://pmc.ncbi.nlm.nih.gov/articles/PMC7794362
9. D'Osualdo et al. *PLoS One*, 2011. PMID 22087307. https://pmc.ncbi.nlm.nih.gov/articles/PMC3210808
10. "The NLRP1 and CARD8 inflammasomes detect reductive stress." bioRxiv preprint, Mar 2022. https://www.biorxiv.org/content/10.1101/2022.03.22.485209.full.pdf
11. Hsiao et al. *J Biol Chem* 298:102032, 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9213247
12. "Proteasome switching sustains CARD8 inflammasome activation." *J Biol Chem*, 2026. https://www.jbc.org/article/S0021-9258(26)02700-6/pdf
13. Sharif et al. *Immunity* 54:1392–1404, 2021. PMID 34019797. https://pmc.ncbi.nlm.nih.gov/articles/PMC8423358
14. Griswold et al. *ACS Chem Biol*, 15 Nov 2019. PMID 31525884. https://doi.org/10.1021/acschembio.9b00462
15. Rao et al. *Nat Chem Biol*, May 2022. PMID 35165443. https://doi.org/10.1038/s41589-021-00964-7
16. Clark et al. *Nat Chem Biol* 19:431–439, Apr 2023. PMID 36357533. https://www.nature.com/articles/s41589-022-01182-5
17. Wang et al. *Cell* 187:1223–1237, 2024. PMID 38428396. https://pmc.ncbi.nlm.nih.gov/articles/PMC10919936
18. Kulsuptrakul et al. *eLife*, 2025. PMID 39229127 (preprint record). https://elifesciences.org/articles/102676
19. "Viral proteases activate the CARD8 inflammasome in the human cardiovascular system." *J Exp Med* 219(10):e20212117, 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9499823
20. Study of host-specific CARD8 sensing of coronaviruses and picornaviruses. *PLoS Biol*, 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC10249858
21. Johnson et al. *Nat Med* 24:1151–1156, 2018. PMID 29967349. https://pmc.ncbi.nlm.nih.gov/articles/PMC6082709
22. Linder et al. *EMBO J*, 1 Oct 2020. PMID 32840892. https://pmc.ncbi.nlm.nih.gov/articles/PMC7527815
23. Johnson et al. *Cell Death Dis*, 2020. PMID 32796818. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7428001/
24. Bouchier-Hayes et al. *J Biol Chem* 276:44069–77, 2001. PMID 11551959. https://pubmed.ncbi.nlm.nih.gov/11551959/
25. Pathan et al. *J Biol Chem*, 2001. PMID 11408476. https://pubmed.ncbi.nlm.nih.gov/11408476/
26. Razmara et al. *J Biol Chem*, 2002. PMID 11821383. https://pubmed.ncbi.nlm.nih.gov/11821383/
27. Paramel et al. *Sci Rep*, 5 Nov 2020. PMID 33154409. https://doi.org/10.1038/s41598-020-73600-4
28. "A human-specific motif facilitates CARD8 inflammasome activation after HIV-1 infection." *eLife*, 2023. https://elifesciences.org/articles/84108
29. Mao et al. *J Clin Invest*, 1 May 2018. PMID 29408806. https://doi.org/10.1172/JCI98642
30. Meta-analysis of CARD8 rs2043211 in Crohn's disease. *Autoimmunity*, 2015. PMID 26462578. https://pubmed.ncbi.nlm.nih.gov/26462578
31. Cheung et al. *J Immunol*, 1 Mar 2017. PMID 28137891. https://doi.org/10.4049/jimmunol.1600760

**Further reading:** "CARD8: A Novel Inflammasome Sensor with Well-Known Anti-Inflammatory and Anti-Apoptotic Activity." *Cells* 13(12):1032, Jun 2024. https://mdpi.com/2073-4409/13/12/1032

## Citations

1. https://www.uniprot.org/uniprotkb/Q9Y2G2
2. https://doi.org/10.1186/ar4483
3. https://pubmed.ncbi.nlm.nih.gov/15030775/
4. https://doi.org/10.1016/j.celrep.2020.108264
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC8029496
6. https://doi.org/10.26508/lsa.202000664
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC7794386
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC7794362
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC3210808
10. https://www.biorxiv.org/content/10.1101/2022.03.22.485209.full.pdf
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC9213247
12. https://www.jbc.org/article/S0021-9258(26
13. https://pmc.ncbi.nlm.nih.gov/articles/PMC8423358
14. https://doi.org/10.1021/acschembio.9b00462
15. https://doi.org/10.1038/s41589-021-00964-7
16. https://www.nature.com/articles/s41589-022-01182-5
17. https://pmc.ncbi.nlm.nih.gov/articles/PMC10919936
18. https://elifesciences.org/articles/102676
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC9499823
20. https://pmc.ncbi.nlm.nih.gov/articles/PMC10249858
21. https://pmc.ncbi.nlm.nih.gov/articles/PMC6082709
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC7527815
23. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7428001/
24. https://pubmed.ncbi.nlm.nih.gov/11551959/
25. https://pubmed.ncbi.nlm.nih.gov/11408476/
26. https://pubmed.ncbi.nlm.nih.gov/11821383/
27. https://doi.org/10.1038/s41598-020-73600-4
28. https://elifesciences.org/articles/84108
29. https://doi.org/10.1172/JCI98642
30. https://pubmed.ncbi.nlm.nih.gov/26462578
31. https://doi.org/10.4049/jimmunol.1600760
32. https://mdpi.com/2073-4409/13/12/1032
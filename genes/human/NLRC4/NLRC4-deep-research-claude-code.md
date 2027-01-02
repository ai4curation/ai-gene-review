---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:03:17.475377'
end_time: '2026-12-24T23:06:03.624849'
duration_seconds: 166.15
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: NLRC4
  gene_symbol: NLRC4
  uniprot_accession: Q9NPP4
  protein_description: 'RecName: Full=NLR family CARD domain-containing protein 4;
    AltName: Full=CARD, LRR, and NACHT-containing protein; Short=CED-4-like protein
    Clan {ECO:0000303|PubMed:11472070}; AltName: Full=Caspase recruitment domain-containing
    protein 12 {ECO:0000303|PubMed:11374873}; AltName: Full=Ice protease-activating
    factor {ECO:0000303|PubMed:11390368}; Short=Ipaf {ECO:0000303|PubMed:11390368};'
  gene_info: Name=NLRC4; Synonyms=CARD12 {ECO:0000303|PubMed:11374873}, CLAN {ECO:0000303|PubMed:11472070},
    CLAN1, IPAF {ECO:0000303|PubMed:11390368}; ORFNames=UNQ6189/PRO20215;
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: CARD. (IPR001315); DEATH-like_dom_sf. (IPR011029); LRR_dom_sf.
    (IPR032675); LRR_NLRC4. (IPR064028); NACHT_NTPase. (IPR007111)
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
  web_search_requests: 17
  num_turns: 41
  total_cost_usd: 1.6925995000000003
  session_id: e18b9436-72c5-442d-993e-0d79324d13c9
  stop_reason: end_turn
  permission_denials: 9
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 1
citation_count: 44
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9NPP4
- **Protein Description:** RecName: Full=NLR family CARD domain-containing protein 4; AltName: Full=CARD, LRR, and NACHT-containing protein; Short=CED-4-like protein Clan {ECO:0000303|PubMed:11472070}; AltName: Full=Caspase recruitment domain-containing protein 12 {ECO:0000303|PubMed:11374873}; AltName: Full=Ice protease-activating factor {ECO:0000303|PubMed:11390368}; Short=Ipaf {ECO:0000303|PubMed:11390368};
- **Gene Information:** Name=NLRC4; Synonyms=CARD12 {ECO:0000303|PubMed:11374873}, CLAN {ECO:0000303|PubMed:11472070}, CLAN1, IPAF {ECO:0000303|PubMed:11390368}; ORFNames=UNQ6189/PRO20215;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** CARD. (IPR001315); DEATH-like_dom_sf. (IPR011029); LRR_dom_sf. (IPR032675); LRR_NLRC4. (IPR064028); NACHT_NTPase. (IPR007111)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "NLRC4" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'NLRC4' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **NLRC4** (gene ID: NLRC4, UniProt: Q9NPP4) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# NLRC4 (human, UniProt Q9NPP4): functional research report

## 1. Identity check and scope

The symbol matches the target. NLRC4, IPAF, CARD12 and CLAN are the same human protein, reported under three names in 2001:

- **Ipaf**, with an N-terminal CARD, a central nucleotide-binding domain and a C-terminal regulatory LRR domain [1].
- **CARD12**, with the same architecture [2].
- **CLAN**, with several splice isoforms [3].

This agrees with the UniProt domain assignments. I found no conflicting gene with this symbol.

**How the evidence was read.** This matters for how far to trust each claim:

- **Read directly:** abstracts for [1–3], [5], [6], [16] and [23]; full-text passages for [4] and [13]; and the UniProt record.
- **Read only as search-engine extracts:** most of the remaining papers. I did not open their full texts. They are marked † in the reference list.
- **Mouse or human:** much of the mechanistic detail comes from mouse NLRC4, and this is flagged where it applies.

## 2. Summary

- **Primary function.** NLRC4 is a cytosolic signal-transducing scaffold, not an enzyme acting on a substrate and not the direct ligand receptor. Ligand-bound NAIP triggers it to oligomerize, and its clustered CARDs then recruit and activate pro-caspase-1.
- **Pathway.** Bacterial flagellin or type III secretion system (T3SS) needle/rod protein → NAIP → NLRC4 oligomer → caspase-1, directly or through ASC → IL-1β/IL-18 maturation and pyroptosis.
- **Location.** Cytosol, within the NLRC4 (IPAF) inflammasome complex.
- **Best-supported human cell context.** Monocytes and macrophages. The strong intestinal epithelial role seen in mice has not been reproduced in human epithelial cells.
- **Disease.** Heterozygous gain-of-function variants cause autoinflammation marked by high IL-18.

## 3. Molecular function

### 3.1 Domains

| Region (Q9NPP4 numbering, UniProt) | Role |
|---|---|
| CARD, 1–88 | Homotypic binding to caspase-1 and ASC CARDs |
| NACHT, 163–476 (NBD 95–298; WHD 356–463) | Nucleotide binding, autoinhibition, oligomerization |
| LRRs, about 578–1021 | Autoinhibition; outer ring of the assembled disk |

### 3.2 Caspase-1 activation (core activity)

- Human Ipaf binds the CARD of procaspase-1 directly and specifically through a CARD–CARD interaction [1].
- Ipaf lacking its LRR domain is constitutively active. It induces procaspase-1 autoprocessing and caspase-1-dependent apoptosis in transfected cells [1].
- CARD12 also interacts with the ASC CARD and coprecipitates caspase-1 [2].

These findings support an activity described as an endopeptidase (caspase-1) activator or signaling adaptor. "Protein binding" alone understates it.

### 3.3 Nucleotide binding

- The human NBD binds ATP/dATP specifically, and the P-loop mutation K175R abolishes binding [5].
- K175R also markedly reduces self-association, procaspase-1 association and pro-IL-1β processing [5].
- In the autoinhibited mouse protein, ADP bridges the NBD and winged-helix domain, and the LRR domain occludes one face of the NBD, keeping NLRC4 monomeric (UniProt, by similarity to mouse Q3UP24).

Nucleotide binding is therefore a conformational switch. NLRC4 belongs to an ATPase fold class, but I found no evidence that ATP hydrolysis is its biological output.

### 3.4 Assembly mechanism

**Nucleated polymerization (mouse).**
- The PrgJ–NAIP2–NLRC4 complex forms disk-like structures by unidirectional polymerization, primed by a single PrgJ-activated NAIP2 per disk [7].
- Activated NLRC4 exposes a catalytic surface that activates the next NLRC4 protomer.
- One NAIP recruits roughly 10–12 NLRC4 molecules [7,8].
- Activation involves a rotation of about 90° of the WHD–HD2–LRR module relative to NBD–HD1 [8].

**Human complex.** Matico et al. (2024) provided the key human structures [9]:
- They used *Burkholderia (Bacillus) thailandensis* T3SS needle protein as the trigger. The abstract prints "Bacillus"; the T3SS-bearing organism is *Burkholderia*.
- NACHT domains form the inner ring and LRR domains the outer ring.
- They propose a lasso-like sensing motif and a "lock–key" activation step. NAIP Leu736 is the reported key.
- NLRC4 R288A blocks full assembly and traps a needle–NAIP–NLRC4 intermediate.
- Deposited structures include a full-length human NLRC4 C12 oligomer at 4.46 Å (8FW9), a C11 form (8FW2) and the R288A ternary complex at 3.60 Å (8FVU) [10].

**CARD filament.**
- The human NLRC4 CARD forms a one-start left-handed helix with about 3.6 subunits per turn, solved at 3.4 Å. It closely resembles the caspase-1 CARD filament [11].
- A parallel study of ASC and NLRC4 filaments proposed a shared mechanism for nucleating caspase-1 [12].
- A third study solved the human filament at about 3.3 Å. Overexpressed NLRC4 CARD nucleated ASC and caspase-1 specks and filaments at similar levels [13].

Human NLRC4 can therefore signal through either partner.

### 3.5 Role of ASC

ASC is not strictly required, because NLRC4 can engage caspase-1 directly. In macrophages infected with *Legionella*, ASC enhanced NLRC4-dependent IL-1β secretion but did not contribute to NLRC4-induced pyroptosis [14]. ASC is best described as an amplifier of the cytokine arm.

## 4. Ligand sensing: NAIP is the receptor

| Ligand | Mouse receptor | Human receptor |
|---|---|---|
| Flagellin | NAIP5, NAIP6 | NAIP |
| T3SS inner rod | NAIP2 | NAIP |
| T3SS needle | NAIP1 | NAIP |

- NAIP5 binds flagellin directly, and this promotes NAIP5–NLRC4 association. NAIP2 does the same for rod proteins such as PrgJ [6].
- Human NAIP, the only human family member, recognizes the *Chromobacterium violaceum* needle protein CprI [6].
- Mice lacking all functional *Naip* genes do not respond to cytosolic flagellin. Naip1 and Naip2 are uniquely required for needle and rod respectively [15].

**A revised view of human specificity.** Early cell-line work suggested that humans detect only needle protein. Later work changed this:
- Primary human macrophages do sense cytosolic flagellin, and this requires a full-length NAIP isoform [17].
- A single human NAIP isoform can sense rod, needle and flagellin [18].
- Full-length NAIP and NLRC4 are abundant in primary macrophages but much reduced in U937 and THP-1 cells, a plausible reason for the earlier discrepancy [19].

**Annotation consequence.** "Detection of bacterium" is reasonable for NLRC4 at the pathway level, but the molecular act of ligand recognition belongs to NAIP. UniProt likewise says NLRC4 senses bacterial proteins "indirectly".

## 5. Biological processes

### 5.1 Antibacterial defense in human macrophages

CRISPR disruption in THP-1 cells gives the clearest human loss-of-function evidence [20]:
- NAIP and NLRC4 are both required for responses to T3SS ligands.
- They are only partially required during *Salmonella* infection, where NLRP3 and caspase-4/5 also contribute.
- NAIP/NLRC4 and NLRP3 together restrict intracellular *Salmonella* replication.

### 5.2 Pyroptosis and cytokine maturation

Inflammasome-activated caspase-1 processes IL-1β and IL-18 and initiates lytic cell death [16]. In mice, systemic flagellin also triggers a rapid "eicosanoid storm" that depends on NAIP5, NLRC4 and caspase-1 but not on IL-1β or IL-18 [16]. This is a downstream consequence in primed peritoneal macrophages. It does not make NLRC4 a participant in eicosanoid synthesis.

### 5.3 Intestinal epithelium: a mouse–human difference

- **Mouse:** Epithelial NLRC4 activation drives expulsion of infected cells, which does not absolutely require caspase-1 or gasdermin D. A caspase-8 pathway also operates [21].
- **Human:** NAIP/NLRC4 was dispensable for early inflammasome responses to *Salmonella* in epithelial lines and enteroids. T3SS ligands and flagellin did not activate the inflammasome there, and caspase-4 was the main mediator. The authors suggest low NAIP and NLRC4 expression as the reason [22].

Epithelial functions should not be transferred from mouse to human without direct evidence.

### 5.4 Apoptosis

- Overexpressed CARD12 induces apoptosis [2].
- Co-expression of ASC with Ipaf induces apoptosis and NF-κB activation. ASC-mediated apoptosis was blocked by mutant caspase-8 but not by mutant caspase-1 [23].
- Mouse macrophage work supports an ASC- and caspase-8-dependent branch that diverges from the canonical pathway [24].

This is best treated as a secondary or backup output. Pyroptosis is the main death program.

### 5.5 Interactions with other NLRs

Overexpressed human CLAN associated with NOD1, NOD2, NLRP1 and other NACHT proteins. It also suppressed NOD1/NOD2-driven NF-κB activation and NOD2-dependent IL-1β secretion [4]. Association with endogenous NOD2 rose transiently after peptidoglycan exposure, but in THP-1 cells overexpressing tagged CLAN [4]. These results come from overexpression systems, and I found no later work establishing a physiological role. They are weak support for a core function.

## 6. Regulation

**Phosphorylation at Ser533 (disputed as a requirement).**
- Qu et al. (2012) reported that PKCδ phosphorylates this site and that the S533A mutant failed to assemble inflammasomes during *Salmonella* infection [25].
- LRRK2 was later reported to form a complex with NLRC4 and promote the same phosphorylation [26].
- Independent S533A knock-in mice showed only a partial macrophage defect and no in vivo change. NLRP3 loss had no additional effect, while NAIPs were essential [27].
- Phosphorylation in *Naip5*⁻/⁻ cells did not lead to caspase-1 activation [27].

The balance of evidence favors a modest tuning role. UniProt's statement that phosphorylation is "essential", inferred from mouse, looks too strong.

**p38 priming.** p38 MAPK rapidly and transiently primes NAIP–NLRC4 without new transcription or translation. The *Shigella* effector OspF inactivates p38 and so suppresses the inflammasome in human cells [28].

**PKR (EIF2AK2).** PKR co-immunoprecipitated with NLRC4 when co-expressed in HEK293A cells, and its loss reduced caspase-1 activation by several inflammasomes [29]. It is a broad regulator, not an NLRC4-specific one.

## 7. Localization and expression

- **Subcellular.** UniProt lists cytoplasm (experimental, from [1]), cytosol (by similarity to mouse) and the inflammasome complex (experimental, from [4] and [13]). Cytosol is the informative term, since the pathway detects bacterial proteins that reach this compartment.
- **Tissue.** UniProt reports the full-length isoform as highest in lung, then leukocytes (especially monocytes), lymph node, colon, brain, prostate, placenta, spleen, bone marrow and fetal liver.
- **Isoforms.** Isoform 2 lacks residues 89–753, which includes the whole NACHT domain. Isoforms 3 and 4 are truncated after the CARD region. None of these short forms should be able to undergo NAIP-triggered NACHT oligomerization. That is my inference from sequence, and I found no functional test of it.

## 8. Human genetics and clinical relevance

| Variant | Phenotype | Functional effect |
|---|---|---|
| T337S | AIFEC / recurrent macrophage activation syndrome [30] | Constitutive caspase-1 activation (UniProt) |
| V341A | AIFEC: enterocolitis and autoinflammation [31] | Constitutive caspase-1 activation (UniProt) |
| H443P | Familial cold autoinflammatory syndrome 4 [32] | Increased oligomerization and IL-1β secretion (UniProt) |
| W655C (LRR) | Autoinflammation [33] | More ASC specks, cell death and IL-1β/IL-18 |

- T337S, V341A and H443P lie in the NACHT module, consistent with loss of autoinhibition.
- High free serum IL-18 distinguishes NLRC4 disease from other inflammasomopathies such as FMF and CAPS [33].
- A 2025 report on somatic mosaicism noted that mosaic variants cluster near the ADP-binding site [34].
- V341A knock-in mice overproduce IL-18 but do not reproduce the human disease, so the mouse is an imperfect model [35].

**Therapy.** IL-1 blockade has been used clinically. The IL-18-binding protein tadekinig alfa was tested in a phase 3 trial in NLRC4 and XIAP disease (NCT03113760), listed as completed with primary completion in October 2023 [36]. A conference abstract reported elevated free IL-18 at entry in 11 of 14 patients, with substantial reductions on treatment [37]. I did not find a full peer-reviewed efficacy report.

## 9. Evolutionary evidence

In the PANTHER 19.0 tree (PTHR47688), human and mouse NLRC4 are one-to-one orthologs with 75% identity over the full 1,024 residues. The family contains 14 members across bony vertebrates, with no duplications on the path to human NLRC4 (repository file `NLRC4-phylo.yaml`). This supports transferring the core assembly mechanism from mouse. It does not support transferring ligand specificity, because the *NAIP* repertoire differs between the species, or tissue-specific roles (section 5.3).

## 10. Assessment for annotation

| Claim | Confidence | Basis |
|---|---|---|
| Caspase-1 activator / signaling scaffold | High | Human biochemistry and structures |
| Homo-oligomerization; inflammasome component | High | Human cryo-EM |
| ATP/dATP binding | High | Human binding assay and mutant |
| Cytosolic location | High | Human and mouse data |
| Defense against bacteria; pyroptosis; IL-1β/IL-18 output | High | Human knockouts, disease variants, mouse genetics |
| Direct ligand receptor | Not supported | NAIP performs this step |
| Apoptosis regulation | Moderate, non-core | Overexpression; mouse macrophages |
| NOD1/NOD2 regulation | Low | Overexpression only |
| Eicosanoid biosynthesis | Not a direct role | Downstream effect in mouse |
| Epithelial cell expulsion in humans | Not established | Negative data in human enteroids |

**Open questions**
- What p38 modifies to prime the pathway.
- How much NLRC4 contributes in human tissues where NLRP3 and caspase-4/5 are also active.
- Why NLRC4 variants favor IL-18 so strongly.
- Whether the short isoforms have any function.

## References

† = read only as search-result extracts, not opened in full.

1. Poyet et al. Identification of Ipaf. *J Biol Chem*, Jul 2001. https://doi.org/10.1074/jbc.C100250200
2. Geddes et al. Human CARD12 is a novel CED4/Apaf-1 family member. *BBRC*, Jun 2001. https://doi.org/10.1006/bbrc.2001.4928
3. Damiano et al. CLAN, a novel human CED-4-like gene. *Genomics*, Jul 2001. https://doi.org/10.1006/geno.2001.6579
4. CLAN–NACHT protein interactions study, PMID 15107016 (*Biochem J*). https://doi.org/10.1042/bj20031506
5. Lu et al. Nucleotide binding to CARD12. *BBRC*, Jun 2005. https://doi.org/10.1016/j.bbrc.2005.04.027
6. Zhao et al. The NLRC4 inflammasome receptors for bacterial flagellin and type III secretion apparatus. *Nature*, Sep 2011. https://doi.org/10.1038/nature10510
7. † Cryo-EM structure of the activated NAIP2-NLRC4 inflammasome reveals nucleated polymerization. *Science*, 2015. https://www.science.org/doi/10.1126/science.aac5789
8. † Structural reviews: https://pmc.ncbi.nlm.nih.gov/articles/PMC4706488/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8597577/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6778493/
9. † Matico et al. Structural basis of the human NAIP/NLRC4 inflammasome assembly and pathogen sensing. *Nat Struct Mol Biol* 31:82–91, Jan 2024. https://www.nature.com/articles/s41594-023-01143-z
10. † PDB entries: https://rcsb.org/structure/8fw9 ; https://www.rcsb.org/structure/8FW2 ; https://www.rcsb.org/structure/8FVU
11. † Cryo-EM structure of the NLRC4 CARD filament, 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC6311515
12. † ASC and NLRC4 CARD filaments and caspase-1 nucleation. *PNAS*, 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC6205419
13. Gong et al. Structural basis for distinct inflammasome complex assembly by human NLRP1 and CARD8. *Nat Commun*, Jan 2021. https://doi.org/10.1038/s41467-020-20319-5
14. † Asc modulates the function of NLRC4 in response to *Legionella*. *mBio*, 2011. https://journals.asm.org/doi/10.1128/mbio.00117-11
15. † Rauch et al. NAIP proteins are required for cytosolic detection of specific bacterial ligands in vivo. *J Exp Med* 213:657–665, 2016. https://pmc.ncbi.nlm.nih.gov/articles/PMC4854734
16. von Moltke et al. Rapid induction of inflammatory lipid mediators by the inflammasome in vivo. *Nature*, Oct 2012. https://doi.org/10.1038/nature11351
17. † Inflammasome activation in primary human macrophages is dependent on flagellin, 2015. https://pmc.ncbi.nlm.nih.gov/articles/PMC4505955/
18. † Human NAIP detection of T3SS rod, needle and flagellin. *PNAS*, 2017. https://pmc.ncbi.nlm.nih.gov/articles/PMC5740664
19. † *Salmonella* flagellin activates NAIP/NLRC4 and canonical NLRP3 inflammasomes in human macrophages. *J Immunol* 206:631, 2021. The expression comparison came from a combined search extract, so it may belong to another paper in that result set. https://journals.aai.org/jimmunol/article/206/3/631/107967/
20. † Human NAIP/NLRC4 and NLRP3 inflammasomes detect *Salmonella* type III secretion system activities. *PLoS Pathog*, 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC8812861/
21. † Rauch et al., *Immunity*, 2017 (epithelial NAIP–NLRC4, caspase-8 and cell expulsion). Found through eScholarship results: https://escholarship.org/uc/item/3st853r8
22. † Naseer et al. *Salmonella* induces NAIP/NLRC4- and NLRP3/ASC-independent, caspase-4-dependent inflammasome activation in human intestinal epithelial cells. *Infect Immun*. https://journals.asm.org/doi/10.1128/iai.00663-21
23. Masumoto et al. ASC is an activating adaptor for NF-κB and caspase-8-dependent apoptosis. *BBRC*, Mar 2003. https://doi.org/10.1016/s0006-291x(03)00309-7
24. † ASC- and caspase-8-dependent apoptotic pathway diverges from the NLRC4 inflammasome. *Sci Rep*, 2018. https://www.nature.com/articles/s41598-018-21998-3
25. † Qu et al. Phosphorylation of NLRC4 is critical for inflammasome activation. *Nature*, 2012. https://www.nature.com/articles/nature11429
26. † LRRK2 promotes the activation of NLRC4 inflammasome. *J Exp Med* 214:3051, 2017. https://pubmed.ncbi.nlm.nih.gov/28821568/
27. † Tenthorey et al. NLRC4 inflammasome activation is NLRP3- and phosphorylation-independent. *J Exp Med* 217(7), 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC7336302
28. † Turcotte et al. *Shigella* OspF blocks rapid p38-dependent priming of the NAIP–NLRC4 inflammasome. *PNAS* (preprint Feb 2025). https://www.pnas.org/doi/10.1073/pnas.2510950123
29. PKR and inflammasome activation, PMID 22801494. *Nature*, 2012 (relevant passage read). https://doi.org/10.1038/nature11290
30. † Canna et al. An activating NLRC4 inflammasome mutation causes autoinflammation with recurrent macrophage activation syndrome. *Nat Genet*, 2014. https://pmc.ncbi.nlm.nih.gov/articles/PMC4177369
31. † Romberg et al. Mutation of NLRC4 causes a syndrome of enterocolitis and autoinflammation. *Nat Genet* 46:1135–1139, 2014. https://link.springer.com/article/10.1038/ng.3066
32. † Kitamura et al. H443P and familial cold autoinflammatory syndrome. *J Exp Med*, 2014. https://doi.org/10.1084/jem.20141091
33. † NLRC4 GOF mutations, a challenging diagnosis from neonatal age to adulthood, 2021 (IL-18 and W655C statements came from the same search result set). https://pmc.ncbi.nlm.nih.gov/articles/PMC8509521/
34. † Somatic mosaic NLRC4 variants. *J Clin Immunol*, 2025. https://link.springer.com/article/10.1007/s10875-025-01907-w
35. † NLRC4 V341A mice and IL-18 production. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10713841/
36. † Tadekinig alfa trial record. https://clinicaltrials.gov/study/NCT03113760
37. † Tadekinig alfa ACR meeting abstract. https://acrabstracts.org/abstract/targeted-inhibition-of-il-18-with-tadekinig-alfa-correlates-with-disease-control-of-primary-monogenic-il-18-driven-hyperinflammatory-syndrome-a-serious-and-potentially-life-threatening-disease-in-pat/

**Database record:** UniProtKB Q9NPP4, https://www.uniprot.org/uniprotkb/Q9NPP4 (local cached copy).

**Recent reviews for follow-up (found but not read):** NLRC4 in Host Defense and Disease, 2026, https://onlinelibrary.wiley.com/doi/10.1002/iid3.70622 ; Current understanding of the NLRC4 inflammasome in autoinflammation and enterocolitis, 2026, https://www.nature.com/articles/s42003-026-10174-3

## Citations

1. https://doi.org/10.1074/jbc.C100250200
2. https://doi.org/10.1006/bbrc.2001.4928
3. https://doi.org/10.1006/geno.2001.6579
4. https://doi.org/10.1042/bj20031506
5. https://doi.org/10.1016/j.bbrc.2005.04.027
6. https://doi.org/10.1038/nature10510
7. https://www.science.org/doi/10.1126/science.aac5789
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC4706488/
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC8597577/
10. https://pmc.ncbi.nlm.nih.gov/articles/PMC6778493/
11. https://www.nature.com/articles/s41594-023-01143-z
12. https://rcsb.org/structure/8fw9
13. https://www.rcsb.org/structure/8FW2
14. https://www.rcsb.org/structure/8FVU
15. https://pmc.ncbi.nlm.nih.gov/articles/PMC6311515
16. https://pmc.ncbi.nlm.nih.gov/articles/PMC6205419
17. https://doi.org/10.1038/s41467-020-20319-5
18. https://journals.asm.org/doi/10.1128/mbio.00117-11
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC4854734
20. https://doi.org/10.1038/nature11351
21. https://pmc.ncbi.nlm.nih.gov/articles/PMC4505955/
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC5740664
23. https://journals.aai.org/jimmunol/article/206/3/631/107967/
24. https://pmc.ncbi.nlm.nih.gov/articles/PMC8812861/
25. https://escholarship.org/uc/item/3st853r8
26. https://journals.asm.org/doi/10.1128/iai.00663-21
27. https://doi.org/10.1016/s0006-291x(03
28. https://www.nature.com/articles/s41598-018-21998-3
29. https://www.nature.com/articles/nature11429
30. https://pubmed.ncbi.nlm.nih.gov/28821568/
31. https://pmc.ncbi.nlm.nih.gov/articles/PMC7336302
32. https://www.pnas.org/doi/10.1073/pnas.2510950123
33. https://doi.org/10.1038/nature11290
34. https://pmc.ncbi.nlm.nih.gov/articles/PMC4177369
35. https://link.springer.com/article/10.1038/ng.3066
36. https://doi.org/10.1084/jem.20141091
37. https://pmc.ncbi.nlm.nih.gov/articles/PMC8509521/
38. https://link.springer.com/article/10.1007/s10875-025-01907-w
39. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10713841/
40. https://clinicaltrials.gov/study/NCT03113760
41. https://acrabstracts.org/abstract/targeted-inhibition-of-il-18-with-tadekinig-alfa-correlates-with-disease-control-of-primary-monogenic-il-18-driven-hyperinflammatory-syndrome-a-serious-and-potentially-life-threatening-disease-in-pat/
42. https://www.uniprot.org/uniprotkb/Q9NPP4
43. https://onlinelibrary.wiley.com/doi/10.1002/iid3.70622
44. https://www.nature.com/articles/s42003-026-10174-3
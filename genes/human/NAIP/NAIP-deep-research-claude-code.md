---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:03:17.375154'
end_time: '2026-12-24T23:08:56.953826'
duration_seconds: 339.58
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: NAIP
  gene_symbol: NAIP
  uniprot_accession: Q13075
  protein_description: 'RecName: Full=Baculoviral IAP repeat-containing protein 1;
    AltName: Full=Neuronal apoptosis inhibitory protein;'
  gene_info: Name=NAIP; Synonyms=BIRC1;
  organism_full: Homo sapiens (Human).
  protein_family: Not specified in UniProt
  protein_domains: AAA+_ATPase. (IPR003593); BIR_rpt. (IPR001370); LRR_dom_sf. (IPR032675);
    NACHT_NTPase. (IPR007111); Naip. (IPR028789)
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
  web_search_requests: 11
  num_turns: 31
  total_cost_usd: 1.661763105
  session_id: d3f61bce-a8b8-49e1-8331-65c5ccaa99f7
  stop_reason: end_turn
  permission_denials: 4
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
- **UniProt Accession:** Q13075
- **Protein Description:** RecName: Full=Baculoviral IAP repeat-containing protein 1; AltName: Full=Neuronal apoptosis inhibitory protein;
- **Gene Information:** Name=NAIP; Synonyms=BIRC1;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** AAA+_ATPase. (IPR003593); BIR_rpt. (IPR001370); LRR_dom_sf. (IPR032675); NACHT_NTPase. (IPR007111); Naip. (IPR028789)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "NAIP" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'NAIP' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **NAIP** (gene ID: NAIP, UniProt: Q13075) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

## Summary

Two of the three full-text papers are not cryo-EM papers. Only PMC10803261 is the human NAIP/NLRC4 cryo-EM structure. PMC5740664 and PMC8812861 are cell-biology papers on human NAIP in macrophages. Where I cite text from fetched pages, I keep quotes short (125 characters or fewer) because the sources are non-preapproved. Anything from a model-generated summary is marked as such.

## Full text

**PMC10803261: cryo-EM structure (read, mostly verbatim)**
- **Title:** Structural basis of the human NAIP/NLRC4 inflammasome assembly and pathogen sensing
- **First author:** Rosalie E. Matico (with Xiaodi Yu, equal contribution)
- **Journal:** Nature Structural & Molecular Biology, vol 31 issue 1, pp 82–91. The fetched XML gives 2024; a summary I got said 2023, which is wrong.
- **PMID:** 38177670. **DOI:** 10.1038/s41594-023-01143-z
- **Read:** The first 39,913 of 140,440 characters verbatim, covering the abstract, results, Table 1, and extended-data legends. The last 527 characters were not read. The rest was covered by a model summary.
- **Ligands:** NeedleTox (His–Lfn–Needle, from *Bacillus thailandensis*) was the trigger for the structure. The study also used a Needle R288A mutant of huNLRC4.
- **Knockdown/knockout and cells:** None in the verbatim text. The work is biochemical and structural, using a baculovirus expression system. A summary claimed that broad recognition was seen in primary macrophages but not THP-1 or U937 cells. That is not verified.
- **Stoichiometry:** Mixing was done at NeedleTox:huNAIP:huNLRC4 = 1:1:10 (verbatim). This gave a high-molecular-weight complex above 1 MDa. Cryo-EM disks had 11 or 12 NLRC4 protomers. The R288A complex was Needle:huNAIP:huNLRC4-R288A at 1:1:1.
- **NAIP domains and residues:** The verbatim text says NAIP has three BIR domains and a catalytic "key" surface but no receptor "lock" site. The quote is "huNAIP only has the catalytic 'key' without a receptor 'lock' site." Verbatim interface residues include Phe435 of the activated NLRC4 protomer, which inserts into a pocket formed by Ile124, Ile126, Ala346, Met349, Thr365 and Leu369. The text also lists extra salt bridges (Asp104–Lys272, Asp222–Arg270). The specific NAIP–Needle residues (Arg375, Lys364, Asp367, Trp300, and others) came only from the summary and are not verified.
- **BIR domains:** Verbatim: "Unlike NLRC4, NAIP hosts three baculovirus IAP-repeat (BIR) domains." Multiple 3D classifications did not separate any particle showing BIR or Needle features, and the authors suggest symmetry averaging may explain this. The modeled R288A complex has a NAIP protomer with BIR features that embraces Needle. The claim that BIR1–3 make no direct contact with NLRC4 is from the summary only.
- **Nucleotide state:** Table 1 and the figure legends show ATP in the huNAIP and NLRC4-R288A nucleotide pockets, and ADP is modeled in the open and closed NLRC4 comparison. The summary's claim that the open NLRC4 has no nucleotide is not verified.
- **Resolutions (Table 1, verbatim):**
  - huNLRC4 C11 disk (EMDB-29496, PDB 8FW2): 3.80 Å, C11 global symmetry
  - huNLRC4 C12 disk (EMDB-29498, PDB 8FW9): 4.46 Å, C12 global symmetry
  - Needle/huNAIP/huNLRC4-R288A (EMDB-29493, PDB 8FVU): 3.60 Å, C1 symmetry
- **Limitations (verbatim evidence):** The CARD density is weaker than the NACHT and LRR density, and the CARD helix is tilted about 9° from the disk axis. The summary also listed in-vitro-only work, the lack of cell validation, and an unmodeled BIR3–NACHT loop. These are not verified verbatim.

**PMC8812861: human NAIP in Salmonella infection (partly read)**
- **Title:** Human NAIP/NLRC4 and NLRP3 inflammasomes detect Salmonella type III secretion system activities to restrict intracellular bacterial replication
- **First author:** Nawar Naseer (with Marisa S. Egan and others; Sunny Shin senior)
- **Journal:** PLoS Pathogens, 2022, 18(1):e1009718
- **PMID:** 35073381. **DOI:** 10.1371/journal.ppat.1009718
- **Read:** Verbatim for characters 0–39,913 and 139,914–179,828. The rest (about 100k and 81k characters) was not read verbatim. Parts of the summary were in the same range, and I mark them below.
- **Cells:** THP-1 WT and single-cell CRISPR clones: NAIP−/− clone #12 (1–2 nt deletions in both alleles) and NLRC4−/− clones #4 and #7 (complete loss of NLRC4 protein). Cells were primed with 100 ng/mL Pam3CSK4 for 16 h.
- **Human NAIP results (verbatim):**
  - With anthrax-toxin delivery (FlaTox, PrgJTox, YscFTox), NAIP−/− and NLRC4−/− cells released negligible IL-1β, IL-18, or IL-1α and did not die. WT cells responded robustly.
  - With LPS plus nigericin (NLRP3 stimulus), the knockouts released IL-1β comparable to WT.
  - With WT Salmonella at MOI 20 for 6 h, IL-1β and IL-18 in NAIP−/− and NLRC4−/− cells were significantly reduced but not abolished. Western blot agreed.
  - MCC950 (NLRP3 inhibitor) in WT cells reduced cytokine release to levels similar to the knockouts.
  - No percentages or absolute values were given in the verbatim text.
- **Knockdown numbers:** None verified. A summary said siRNA against CASP4/5 gave 70–90% mRNA knockdown. A second summary said the S8 legend gives no values. I could not resolve this, so treat the 70–90% figure as unverified.
- **SsaG / SPI-2 needle (abstract, verbatim-equivalent):** The abstract says human NAIP detects the SPI-2 needle protein SsaG. The detailed results are in the supplementary legends (S10–S12), which the summary covered without numbers.
- **Not applicable:** Stoichiometry, domain mapping, BIR role, nucleotide state, and resolution. This is not a structural paper, and none of these appear in the text I read.

**PMC5740664 (abstract only, via your fallback)**
- **Full-text attempt:** https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5740664/fullTextXML returned HTTP 500. That is a permanent failure for this policy, so I did not retry it.
- **Title:** Broad detection of bacterial type III secretion system and flagellin proteins by the human NAIP/NLRC4 inflammasome
- **First author:** Valeria M. Reyes Ruiz. **Journal:** PNAS 2017, 114(50):13242–13247. **PMID:** 29180436. **DOI:** 10.1073/pnas.1710433114
- **Abstract (paraphrased):** Human NAIP also senses the Salmonella SPI-1 inner rod protein PrgJ, and inner rod proteins from several species. A single human NAIP isoform detects rod, needle, and flagellin. This is unlike mouse NAIPs, which each recognize one ligand.

## Abstract records (Europe PMC search, all HTTP 200)

Abstract text is paraphrased because of the quoting limit for non-preapproved sources. Only short phrases are quoted.

| PMID | Title | First author | Journal, year | DOI | Relevance |
|---|---|---|---|---|---|
| 23940371 | Human NAIP and mouse NAIP1 recognize bacterial type III secretion needle protein for inflammasome activation | Yang J | PNAS 2013 (110:14408–14413) | 10.1073/pnas.1306376110 | Relevant. Needle proteins activate NLRC4 through human NAIP. Mouse NAIP1 is the functional counterpart. Full text is in PMC3761597, not fetched. |
| 26109648 | Cutting Edge: Inflammasome Activation in Primary Human Macrophages Is Dependent on Flagellin | Kortmann J | J Immunol 2015 (195:815–819) | 10.4049/jimmunol.1403100 | Relevant. Flagellin detection needs a full-length human NAIP isoform. That isoform is high in primary macrophages and low in THP-1 and U937. |
| 15280366 | Neuronal apoptosis-inhibitory protein does not interact with Smac and requires ATP to bind caspase-9 | Davoodi J | J Biol Chem 2004 (279:40622–40628) | 10.1074/jbc.M405963200 | Biochemistry, not inflammasome. Caspase-9 binding needs ATP, and the LRR autoregulates the BIR domains. |
| 11896143 | The neuronal apoptosis inhibitory protein is a direct inhibitor of caspases 3 and 7 | Maier JK | J Neurosci 2002 (22:2035–2043) | 10.1523/jneurosci.22-06-02035.2002 | BIR-domain function, not inflammasome. BIR2 and to a lesser extent BIR3 inhibit caspases 3 and 7. |
| 20599519 | Escape of intracellular Shigella from autophagy requires binding to cholesterol through the type III effector, IcsB | Kayath CA | Microbes Infect 2010 (12:956–966) | 10.1016/j.micinf.2010.06.006 | Unrelated. This is about the Shigella IcsB effector and cholesterol binding, not NAIP. |
| 19923725 | Structures of BIR domains from human NAIP and cIAP2 | Herman MD | Acta Cryst F 2009 (65:1091–1096) | 10.1107/S1744309109038597 | Relevant to BIR domains. Crystal structures of human NAIP and cIAP2 BIR domains with bound N-terminal tetrapeptides. |
| 22504023 | The human apoptosis inhibitor NAIP induces pyroptosis in macrophages infected with Legionella pneumophila | Katagiri N | Microbes Infect 2012 (14:1123–1132) | 10.1016/j.micinf.2012.03.006 | Relevant. Human NAIP in RAW264.7 macrophages promotes caspase-1-linked cytotoxicity and restricts Legionella growth, and flagellin is required. |
| 36604500 | Mechanism of NAIP-NLRC4 inflammasome activation revealed by cryo-EM structure of unliganded NAIP5 | Paidimuddala B | Nat Struct Mol Biol 2023 (30:159–166) | 10.1038/s41594-022-00889-2 | Mouse NAIP5, not human. Cryo-EM of unliganded NAIP5, which is wide open and exposes its nucleating surface. Ligand binding rotates the WHD. |

## Failures
- PMC5740664 full text: HTTP 500 from the Europe PMC full-text endpoint. Permanent, not retried. Sending the same URL again would fail the same way.
- No other fetch failed.

## Files
None. No files were written.

# NAIP (BIRC1, UniProt Q13075) in human: functional research report

## Summary

- **Primary function:** Human NAIP is a cytosolic innate immune receptor. It binds bacterial type III secretion system (T3SS) needle and inner rod proteins and flagellin, then nucleates the NLRC4 inflammasome. This leads to caspase-1 activation, IL-1β/IL-18 release and pyroptosis.
- **Not an enzyme:** I found no evidence that it catalyses a reaction as its main function. It binds ATP through its NACHT domain, but works as a ligand-gated initiator of NLRC4 assembly.
- **Second function:** NAIP was first described as an inhibitor of apoptosis (IAP). Its BIR domains can inhibit caspases-3, -7 and -9 in vitro or when overexpressed. The physiological weight of this is less certain, and the literature conflicts.
- **Disease:** NAIP lies beside *SMN1* and is often co-deleted in spinal muscular atrophy (SMA). It is not the causal gene, and its value as a severity modifier is disputed.

**Identity check.** The symbol, organism and domains agree with the literature: three BIR repeats, a NACHT domain and leucine-rich repeats (LRRs). Mouse has several Naip paralogs with divided ligand specificity, so mouse findings are labelled below.

**Depth of reading.** Sources are marked [F] full text read at least in part, [A] abstract only, or [S] search extract only.

## 1. Domain architecture

| Region (UniProt Q13075, 1,403 aa) | Role |
|---|---|
| BIR1–3 (60–127, 159–227, 278–345) | Zinc-binding IAP repeats; caspase inhibition in vitro |
| NACHT (464–758), ATP-binding segment 473–478 | Nucleotide binding, interaction with NLRC4 and APAF1 |
| C-terminal LRRs and tail | Ligand sensing and activation; reported autoregulation of the BIRs |

- Human NAIP lacks the RING and UBA domains found in XIAP and cIAP1/2 [1, F]. There is therefore no domain basis for ubiquitin ligase activity.
- A crystal structure covers residues 139–244 (PDB 2VM5, 1.8 Å), which spans BIR2. It comes from a study of NAIP and cIAP2 BIR domains with bound N-terminal tetrapeptides [2, A].

## 2. Primary function: sensor of the NAIP–NLRC4 inflammasome

### Ligand specificity

| Ligand | Evidence in human systems |
|---|---|
| T3SS needle | *Chromobacterium violaceum* CprI is "specifically recognized by human NAIP" [3, A]. Needle proteins activate NLRC4 through human NAIP, and mouse NAIP1 is the counterpart [4, A]. |
| T3SS inner rod | Human NAIP senses *Salmonella* PrgJ and rod proteins from several other species [5, A]. |
| Flagellin | Detection requires a full-length NAIP isoform that is abundant in primary macrophages but low in THP-1 and U937 cells [6, A]. |
| *Salmonella* SPI-2 needle SsaG | Detected by human NAIP/NLRC4 [7, F in part]. |

Early work suggested human NAIP detected only the needle protein. Later work showed that one human isoform detects all three ligand classes [5]. In mice this job is divided: NAIP1 detects needle, NAIP2 detects rod, and NAIP5/6 detect flagellin.

The earlier discrepancy may reflect isoform levels in tumour lines [6]. That does not explain everything, because wild-type THP-1 cells did respond to delivered flagellin in the 2022 study below.

### Genetic evidence

The strongest loss-of-function evidence comes from CRISPR knockout THP-1 macrophages [7]:

- *NAIP*⁻/⁻ and *NLRC4*⁻/⁻ cells released negligible IL-1 and IL-18, and did not die, when flagellin, rod or needle was delivered to the cytosol.
- Both knockouts responded normally to LPS plus nigericin, an NLRP3 stimulus. The defect is therefore specific.
- During *Salmonella* infection, cytokine release was reduced but not abolished. NLRP3 supplies a parallel response.
- NAIP/NLRC4 and NLRP3 both help restrict intracellular *Salmonella* replication.

In a gain-of-function test, human NAIP expressed in mouse RAW264.7 macrophages promoted caspase-1-linked cell death. It also restricted *Legionella pneumophila* growth in a flagellin-dependent manner [8, A].

### Activation mechanism

A 2024 cryo-EM study solved the human complex using the *Burkholderia thailandensis* needle protein, named "Bacillus thailandensis" in the paper [9, F in part].

- **Structures:** needle/NAIP/NLRC4-R288A at 3.60 Å (PDB 8FVU), and NLRC4 disks of 11 or 12 protomers at 3.80 Å and 4.46 Å (8FW2, 8FW9).
- **Direction of assembly:** "huNAIP only has the catalytic 'key' without a receptor 'lock' site." Open NAIP can activate closed NLRC4, but neither open NAIP nor open NLRC4 can activate closed NAIP. Ligand is therefore required, and NAIP acts as the initiator.
- **Propagation:** activated NLRC4 then activates further NLRC4 protomers.
- **Nucleotide:** ATP is modelled in the NAIP nucleotide pocket.
- **Lasso motif:** a C-terminal loop is implicated in activation. A 2025 review describes human NAIP activation as ligand-induced tightening of this motif [10, S].

How one human NAIP accommodates three ligand types is not fully explained by this structure. I read that section only in summary, so residue-level contacts should be checked against 8FVU.

In mouse, unliganded NAIP5 adopts a wide-open conformation with its nucleating surface exposed. This differs from autoinhibited NLRC4 [11, A]. Whether human NAIP rests in the same state is not established by the sources I read.

### Pathway

Bacterial ligand in cytosol → NAIP → NLRC4 oligomerisation → caspase-1 (with or without ASC) → IL-1β/IL-18 maturation and gasdermin D cleavage → pyroptosis [10].

### Cell-type and species context

- **Priming:** TLR priming raises NLRC4 and lets mouse macrophages detect poorly recognised ligands. Human macrophages "remained unable to detect NAIP-evasive ligands even following priming" [12, A].
- ***Shigella*:** the effector OspF blocks p38-dependent priming of the pathway. THP-1 cells infected with *Shigella* lose responsiveness to NAIP–NLRC4 stimuli, although human NAIP–NLRC4 can detect *Shigella* T3SS proteins [13, A].
- **Intestinal epithelium:** *NAIP*⁻/⁻ Caco-2 cells showed no loss of IL-18 release or membrane damage after *Salmonella* infection. *NAIP* and *NLRC4* mRNA was very low in Caco-2, T84 and small intestinal organoids compared with THP-1 cells and PBMCs [14, F]. Caspase-4 has the main role there. The strong epithelial role seen in mice should not be assumed for humans.

## 3. Anti-apoptotic (IAP) activity

### Supporting evidence

- NAIP suppressed apoptosis induced by several signals in mammalian cells [15, A].
- A recombinant N-terminal BIR fragment inhibited caspase-3 (Ki about 14 nM) and caspase-7 (about 45 nM). BIR2 alone, and BIR3 to a lesser extent, was sufficient. The same study reported protection of cortical neurons [16, A].
- Full-length NAIP bound caspase-9 only in the presence of ATP. It did not bind Smac, and the LRR region was reported to autoregulate the BIR domains [17, A].
- Full-length NAIP blocked procaspase-9 autoprocessing in the apoptosome, with BIR3 as the inhibitory region [18, S].
- The Walker-A mutant K476T blocked procaspase-9 autocleavage inefficiently, but did not affect the block on procaspase-3 cleavage. The NACHT/NOD region bound the CARD–NOD region of APAF1 [19, A].
- A separate mechanism runs through TAK1 and JNK1. NAIP bound TAK1 and activated JNK1, and catalytically inactive JNK1 blocked its protection [20, F in part].

### Reasons for caution

- **Conflicting biochemistry:** Roy et al. (1997) reported that NAIP did not bind these caspases tightly or inhibit them [21, S].
- **Truncated constructs:** the TAK1/JNK1 study used only residues 1–367. The authors could not express full-length NAIP in 293T cells [20]. The caspase-3/7 work also used an N-terminal fragment [16].
- **Possible autoregulation:** if the LRRs restrain the BIRs [17], isolated BIR fragments may overstate the activity of the intact protein.
- **Expert view:** a 2017 IAP review concluded that NAIP's main role "appears to be in the regulation of innate immunity" [1].

**My assessment:** caspase inhibition is a real in vitro property. It is best treated as secondary or context-dependent until shown with endogenous full-length protein.

## 4. Localization

- **Cytosol:** this is the site best supported by function, since NAIP detects ligands delivered to the cytosol and assembles a soluble inflammasome. The Human Protein Atlas also describes cytoplasmic staining in most tissues [22, S].
- **NLRC4 inflammasome complex:** directly supported by the human structure [9].
- **Mitotic apparatus:** in HeLa cells, NAIP was seen at spindle poles in metaphase, the central spindle in anaphase and the midbody stem in late cytokinesis. Overexpression produced multinucleate cells, and siRNA was lethal [23, F].
  - This rests mainly on one C-terminal antibody and one laboratory.
  - Three custom monoclonals did not show the cytokinetic pattern.
  - The viability of *NAIP*⁻/⁻ THP-1 and Caco-2 clones argues against a universal essential role.
- **Basolateral plasma membrane:** the GO annotation is transferred by similarity from a mouse protein (Q9QWK5). I found no direct human evidence.

**Expression.** The Human Protein Atlas classes NAIP as enriched in macrophages [22]. UniProt records expression in motor neurons but not sensory neurons, and in liver, placenta and, to a lesser extent, spinal cord.

## 5. Genetics and disease

- **SMA discovery:** the first two coding exons were deleted in about 67% of type I SMA chromosomes, compared with 2% of non-SMA chromosomes [24, A]. The 2017 review states that the proposed causal link "proved erroneous" [1]. *SMN1* is the causal gene.
- **SMA severity:** results conflict.
  - A cohort of 157 Chinese patients found an inverse correlation between *NAIP* copy number and severity [25, S].
  - A 2024 Egyptian study evaluated *NAIP* deletion and *SMN2* copy number as severity predictors [26, S].
  - A Dutch study of 286 patients found *NAIP* added nothing beyond *SMN2* copy number [27, S].
  - Co-deletion with neighbouring genes is a likely confounder.
- **Copy number:** *NAIP* lies in one of the most copy-number-variable human-specific duplications [28, F in part]. Short-read data and reference annotation at this locus need care.
- **Autoinflammation:** gain-of-function *NLRC4* variants cause autoinflammatory disease with enterocolitis [29, S]. My limited search found no equivalent disease caused by *NAIP* variants.

## 6. Evolution

The PANTHER family (PTHR46914) has 24 members in 13 vertebrate species. Human NAIP is about 66–68% identical to mouse NAIP1, 2, 5 and 6. The mouse genes arose by duplication after the human and rodent lineages split, so none is a one-to-one ortholog. The pathogen-sensing role is conserved, but ligand specificity must be established in human NAIP directly.

## 7. Implications for GO annotation

| Claim | Support | Comment |
|---|---|---|
| Pattern recognition receptor activity for bacterial proteins | Strong | Best core molecular function; absent from the current GOA file |
| NLRC4 (IPAF) inflammasome complex | Strong | Direct human structure |
| Detection of, and defence against, bacteria; pyroptotic inflammatory response | Strong | Knockout and reconstitution evidence |
| Positive regulation of IL-1β production | Strong | Lost in *NAIP*⁻/⁻ cells given purified ligands |
| ATP binding | Good | K476T mutant and ATP in the structure |
| Caspase inhibitor activity; negative regulation of apoptosis | Moderate | In vitro and overexpression evidence, with a conflicting report; likely non-core |
| JNK activation; TAK1 binding | Limited | BIR1–3 fragment, overexpressed |
| Nervous system development | Weak | Rests on the original SMA association |
| Basolateral plasma membrane | Weak | Inferred from mouse only |
| Icosanoid biosynthetic process | Weak | Downstream effect, not a NAIP activity |

## 8. Open questions

1. How does one human NAIP recognise needle, rod and flagellin at the structural level?
2. Does endogenous full-length NAIP inhibit caspases in neurons or macrophages?
3. Do the BIR domains link inflammasome sensing to apoptosis control?
4. Which *NAIP* copies and isoforms are functional in different people, and does this alter infection risk?
5. Can the mitotic localization be reproduced with tagged endogenous protein and knockout controls?

## Limitations of this report

PubMed Central, PubMed and several publisher pages blocked automated access. Many claims therefore rest on abstracts, and items marked [S] rest on search extracts. Items marked [S] should be checked before being used as curation evidence.

## References

1. Finlay D, et al. Inducing death in tumor cells: roles of the inhibitor of apoptosis proteins. *F1000Research* 2017;6:587. PMID 28529715. https://doi.org/10.12688/f1000research.10625.1
2. Herman MD, et al. Structures of BIR domains from human NAIP and cIAP2. *Acta Cryst F* 2009;65:1091–1096. PMID 19923725. https://doi.org/10.1107/S1744309109038597
3. Zhao Y, et al. The NLRC4 inflammasome receptors for bacterial flagellin and type III secretion apparatus. *Nature* 2011;477:596–600. PMID 21918512. https://doi.org/10.1038/nature10510
4. Yang J, et al. Human NAIP and mouse NAIP1 recognize bacterial type III secretion needle protein for inflammasome activation. *PNAS* 2013;110:14408–14413. PMID 23940371. https://doi.org/10.1073/pnas.1306376110
5. Reyes Ruiz VM, et al. Broad detection of bacterial type III secretion system and flagellin proteins by the human NAIP/NLRC4 inflammasome. *PNAS* 2017;114:13242–13247. PMID 29180436. https://doi.org/10.1073/pnas.1710433114
6. Kortmann J, et al. Cutting Edge: Inflammasome activation in primary human macrophages is dependent on flagellin. *J Immunol* 2015;195:815–819. PMID 26109648. https://doi.org/10.4049/jimmunol.1403100
7. Naseer N, et al. Human NAIP/NLRC4 and NLRP3 inflammasomes detect *Salmonella* type III secretion system activities to restrict intracellular bacterial replication. *PLoS Pathog* 2022;18:e1009718. PMID 35073381. https://doi.org/10.1371/journal.ppat.1009718
8. Katagiri N, et al. The human apoptosis inhibitor NAIP induces pyroptosis in macrophages infected with *Legionella pneumophila*. *Microbes Infect* 2012;14:1123–1132. PMID 22504023. https://doi.org/10.1016/j.micinf.2012.03.006
9. Matico RE, et al. Structural basis of the human NAIP/NLRC4 inflammasome assembly and pathogen sensing. *Nat Struct Mol Biol* 2024;31:82–91. PMID 38177670. https://doi.org/10.1038/s41594-023-01143-z
10. Molecular mechanisms and regulation of inflammasome activation and signaling. *Cell Mol Immunol* 2025. PMID 41062723. https://www.nature.com/articles/s41423-025-01354-y
11. Paidimuddala B, et al. Mechanism of NAIP–NLRC4 inflammasome activation revealed by cryo-EM structure of unliganded NAIP5. *Nat Struct Mol Biol* 2023;30:159–166. PMID 36604500. https://doi.org/10.1038/s41594-022-00889-2
12. Grayczyk JP, et al. TLR priming licenses NAIP inflammasome activation by immunoevasive ligands. *PNAS* 2024;121:e2412700121. PMID 39556752. https://doi.org/10.1073/pnas.2412700121
13. Turcotte EA, et al. *Shigella* OspF blocks rapid p38-dependent priming of the NAIP–NLRC4 inflammasome. bioRxiv, February 2025; listed by Europe PMC as published in *PNAS* 2026;123:e2510950123 (PMID 41533441). https://doi.org/10.1101/2025.02.01.636075
14. Naseer N, et al. *Salmonella* Typhimurium induces NAIP/NLRC4- and NLRP3/ASC-independent, caspase-1/4-dependent inflammasome activation in human intestinal epithelial cells. bioRxiv, December 2021 (preprint version read). https://doi.org/10.1101/2021.12.09.472040
15. Liston P, et al. Suppression of apoptosis in mammalian cells by NAIP and a related family of IAP genes. *Nature* 1996;379:349–353. PMID 8552191. https://doi.org/10.1038/379349a0
16. Maier JK, et al. The neuronal apoptosis inhibitory protein is a direct inhibitor of caspases 3 and 7. *J Neurosci* 2002;22:2035–2043. PMID 11896143. https://doi.org/10.1523/JNEUROSCI.22-06-02035.2002
17. Davoodi J, et al. Neuronal apoptosis-inhibitory protein does not interact with Smac and requires ATP to bind caspase-9. *J Biol Chem* 2004;279:40622–40628. PMID 15280366. https://doi.org/10.1074/jbc.M405963200
18. Davoodi J, et al. Study of NAIP and its BIR3 domain in procaspase-9 inhibition. *Int J Biochem Cell Biol* 2010 (title paraphrased). https://pmc.ncbi.nlm.nih.gov/articles/PMC2943263
19. Study of the NAIP ATP-binding site (K476T) and APAF1 interaction. *Biochem Biophys Res Commun* 2011 (title paraphrased). PMID 21371431. https://doi.org/10.1016/j.bbrc.2011.02.130
20. Sanna MG, et al. IAP suppression of apoptosis involves distinct mechanisms: the TAK1/JNK1 signaling cascade and caspase inhibition. *Mol Cell Biol* 2002;22:1754–1766. PMID 11865055. https://doi.org/10.1128/MCB.22.6.1754-1766.2002
21. Roy N, et al. The c-IAP-1 and c-IAP-2 proteins are direct inhibitors of specific caspases. *EMBO J* 1997;16:6914–6925. PMID 9384571. https://pmc.ncbi.nlm.nih.gov/articles/PMC1170295
22. Human Protein Atlas, NAIP. https://www.proteinatlas.org/ENSG00000249437/tissue
23. Abadía-Molina F, et al. Neuronal apoptosis inhibitory protein (NAIP) localizes to the cytokinetic machinery during cell division. *Sci Rep* 2017;7:39981. https://doi.org/10.1038/srep39981
24. Roy N, et al. The gene for neuronal apoptosis inhibitory protein is partially deleted in individuals with spinal muscular atrophy. *Cell* 1995;80:167–178. PMID 7813013. https://doi.org/10.1016/0092-8674(95)90461-1
25. Molecular analysis of *SMN1*, *SMN2*, *NAIP*, *GTF2H2*, and *H4F5* genes in 157 Chinese patients with spinal muscular atrophy. https://agris.fao.org/search/en/records/65df13224c5aef494fdf7d88
26. *NAIP* gene deletion and *SMN2* copy number as molecular tools in predicting the severity of spinal muscular atrophy. *Biochem Genet* 2024. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11604826/
27. Dutch SMA cohort study of 286 patients (title not confirmed; the link is my best match from the search results). https://pmc.ncbi.nlm.nih.gov/articles/PMC7425299
28. The evolution and population diversity of human-specific segmental duplications. 2017. PMID 28580430. https://pubmed.ncbi.nlm.nih.gov/28580430/
29. *NLRC4* gain-of-function mutation (p.Val341Ala) in neonatal enterocolitis and autoinflammation. *Nat Genet* 2014 (title paraphrased). https://doi.org/10.1038/ng.3066

**Databases:** UniProt Q13075 (https://www.uniprot.org/uniprotkb/Q13075), PDB 8FVU (https://www.rcsb.org/structure/8fvu), and the GOA and PANTHER 19.0 files held in this repository.

## Citations

1. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5740664/fullTextXML
2. https://doi.org/10.12688/f1000research.10625.1
3. https://doi.org/10.1107/S1744309109038597
4. https://doi.org/10.1038/nature10510
5. https://doi.org/10.1073/pnas.1306376110
6. https://doi.org/10.1073/pnas.1710433114
7. https://doi.org/10.4049/jimmunol.1403100
8. https://doi.org/10.1371/journal.ppat.1009718
9. https://doi.org/10.1016/j.micinf.2012.03.006
10. https://doi.org/10.1038/s41594-023-01143-z
11. https://www.nature.com/articles/s41423-025-01354-y
12. https://doi.org/10.1038/s41594-022-00889-2
13. https://doi.org/10.1073/pnas.2412700121
14. https://doi.org/10.1101/2025.02.01.636075
15. https://doi.org/10.1101/2021.12.09.472040
16. https://doi.org/10.1038/379349a0
17. https://doi.org/10.1523/JNEUROSCI.22-06-02035.2002
18. https://doi.org/10.1074/jbc.M405963200
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC2943263
20. https://doi.org/10.1016/j.bbrc.2011.02.130
21. https://doi.org/10.1128/MCB.22.6.1754-1766.2002
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC1170295
23. https://www.proteinatlas.org/ENSG00000249437/tissue
24. https://doi.org/10.1038/srep39981
25. https://doi.org/10.1016/0092-8674(95
26. https://agris.fao.org/search/en/records/65df13224c5aef494fdf7d88
27. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11604826/
28. https://pmc.ncbi.nlm.nih.gov/articles/PMC7425299
29. https://pubmed.ncbi.nlm.nih.gov/28580430/
30. https://doi.org/10.1038/ng.3066
31. https://www.uniprot.org/uniprotkb/Q13075
32. https://www.rcsb.org/structure/8fvu
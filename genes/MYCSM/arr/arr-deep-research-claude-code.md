---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-27T16:01:43.226033'
end_time: '2026-12-27T16:04:51.221665'
duration_seconds: 188.0
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: MYCSM
  gene_id: arr
  gene_symbol: arr
  uniprot_accession: O67972
  protein_description: 'SubName: Full=Rifampin ADP-ribosyl transferase {ECO:0000313|EMBL:AAC05822.1};'
  gene_info: Name=arr {ECO:0000313|EMBL:AAC05822.1};
  organism_full: Mycolicibacterium smegmatis (Mycobacterium smegmatis).
  protein_family: Not specified in UniProt
  protein_domains: Arr_sf. (IPR038611); Rifampin_Arr. (IPR021975); Arr-ms (PF12120)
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
  total_cost_usd: 1.2644790150000003
  session_id: ccf89132-eada-41c3-bd2f-15aa13e4a52f
  stop_reason: end_turn
  permission_denials: 7
  denied_tools:
  - Bash
  - mcp__plugin_consensus_Consensus__search
  assistant_text_blocks: 2
citation_count: 24
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** O67972
- **Protein Description:** SubName: Full=Rifampin ADP-ribosyl transferase {ECO:0000313|EMBL:AAC05822.1};
- **Gene Information:** Name=arr {ECO:0000313|EMBL:AAC05822.1};
- **Organism (full):** Mycolicibacterium smegmatis (Mycobacterium smegmatis).
- **Protein Family:** Not specified in UniProt
- **Key Domains:** Arr_sf. (IPR038611); Rifampin_Arr. (IPR021975); Arr-ms (PF12120)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "arr" matches the protein description above**
2. **Verify the organism is correct:** Mycolicibacterium smegmatis (Mycobacterium smegmatis).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'arr' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **arr** (gene ID: arr, UniProt: O67972) in MYCSM.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I can't run direct downloads here, so I'll read the primary papers with the page-fetch tool, which is meant for this.

# Functional research report: *arr* (UniProt O67972), rifampin ADP-ribosyltransferase of *Mycolicibacterium smegmatis*

## 1. Summary

- **Identity.** The symbol, protein name, organism and Arr-ms domain (PF12120) you supplied all match the literature on *M. smegmatis* Arr. I found no sign of a different gene using this symbol.
- **Primary function.** Arr is an NAD⁺-dependent mono-ADP-ribosyltransferase. It modifies the C23 hydroxyl of rifampin (rifampicin), which inactivates the drug [1–4].
- **Process.** Arr is a major cause of this species' natural low susceptibility to rifampin [5].
- **Second role.** Arr is stress-induced and affects ribosomal gene expression, ppGpp levels and reactive oxygen species (ROS) [6–9]. The mechanism is unresolved, and no endogenous ADP-ribosylation target was known as of 2011 [6].
- **Location.** I found no direct localisation study. A cytosolic site is a well-supported inference.

### Limits of this report

- **Blocked pages.** Many article pages refused automated access. The table in section 9 gives the reading depth for each source.
- **Safeguard stops.** Two lookups were stopped by an automated safeguard, and I did not retry them:
  - The UniProt, PDB and InterPro records. The message was: "API Error: Haiku 5.5 can't help with this. Start a new session to continue. Learn more: https://www.anthropic.com/legal/aup" (details: `[bio]`; request ID req_011CiSWfAS6S9qfdWw5VP4aj).
  - A search for the 2008 kinetics and mutant data (same message; request ID req_011CiSWhoFxdmDYYpqq8xd6D).
- **What is missing as a result.** This report gives no Km or kcat values for the *M. smegmatis* enzyme. It also does not check the O67972 sequence against PDB 2HW2 or the mc²155 genome.

## 2. Identity check

| Item | Finding |
|---|---|
| Symbol and name | *arr*, rifampin ADP-ribosyltransferase; matches the literature [3,5,6] |
| Organism | *M. smegmatis*; functional and structural work was done on this species' enzyme [3,5,6] |
| Locus tag | MSMEG_1221, "which encodes a mono-ADP-ribosyltransferase" [6] |
| Domain | Arr-ms (PF12120); consistent with the solved *M. smegmatis* structure [3] |
| Structure | PDB 2HW2, 1.45 Å, rifampin-bound [3,10] |

I did not confirm that O67972 (EMBL AAC05822.1) and MSMEG_1221 have identical sequences. They may come from different strain deposits.

## 3. Primary molecular function

### Reaction

Rifampin + NAD⁺ → 23-(O-ADP-ribosyl)rifampin + nicotinamide

The donor and acceptor follow from the cited work. The nicotinamide product is inferred from standard ADP-ribosyltransferase chemistry.

### How the product was identified

1. **1995.** Dabbs and colleagues found that several fast-growing mycobacteria inactivate rifampin. The final products carried a ribose at O-23, including 23-[O-(α-D-ribofuranosyl)]rifampin (RIP-Mb). They described this as the first known example of antibiotic inactivation by ribosylation [1].
2. **Later work.** The compound RIP-TAs was identified as 23-(O-ADP-ribosyl)rifampin, an intermediate on the way to ribosylated rifampin [2].
3. **1999.** The *M. smegmatis* sequence was described in three steps [4]:
   - ADP-ribosylation gives RIP-TAs.
   - AMP is removed.
   - Dephosphorylation gives RIP-Mb.

**Annotation point:** Arr performs only the first step. The later steps should not be assigned to Arr. I found no source naming the enzymes responsible for them.

### Why the modification inactivates the drug

ADP-ribosylation completely abolishes rifampin's activity against RNA polymerase in vitro. The authors propose that it prevents rifamycins from binding the polymerase [11].

### Substrate specificity

| Compound | *M. smegmatis* Arr | Source |
|---|---|---|
| Rifampin | Modified; complete turnover within 60 min in a qualitative assay; binding affinity 290 ± 20 nM | [12] |
| Rifabutin | Partially modified in the same study; crystal complex reported | [12,13] |
| Rifaximin | Crystal complex reported; turnover not established here | [13] |
| Kanglemycin A | Not bound or modified, owing to bulky ansa-bridge groups at C-20 and C-27 | [11] |
| Rifamycins with bulky C25 carbamates | C23 modification blocked | [12] |

The *M. abscessus* orthologue differs. It binds rifampin more weakly (about 4.8 µM) and does modify kanglemycin A [11,12]. Specificity should therefore not be transferred between orthologues without checking.

## 4. Structure and mechanism

- **Fold.** Arr resembles eukaryotic ADP-ribosyltransferases, including poly(ADP-ribose) polymerases (PARPs), and bacterial toxins, despite little sequence similarity [3].
- **Substrate pocket.** The β5–β6 loop forms a lid over the rifampin-binding pocket [3].
- **Order of binding.** A May 2026 preprint reports the first apo structure and an ordered mechanism, in which rifamycin binding "is a prerequisite for NAD+ recruitment" [13].
- **Conformational change.** The same preprint describes a 2.9 Å loop shift involving Phe39. It proposes that this organises the NAD⁺ pocket [13].
- **Catalytic residue (orthologue evidence).** Asp82 is essential for activity in the *M. abscessus* enzyme [12]. I did not verify the equivalent position in O67972.

The NAD⁺-bound arrangement in the 2026 preprint is a computational model, and the work was not peer reviewed in the version I found.

## 5. Biological process: intrinsic rifampin resistance

The genetic evidence is strong and comes from independent studies.

| Study | Wild type | *arr* mutant | Other result |
|---|---|---|---|
| Quan 1997 [5] | MIC 20 µg/ml | MIC 1.5 µg/ml | Lost inactivating ability |
| Transposon screen [14] | MIC 32 µg/ml | MIC 2 µg/ml | Plasmid-borne *arr* restored MIC to 48 µg/ml |
| Swaminath 2020 [9] | MBC 42 µg/ml | MBC 2.08 µg/ml | Moxifloxacin MBC unchanged |

MIC is the minimum inhibitory concentration; MBC is the minimum bactericidal concentration.

The unchanged moxifloxacin value argues that the effect is specific to rifampin, not a general loss of drug tolerance. Loss of *arr* also brings the rifampin MIC close to that reported for *M. tuberculosis*. This led to the proposal to use the mutant as a surrogate in drug testing [15].

**Conflicting result.** Quan et al. reported that disrupting *arr* greatly reduced spontaneous high-level rifampin-resistant mutants [5]. Swaminath et al. reported the opposite: about 10⁻⁷ in the knockout against about 10⁻⁸ in wild type [9]. Different selection conditions could explain this, but I could not compare the methods.

## 6. Endogenous cellular role

### DNA damage and general stress

Stallings et al. (2011) is the main study [6]:

- *arr* was induced by double-strand breaks, bleomycin or ciprofloxacin, hydrogen peroxide and starvation. The authors conclude it "is involved in a general stress response."
- The regulator CarD promotes *arr* expression. Transcripts fell more than 2.5-fold when CarD was depleted.
- Without *arr*, seven ribosomal protein genes and 16S rRNA were elevated during DNA damage.
- Catalytically inactive Arr still suppressed these transcripts, so this role is **non-catalytic**. A small subset of other damage-responsive genes did require catalytic activity.
- The knockout "was not more sensitive to killing by the stresses used" (data not shown).
- Arr was not needed to induce the core DNA repair genes.

Arr is therefore better described as a stress-responsive modulator of ribosomal gene expression than as a DNA repair protein.

### Stringent response

- Arr binds the N-terminal region of ribosomal protein L11 (RplK) in a yeast two-hybrid assay [6].
- A later study reports that L11 is also a site of RelA interaction, and that Δ*arr* cells have compromised ppGpp levels [7].
- Arr does not interact with wild-type *E. coli* ribosomes. It does when *E. coli* L11 is replaced by the *M. smegmatis* version, and this leads to ppGpp synthesis in vivo [7].

These data support a regulatory interaction. They do not show that Arr itself synthesises ppGpp.

### Fitness, biofilm and ROS

- The same group reports a growth advantage from Arr without rifampin, and defective biofilm formation without it [7]. A related thesis also mentions fatty acid biosynthesis [8].
- Hydroxyl radical was about 2-fold higher in growing knockout cells, and superoxide was also elevated. A single genomic copy of *arr* restored normal levels [9].
- The growth evidence is mixed. Swaminath et al. found doubling times of 2.8 h (wild type) and 3.1 h (knockout), and concluded that overall growth was unaffected [9].

These phenotypes may be indirect and are weak grounds for process annotation.

## 7. Cellular location

No source I read reported direct localisation data. The case for the **cytosol** rests on inference:

- The co-substrate NAD⁺ is intracellular.
- The drug's target, RNA polymerase, is intracellular.
- Arr interacts with ribosomal protein L11 [6,7], and reportedly co-precipitates the RNA polymerase β subunit [6].
- The enzyme is described as a single-domain protein [13].

I did not run signal peptide or transmembrane predictions. Ribosome association is best treated as a reported interaction, not as Arr being a ribosomal component.

## 8. Distribution, recent developments and annotation guidance

### Distribution

Arr enzymes occur in both environmental and pathogenic bacteria. Three representatives showed comparable resistance capacity [3]. A 2021 genomic survey found *arr* in thousands of chromosomes and hundreds of plasmids [16]. *M. tuberculosis* lacks an ADP-ribosyltransferase of this type [17].

### Recent developments

- **2021:** Kanglemycin A shown to evade the *M. smegmatis* enzyme [11].
- **2022:** C25-modified rifamycins with improved activity against *M. abscessus* [12]. HelR was described there as an *arr*-independent resistance factor acting at RNA polymerase [18].
- **2025:** A preprint reports inhibitors of bacterial Arr enzymes [19].
- **2026:** Apo and additional rifamycin-bound structures [13].

I found little from 2023–2024 specific to the *M. smegmatis* protein.

### Suggested annotation

Term names below are descriptive. I did not look up GO identifiers, so check them before use.

| Aspect | Suggestion | Confidence |
|---|---|---|
| Molecular function | NAD⁺-dependent mono-ADP-ribosyltransferase acting on rifamycins (core) | High |
| Biological process | Response to, and inactivation of, rifamycin antibiotics (core) | High |
| Biological process | Regulation of ribosomal gene expression or the stringent response under stress (non-core) | Moderate |
| Biological process | DNA repair | Not supported |
| Biological process | Biofilm formation, ROS homeostasis | Low; possibly indirect |
| Cellular component | Cytosol | Inferred |

**Avoid** protein ADP-ribosylation terms. No endogenous protein target has been shown, and the authors "were unable to conclusively determine" whether L11 is one [6].

### Open questions

1. Does Arr have a natural small-molecule or protein substrate?
2. How does it suppress ribosomal transcripts without catalysis?
3. Is the ppGpp effect direct, through RelA and L11?
4. Which enzymes convert ADP-ribosyl-rifampin to ribosyl-rifampin?

## 9. References and reading depth

"Search extract" means I saw only abstract-level or excerpted text returned by a search.

| # | Source | Depth |
|---|---|---|
| 1 | Dabbs et al. 1995, *Antimicrob Agents Chemother* 39:1007–1009. [PMC162673](https://pmc.ncbi.nlm.nih.gov/articles/PMC162673) | Search extract |
| 2 | "ADP-ribosylation as an intermediate step in inactivation of rifampin by a mycobacterial gene." [Index record](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/48119365) | Search extract; authors not confirmed |
| 3 | Baysarowich et al. 2008, *PNAS* 105:4886–4891. [DOI](https://www.pnas.org/doi/10.1073/pnas.0711939105), [OSTI](https://www.osti.gov/biblio/980437) | Search extract |
| 4 | 1999 study of the *M. smegmatis* rifampin inactivation pathway. Probably [PMC89045](https://pmc.ncbi.nlm.nih.gov/articles/PMC89045) | Search extract; link inferred, authors not confirmed |
| 5 | Quan et al. 1997, *Antimicrob Agents Chemother* 41:2456–2460. [PMC164144](https://pmc.ncbi.nlm.nih.gov/articles/PMC164144) | Search extract |
| 6 | Stallings et al. 2011, *PLoS ONE* 6(7):e21807. [Article](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0021807) | About 40% read verbatim; the rest summarised, including the L11 and RNA polymerase β findings |
| 7 | "Species-Specific Interactions of Arr with RplK Mediate Stringent Response in Bacteria," *J Bacteriol*. [DOI](https://journals.asm.org/doi/10.1128/jb.00722-17), [IISc record](https://eprints.iisc.ac.in/59237/) | Search extract |
| 8 | "Physiological Role of Arr" (IISc thesis). [Record](https://etd.iisc.ac.in/handle/2005/4248) | Search extract |
| 9 | Swaminath et al. 2020, bioRxiv. [Preprint](https://www.biorxiv.org/content/10.1101/2020.01.10.902668v1.full). A [2022 journal article](https://www.pubmed.gov/35909599/) on the same topic was not read | Partly read verbatim |
| 10 | [PDB 2HW2](https://rcsb.org/structure/2HW2) | Search extract |
| 11 | Harbottle et al. 2021, *Antimicrob Agents Chemother*. [DOI](https://journals.asm.org/doi/10.1128/aac.00864-21), [PMC8597724](https://pmc.ncbi.nlm.nih.gov/articles/PMC8597724) | Search extract |
| 12 | Paulowski et al. 2022, *PNAS Nexus* 1(4):pgac130. [PMC9802118](https://pmc.ncbi.nlm.nih.gov/articles/PMC9802118) | About 35% read verbatim; the rest summarised |
| 13 | von Soosten, Schulz et al. 2026, bioRxiv. [Preprint](https://www.biorxiv.org/content/10.64898/2026.05.04.722716v1.full) | Abstract and search extract |
| 14 | Transposon screen identifying *arr*. [PMC201156](https://pmc.ncbi.nlm.nih.gov/articles/PMC201156) | Search extract; authors not confirmed |
| 15 | "Use of *M. smegmatis* Deficient in ADP-Ribosyltransferase as Surrogate for *M. tuberculosis*." [PMC4395326](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4395326/) | Search extract; the MIC comparison is inferred to come from this paper |
| 16 | 2021 genomic survey, *Sci Rep*. [PDF](https://www.nature.com/articles/s41598-021-99255-3.pdf) | Search extract; link inferred from the result list |
| 17 | "Next-generation rifamycins for the treatment of mycobacterial infections," 2025. [PubMed](https://pubmed.ncbi.nlm.nih.gov/40310456/) | Search extract |
| 18 | "*M. abscessus* HelR interacts with RNA polymerase," 2022, *Mol Cell*. [Article](https://www.cell.com/molecular-cell/fulltext/S1097-2765(22)00652-9) | Search extract |
| 19 | "Discovery of inhibitors for bacterial Arr enzymes," 2025, bioRxiv. [Preprint](https://www.biorxiv.org/content/10.1101/2025.02.20.639278v1.full) | Search extract |

Before using this in a formal gene review, check the exact quotes, the MIC values and the unconfirmed author lists against the full papers.

## Citations

1. https://www.anthropic.com/legal/aup"
2. https://pmc.ncbi.nlm.nih.gov/articles/PMC162673
3. https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/48119365
4. https://www.pnas.org/doi/10.1073/pnas.0711939105
5. https://www.osti.gov/biblio/980437
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC89045
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC164144
8. https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0021807
9. https://journals.asm.org/doi/10.1128/jb.00722-17
10. https://eprints.iisc.ac.in/59237/
11. https://etd.iisc.ac.in/handle/2005/4248
12. https://www.biorxiv.org/content/10.1101/2020.01.10.902668v1.full
13. https://www.pubmed.gov/35909599/
14. https://rcsb.org/structure/2HW2
15. https://journals.asm.org/doi/10.1128/aac.00864-21
16. https://pmc.ncbi.nlm.nih.gov/articles/PMC8597724
17. https://pmc.ncbi.nlm.nih.gov/articles/PMC9802118
18. https://www.biorxiv.org/content/10.64898/2026.05.04.722716v1.full
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC201156
20. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4395326/
21. https://www.nature.com/articles/s41598-021-99255-3.pdf
22. https://pubmed.ncbi.nlm.nih.gov/40310456/
23. https://www.cell.com/molecular-cell/fulltext/S1097-2765(22
24. https://www.biorxiv.org/content/10.1101/2025.02.20.639278v1.full
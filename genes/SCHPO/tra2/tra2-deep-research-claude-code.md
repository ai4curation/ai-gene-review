---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-29T15:16:47.435458'
end_time: '2026-12-29T15:20:23.118149'
duration_seconds: 215.68
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: SCHPO
  gene_id: tra2
  gene_symbol: tra2
  uniprot_accession: Q10064
  protein_description: 'RecName: Full=NuA4 acetyltransferase complex subunit Tra2
    {ECO:0000305}; AltName: Full=Transcription-associated protein 2;'
  gene_info: Name=tra2 {ECO:0000303|PubMed:18076573}; ORFNames=SPAC1F5.11c;
  organism_full: Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
  protein_family: Belongs to the PI3/PI4-kinase family. TRA1 subfamily.
  protein_domains: ARM-type_fold. (IPR016024); DDR_Repair_Kinase. (IPR050517); FATC_dom.
    (IPR003152); Kinase-like_dom_sf. (IPR011009); PI3/4_kinase_cat_dom. (IPR000403)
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
  web_search_requests: 13
  num_turns: 50
  total_cost_usd: 2.3648475400000004
  session_id: 9311557a-983c-4f39-b4b5-2523f2b6b27f
  stop_reason: end_turn
  permission_denials: 15
  denied_tools:
  - Bash
  - mcp__claude_ai_Firecrawl__firecrawl_scrape
  - mcp__claude_ai_PubMed__search_articles
  assistant_text_blocks: 3
citation_count: 16
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q10064
- **Protein Description:** RecName: Full=NuA4 acetyltransferase complex subunit Tra2 {ECO:0000305}; AltName: Full=Transcription-associated protein 2;
- **Gene Information:** Name=tra2 {ECO:0000303|PubMed:18076573}; ORFNames=SPAC1F5.11c;
- **Organism (full):** Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
- **Protein Family:** Belongs to the PI3/PI4-kinase family. TRA1 subfamily.
- **Key Domains:** ARM-type_fold. (IPR016024); DDR_Repair_Kinase. (IPR050517); FATC_dom. (IPR003152); Kinase-like_dom_sf. (IPR011009); PI3/4_kinase_cat_dom. (IPR000403)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "tra2" matches the protein description above**
2. **Verify the organism is correct:** Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'tra2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **tra2** (gene ID: tra2, UniProt: Q10064) in SCHPO.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

The key primary papers are cached locally, so I'll read the Tra2-specific passages there.

Now the results of the assembly paper.

# *Schizosaccharomyces pombe* tra2 (SPAC1F5.11c, Q10064): functional research report

## Summary

- **What it is.** Tra2 is a 3,655-residue, catalytically inactive member of the PI3K-related kinase (PIKK) family. It is one of two fission yeast paralogs of budding yeast Tra1 and human TRRAP.
- **Primary function.** It is the structural scaffold of the NuA4 histone acetyltransferase complex. Depleting it lowers recovery of all 13 NuA4 subunits [1].
- **Not an enzyme.** No catalysed reaction or substrate is known, and critical catalytic residues are missing [2]. Histone acetylation by NuA4 is carried out by a different subunit, Mst1.
- **Specificity.** Tra2 belongs to NuA4, and Tra1 belongs to SAGA. The two are not interchangeable [1,2].
- **Essentiality.** *tra2*+ is essential, while *tra1*+ is not [2].
- **Assembly.** Incorporation of Tra2 into NuA4 is promoted by the Hsp90 cochaperone TTT (Tel2–Tti1–Tti2) [1].
- **Main uncertainties.** Membership of the Swr1 complex, activator binding by Tra2 itself, and a Tra2-specific role in DNA repair are all less well supported than NuA4 scaffolding.

## 1. Identity check

The symbol matches the target. Helmlinger et al. name SPAC16F5.03c as Tra1 and SPAC1F5.11c as Tra2, citing Hayashi et al. 2007 for the names [2]. UniProt Q10064 carries the same ORF name and places the protein in the TRA1 subfamily.

The symbol is ambiguous across species. Animal *tra2*/TRA2 (transformer-2) encodes unrelated RNA-binding splicing factors, and *C. elegans tra-2* is a sex-determination gene. No literature on those genes is used here.

**Evidence depth**
- I read the relevant sections of refs 1–3 in cached full text, and the main text of ref 5 in part. Supplementary tables were not examined.
- Ref 4 was read as an abstract.
- Refs 6–14 were seen only as abstracts or search extracts, because the publisher and PMC pages blocked retrieval.
- PomBase's gene page could not be rendered, so its phenotype and localization data were not checked directly.

## 2. Family, domains and evolution

**Domain architecture.** Tra2 has the FAT, PI-kinase-like and FATC domains found in Tra1/TRRAP orthologs [2]. PIKKs share a long stretch of helical HEAT repeats, then TPR repeats forming the FAT domain, then the FRB, kinase-like and FATC domains [1].

**Structural model by homology.** I found no experimental structure of *S. pombe* Tra2. The closest template is *S. cerevisiae* Tra1, solved at 3.7 Å. It has 49 HEAT and 15 TPR repeats that make up 86% of its mass, followed by FRB, kinase and FATC domains [6]. The solenoids form a diamond-shaped ring resembling DNA-PKcs [6].

**Pseudokinase status.** Both fission yeast proteins lack some residues critical for catalysis in the kinase-like domain, suggesting that lack of kinase activity is conserved [2]. This is a sequence-based inference. I found no report of a kinase assay on Tra2.

**Origin of the paralogs**
- Orthologs of both Tra1 and Tra2 were found only in the four sequenced *Schizosaccharomyces* species. This suggests an ancestral *tra1* gene duplicated before those species diverged [2].
- The PANTHER 19.0 tree in the local project files also places the duplication within the *Schizosaccharomyces* lineage.
- In that alignment, Tra2 is about 36% identical to *S. cerevisiae* Tra1 and 27% identical to human TRRAP over the aligned region.

In budding yeast a single Tra1 serves both SAGA and NuA4. Fission yeast has divided these jobs, which makes it possible to study the NuA4 role in isolation [1].

## 3. Primary function: scaffold of NuA4

### 3.1 Physical membership

- **Shevchenko et al. 2008.** Tandem affinity purification and mass spectrometry defined an *S. pombe* NuA4 complex with orthologs of the 12 core budding yeast subunits, including the catalytic subunit Mst1. Tra2 was assigned to NuA4 and Tra1 to the ASTRA complex [3]. Purification using Tra2 itself as bait failed, so this evidence comes from other baits [3].
- **Helmlinger et al. 2011.** N-terminally tagged Tra2 was purified successfully. It co-purified with 10 proteins, each a NuA4 subunit. Tra1 co-purified with SAGA and several ASTRA subunits [2].
- **Elías-Villalobos et al. 2019.** Purifications of Mst1, Epl1 and Vid21 each recovered a similar set of 13 proteins, which define *S. pombe* NuA4 [1].

Shevchenko et al. presumed that Tra2 might also be in SAGA, but left this open [3]. Later work resolved it. No Tra2 peptides were found in SAGA, even when Tra1 was absent [2].

### 3.2 Direct evidence for a scaffolding role

The key experiment used a conditional *tra2* knockout [1]:

- Tra2 loss caused an overall decrease in purified NuA4, using either Epl1 or Vid21 as bait.
- Quantitative mass spectrometry of Vid21 purifications showed a decrease in all 13 subunits.
- Cell viability and total protein content were unaffected at the time point used.
- Control purifications indicated that SAGA could still be extracted efficiently.

The authors concluded that Tra2 "contributes to the scaffolding and stabilisation of the entire NuA4 complex" [1]. By contrast, SAGA assembles without Tra1, lacking only Tra1 itself, with reduced levels of three subunits: Sgf73, Ubp8 and Sus1 [2].

### 3.3 Structural context from other species

- Budding yeast NuA4 structures place Tra1 centrally, whereas it is peripheral in SAGA [1].
- The *S. cerevisiae* NuA4 hub contains Tra1 plus a core of Swc4, Arp4, Act1, Eaf1 and the Epl1 C-terminal region. **Eaf1 is described as the primary scaffolding factor**, contacting Tra1, Swc4 and Epl1 [7].
- Core subunits attach to Tra1 and tether the flexible acetyltransferase and TINTIN modules [7].
- In human TIP60, EP400 is the backbone and TRRAP forms a separate, flexibly tethered activator-binding module [8,9].

"Scaffold" therefore needs a careful reading. Tra2 is required for NuA4 integrity in fission yeast, but it is probably not the only organising subunit. Vid21, the Eaf1 ortholog, likely shares that role.

## 4. How Tra2 is assembled into NuA4

PIKKs rely on Hsp90 and the dedicated TTT cochaperone for maturation. Several findings extend this to Tra2:

- Tel2 bound to Tti1 interacts with several PIKKs, including Tra1, Tra2, Rad3, Tor1 and Tor2 [4].
- Tti2 interacts with both Tra1 and Tra2 [1].
- Tti2 depletion reduced Tra2 in Mst1-purified NuA4 about twofold, compared with a tenfold loss of Tra1 from SAGA [1].
- Tti2 depletion reduced Epl1 occupancy at the *ssa2* promoter, although Epl1 levels were normal [1].

**Two caveats**
- **Hsp90 dependence is inferred for Tra2.** The Hsp90 mutant experiments measured Tra1 incorporation into SAGA. The results section says TTT acts as an Hsp90 cochaperone for Tra1 "and likely Tra2 into NuA4" [1]. The abstract-level statement, and UniProt's summary, are stronger than the direct data.
- **Mst1 levels also fell** in extracts from Tti2-depleted cells, which may partly explain the lower NuA4 yield [1].

Tra2 is a client of this chaperone pathway, not a component of it.

## 5. What determines NuA4 versus SAGA specificity

Tra1 contacts SAGA through a region of about 50 residues near the start of the FAT domain, called the Cup SAGA Interacting (CSI) region. It binds the core subunit Spt20 [1].

The equivalent region of Tra2 (residues 2564–2617) has diverged. Swapping it into Tra1 abolished detectable association with SAGA, although the hybrid was expressed normally and still bound Tti2. The matching segment from *S. cerevisiae* Tra1 worked normally [1].

This explains why Tra2 is excluded from SAGA. Whether the same region directs Tra2 into NuA4 "remains to be determined" [1].

## 6. Biological processes

### 6.1 Transcription regulation

- Tra2 depletion changed expression of 153 genes (fold change ≥1.5, P ≤ 0.01), compared with 59 in *tra1*Δ [1].
- Tra2 and Tra1 profiles were uncorrelated (r = −0.07), consistent with separate complexes [1].
- Tra2 and Tti2 profiles correlated positively (r = 0.46). Of 184 Tti2-dependent genes, 72 were shared with Tra2 alone and 8 with both paralogs [1].

These were steady-state RNA measurements. The authors caution that nascent RNA methods could reveal broader effects [1].

**Activator recruitment.** In budding yeast, Tra1's main established role is recruiting SAGA or NuA4 to promoters through transcription activators [1]. Mutations affecting activator targeting cluster partly in its N-terminal Finger region [6]. I found no direct demonstration of an activator binding *S. pombe* Tra2, so this function is a reasonable inference from orthology.

### 6.2 Histone acetylation

Tra2 supports this process by maintaining the complex. The chemistry belongs to Mst1, the KAT5-family subunit.

- Mst1 is required for acetylation of the H2A.Z variant Pht1, after the Swr1 complex inserts Pht1 into chromatin [5].
- In fission yeast, shortening the Epl1 linker causes severe growth defects and reduces H4 acetylation over broad chromatin regions [10].

I found no study directly measuring histone acetylation after Tra2 loss.

### 6.3 DNA repair and genome stability

The evidence here concerns NuA4 as a whole, not Tra2 specifically:

- Mst1 is essential and needed for DNA damage recovery and chromosome segregation [11].
- Reduced NuA4 function causes camptothecin sensitivity, poor recovery of collapsed replication forks and raised Rad52 foci. Vid21 interacts with the Swi1–Swi3 fork protection complex [12].

A repair role for Tra2 is plausible through NuA4 integrity, but I found no separation-of-function evidence for it.

### 6.4 Viability

Sporulation of *tra2*+/*tra2*Δ diploids gave 2:2 segregation of inviability, and all viable spores were *tra2*+. Endogenous *tra1*+ cannot compensate [2]. Because Mst1 is also essential, the authors suggest that Tra2 is essential through its role in NuA4 [2].

## 7. Localization

Tra2 is expected to act in the **nucleus, on chromatin**, as part of NuA4. The support is indirect:

- It co-purifies with a chromatin-modifying complex [1–3].
- The NuA4 subunit Epl1 is detected at a target promoter by ChIP [1].

I found no focused imaging study of Tra2, and no ChIP of Tra2 itself. Its interaction with TTT and Hsp90 presumably occurs during maturation, but where in the cell this happens has not been established for Tra2.

## 8. Is Tra2 a Swr1 complex subunit?

This point deserves caution. GO annotations place Tra2 in the Swr1 complex, citing Kim et al. 2009 [5]. The evidence is mixed:

| Evidence | Reading |
|---|---|
| Kim et al. purified Swr1 complex components and reported subunits shared between the Swr1 and Mst1 complexes [5] | Compatible with membership, but the main text I searched does not name Tra2. The figure and supplementary table need checking |
| Shevchenko et al. assigned Tra2 to NuA4 and possibly SAGA, not Swr1 [3] | Against stable membership |
| Tagged Tra2 recovered only NuA4 subunits [2] | Against stable membership |
| Budding yeast NuA4 and SWR1 share subunits such as Swc4, Yaf9, Arp4 and actin, and Tra1 is not a recognised SWR1 subunit | Shared subunits could explain co-purification |
| In humans, TIP60 merges SWR1-like and NuA4-like parts [9] | Explains why orthology can blur the two complexes |

The current balance favours NuA4 as the principal and possibly only stable complex. The annotation should not be dismissed until the Kim et al. supplementary data are examined.

## 9. Recent developments (2022–2024)

I found no recent paper focused on *S. pombe* Tra2. Progress has come from NuA4/TIP60 structures:

- **2022:** Structures of *S. cerevisiae* NuA4 clarified the hub [7]. A nucleosome-bound structure showed the nucleosome held mainly by the acetyltransferase module, close to a polybasic surface on the Tra1-containing module [13].
- **2022:** Another study found the NuA4–nucleosome interaction to be short-lived [14].
- **2023:** A 3.4 Å NuA4 core structure from *Pichia pastoris*, combined with fission yeast genetics, supported long-range acetylation through a flexible Epl1 linker [10].
- **2024:** Human TIP60 structures defined TRRAP as an activator-binding module [8,9].

Together these support a model in which the Tra1/Tra2/TRRAP module anchors the complex at specific sites while a flexible catalytic module acetylates nearby nucleosomes [7,10].

**Applications.** I found no direct application of *S. pombe* Tra2. Its main practical value is as a model, because it separates the NuA4 function of the Tra1/TRRAP family from the SAGA function.

## 10. Confidence assessment

| Claim | Confidence | Basis |
|---|---|---|
| NuA4 subunit | High | Reciprocal purifications in three studies [1–3] |
| Structural scaffold of NuA4 | High | Conditional depletion with quantitative MS [1] |
| Essential gene | High | Tetrad analysis [2] |
| Not a SAGA subunit | High | MS and domain swap [1,2] |
| Catalytically inactive | Moderate–high | Missing residues; no assay found [2] |
| TTT-dependent incorporation | Moderate–high | About twofold loss on Tti2 depletion [1] |
| Hsp90-dependent incorporation | Moderate | Inferred from Tra1 [1] |
| Transcription regulation | Moderate–high | RNA-seq on depletion [1] |
| Activator recruitment | Moderate | Orthology only |
| Nuclear, chromatin-associated | Moderate–high | Complex membership; not directly imaged |
| DNA repair role | Low–moderate | NuA4-level evidence [11,12] |
| Swr1 complex subunit | Low–moderate | Conflicting proteomics [2,3,5] |

## 11. Annotation implications

- **Molecular function:** structural molecule or scaffold activity is the best-supported description. Kinase and acetyltransferase activity should not be assigned to Tra2 itself.
- **Cellular component:** NuA4 histone acetyltransferase complex, in the nucleus.
- **Biological process:** regulation of transcription is supported by depletion data. DNA repair-related terms rest on NuA4 as a whole or on orthologs.

## 12. Open questions

1. Which transcription factors, if any, bind Tra2 directly?
2. Which region of Tra2 directs it into NuA4?
3. Does Tra2 loss reduce H4 and Pht1 acetylation across the genome?
4. Does purified Swr1 complex contain Tra2 at stoichiometric levels?
5. Is Hsp90 directly required for new Tra2 to enter NuA4?

## References

1. Elías-Villalobos A, Toullec D, Faux C, Séveno M, Helmlinger D. Chaperone-mediated ordered assembly of the SAGA and NuA4 transcription co-activator complexes in yeast. *Nat Commun* 2019;10:5237. PMID:31748520. https://doi.org/10.1038/s41467-019-13243-w
2. Helmlinger D, et al. Tra1 has specific regulatory roles, rather than global functions, within the SAGA co-activator complex. *EMBO J* 2011;30:2843–2852. PMID:21642955. https://doi.org/10.1038/emboj.2011.181
3. Shevchenko A, et al. Chromatin Central: towards the comparative proteome by accurate mapping of the yeast proteomic environment. *Genome Biol* 2008;9:R167. PMID:19040720. https://doi.org/10.1186/gb-2008-9-11-r167
4. Hayashi T, et al. Rapamycin sensitivity of the *Schizosaccharomyces pombe* tor2 mutant and organization of two highly phosphorylated TOR complexes by specific and common subunits. *Genes Cells* 2007;12:1357–1370. PMID:18076573. https://doi.org/10.1111/j.1365-2443.2007.01141.x
5. Kim HS, et al. An acetylated form of histone H2A.Z regulates chromosome architecture in *Schizosaccharomyces pombe*. *Nat Struct Mol Biol* 2009. PMID:19915592. https://doi.org/10.1038/nsmb.1688
6. Díaz-Santín LM, et al. Cryo-EM structure of the SAGA and NuA4 coactivator subunit Tra1 at 3.7 angstrom resolution. *eLife* 2017;6:e28384. PMID:28767037. https://elifesciences.org/articles/28384
7. Structure and flexibility of the yeast NuA4 histone acetyltransferase complex. *eLife* 2022;11:e81400. https://elifesciences.org/articles/81400
8. Chen et al. Cryo-EM structures of the human TIP60 complex. *Nat Commun* August 2024;15. https://pmc.ncbi.nlm.nih.gov/articles/PMC11330486 (descriptive title; exact title not verified)
9. Li, Smirnova, Ben-Shem, et al. Endogenous human TIP60 complex structure, PDB 8QR1. https://www.rcsb.org/structure/8QR1 (cited from the database entry)
10. Fréchard et al. The structure of the NuA4–Tip60 complex reveals the mechanism and importance of long-range chromatin modification. *Nat Struct Mol Biol* 2023;30:1337–1345. PMID:37550452. https://doi.org/10.1038/s41594-023-01056-x
11. Gómez, Nugent, Laria, Forsburg. Study of the essential *S. pombe* MYST acetyltransferase Mst1. *Genetics* 2008. PMID:18505873. https://pmc.ncbi.nlm.nih.gov/articles/PMC2429872 (descriptive title; exact title not verified)
12. Noguchi et al. The NuA4 acetyltransferase and histone H4 acetylation promote replication recovery after topoisomerase I-poisoning. *Epigenetics Chromatin* 2019;12:24. PMID:30992049. https://doi.org/10.1186/s13072-019-0271-z
13. Structure of the yeast NuA4–nucleosome complex. *Nature* 2022. https://doi.org/10.1038/s41586-022-05303-x (descriptive title; exact title not verified)
14. Structure of the NuA4 histone acetyltransferase complex. *PNAS* 2022. PMID:36417436. https://pubmed.ncbi.nlm.nih.gov/36417436/

**Database records:** UniProt Q10064 (entry version 159, 4 November 2026), https://www.uniprot.org/uniprotkb/Q10064. PomBase SPAC1F5.11c, https://www.pombase.org/gene/SPAC1F5.11c (page not readable during this research).

## Citations

1. https://doi.org/10.1038/s41467-019-13243-w
2. https://doi.org/10.1038/emboj.2011.181
3. https://doi.org/10.1186/gb-2008-9-11-r167
4. https://doi.org/10.1111/j.1365-2443.2007.01141.x
5. https://doi.org/10.1038/nsmb.1688
6. https://elifesciences.org/articles/28384
7. https://elifesciences.org/articles/81400
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC11330486
9. https://www.rcsb.org/structure/8QR1
10. https://doi.org/10.1038/s41594-023-01056-x
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC2429872
12. https://doi.org/10.1186/s13072-019-0271-z
13. https://doi.org/10.1038/s41586-022-05303-x
14. https://pubmed.ncbi.nlm.nih.gov/36417436/
15. https://www.uniprot.org/uniprotkb/Q10064
16. https://www.pombase.org/gene/SPAC1F5.11c
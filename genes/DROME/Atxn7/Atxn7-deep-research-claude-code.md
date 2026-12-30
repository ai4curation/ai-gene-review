---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-27T17:10:21.455540'
end_time: '2026-12-27T17:14:16.356799'
duration_seconds: 234.9
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: DROME
  gene_id: Atxn7
  gene_symbol: Atxn7
  uniprot_accession: Q9VQB6
  protein_description: 'RecName: Full=Ataxin-7 {ECO:0000303|PubMed:24493646, ECO:0000312|FlyBase:FBgn0031420};'
  gene_info: Name=Atxn7 {ECO:0000312|FlyBase:FBgn0031420}; ORFNames=CG9866 {ECO:0000312|FlyBase:FBgn0031420};
  organism_full: Drosophila melanogaster (Fruit fly).
  protein_family: Belongs to the ataxin-7 family. .
  protein_domains: Ataxin_7 (PF30084)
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
  web_search_requests: 8
  num_turns: 33
  total_cost_usd: 1.8273343600000005
  session_id: 10b5beae-021c-46f2-b124-ed6d8221ee2e
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__plugin_bio-research_pubmed__search_articles
  assistant_text_blocks: 3
citation_count: 18
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9VQB6
- **Protein Description:** RecName: Full=Ataxin-7 {ECO:0000303|PubMed:24493646, ECO:0000312|FlyBase:FBgn0031420};
- **Gene Information:** Name=Atxn7 {ECO:0000312|FlyBase:FBgn0031420}; ORFNames=CG9866 {ECO:0000312|FlyBase:FBgn0031420};
- **Organism (full):** Drosophila melanogaster (Fruit fly).
- **Protein Family:** Belongs to the ataxin-7 family. .
- **Key Domains:** Ataxin_7 (PF30084)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "Atxn7" matches the protein description above**
2. **Verify the organism is correct:** Drosophila melanogaster (Fruit fly).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'Atxn7' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **Atxn7** (gene ID: Atxn7, UniProt: Q9VQB6) in DROME.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

PubMed access was declined, so I'll use the cached papers and web search instead.

Two preprints look directly relevant. I'll read those, along with the cached structural abstracts.

# *Drosophila melanogaster* Atxn7 (CG9866; UniProt Q9VQB6): functional research report

## 1. Summary

**Primary function.** Atxn7 is a non-catalytic structural subunit of the SAGA (Spt-Ada-Gcn5 acetyltransferase) transcriptional coactivator complex. It is the tether that holds the histone H2B deubiquitinase (DUB) module, made of Non-stop, Sgf11 and E(y)2, on the rest of SAGA [1].

**What sets the fly protein apart from yeast.** Yeast Sgf73 is both the anchor and an obligate activator of the DUB enzyme. The fly DUB module stays active without Atxn7, so losing Atxn7 releases an active enzyme and H2B ubiquitination goes down, not up [1]. Atxn7 is therefore best described as an adaptor that confines and directs Non-stop activity.

**Where it acts.** It acts in the nucleus on transcribed chromatin, where it colocalizes with RNA polymerase II on polytene chromosomes [1].

**Catalysis and transport.** I found no evidence that Atxn7 has enzymatic or transporter activity.

## 2. Identity verification

| Check | Result |
|---|---|
| Symbol and protein | Atxn7 = CG9866 = FBgn0031420, a 971-aa protein [2,3] |
| Organism | *D. melanogaster*, chromosome 2L, 22E1 [3] |
| Family | Ataxin-7 family; Pfam PF30084; PANTHER PTHR31534 [2] |
| Basis of orthology | PSI-BLAST similarity to human ATXN7, all three "Ataxin-7 signature" blocks, and co-purification with SAGA [1] |

The symbol is unambiguous within the fly. Two sources of confusion remain:

- **"*Drosophila* SCA7 models" usually express human ATXN7.** Examples are Latouche et al. 2007 [15] and the 2024 Q10/Q92 lines [16]. They describe polyglutamine toxicity, not the function of the endogenous fly gene.
- **The gene was first reported only as "a potential ortholog of Sgf73/ATXN7"** in 2009 [4]. Direct characterization came in 2014 [1].

## 3. Molecular function

### 3.1 Stable SAGA subunit

- CG9866 peptides appeared consistently in purifications of fly SAGA made with other subunits as bait [1,4].
- In the reciprocal experiment, tagged Atxn7 from S2 cell nuclear extracts recovered the entire SAGA complex, including Gcn5 and Ada2b [1].
- Most Atxn7 co-elutes with Ada2b on gel filtration, so it is predominantly SAGA-associated [1].
- SAGA has the same subunit composition in embryonic muscle and neurons [5].

### 3.2 Tether for the deubiquitinase module

- In *Atxn7* mutant larvae, SAGA is reduced in size [1].
- Non-stop co-precipitates robustly with Gcn5 in wild type, but this association is nearly absent in the mutant. Total Non-stop and Gcn5 levels are unchanged [1].

This is the strongest direct evidence for the molecular role. The adaptor function was shown on the endogenous complex, using a loss-of-function allele.

### 3.3 Not required for deubiquitinase catalysis

- Endogenous Non-stop complexes from *Atxn7* mutants still cleave the reporter substrate ubiquitin-AMC [1].
- A module rebuilt from purified Non-stop, E(y)2 and Sgf11 is active without Atxn7, at a similar level [1].
- Yeast differs: Ubp8 activity depends on all four module proteins, including Sgf73 [6].

The authors suggest that fly Atxn7 may hold the module together tightly while being dispensable for optimal enzyme conformation [1]. These assays used a model substrate. They do not exclude an effect of Atxn7 on activity toward nucleosomal H2B.

### 3.4 Consequences for histone marks

- Loss of Atxn7 lowers bulk H2Bub and H3K9 acetylation in larvae. H3K14ac, H3K4me2/3 and H3K79me3 do not change significantly [1].
- Precise excision of the P-element restores normal H2Bub [1].
- Removing one copy of *non-stop* partially rescues *Atxn7* lethality: 12% of adult progeny were *Atxn7* homozygotes, versus none among 1,255 flies without the *non-stop* mutation [1]. The harm is therefore at least partly due to unregulated Non-stop.
- ATXN7 knockdown in HeLa cells also lowers H2Bub, and this depends on hSgf11 [1].

**A conflict on acetylation.** In embryos from germline-clone mothers, H3K9ac, H3K14ac and Ada2b binding sites did not change [7]. The larval H3K9ac drop may be stage-specific or indirect, so I would not treat acetylation as a direct Atxn7 function.

## 4. Structure and domain inference

No experimental structure of fly Atxn7 was found. The following is inferred from homologs and sequence.

- **N-terminal region.** In yeast, the Sgf73 N-terminus sits between the two Ubp8 domains, and its C-terminal part inserts into the SAGA core [6,8]. The fly work used an Atxn7 fragment of residues 1–200 when assembling the DUB module [1], and later work states that the amino terminus anchors Non-stop [9].
- **Candidate zinc finger.** From my own reading of the UniProt sequence, residues 118–138 (`CSSCSGCYTKAGFQHHIALQH`) contain a C-x2-C…H-x4-H-like pattern. It lies in the region expected to contact the DUB module. This is a prediction and has not been tested.
- **SCA7 domain.** Human ATXN7 and yeast Sgf73 SCA7 domains bind nucleosomes through the H2A–H2B dimer [10]. This should not be transferred to the fly protein without testing:
  - The order of signature blocks 2 and 3 is reversed in the fly [1,2].
  - By my reading, the C-terminal similarity region near residue 791 has only one cysteine nearby, which argues against an intact SCA7-type zinc site.
- **Core insertion.** In human SAGA, ATXN7 residues 509–552 thread through the core module toward the density assigned to the DUB module [11]. I saw this only in a search extract, not in the full paper.
- **Polyglutamine.** The fly sequence has short glutamine-rich stretches in its middle region but no N-terminal polyQ tract like the one expanded in human SCA7 (my reading of the sequence).
- **Disorder.** Much of the protein is predicted to be disordered [2], which fits a flexible linker.

## 5. Subcellular localization

| Location | Evidence | Confidence |
|---|---|---|
| Nucleus | Purified from nuclear extracts within SAGA [1]; curated from three studies [2] | High |
| Polytene chromosomes, with Pol II | Specific antibody; signal lost in mutant [1] | High |
| Transcribed regions | SAGA as a complex peaks at 5′ Pol II pause sites and extends through gene bodies [5] | High for SAGA; indirect for Atxn7 |
| Cytoplasm in some brain cells | Time-of-day staining in a 2025 preprint [12] | Low; not peer reviewed |

Non-stop stays on chromatin in *Atxn7* mutants [1]. Atxn7 is therefore not needed for the DUB module to reach chromatin, only for keeping it within SAGA.

## 6. Pathways and biological processes

### 6.1 Transcriptional coactivation

SAGA mainly colocalizes with Pol II inside transcribed sequences, and many tissue-specific SAGA-bound genes need its ubiquitin protease activity for full expression [5].

Li et al. (2017) compared mutants of the two enzymatic modules [7]:

- **Ovary:** only a few hundred genes changed without Atxn7 or Non-stop. Oogenesis was normal, whereas loss of Ada2b (the acetyltransferase module) caused oocyte degeneration.
- **Stage 5 embryo:** about 40% of the roughly 6,000 expressed genes changed.
- **Overlap:** about 50% of affected genes changed similarly in *Atxn7* and *non-stop* mutants, which supports a shared but not identical role.
- **Gene-level H2Bub:** it fell in the coding regions of down-regulated genes and rose at up-regulated genes.

Independent work agrees that the DUB module is dispensable in the germline: mature eggs form after Non-stop depletion, while loss of several SAGA core subunits arrests oogenesis [13].

### 6.2 Early embryogenesis

Maternal Atxn7 is needed for normal cellularization and nuclear anchoring. Early patterning still occurs, with a seven-stripe Eve pattern and ventral Twist. About 75% of embryos lacking maternal Atxn7 but carrying one zygotic copy die [7]. The authors attribute the defects to reduced expression of cellularization genes, including *kuk* [7]. This is a transcriptional consequence, not evidence that Atxn7 acts directly in cellularization.

### 6.3 Neural and retinal maintenance

- Most mutants die before pupation. Rare adult escapers show brain and retinal lesions, poor climbing and short lifespan, and P-element excision rescues these defects [1].
- Knockdown restricted to the retina and lamina gives eyes that are normal at eclosion but rough by 14 days, indicating progressive degeneration [1].
- Loss of Non-stop or Sgf11 causes photoreceptor axon-targeting defects [14], and Atxn7 knockdown also disrupts axon targeting [9].

### 6.4 Restraint of Non-stop outside SAGA: SCAR and actin

Cloud et al. (2019) found that Non-stop released from Atxn7 binds the Arp2/3 and WAVE regulatory complexes and protects SCAR from proteasomal degradation [9].

- Loss of Atxn7 raised SCAR protein about 2.5-fold, and loss of Non-stop lowered it by about 70% [9].
- *SCAR* transcript did not fall on Atxn7 knockdown [9].
- Heterozygous *Atxn7* mutation rescued *SCAR* haploinsufficiency, but the reverse rescue was not significant [9].

The actin effect is carried out by Non-stop. Atxn7's contribution is to limit how much Non-stop is free.

### 6.5 Preliminary findings (preprints)

- **Follicle cells (2022).** Atxn7 loss impaired posterior follicle cell maturation and border cell migration, and loss of *yorkie* suppressed the follicle cell defects. Disrupting both SAGA enzymatic modules, but neither alone, reproduced the phenotype [17,18]. I found no journal version. I read a public review and search extracts, not the preprint itself.
- **Circadian clock (December 2025).** Atxn7 protein cycles about 2.5-fold in wild-type heads but not in *per⁰* flies. Knockdown in clock cells reportedly alters period and rhythmicity [12]. The knockdown details come from a machine summary of the preprint and need checking.

## 7. Recent developments, applications and data

- **Direct work on the fly gene is sparse for 2023–2024.** The main recent items are the 2025 circadian preprint [12] and a new SCA7 fly model expressing human ATXN7 with Q10 or Q92 repeats [16].
- **Disease modelling.** Fly *Atxn7* loss resembles expression of polyQ-expanded human ATXN7: reduced lifespan, reduced mobility and retinal degeneration [9]. This raises the possibility that altered DUB regulation contributes to SCA7, but it does not prove it.
- **Expert assessment.** A 2020 review of SAGA concludes that, unlike in yeast, the anchoring subunit is dispensable for DUB enzymatic activity in humans and *Drosophila* [8].

## 8. Implications for GO annotation

| Aspect | Suggested reading | Support |
|---|---|---|
| Molecular function | Adaptor activity linking the DUB module to the SAGA core. The current GOA row is "no data" (ND), but the 2014 paper does identify a function. | Strong [1] |
| Molecular function to avoid | Deubiquitinase activity as an `enables` claim; the enzyme is Non-stop | Strong [1] |
| Molecular function to avoid | Nucleosome or histone binding, by transfer from human or yeast | Untested in fly |
| Cellular component | SAGA complex; nucleus; polytene chromosome | Strong [1,4,5] |
| Biological process | SAGA complex assembly, in the sense of DUB module retention | Good [1] |
| Biological process | Positive regulation of transcription, as a SAGA subunit | Good [5,7] |
| Likely downstream | Cellularization, neural maintenance, actin organization, circadian rhythm | Phenotypic or indirect |

## 9. Open questions

1. Which fly residues contact the DUB module, and which contact the SAGA core?
2. Does fly Atxn7 bind nucleosomes, given its rearranged signature blocks?
3. Is Non-stop release regulated in normal cells, or seen mainly when Atxn7 is depleted?
4. Which phenotypes come from excess free Non-stop, and which from lost SAGA-bound DUB activity? The rescue by reduced *non-stop* is only partial [1].

## 10. Evidence limits

- PubMed tools were unavailable, and several PMC, PubMed and Nature pages refused automated access.
- I read the relevant results of [1], and extracts from the cached full texts of [7], [8] and [9]. For [4], [5], [10] and [14] I relied on the abstract, and for [6] on the abstract and introduction.
- References [11], [15] and [16] rest on search extracts only.

## References

1. Mohan RD et al. (Feb 2014) Loss of *Drosophila* Ataxin-7, a SAGA subunit, reduces H2B ubiquitination and leads to neural and retinal degeneration. *Genes Dev* 28:259–272. PMID:24493646. https://doi.org/10.1101/gad.225151.113
2. UniProtKB Q9VQB6, ATX7_DROME (entry version 169, 4 Nov 2026). https://www.uniprot.org/uniprotkb/Q9VQB6
3. FlyBase gene report, *Dmel\Atxn7*, FBgn0031420 (summary last reviewed 7 Mar 2019). https://flybase.org/reports/FBgn0031420
4. Weake VM et al. (Dec 2009) A novel histone fold domain-containing protein that replaces TAF6 in *Drosophila* SAGA is required for SAGA-dependent gene expression. *Genes Dev* 23:2818–2823. PMID:20008933. https://doi.org/10.1101/gad.1846409
5. Weake VM et al. (Jul 2011) Post-transcription initiation function of the ubiquitous SAGA complex in tissue-specific gene activation. *Genes Dev* 25:1499–1509. PMID:21764853. https://doi.org/10.1101/gad.2046211
6. Samara NL et al. (May 2010) Structural insights into the assembly and function of the SAGA deubiquitinating module. *Science* 328:1025–1029. PMID:20395473. https://doi.org/10.1126/science.1190049
7. Li X et al. (2017) Enzymatic modules of the SAGA chromatin-modifying complex play distinct roles in *Drosophila* gene expression and development. *Genes Dev* 31:1588–1600. PMID:28887412. https://doi.org/10.1101/gad.300988.117
8. Review of SAGA structure and function (2020). PMID:33004486. https://pubmed.ncbi.nlm.nih.gov/33004486/
9. Cloud V et al. (Jul 2019) Ataxin-7 and Non-stop coordinate SCAR protein levels, subcellular localization, and actin cytoskeleton organization. *eLife* 8:e49677. PMID:31348003. https://doi.org/10.7554/eLife.49677
10. Bonnet J et al. (Aug 2010) The structural plasticity of SCA7 domains defines their differential nucleosome-binding properties. *EMBO Rep* 11:612–618. PMID:20634802. https://doi.org/10.1038/embor.2010.98
11. Cryo-EM structure of human SAGA transcriptional coactivator complex (2022). https://doi.org/10.1038/s41421-022-00489-w
12. Costanzo KM et al. (16 Dec 2025) Bidirectional crosstalk between the SAGA complex deubiquitinase module and the molecular circadian clock. bioRxiv preprint. https://doi.org/10.64898/2025.12.14.694213
13. Soffers JHM et al. (22 Nov 2021) The SAGA core module is critical during *Drosophila* oogenesis and is broadly recruited to promoters. *PLoS Genet* 17:e1009668. https://doi.org/10.1371/journal.pgen.1009668
14. Weake VM et al. (Jan 2008) SAGA-mediated H2B deubiquitination controls the development of neuronal connectivity in the *Drosophila* visual system. *EMBO J* 27:394–405. PMID:18188155. https://doi.org/10.1038/sj.emboj.7601966
15. Latouche M et al. (2007) A conditional pan-neuronal *Drosophila* model of spinocerebellar ataxia 7. *J Neurosci*. https://pmc.ncbi.nlm.nih.gov/articles/PMC6672519
16. Progressive degeneration in a new *Drosophila* model of spinocerebellar ataxia type 7 (Jun 2024). *Sci Rep*. https://doi.org/10.1038/s41598-024-65172-4
17. Badmos and Bennett (Aug 2022) Ataxin-7 promotes *Drosophila* posterior follicle cell maturation by suppressing yorkie function. bioRxiv preprint. https://doi.org/10.1101/2022.08.03.502610
18. PREreview of reference 17 (30 Aug 2022). https://prereview.org/reviews/7034482

## Citations

1. https://doi.org/10.1101/gad.225151.113
2. https://www.uniprot.org/uniprotkb/Q9VQB6
3. https://flybase.org/reports/FBgn0031420
4. https://doi.org/10.1101/gad.1846409
5. https://doi.org/10.1101/gad.2046211
6. https://doi.org/10.1126/science.1190049
7. https://doi.org/10.1101/gad.300988.117
8. https://pubmed.ncbi.nlm.nih.gov/33004486/
9. https://doi.org/10.7554/eLife.49677
10. https://doi.org/10.1038/embor.2010.98
11. https://doi.org/10.1038/s41421-022-00489-w
12. https://doi.org/10.64898/2025.12.14.694213
13. https://doi.org/10.1371/journal.pgen.1009668
14. https://doi.org/10.1038/sj.emboj.7601966
15. https://pmc.ncbi.nlm.nih.gov/articles/PMC6672519
16. https://doi.org/10.1038/s41598-024-65172-4
17. https://doi.org/10.1101/2022.08.03.502610
18. https://prereview.org/reviews/7034482
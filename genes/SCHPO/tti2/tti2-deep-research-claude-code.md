---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-29T15:16:47.435481'
end_time: '2026-12-29T15:26:37.326565'
duration_seconds: 589.89
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: SCHPO
  gene_id: tti2
  gene_symbol: tti2
  uniprot_accession: O94729
  protein_description: 'RecName: Full=Tel2-interacting protein 2 {ECO:0000303|PubMed:27935167};'
  gene_info: Name=tti2 {ECO:0000303|PubMed:27935167}; ORFNames=SPBC1604.17c;
  organism_full: Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
  protein_family: Belongs to the TTI2 family. .
  protein_domains: Tti2. (IPR018870); Tti2 (PF10521)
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
  web_search_requests: 9
  num_turns: 48
  total_cost_usd: 2.2826252600000005
  session_id: d678fce7-dc02-44db-a93a-c1d5c822a0dd
  stop_reason: end_turn
  permission_denials: 11
  denied_tools:
  - Bash
  - Read
  - mcp__claude_ai_Firecrawl__firecrawl_scrape
  - mcp__claude_ai_PubMed__search_articles
  assistant_text_blocks: 2
citation_count: 15
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** O94729
- **Protein Description:** RecName: Full=Tel2-interacting protein 2 {ECO:0000303|PubMed:27935167};
- **Gene Information:** Name=tti2 {ECO:0000303|PubMed:27935167}; ORFNames=SPBC1604.17c;
- **Organism (full):** Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
- **Protein Family:** Belongs to the TTI2 family. .
- **Key Domains:** Tti2. (IPR018870); Tti2 (PF10521)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "tti2" matches the protein description above**
2. **Verify the organism is correct:** Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'tti2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **tti2** (gene ID: tti2, UniProt: O94729) in SCHPO.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

The PubMed connector isn't permitted here, so I'll use Europe PMC's public API instead.

# Fission yeast *tti2* (SPBC1604.17c, UniProt O94729): functional research report

## 1. Summary

- **What it is.** Tti2 is a 467-residue, non-enzymatic subunit of the Tel2–Tti1–Tti2 (TTT) complex, a cochaperone of Hsp90 dedicated to one client family.
- **What it does.** TTT binds newly made phosphatidylinositol 3-kinase-related kinases (PIKKs) and supports their maturation. *S. pombe* has six: Rad3 (ATR), Tel1 (ATM), Tor1, Tor2, and the pseudokinases Tra1 and Tra2 [1,2].
- **Best direct evidence for Tti2 itself.** Conditional loss of *tti2* cuts Tra1 in purified SAGA about tenfold and Tra2 in purified NuA4 about twofold. It also disturbs Tra1- and Tra2-dependent transcription [3].
- **Where it acts.** Probably mainly in the cytosol, where PIKKs are translated. This is an inference; the only direct localisation data are high-throughput and report both cytosol and nucleus [4].
- **Main caveat.** Most mechanistic detail comes from the whole complex, from Tel2 or Tti1, or from human and budding yeast proteins.

## 2. Identity check

The symbol, organism and family agree.

- UniProt O94729 is "Tel2-interacting protein 2", gene *tti2*/SPBC1604.17c, in *S. pombe* 972, with the Tti2 domain (PF10521, IPR018870) [5].
- *S. pombe* papers use the name for this protein [3,6,7].
- In the PANTHER 19.0 tree (PTHR32226), human TTI2 (Q6NXR4) is a one-to-one ortholog. The two share only about 15% identity over 397 aligned columns, so residue-level transfer from human is unsafe.
- The budding yeast counterpart is Tti2/YJR136C.

## 3. Molecular function

### 3.1 No catalytic activity

No source I found reports an enzymatic or transport activity for Tti2, so there is no reaction or substrate specificity to state. Its function is protein–protein adaptation within a cochaperone. The PIKKs are its clients.

### 3.2 Subunit of the TTT complex

| Evidence in *S. pombe* | Finding | Ref |
|---|---|---|
| Tel2 association study | "Tel2 forms the TTT complex with Tti1 and Tti2 and also associates with PIKKs, Rvb2, and Hsp90 in vivo" (abstract) | [6] |
| Reciprocal co-IP | Tti2 and Tel2 co-precipitate. In *tel2-C307Y*, Tel2 recovered with Tti2 falls to 26.5% of wild type, and Tti2 recovered with Tel2 falls to 15.1% | [7] |
| Co-IP in *tti1-N18* | Tel2 recovered with Tti2 is moderately reduced | [2] |
| Tti2 interactome (mass spectrometry) | Tti2 interacts with both Tra1 and Tra2 | [3] |

In mammals, CK2 phosphorylation of TEL2 lets PIHD1 bind and is important for PIKK stability. In *S. pombe*, CK2 phosphorylates Tel2 at Ser490 and Thr493, but this affects neither the stability nor the association of Tel2's partners [6]. The human recruitment mechanism should therefore not be assumed for fission yeast.

### 3.3 Structural role, inferred from orthologs

- **Fold.** A 4.2 Å human TTT structure shows that all three proteins are elongated helical repeats. TTI1 is the platform; TTI2 binds its C-terminal end and TELO2 its central region. Only part of TTI2 was resolved [8].
- **Interface.** Pull-downs place the N-terminus of TTI2 on the C-terminus of TTI1 [9].
- **Link to the RUVBL1–RUVBL2 ring.** A RUVBL2 DII domain packs into the cleft between TTI1 and TTI2. TTI1–TTI2 binds the ring without TELO2, RPAP3 or PIH1D1 [9].
- **Client binding.** In a yeast reconstitution, TOR was pulled down by Tti1p–GST-Tti2p but not by GST-Tel2p [9]. This implicates the Tti1–Tti2 module, but does not separate Tti2 from Tti1.
- **Effect on activity.** Human TTT lowers RUVBL1–RUVBL2 ATPase activity. TTT binds the TOR kinase region without inhibiting catalysis [9].

The likely role of *S. pombe* Tti2 is therefore a helical-repeat scaffold that stabilises Tti1 and helps couple clients to the chaperone machinery. No experimental *S. pombe* TTT structure was found. An AlphaFold3 model appears in a 2026 study, without Tti2-specific analysis in the text I examined [2].

## 4. Biological process: PIKK maturation and complex assembly

### 4.1 Tra1/SAGA and Tra2/NuA4 (direct Tti2 evidence)

Elías-Villalobos *et al.* (2019) used an inducible *tti2* knockout (*tti2-CKO*) [3].

- **Assembly.** Tra1 in SAGA fell about tenfold and Tra2 in NuA4 about twofold, each from two independent experiments.
- **Promoter binding.** Occupancy of the SAGA subunit Spt7 (*pho84*, *mei2*) and the NuA4 subunit Epl1 (*ssa2*) fell, although total levels of both were normal.
- **Transcription.** 184 genes changed, and 105 of these also depend on Tra1, Tra2 or both.
- **De novo incorporation.** Newly made Tra1 needs TTT to enter SAGA. This experiment depleted Tel2, not Tti2, because the Tti2 degron strain was already unstable without auxin.
- **Interpretation.** The authors conclude that Tra1 and Tra2, although pseudokinases, need TTT just as the active kinases do.

The transcriptional effects are best read as downstream of defective Tra1/Tra2 assembly. They do not show that Tti2 is a transcription regulator.

### 4.2 Cotranslational action

Toullec *et al.* (2021) showed in fission yeast that "TTT recognizes newly synthesized PIKKs during translation". PIKKs do not assemble cotranslationally with their partners. The proposed model is that TTT protects nascent PIKKs from misfolding and degradation until they reach their native state after translation ends [1].

A 2023 review reports from this work that TTT is enriched on the mRNAs of all six PIKKs, and that it binds the FAT and kinase domains rather than the N-terminal HEAT repeats [10]. I could read only the abstract of the primary paper, so I cannot say which of its experiments used Tti2.

### 4.3 Checkpoint, telomere and TOR pathways (complex-level evidence)

| Mutant | Effect on PIKKs | Ref |
|---|---|---|
| *tel2-C307Y* | Destabilises TTT. Rad3 falls to about 60% and Tel1 to about 38% (very variable). Replication checkpoint signalling is lost and telomeres shorten | [7] |
| *tti1-N18* | Rad3 function is lost. Tel1, Tor1, Tor2 and Tra1 functions are largely intact, and Tor1, Tor2 and Tra1 levels are unreduced | [2] |

Neither study made a *tti2* mutant. They support Tti2 as part of the machinery serving these pathways, not a direct signalling role. The *tti1-N18* result also suggests that TTT may treat its clients differently, rather than stabilising all of them equally.

### 4.4 Supporting ortholog evidence

- **Budding yeast.** Depleting Tti2 lowers Tra1, Mec1 and Tor1. The authors conclude that Tti2 "does not act as a general chaperone, but may have a specialized function in PIKK folding and/or complex assembly" [11].
- **Human.** TTI1 and TTI2 are needed for the intra-S and G2/M checkpoints. TTT components are "mutually dependent on each other" and are critical regulators of PIKK abundance [12].

### 4.5 ASTRA

Tandem affinity purification in both yeasts defined ASTRA as Rvb1/2, Tel2, Tti1, Tti2, Asa1 and a Tra1-family protein. In *S. pombe* only Tra1, not Tra2, was present [13].

Its discoverers suggested a role in telomeric chromatin. Given the later evidence, ASTRA may instead represent TTT and Rvb1/2 caught with a Tra1 client; that reading is mine. UniProt's statement that Tti2 belongs to a chromatin-remodelling ASTRA complex is marked "by similarity" [5], so I would not treat chromatin remodelling as a Tti2 function.

## 5. Localisation

- A proteome-wide study tagged 4,431 *S. pombe* proteins with YFP [4]. PomBase annotations from it place Tti2 in both the cytosol and nucleus.
- UniProt lists only "Nucleus", as a curator inference citing the Tel2 paper [5,6]. Its abstract reports no localisation.
- Cotranslational client binding [1] implies that the core activity is cytosolic.
- I found no targeted study of endogenous Tti2 localisation. What a nuclear pool does is unknown.

## 6. Phenotype

*tti2* is essential in *S. pombe* [3]. Inducible loss causes progressive proliferation defects without an obvious drop in viability in the period examined [3]. Essentiality is consistent with the client set, since Tra2 is itself essential [3].

## 7. Recent developments

- **2026, fission yeast.** The *tti1-N18* study separates Rad3 function from that of other PIKKs [2].
- **2025, human.** WAC was reported to bind mTOR–mLST8, R2TP and TELO2, but not TTI1 or TTI2 [14].
- **2026, clinical.** A new biallelic splice-site variant adds to *TTI2*-related neurodevelopmental disorder [15].
- **Applications.** TTT has been proposed as a target for cancer chemotherapy [10]. I found no application specific to the *S. pombe* protein.

## 8. Implications for GO annotation

| Candidate annotation | Assessment |
|---|---|
| TTT Hsp90 cochaperone complex (GO:0110078) | Strong; direct evidence in *S. pombe* [3,6,7] |
| Protein-macromolecule adaptor activity (GO:0030674) | Reasonable. Tti2 binds Tra1/Tra2 complexes and is needed for their assembly, but direct contact by Tti2 alone is unproven |
| 'De novo' cotranslational protein folding (GO:0051083) | Supported for TTT [1]; Tti2's individual contribution could not be checked |
| Cytosol | Plausible as the main site of action; high-throughput evidence |
| Nucleus | High-throughput evidence plus curator inference; function there unknown |
| Chromatin remodelling, DNA repair, telomere maintenance | Weak as direct roles; better explained through PIKK clients |

## 9. Open questions

1. Does Tti2 contact PIKKs directly, or only through Tti1?
2. Does losing Tti2 lower Rad3, Tel1, Tor1 and Tor2 in *S. pombe*? I found no direct test.
3. Does *S. pombe* Tti2 stabilise Tel2 and Tti1, as in human cells?
4. How does TTT reach Hsp90 in fission yeast, where CK2 phosphorylation of Tel2 is dispensable [6]? The review notes that Pih1 and Tah1 homologs have not been found there [10].

## 10. Source limitations

- **Abstract only:** refs 1, 6, 8, 11, 12, 14 and 15.
- **Read in part:** refs 2, 3, 7, 9, 10 and 13. Supplementary data were not examined, including the Tti2 interactome table in ref 3.
- **Bibliographic record only:** ref 4. The localisation calls come from the annotation file.
- **PomBase:** the gene page could not be loaded, so its phenotype and interaction data were not checked.

## References

1. Toullec D *et al.* The Hsp90 cochaperone TTT promotes cotranslational maturation of PIKKs prior to complex assembly. *Cell Rep* 37:109867 (Oct 2021). PMID:34686329. https://doi.org/10.1016/j.celrep.2021.109867
2. Bhadra S *et al.* A *tti1* mutation in the Tel2-Tti1-Tti2 complex specifically eliminates the cellular function of Rad3ATR, but not that of other PIKKs in fission yeast. *PLoS Genet* 22(6):e1012206 (11 Jun 2026). PMID:42275414. https://doi.org/10.1371/journal.pgen.1012206
3. Elías-Villalobos A *et al.* Chaperone-mediated ordered assembly of the SAGA and NuA4 transcription co-activator complexes in yeast. *Nat Commun* 10:5237 (2019). PMID:31748520. https://doi.org/10.1038/s41467-019-13243-w
4. Matsuyama A *et al.* ORFeome cloning and global analysis of protein localization in the fission yeast *Schizosaccharomyces pombe*. *Nat Biotechnol* 24:841–847 (2006). PMID:16823372. https://www.nature.com/articles/nbt1222
5. UniProtKB O94729, TTI2_SCHPO, entry version 109 (4 Nov 2026). https://www.uniprot.org/uniprotkb/O94729
6. Inoue H *et al.* CK2 phospho-independent assembly of the Tel2-associated stress-signaling complexes in *Schizosaccharomyces pombe*. *Genes Cells* 22:59–70 (2017). PMID:27935167. https://doi.org/10.1111/gtc.12454
7. Xu YJ *et al.* A *tel2* mutation that destabilizes the Tel2-Tti1-Tti2 complex eliminates Rad3ATR kinase signaling in the DNA replication checkpoint and leads to telomere shortening in fission yeast. *Mol Cell Biol* 39(20):e00175-19 (2019). PMID:31332096. https://doi.org/10.1128/MCB.00175-19
8. Structure of the Human TELO2-TTI1-TTI2 Complex. *J Mol Biol* (2022). PMID:34838521. https://doi.org/10.1016/j.jmb.2021.167370
9. Pal M *et al.* Structure of the TELO2-TTI1-TTI2 complex and its function in TOR recruitment to the R2TP chaperone. *Cell Rep* 36:109317 (2021). PMID:34233195. https://doi.org/10.1016/j.celrep.2021.109317
10. Bhadra S, Xu YJ. TTT (Tel2-Tti1-Tti2) Complex, the Co-Chaperone of PIKKs and a Potential Target for Cancer Chemotherapy. *Int J Mol Sci* 24:8268 (2023). PMID:37175973. https://doi.org/10.3390/ijms24098268
11. Hoffman KS *et al.* *Saccharomyces cerevisiae* Tti2 Regulates PIKK Proteins and Stress Response. *G3* 6(6) (2016). PMID:27172216. https://doi.org/10.1534/g3.116.029520
12. Hurov KE *et al.* A genetic screen identifies the Triple T complex required for DNA damage signaling and ATM and ATR stability. *Genes Dev* 24:1939 (2010). PMID:20810650. https://doi.org/10.1101/gad.1934210
13. Shevchenko A *et al.* Chromatin Central: towards the comparative proteome by accurate mapping of the yeast proteomic environment. *Genome Biol* 9:R167 (2008). PMID:19040720. https://doi.org/10.1186/gb-2008-9-11-r167
14. Characterization of WAC interactions with R2TP and TTT chaperone complexes linking glucose and glutamine availability to mTORC1 activity. (2025). PMID:40653822. https://doi.org/10.1002/2211-5463.70085
15. Expanding the Phenotypic Spectrum of TTI2-Related Neurodevelopmental Disorder: A Novel Biallelic Splice-Site Variant in Two Siblings. (2026). PMID:43073199. https://doi.org/10.1002/ajmg.b.70045

## Citations

1. https://doi.org/10.1016/j.celrep.2021.109867
2. https://doi.org/10.1371/journal.pgen.1012206
3. https://doi.org/10.1038/s41467-019-13243-w
4. https://www.nature.com/articles/nbt1222
5. https://www.uniprot.org/uniprotkb/O94729
6. https://doi.org/10.1111/gtc.12454
7. https://doi.org/10.1128/MCB.00175-19
8. https://doi.org/10.1016/j.jmb.2021.167370
9. https://doi.org/10.1016/j.celrep.2021.109317
10. https://doi.org/10.3390/ijms24098268
11. https://doi.org/10.1534/g3.116.029520
12. https://doi.org/10.1101/gad.1934210
13. https://doi.org/10.1186/gb-2008-9-11-r167
14. https://doi.org/10.1002/2211-5463.70085
15. https://doi.org/10.1002/ajmg.b.70045
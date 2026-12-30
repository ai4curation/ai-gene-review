---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-29T15:16:47.435520'
end_time: '2026-12-29T15:23:00.792330'
duration_seconds: 373.36
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: SCHPO
  gene_id: swo1
  gene_symbol: swo1
  uniprot_accession: P41887
  protein_description: 'RecName: Full=Heat shock protein 90 homolog;'
  gene_info: Name=swo1; Synonyms=hsp90; ORFNames=SPAC926.04c;
  organism_full: Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
  protein_family: Belongs to the heat shock protein 90 family. .
  protein_domains: HATPase_C_sf. (IPR036890); HATPase_dom. (IPR003594); Heat_shock_protein_90_CS.
    (IPR019805); HSP90_C. (IPR037196); Hsp90_fam. (IPR001404)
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
  web_search_requests: 5
  num_turns: 35
  total_cost_usd: 2.1383772199999997
  session_id: 4be7a9a3-f85a-4b11-8093-27dbf40752cd
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - mcp__claude_ai_Firecrawl__firecrawl_scrape
  - mcp__claude_ai_PubMed__search_articles
  assistant_text_blocks: 1
citation_count: 26
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P41887
- **Protein Description:** RecName: Full=Heat shock protein 90 homolog;
- **Gene Information:** Name=swo1; Synonyms=hsp90; ORFNames=SPAC926.04c;
- **Organism (full):** Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
- **Protein Family:** Belongs to the heat shock protein 90 family. .
- **Key Domains:** HATPase_C_sf. (IPR036890); HATPase_dom. (IPR003594); Heat_shock_protein_90_CS. (IPR019805); HSP90_C. (IPR037196); Hsp90_fam. (IPR001404)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "swo1" matches the protein description above**
2. **Verify the organism is correct:** Schizosaccharomyces pombe (strain 972 / ATCC 24843) (Fission yeast).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'swo1' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **swo1** (gene ID: swo1, UniProt: P41887) in SCHPO.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# Swo1/Hsp90 (SPAC926.04c, UniProt P41887) in *Schizosaccharomyces pombe*: function, processes and localisation

## Summary

- **Identity.** *swo1* encodes the fission yeast cytosolic Hsp90. It is also called *hsp90* and *git10*.
- **Primary function.** It is an ATP-dependent, homodimeric protein-folding chaperone. It binds non-native or metastable proteins and supports their maturation, stability or assembly into complexes.
- **Reaction.** It hydrolyses ATP (ATP + H2O → ADP + phosphate), but the biological output is client maturation. A 2023 study found that nucleotide binding is essential in vivo, while efficient hydrolysis is not.
- **Specificity.** This lies in the choice of client proteins, which is partly set by cochaperones.
- **Best-supported clients and client pathways:**
  - the mitotic inhibitor kinases Wee1 and Mik1
  - type II myosin, with the UCS protein Rng3
  - the PIKK-family pseudokinase Tra1, with the TTT cochaperone
  - Argonaute/RNAi and other silencing complexes
  - the glucose/cAMP pathway, where the direct client is not established
- **Location.** It is mainly cytoplasmic/cytosolic, with a lower nuclear signal. It forms cytoplasmic granules during heat or arsenite stress.

## 1. Identity check

The symbol, organism, family and domains all agree with the literature.

- The *swo* (suppressor of *wee1* overproduction) screen identified *swo1+*, which "encodes a member of the Hsp90 family" (Aligue et al., 1994, [PMID:7813446](https://pmc.ncbi.nlm.nih.gov/articles/PMC395589)).
- *git10+*, found through glucose-repression defects, is the same gene (Alaamery & Hoffman, 2008, [PMID:18430926](https://pmc.ncbi.nlm.nih.gov/articles/PMC2323787)).
- **Symbol ambiguity.** "Swo1" also names unrelated swollenins in *Trichoderma* and *Aspergillus*, and an unrelated *Arabidopsis* protein. None of that literature is used here.

## 2. Molecular function

### Biochemical activity

The most direct evidence comes from work on *S. pombe* Hsp90 itself (Ishida et al., 2013, [PMID:23664927](https://doi.org/10.1016/j.jbiosc.2013.04.020); abstract read). It reports that the protein:

- exists as a dimer and undergoes ATP-dependent conformational changes
- "captured unfolded proteins in the ATP-free open conformation and protected them from thermal aggregation"
- can refold thermally denatured firefly luciferase
- binds the cochaperones Sti1 and Aha1, which modulate its activity; Sti1 has the higher affinity and appears to dominate when both are present

Independent evidence for ligand binding comes from a biotinylated radicicol derivative that bound Swo1 (Ki et al., 2001, [PMID:11791728](https://doi.org/10.1271/bbb.65.2528); abstract read). Radicicol is a known Hsp90 ATP-pocket inhibitor.

### Is ATP hydrolysis required?

Reidy et al. (2023, [PMID:37120429](https://pmc.ncbi.nlm.nih.gov/articles/PMC10148809)) tested this in *S. pombe* using plasmid shuffling in an *hsp90Δ* strain.

| Variant | Defect | Result in *S. pombe* |
|---|---|---|
| E34A | ATP hydrolysis | Supports viability; temperature-sensitive, osmotically remediable |
| D80N | Nucleotide binding | Does not support viability |
| E34A + T172A or E34A + E367K | Hydrolysis mutant plus suppressor | Supports good growth |

The authors propose that nucleotide exchange is enough to advance the cycle, with hydrolysis acting as a regulatory step.

Three caveats apply:

- The accompanying ATPase measurements used purified budding yeast Hsp82, not the *S. pombe* protein.
- The authors could not explain the conflict with earlier reports that hydrolysis is essential.
- The result does not contradict annotation to ATP hydrolysis activity. It concerns whether that activity is needed for viability.

### Structure and sequence inference

These features come from the [UniProt P41887 record](https://www.uniprot.org/uniprotkb/P41887/entry). The ATP-site assignments are by similarity, not from an *S. pombe* structure.

- The protein has 704 residues, with an N-terminal GHKL-type ATPase domain, a middle domain and a C-terminal domain.
- Predicted ATP contacts are at residues 38, 80, 99, 125 and 375.
- The C-terminus is MEEVD, the motif that docks TPR-containing cochaperones.
- Phosphorylation was mapped to Ser245, Ser277 and Ser286 by proteomics (Wilson-Grady et al., 2008, [PMID:18257517](https://doi.org/10.1021/pr7006335)). I found no functional test of these sites.

### Informative alleles

| Allele | Change | Domain | Main use or phenotype |
|---|---|---|---|
| *swo1-25*, *swo1-26* | G84C | N-terminal ATPase | General reduction of function; Wee1 suppression |
| *swo1-w1* | G155D | N-terminal | Partial loss; mitotic and cytokinesis defects |
| *swo1-21* | L654R | C-terminal dimerisation | General reduction of function |
| *git10-201* | L338P | Middle | Separation of function; cAMP pathway defect |
| *hsp90-A4* | R33C | N-terminal ATPase | RNAi silencing defect |

Sources: [Alaamery & Hoffman, 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC2323787); [Muñoz & Jimenez, 1999](https://doi.org/10.1007/s004380050963); [Okazaki et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5985592/). I checked that each wild-type residue matches the UniProt sequence at the stated position. Domain labels for G155 are inferred from position.

## 3. Cochaperones

| Cochaperone | Evidence in *S. pombe* | Role |
|---|---|---|
| Sti1, Aha1 | Direct binding in vitro ([PMID:23664927](https://doi.org/10.1016/j.jbiosc.2013.04.020)) | Modulate Hsp90 activity |
| Wos2 (p23) | Excess Wos2 is synergistic with Hsp90 deficiency ([PMID:10581266](https://doi.org/10.1093/genetics/153.4.1561)) | Mitotic control, linked to Wee1 and Cdc2 |
| Rng3 (UCS) | Two-hybrid and co-immunoprecipitation with Swo1 ([PMID:15755919](https://doi.org/10.1128/ec.4.3.567-576.2005)) | Myosin II function |
| Tel2–Tti1–Tti2 (TTT) | Tel2 associates with Hsp90 in vivo ([PMID:27935167](https://doi.org/10.1111/gtc.12454)) | PIKK maturation |
| Cdc37 | A small fraction is in a complex containing Hsp90 ([PMID:16098195](https://doi.org/10.1111/j.1742-4658.2005.04825.x)) | Kinase maturation, partly independent of Hsp90 |
| Git7 (Sgt1 family) | Similar mutant phenotypes; joint action presumed ([PMID:18430926](https://pmc.ncbi.nlm.nih.gov/articles/PMC2323787)) | cAMP signalling |

**Cdc37 clients should not be assumed to be Swo1 clients.**

- The Cdc37 N-terminal domain, which lacks the Hsp90-binding region, supports viability ([PMID:16098195](https://doi.org/10.1111/j.1742-4658.2005.04825.x)).
- The MAP kinase Spc1 depends on Cdc37, but an Hsp90 mutation did not affect the Spc1 pathway (Tatebe & Shiozaki, 2003, [PMID:12861001](https://doi.org/10.1128/mcb.23.15.5132-5142.2003)).

## 4. Biological processes

### 4.1 Mitotic entry: Wee1 and Mik1

This is the founding and best-supported client relationship.

- Swo1 co-immunoprecipitates with Wee1.
- *swo1-26* cells enter mitosis prematurely at semi-permissive temperature.
- The authors conclude that forming active Wee1 requires interaction with Swo1 ([PMID:7813446](https://pmc.ncbi.nlm.nih.gov/articles/PMC395589); abstract read).
- Goes & Martin (2001, [PMID:11298745](https://doi.org/10.1046/j.1432-1327.2001.02105.x); abstract read) extended this to Mik1 and budding yeast Swe1. The kinase domain is sufficient for interaction, and impaired Hsp90 function leads to proteasomal degradation of the kinases.

Swo1's role here is upstream support of the inhibitory kinases. It is not itself a cell-cycle signalling component.

### 4.2 Cdc2 and Plo1

- *swo1-w1* is synthetically lethal with *cdc2-33* and *cdc2-M26*. Cdc2 protein level and H1 kinase activity were normal in *swo1-w1 cdc2-33* cells.
- The authors infer that Hsp90 helps Cdc2 engage substrates or regulators rather than fold (Muñoz & Jimenez, 1999, [PMID:10102358](https://doi.org/10.1007/s004380050963)).
- Cdc2 and Plo1 bind Hsp90 in vitro. Plo1 binding is ATP-dependent and Cdc2 binding is not (Santino et al., 2012, [PMID:22543982](https://doi.org/10.1007/s00294-012-0376-4)).

### 4.3 Cytokinesis and myosin II

- *swo1-w1* is defective in actomyosin ring assembly at the restrictive temperature.
- *swo1-w1* and *swo1-26* are synthetically lethal with the myosin head mutation *myo2-E1*. They are not lethal with two other *myo2* alleles or with mutations in 14 other cytokinesis genes.
- Rng3 binds both the myosin head domain and Swo1. The authors conclude that "Swo1p and Rng3p collaborate in vivo to modulate myosin II function" (Mishra et al., 2005, [PMID:15755919](https://doi.org/10.1128/ec.4.3.567-576.2005); abstract read).
- In *hsp90-w1* cells, ring components form a cortical network that fails to condense ([PMID:22543982](https://doi.org/10.1007/s00294-012-0376-4)).
- Radicicol blocks cytokinesis in *cdc7*, *cdc11* and *cdc14* mutants, and extra Swo1 partly rescues this ([PMID:11791728](https://doi.org/10.1271/bbb.65.2528)). The authors leave open whether Swo1 stabilises the mutant proteins or activates the septation cascade.

**Interpretation.** The evidence supports a chaperone acting on myosin II, not a structural ring component. Swo1-GFP was seen at rings in *myo2-E1* cells but not in wild type.

### 4.4 PIKK-family maturation and SAGA/NuA4 assembly

- Hsp90 and TTT promote de novo incorporation of Tra1 into the SAGA co-activator complex (Elías-Villalobos et al., 2019, [PMID:31748520](https://pmc.ncbi.nlm.nih.gov/articles/PMC6868236)).
- Inactivating Hsp90 in *hsp90-26* specifically reduced Tra1 in SAGA purifications. Newly made Tra1 also decreased in SAGA from *hsp90-201* cells, an effect the authors call "modest in this hypomorphic mutant".
- For NuA4, the evidence I could read is Tti2 depletion, which reduced Tra2 about twofold. I did not find a direct Hsp90 test on NuA4 in the text I read.
- TTT recognises PIKKs while they are being translated and protects nascent chains from misfolding and degradation (Toullec et al., 2021, [PMID:34686329](https://doi.org/10.1016/j.celrep.2021.109867); abstract read).

The cotranslational evidence in that abstract concerns TTT. A cotranslational role for Swo1 itself is an inference from TTT being an Hsp90 cochaperone.

### 4.5 Heterochromatin and RNAi silencing

- In *hsp90-A4*, Ago1 fell to less than half of wild type and pericentromeric siRNA was undetectable (Okazaki et al., 2018, [PMID:29866182](https://pmc.ncbi.nlm.nih.gov/articles/PMC5985592/)). The Hsp40 protein Mas5 was also required.
- In *hsp90-G84C*, silencing was weakened at centromeres, telomeres, the mating-type locus and rDNA. Hsp90 was needed for stability or assembly of RITS, ARC, Fft3, the shelterin subunit Poz1 and SHREC (Sun et al., 2020, [PMID:32499408](https://doi.org/10.1242/jcs.244863); abstract read).

**Conflicting evidence on direct Ago1 binding.**

- A 2012 Chinese-language paper reports a Swo1–Ago1 interaction ([Li et al., 2012](https://core.ac.uk/download/41454951.pdf); seen only through a search summary).
- Okazaki et al. reportedly saw no co-immunoprecipitation above background. This comes from a machine summary of the paper's later sections, so it should be checked.

Hsp90 most likely acts here by stabilising silencing factors, not as a heterochromatin component.

### 4.6 Glucose/cAMP signalling

- *swo1* and *git10* mutations impair glucose repression of *fbp1+*. In *git10-201*, *fbp1-lacZ* expression at 25 °C was 154 units against 15 in wild type.
- Exogenous cAMP suppresses the *git10-201* starvation-independent mating phenotype. This places the defect at or above cAMP production.
- The authors conclude that Hsp90 activity "appears to be required for cells to detect glucose and activate adenylate cyclase" ([PMID:18430926](https://pmc.ncbi.nlm.nih.gov/articles/PMC2323787)).

In the portion I read, adenylate cyclase activity was not measured directly and no client binding was shown. The likely client is a pathway component such as adenylate cyclase, but that is unproven in *S. pombe*. The evidence supports a requirement for the pathway, not a signalling role for Swo1 itself.

### 4.7 Heat and proteotoxic stress

- Swo1 is strongly upregulated on heat stress. It is also abundant without stress in *mas5Δ* and *ssa2Δ* cells, where Hsf1 is derepressed ([PMID:24146635](https://pubmed.ncbi.nlm.nih.gov/24146635/)).
- In that study, the specific Hsf1 repressor identified was the Ssa2–Mas5 (Hsp70–Hsp40) system. The Hsp90 role in Hsf1 repression was cited from other work.
- *ptc1+* (protein phosphatase 2C) is a multicopy suppressor of *swo1-26*, linking the gene genetically to heat-shock survival (Shiozaki et al., 1994, [PMID:8196617](https://doi.org/10.1128/mcb.14.6.3742-3751.1994)).
- Geldanamycin reduces arsenite tolerance (Tomimoto et al., 2024, [PMID:39040524](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261669)).

## 5. Subcellular localisation

| Condition | Observation | Source |
|---|---|---|
| Unstressed, 27 °C | Endogenously tagged Hsp90-GFP mainly cytoplasmic, less in the nucleus, excluded from vacuoles | [Takasaki et al., 2021, PMID:34036246](https://pmc.ncbi.nlm.nih.gov/articles/PMC8140757) |
| 45 °C | Granules within 5 min, gone by 60 min; transient partial overlap with the stress granule marker Pabp | Same |
| 37 °C | Fewer granules, which persist and grow | Same |
| Both heat conditions | Nuclear enrichment within 60 min | Same |
| Arsenite | Granules distinct from conventional stress granules, dependent on reactive oxygen species | [Tomimoto et al., 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11261669) |

- A proteome-wide YFP survey is the source of the high-throughput cytosol annotation (Matsuyama et al., 2006, [PMID:16823372](https://doi.org/10.1038/nbt1222)).
- PomBase annotates Swo1 to protein aggregate centres, citing Cabrera et al. (2020, [PMID:32075773](https://doi.org/10.1016/j.celrep.2020.01.077)). I could not open the full text. The abstract, as paraphrased to me, names Hsp104, Hsp16 and Mas5/Ssa2 but not Hsp90, so I could not confirm this independently.
- I found no *S. pombe* experiment supporting plasma membrane or perinuclear localisation. Those annotations are phylogenetic inferences (IBA).

## 6. Essentiality

Swo1 is essential at all temperatures ([PMID:7813446](https://pmc.ncbi.nlm.nih.gov/articles/PMC395589)). The *hsp90Δ* strain used by Reidy et al. survives only with a functional plasmid copy ([PMID:37120429](https://pmc.ncbi.nlm.nih.gov/articles/PMC10148809)). Wild-type budding yeast Hsp82 or Hsc82 can replace it, which shows strong functional conservation.

## 7. Implications for functional annotation

| Claim | Support | Assessment |
|---|---|---|
| ATP-dependent protein folding chaperone | Direct biochemistry plus several client systems | Core |
| ATP binding | Direct assay; nucleotide-binding mutant is inviable | Core |
| ATP hydrolysis activity | Biochemistry and conservation | Core, though dispensable for viability in one study |
| Protein folding / protein stabilisation | Luciferase refolding; Wee1 and Mik1 stability; Ago1 levels | Core |
| Cytosol | Live imaging and proteome-wide survey | Core location |
| Cotranslational folding | Direct evidence is for TTT | Plausible, indirect for Swo1 |
| Glucose/cAMP signalling | Genetic and inhibitor evidence | Real requirement, probably through a client |
| Heterochromatin, cytokinesis, mitotic control | Mutant phenotypes and client stability | Downstream consequences of chaperone activity |
| Plasma membrane, perinuclear region | Phylogenetic inference only | No *S. pombe* evidence found |

**Reference to check.** The cAMP-pathway annotation cites PMID:21127511, a meeting report on Hsp90. Its cached full text does not discuss *S. pombe* glucose signalling. The paper with the relevant data is PMID:18430926, which may be the intended reference.

## 8. Open questions

1. Which cAMP-pathway protein is the direct Swo1 client?
2. Does Swo1 bind Ago1 directly, or does it act through other factors?
3. Does Swo1 itself engage nascent PIKK chains, or only through TTT?
4. Why is the E34A hydrolysis mutant viable here when earlier studies reported lethality?
5. Do the mapped phosphorylation sites regulate the chaperone cycle?
6. Are stress-induced Hsp90 granules protective, or a by-product of aggregation?

## 9. Evidence depth and limits

- **Substantial full text read:** Reidy 2023 and Takasaki 2021.
- **Partial full text read:** Alaamery & Hoffman 2008, Elías-Villalobos 2019, Okazaki 2018 and Tomimoto 2024. Later sections were truncated.
- **Abstract or record only:** the remaining primary papers, including Aligue 1994, Ishida 2013, Mishra 2005, Sun 2020 and Toullec 2021. Quantitative details and controls in these were not checked.
- **Not accessible:** the PomBase gene page (no data loaded) and the Cabrera 2020 full text.
- **Coverage:** the main literature search used Europe PMC abstracts matching Hsp90 with *S. pombe*. Papers that mention Swo1 only in the full text may be missing. The recent *S. pombe* Hsp90 studies it found were Reidy 2023 and Tomimoto 2024.

## Citations

1. https://pmc.ncbi.nlm.nih.gov/articles/PMC395589
2. https://pmc.ncbi.nlm.nih.gov/articles/PMC2323787
3. https://doi.org/10.1016/j.jbiosc.2013.04.020
4. https://doi.org/10.1271/bbb.65.2528
5. https://pmc.ncbi.nlm.nih.gov/articles/PMC10148809
6. https://www.uniprot.org/uniprotkb/P41887/entry
7. https://doi.org/10.1021/pr7006335
8. https://doi.org/10.1007/s004380050963
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC5985592/
10. https://doi.org/10.1093/genetics/153.4.1561
11. https://doi.org/10.1128/ec.4.3.567-576.2005
12. https://doi.org/10.1111/gtc.12454
13. https://doi.org/10.1111/j.1742-4658.2005.04825.x
14. https://doi.org/10.1128/mcb.23.15.5132-5142.2003
15. https://doi.org/10.1046/j.1432-1327.2001.02105.x
16. https://doi.org/10.1007/s00294-012-0376-4
17. https://pmc.ncbi.nlm.nih.gov/articles/PMC6868236
18. https://doi.org/10.1016/j.celrep.2021.109867
19. https://doi.org/10.1242/jcs.244863
20. https://core.ac.uk/download/41454951.pdf
21. https://pubmed.ncbi.nlm.nih.gov/24146635/
22. https://doi.org/10.1128/mcb.14.6.3742-3751.1994
23. https://pmc.ncbi.nlm.nih.gov/articles/PMC11261669
24. https://pmc.ncbi.nlm.nih.gov/articles/PMC8140757
25. https://doi.org/10.1038/nbt1222
26. https://doi.org/10.1016/j.celrep.2020.01.077
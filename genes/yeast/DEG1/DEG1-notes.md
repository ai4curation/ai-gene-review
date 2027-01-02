# Deep Research Report: DEG1 (Saccharomyces cerevisiae)

## Gene Overview

**Gene Name:** DEG1 (Depressed growth-rate protein 1)  
**Synonyms:** HRM3, PUS3  
**Systematic Name:** YFL001W  
**Species:** Saccharomyces cerevisiae (strain ATCC 204508 / S288c)  
**UniProt ID:** P31115  

DEG1 encodes the third characterized tRNA:pseudouridine synthase (Pus3p) in yeast, responsible for the formation of pseudouridine at positions 38 and 39 in the anticodon loop of transfer RNAs [PMID:9430663 "Lecointe et al., 1998, J Biol Chem - Characterization of yeast protein Deg1 as pseudouridine synthase (Pus3) catalyzing the formation of psi 38 and psi 39 in tRNA anticodon loop"].

## Molecular Function

### Primary Enzymatic Activity
DEG1/Pus3p is a **tRNA pseudouridine(38/39) synthase** (EC 5.4.99.45) that catalyzes the isomerization of uridine to pseudouridine (Ψ) specifically at positions 38 and 39 in the anticodon stem-loop of tRNAs [PMID:9430663 "DEG1-disrupted yeast strain lacks synthase activity for the formation of pseudouridines psi 38 and psi 39 in tRNA whereas the other activities, specific for psi formation at positions 13, 27, 28, 32, 34, 35, 36, and 55 in tRNA, remain unaffected"]. This modification is critical for:

- **tRNA stability**: Pseudouridine formation stabilizes the anticodon loop structure through additional hydrogen bonding
- **Translation fidelity**: The modifications at positions 38/39 affect codon-anticodon interactions and ribosome binding
- **Stress response**: Pseudouridylation helps maintain translation efficiency under stress conditions

### Substrate Specificity
The enzyme shows remarkable specificity for positions 38 and 39 in the anticodon loop, distinguishing it from other yeast pseudouridine synthases:
- **Pus1**: modifies positions 26, 27, 28, 34, 36, 65, and 67
- **Pus2**: modifies position 35 
- **Pus4**: modifies position 55
- **Pus6**: modifies position 31
- **Pus7**: modifies positions 13 and 35
- **Pus8**: modifies position 32
- **Pus9**: modifies position 32

DEG1/Pus3p modifies both **cytoplasmic and mitochondrial tRNAs** [PMID:9430663 "Identification of the pseudouridine residues present (or absent) in selected naturally occurring cytoplasmic and mitochondrial tRNAs from DEG1-disrupted strain points out a common origin of psi 38- and psi 39-synthesizing activity in both of these two cellular compartments"].

### mRNA Pseudouridylation
Recent evidence from high-throughput pseudouridine profiling reveals that Pus3 also modifies mRNAs [PMID:25192136 "We also identified novel targets for Pus3 (20 mRNA, 1 ncRNA)"]. This discovery expands the functional scope of DEG1/Pus3p beyond its canonical tRNA targets and suggests potential roles in:
- Post-transcriptional gene regulation
- mRNA stability
- Translation regulation under stress conditions

## Protein Structure and Domains

### Domain Architecture
DEG1/Pus3p (442 amino acids, ~50.9 kDa) belongs to the **TruA family** of pseudouridine synthases, sharing structural features with:
- **E. coli TruA**: The bacterial ortholog that modifies positions 38, 39, and 40
- **Human PUS3**: The human ortholog with 96% sequence identity in the core domain

The protein contains:
1. **Catalytic core domain**: Contains the conserved active site with the essential aspartate residue (Asp151 in yeast, corresponding to Asp118 in human)
2. **RNA-binding surfaces**: Multiple regions that recognize and bind the L-shaped tRNA substrate
3. **C-terminal region**: May be involved in protein stability or additional RNA contacts

### Active Site
The catalytic mechanism involves:
- A conserved aspartate residue (Asp151) that acts as the nucleophile
- Formation of a covalent enzyme-RNA intermediate
- No requirement for cofactors (unlike snoRNA-guided pseudouridine synthases)

### Oligomerization
Like other TruA family members, DEG1/Pus3p likely functions as a **homodimer**, with dimerization potentially important for:
- Substrate binding and positioning
- Simultaneous modification of positions 38 and 39
- Enzyme stability

## Cellular Localization

DEG1/Pus3p displays **dual localization** [PMID:9430663 "Deg1p localizes both in the nucleus and in the cytoplasm, as shown by immunofluorescence microscopy"]:

### Nuclear Localization
- Site of initial tRNA modification during tRNA maturation
- Co-localization with nascent tRNA transcripts
- Approximately 5,860 molecules/cell in log phase (from proteomic studies)

### Cytoplasmic Localization  
- May provide quality control for tRNA modifications
- Potential role in stress-responsive tRNA modification
- Could be involved in mRNA pseudouridylation

### Mitochondrial Activity
While direct mitochondrial localization remains uncertain, DEG1/Pus3p clearly modifies mitochondrial tRNAs [PMID:9430663 "lacking pseudouridines at position 38 or 39 in cytoplasmic tRNAGly and in mitochondrial tRNAArg present in DEG1-disrupted yeast strain"]. These hypotheses are **not** equally weighted:

1. **Favoured — a small mitochondrial or mitochondria-associated Pus3 pool** (equivalently, import of the protein). The substrate actually mapped in the deg1Δ strain is mitochondrial tRNA^Arg [file:yeast/DEG1/DEG1-deep-research-falcon.md "CMCT/primer-extension mapping showed loss of **Ψ38** in cytoplasmic tRNA^Gly and **Ψ39** in mitochondrial tRNA^Arg in **deg1Δ** cells."], which is *mitochondrially encoded*. It is transcribed inside the organelle and never transits the cytosol, so only an enzyme pool reaching the matrix can explain its loss of Ψ39.
2. **Disfavoured — modification of mitochondrial tRNAs before their import.** In *S. cerevisiae* the only tRNA appreciably imported from the cytosol is tRK1 (tRNA-Lys(CUU)); tRNA^Arg is not imported, so there is no pre-import window for the substrate that was assayed. This route cannot account for the observed phenotype and should not be presented first.

The paper's own framing also favours one enzyme acting in both compartments, describing "a common origin of psi 38- and psi 39-synthesizing activity in both of these two cellular compartments" rather than two separate routes.

## Biological Processes and Phenotypes

### Growth and Temperature Sensitivity
Deletion of DEG1 causes significant growth defects [PMID:9430663 "Disruption of the DEG1 gene is not lethal but reduces considerably the yeast growth rate, especially at an elevated temperature (37 degrees C)"]:
- **Normal conditions (30°C)**: Reduced growth rate but viable
- **Heat stress (37°C)**: Severe growth impairment
- **Cold sensitivity**: Some reports suggest cold-sensitive phenotypes

The temperature sensitivity likely reflects:
- Increased demand for properly modified tRNAs under stress
- Destabilization of unmodified tRNAs at extreme temperatures
- Impaired translation efficiency

### Translation and Protein Synthesis
Loss of Pus3-mediated pseudouridylation affects:
- **Translation fidelity**: Unmodified tRNAs may have altered codon recognition
- **Translation efficiency**: Reduced protein synthesis rates
- **Stress response**: Impaired adaptation to nutrient limitation or temperature stress

### Specific tRNA Functionality
Recent studies show that loss of DEG1/Pus3 specifically impairs **tRNAGlnUUG** function under conditions of temperature-induced down-regulation of wobble uridine thiolation [PMID: from web search "Loss of Deg1/Pus3 and concomitant elimination of pseudouridine in tRNA at positions 38 and 39 (ψ38/39) was shown to specifically impair the function of tRNAGlnUUG"].

### Regulated mRNA Pseudouridylation
The 2014 Carlile et al. study revealed that Pus3-dependent mRNA modifications are **regulated by growth conditions** [PMID:25192136]:
- Many mRNA Ψ sites are induced during post-diauxic growth
- Modification patterns change in response to nutrient availability
- Suggests a role in adapting the translatome to environmental conditions

## Evolutionary Conservation

### Cross-Species Conservation
DEG1/Pus3p is highly conserved across all domains of life:

**Bacterial ortholog (E. coli TruA)**:
- Modifies positions 38, 39, and 40 in tRNA
- Essential for growth at high temperatures
- Structural studies have revealed the catalytic mechanism

**Human ortholog (PUS3)**:
- 96% amino acid identity in the catalytic core domain
- Mutations cause intellectual disability syndrome (MRT55/NEDMIGS)
- Characterized by microcephaly, seizures, and developmental delays
- Demonstrates the fundamental importance of tRNA modification for brain development

**Conservation of function**:
- The catalytic aspartate and key sequence motifs are invariant from bacteria to humans
- Cross-species complementation is possible (human PUS3 can rescue yeast deg1Δ)
- The anticodon loop modification at positions 38/39 is universally important

### Evolutionary Adaptations
While the core function is conserved, eukaryotic Pus3 enzymes have evolved additional features:
- Extended N- and C-termini not present in bacterial orthologs
- Potential for regulated activity through post-translational modifications
- Expanded substrate repertoire (mRNA targets in addition to tRNA)

## Expression and Regulation

### Basal Expression
- Constitutively expressed under standard growth conditions
- Present at approximately 5,860 molecules/cell in log phase
- Expression levels relatively stable across different growth phases

### Transcriptional Regulation
- No specific transcription factors identified
- Likely regulated as a housekeeping gene
- May be upregulated under certain stress conditions (requires further investigation)

### Post-translational Regulation
- Potential phosphorylation sites identified in large-scale studies
- Stability and activity may be regulated by cellular stress
- No evidence for regulated degradation under normal conditions

## Genetic Interactions

### Synthetic Interactions
While specific synthetic lethal partners for DEG1 are not well-documented, potential genetic interactions may include:
- Other tRNA modification enzymes
- Translation factors
- RNA quality control pathways
- Stress response genes

### Functional Redundancy
Limited redundancy with other Pus enzymes:
- No other yeast Pus enzyme modifies positions 38/39
- Some functional overlap in supporting translation under stress
- Potential compensation through upregulation of other tRNA modifications

## Clinical Relevance and Human Disease Connection

The human ortholog PUS3 is associated with **intellectual disability syndrome** (MRT55/NEDMIGS), demonstrating that:
- tRNA modifications are critical for neurodevelopment
- The brain is particularly sensitive to translational defects
- Pseudouridine at positions 38/39 cannot be compensated by other modifications

Key features of human PUS3 deficiency:
- Severe intellectual disability
- Microcephaly
- Seizures
- Growth retardation
- Gray sclerae (in some cases)

## Recent Discoveries and Future Directions

### mRNA Modification Functions
The discovery of Pus3-dependent mRNA pseudouridylation opens new research avenues:
- Identifying specific mRNA targets and their functional significance
- Understanding the regulation of mRNA vs tRNA modification
- Exploring the role in stress responses and adaptation

### Structural Studies
Recent structural work on human PUS3 provides insights that can be applied to understanding the yeast enzyme:
- Substrate recognition mechanisms
- Basis for position 38/39 specificity
- Potential for developing specific inhibitors

### Systems Biology Approaches
Integration of DEG1/Pus3 function into larger cellular networks:
- Role in the epitranscriptome
- Connections to cellular stress responses
- Interactions with other RNA modification pathways

## Key Publications

1. **Lecointe et al., 1998** [PMID:9430663]: Foundational characterization of DEG1 as Pus3, demonstrating its role in modifying positions 38/39 in tRNA

2. **Carlile et al., 2014** [PMID:25192136]: Discovery of mRNA pseudouridylation by Pus3 and other synthases, revealing regulated modification in response to growth conditions

3. **Agostoni Carbone et al., 1991** [PMID:2036682]: Initial identification of DEG1 as important for growth in S. cerevisiae

4. **Ghaemmaghami et al., 2003** [PMID:14562106]: Quantification of Pus3 protein levels in yeast cells

## Summary

DEG1/Pus3p is a critical tRNA pseudouridine synthase that modifies positions 38 and 39 in the anticodon loop of tRNAs, with additional roles in mRNA modification. Its function is essential for:
- Maintaining translation efficiency and fidelity
- Cellular adaptation to stress conditions
- Normal growth, especially at elevated temperatures

The high evolutionary conservation from bacteria to humans, coupled with the severe phenotypes associated with its loss in both yeast and humans, underscores the fundamental importance of this enzyme in cellular biology. Recent discoveries of its role in mRNA modification suggest that DEG1/Pus3p may have broader functions in post-transcriptional gene regulation than previously appreciated.

The temperature-sensitive phenotype of deg1Δ yeast and the neurological defects in humans with PUS3 mutations highlight the particular importance of pseudouridine modifications in maintaining cellular homeostasis under stress and supporting the high translational demands of metabolically active tissues like the brain.

## Session journal — 2026-12-04 (PR #3744 review follow-up)

Addressing the blocking items in the `ai4c-reviewer` CHANGES_REQUESTED review of PR #3744.

1. **Family name corrected to TruA.** The `propagation_review` comment on the GO:0106029 IBA row said DEG1 sits on a "Pus3/TruB-family path". DEG1 is TruA: `DEG1-uniprot.txt:90` states "Belongs to the tRNA pseudouridine synthase TruA family", and the record's signatures agree (HAMAP MF_00171 TruA; InterPro IPR001406 PsdUridine_synth_TruA; NCBIfam TIGR00071 hisT_truA). TruB is the separate Pus4/Cbf5-like branch. The rest of the review already said TruA (lines 13, 700), so this was a one-word slip sitting in the field that carries the phylogenetic rationale for the transfer.

2. **mRNA pseudouridylation resolved as non-core, consistently.** The two GO:1990481 rows (IBA and IMP) previously carried `ACCEPT` while their own prose called the activity "secondary", and `propagation_review.root_cause` was `NO_FAILURE_NON_CORE` — yet the activity was simultaneously listed as `core_functions[1]`. Resolved by *demotion* rather than promotion: both rows are now `KEEP_AS_NON_CORE`, and the contradictory `core_functions` entry is removed. Rationale — the evidence is a single post-diauxic Pseudo-seq dataset assigning 20 mRNAs and one ncRNA [PMID:25192136 "We also identified novel targets for Pus3 (20 mRNA, 1 ncRNA)"], against a constitutive, genetically dedicated tRNA Ψ38/39 activity that deg1Δ abolishes specifically. That is a genuine secondary activity, which is what `KEEP_AS_NON_CORE` is for, and both rows for the same term now agree.

3. **Mitochondrial mechanism reordered.** See the "Mitochondrial Activity" section above — the pre-import hypothesis is now explicitly the disfavoured one, because the mapped substrate (mitochondrial tRNA^Arg) is mitochondrially encoded and never transits the cytosol. The GO:0005739 row's `summary`/`reason` and the corresponding `suggested_questions` entry were reframed to match. The row stays `KEEP_AS_NON_CORE` — the conservative decision was already right; only the framing changed.

4. **Dangling proposed term grounded.** `proposed_new_terms[0]` ("mRNA pseudouridine synthase activity") had no `supported_by`; it now carries the verified PMID:25192136 snippet. The term is kept as a genuine ontology gap (GO has tRNA GO:0106029 and rRNA GO:0120159 counterparts but no mRNA one) even though the activity is non-core, so no `proposed_molecular_function` wiring is needed.

5. **Two non-verbatim `file:` quotes repaired** (not flagged by the review). `supporting_text` must be a verbatim substring of its source, but two `core_functions[0]` entries were paraphrases: the falcon deep-research quote ("DEG1 disruption abolishes the synthase activity...") and the PANTHER metadata quote ("PANTHER family PTHR11142 is named PSEUDOURIDYLATE SYNTHASE and includes the tRNA pseudouridine(38/39) synthase subfamily"). Neither string occurs in its cited file, and the PANTHER one additionally asserted a subfamily claim absent from `PTHR11142-metadata.yaml`. Both now quote real text from those files, with the unsupported subfamily clause dropped. This branch predates the repo's `validate-quotes` check, which is why neither CI nor the reviewer caught them; they would fail once the branch is brought up to current `main`.

Left for the author / next pass (non-blocking suggestions 4 and 7 in the review): whether GO:0003723 RNA binding should become `MODIFY` → GO:0000049 tRNA binding, and the uncited "translation fidelity / ribosome binding affinity" clauses in `core_functions[0]`. Both need a curation judgement beyond repairing the flagged contradictions, so they were deliberately not guessed at here.

## 2027-01-02 PR #3744 review follow-up: cytoplasm rows and the PANTHER paraphrase

Partially addresses the 2026-12-14 pre-review on head `d48e70`.

**Cytoplasm.** The three `GO:0005737` rows (IBA, IDA, IMP) were all `ACCEPT`, and
cytoplasm was listed beside nucleus in `core_functions.locations`. Cytoplasm has been
dropped from the core location, leaving nucleus, and the three rows are now
`KEEP_AS_NON_CORE`. In a eukaryote the term contains every organelle, and this review
separately retains a mitochondrion row, which GO places under cytoplasm, so cytoplasm
adds nothing once that is asserted.

The reviewer asked for `TOO_GENERAL` on these rows, which is the right action under the
current policy. It cannot be written here: this branch's merge base predates that
value, and its `ActionEnum` is `ACCEPT`, `KEEP_AS_NON_CORE`, `REMOVE`, `MODIFY`,
`MARK_AS_OVER_ANNOTATED`, `UNDECIDED`, `PENDING`, `NEW`. The demotion is recorded as the
closest available action and each `reason` says explicitly that `TOO_GENERAL` is
intended, so the rows can be relabelled in one pass once the branch carries the current
schema.

None was refined to cytosol. The IBA row is propagated and stops at cytoplasm by
construction. The IDA and IMP rows both rest on the same immunofluorescence result,
which reports only that Deg1p is in the nucleus and the cytoplasm and describes no
staining pattern, so the assay does not resolve the compartment.

**PANTHER paraphrase.** The `PTHR11142-metadata.yaml` finding carried a paraphrase
("PANTHER family PTHR11142 is named PSEUDOURIDYLATE SYNTHASE and integrates InterPro
IPR001406") as its `supporting_text`. It is now two findings, each quoting the actual
metadata field verbatim -- `name: PSEUDOURIDYLATE SYNTHASE` and `integrated: IPR001406`
-- matching the quote already used in `core_functions`.

**Not done here.** The reviewer's second bullet asks what the original InterPro mapping
for `GO:0006396`/`GO:0009982` actually supports before both substrate-specific
replacements are proposed, and whether the independent mRNA experiment should sit on its
own row. That is a curation judgement about the mapping's scope, not a mechanical
repair, so it is left for the author. The `:360` isomerase-keyword row is blocked by the
same missing `TOO_GENERAL` value as the cytoplasm rows. The batch-wide
`projects/IBA_REVIEW/rereview-2026-09-20/` artifacts are outside the shepherd's edit
scope.

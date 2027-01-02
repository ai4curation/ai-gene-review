---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-24T23:12:20.489663'
end_time: '2026-12-24T23:15:19.520701'
duration_seconds: 179.03
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: PGLYRP1
  gene_symbol: PGLYRP1
  uniprot_accession: O75594
  protein_description: 'RecName: Full=Peptidoglycan recognition protein 1; AltName:
    Full=Peptidoglycan recognition protein short; Short=PGRP-S; Flags: Precursor;'
  gene_info: Name=PGLYRP1; Synonyms=PGLYRP, PGRP, TNFSF3L; ORFNames=SBBI68, UNQ639/PRO1269;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the N-acetylmuramoyl-L-alanine amidase 2 family.
  protein_domains: Amidase/PGRP_sf. (IPR036505); Amidase_domain. (IPR002502); Peptidoglycan_recognition.
    (IPR017331); PGRP. (IPR015510); PGRP_domain_met/bac. (IPR006619)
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
  num_turns: 41
  total_cost_usd: 1.7708535000000003
  session_id: 4f83fd95-531a-47d8-b725-5c4620a4e289
  stop_reason: end_turn
  permission_denials: 8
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
- **UniProt Accession:** O75594
- **Protein Description:** RecName: Full=Peptidoglycan recognition protein 1; AltName: Full=Peptidoglycan recognition protein short; Short=PGRP-S; Flags: Precursor;
- **Gene Information:** Name=PGLYRP1; Synonyms=PGLYRP, PGRP, TNFSF3L; ORFNames=SBBI68, UNQ639/PRO1269;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the N-acetylmuramoyl-L-alanine amidase 2 family.
- **Key Domains:** Amidase/PGRP_sf. (IPR036505); Amidase_domain. (IPR002502); Peptidoglycan_recognition. (IPR017331); PGRP. (IPR015510); PGRP_domain_met/bac. (IPR006619)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "PGLYRP1" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'PGLYRP1' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **PGLYRP1** (gene ID: PGLYRP1, UniProt: O75594) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

I've confirmed the gene identity and the core literature. Next I'm checking the remaining points: amidase activity, binding specificity, zinc dependence and the knockout phenotypes.

# PGLYRP1 (O75594), human: functional research report

## Scope and evidence depth

**Identity check: passed.** The literature on PGLYRP1, PGRP-S and Tag7 refers to the UniProt O75594 protein. It is a 196-residue secreted human protein of the peptidoglycan recognition protein (PGRP) family. The alias "TNFSF3L" is misleading, because the protein has a PGRP/type 2 amidase fold and is not a TNF-family cytokine.

**How the sources were read.** I worked from abstracts, search extracts, the UniProt record and the repository's PANTHER-derived phylogeny file. I did not read most papers in full. Items marked † rest on search extracts or secondary summaries, so check them against the paper before quoting. PMIDs are given only where I saw them.

## Summary

- **Primary function:** PGLYRP1 is a neutrophil granule protein that binds bacterial peptidoglycan and acts directly as a bactericidal or bacteriostatic effector.
- **Not an enzyme:** It has the amidase fold but no amidase activity. This was tested directly, and mutating it toward the "active" configuration did not restore activity [1].
- **Second function:** When complexed with peptidoglycan, or multimerized, it is an agonist ligand for the myeloid receptor TREM-1 [2].
- **Location:** It is stored in neutrophil granules and acts in phagosomes, in neutrophil extracellular traps (NETs) and extracellularly.
- **Less settled roles:** These include tumour-cell killing with Hsp70, chemotaxis with S100A4, intracellular sensing with NOD2, and regulation of T cells.

## 1. Protein, structure and family

| Feature | Detail | Basis |
|---|---|---|
| Signal peptide | Residues 1–21; mature chain 22–196 | UniProt (predicted signal) |
| Domain | One PGRP/amidase-2 domain, about 53–180 | UniProt |
| Disulfides | 30–154, 46–91, 67–73 | Crystal structure 1YCK, 1.70 Å [3] |
| N-glycosylation | Asn112 (predicted site); glycosylation needed for killing | UniProt, citing [4] |
| Oligomer | Disulfide-linked homodimer | UniProt, citing [3,4] |

The crystal structure resembles those of other PGRPs, including *Drosophila* PGRP-LB and PGRP-SA and human PGRP-Iα. Docked ligand models suggest that differences in contact residues tune affinity and specificity [3]†.

Humans have four PGRPs. PGLYRP2 is the amidase, while PGLYRP1, PGLYRP3 and PGLYRP4 are bactericidal proteins [5]†. The family is conserved from insects to mammals [6].

## 2. Molecular function

### 2.1 Peptidoglycan binding

All four human PGRPs bind peptidoglycan and Gram-positive bacteria [7]. PGLYRP1 prefers peptidoglycan with *meso*-diaminopimelic acid (DAP) in the stem peptide over the lysine type:

| Method | DAP-type fragment | Lys-type fragment | Source |
|---|---|---|---|
| Calorimetry | Ka 47.4 × 10³ M⁻¹ (Kd ≈ 21 µM) | Ka 6.3 × 10³ M⁻¹ (Kd ≈ 160 µM) | [8]† |
| Surface plasmon resonance | Kd 104 nM | Significantly weaker | [9]† |

- The Kd values in the calorimetry row are my conversions.
- The two methods agree on the preference but differ about 200-fold in absolute affinity. Neither number should be treated as definitive.
- The predicted discriminating residues are Gly68 and Trp69 [10]†. These appear to use mature-chain numbering and match Gly89 and Trp90 of the UniProt precursor sequence.
- DAP-type stems are typical of Gram-negative bacteria and bacilli. The preference therefore argues against describing PGLYRP1 as a purely Gram-positive receptor.

### 2.2 It is not an amidase

This is the main annotation issue. Domain-based pipelines and phylogenetic inference assign PGLYRP1 N-acetylmuramoyl-L-alanine amidase activity (EC 3.5.1.28), but the evidence is against it:

- **Direct test.** Wang et al. (2003) showed that PGLYRP2 is a Zn²⁺-dependent amidase. They state that the other human members, "PGRP-Ialpha, PGRP-Ibeta, and PGRP-S, do not have the amidase activity" [1].
- **Mutagenesis.** Changing the relevant amino acids to the "active" configuration "does not convert PGRP-S into an active amidase" [1].
- **Residues.** Non-amidase PGRPs carry a serine in place of a zinc-binding cysteine, which can be used to predict activity [5]†. PGLYRP1 has Ser178 at the position equivalent to PGLYRP2 Cys530.
- **Alignment.** The repository's PANTHER 19 alignment also shows Ser60 replacing a zinc-ligand histidine, with only His170 of the triad retained. The adjacent residue is His61, so the Ser60 call depends on alignment register. The Ser178 substitution is the firmer one.
- **Phylogeny.** The amidase annotation is propagated from a node at the base of Bilateria. Its seeds are PGLYRP2, fish and fly proteins, not PGLYRP1 itself. This fits an ancestral activity that was lost in the PGLYRP1 lineage.

**Consequences for related terms:**
- "Peptidoglycan catabolic process" has no support if it rests on the amidase inference.
- "Zinc ion binding" needs separate treatment. Killing requires Zn²⁺ (section 2.3), but this does not show that zinc occupies the degenerate catalytic site.

### 2.3 Direct antibacterial activity

**Spectrum and conditions**
- PGLYRP1, PGLYRP3, PGLYRP4 and the PGLYRP3:4 heterodimer kill Gram-positive and Gram-negative bacteria. Killing depends on Zn²⁺ at levels found in serum, sweat and saliva [11]†.
- Killing does not require permeabilization of the cytoplasmic membrane. It is synergistic with defensins, phospholipase A2 and bactericidal/permeability-increasing protein [11]†.
- In an independent study, human PGRP-S bound *Staphylococcus aureus* and *Escherichia coli* and inhibited their growth. It was synergistic with lysozyme against *E. coli* [12]†.

**Mechanism: two models**

1. *Steric block of wall synthesis.* A structure of the PGRP-Iβ (PGLYRP4) domain with a peptidoglycan fragment suggested that PGRPs block biosynthetic enzymes. They may also lock peptidoglycan in a conformation that cannot be cross-linked [13]. This is modelling from a paralog.
2. *Induced bacterial stress.* PGRPs activate the CssR-CssS two-component system in *Bacillus subtilis* and CpxA-CpxR in *E. coli*. Membrane depolarization, arrest of macromolecular synthesis and hydroxyl radical production follow [14]†.

Later work supports and refines the second model:
- Killing needs combined oxidative, thiol and metal stress, because each stress alone is only bacteriostatic [15]†.
- In *E. coli*, H₂O₂ production is traced to a block in the respiratory chain at the level of cytochrome bd-I [16]†.
- Much of this work used PGLYRP4 as the representative protein. Applying the details to PGLYRP1 is a reasonable inference, not a direct demonstration in every case.

### 2.4 Ligand for TREM-1

Read et al. (2015) identified complexes of PGLYRP1 with bacterial peptidoglycan as a potent ligand that binds TREM-1 and induces its known functions. Multimerized PGLYRP1 activated TREM-1 without peptidoglycan [2]. Crosslinking therefore appears to be the trigger, with peptidoglycan serving as a natural scaffold.

A second group reports that an N-terminal PGLYRP1 peptide (N3) activates TREM-1, while a shorter peptide (N9) may block it [17]†.

## 3. Expression and site of action

**Expression.** PGLYRP1 is found mainly in bone marrow, with lower levels in neutrophils and fetal liver [7]. This pattern fits synthesis during granulocyte development and storage in mature cells.

| Location | Evidence | Confidence |
|---|---|---|
| Neutrophil granules | Human protein found in granules with lysozyme [12]†; mouse protein in tertiary granules [18]† | High for granules; subtype less certain in human |
| Specific and tertiary granule lumen | Reactome assertions in the current GO annotations | Moderate |
| NETs | Colocalizes with lysozyme after neutrophil activation [12]† | Good, single study |
| Extracellular | Secreted [4]; acts on TREM-1 [2] | High |
| Phagosome | Inferred from the intracellular killing defect in knockout neutrophils [18] and a Reactome assertion | Moderate |
| Extracellular exosome | High-throughput proteomics only | Peripheral |
| Endoplasmic reticulum and Golgi | Macrophages, with NOD2 [19]† | Recent; needs replication |

## 4. Biological processes and pathways

### 4.1 Neutrophil killing of bacteria

*Pglyrp1*-deficient mice are more susceptible to intraperitoneal infection with Gram-positive bacteria of low pathogenicity. Their neutrophils take up bacteria normally but are defective in intracellular killing and digestion [18]†.

The phenotype has limits. A separate PGRP-S-null mouse showed normal susceptibility to *E. coli* and *S. aureus* [20]†. PGLYRP1 is best described as a contributing effector that overlaps with other granule antimicrobials.

### 4.2 TREM-1 myeloid activation

Neutrophils release PGLYRP1, which is clustered by peptidoglycan and engages TREM-1 on myeloid cells. This enhances cytokine production in human neutrophils and macrophages [2]†. In this pathway PGLYRP1 is an extracellular ligand, not a transmembrane signalling receptor.

*Bordetella pertussis* may exploit the axis (Rickert et al., eLife) [21]†:
- PGLYRP1 aided early bacterial control, yet knockout mice had lower bacterial burdens at day 7.
- The bacterium's tracheal cytotoxin, bound to PGLYRP1, activated TREM-1 poorly compared with other peptidoglycans.
- Reviewers questioned the purity and amount of toxin used and the in vitro killing data.

### 4.3 Intracellular peptidoglycan sensing (2025)

Chen et al. (Nature Communications, 2025) report that PGLYRP1 is a receptor for the disaccharide motif of GMTriP-K, a lysine-type muropeptide [19]†:
- It is required for responses to GMTriP-K but not to muramyl dipeptide.
- In macrophages it complexes with NOD2 and GEF-H1, and both are needed for GMTriP-K-regulated gene expression.
- GMTriP-K protected mice from TNBS colitis, and PGLYRP1 signatures rise in human ulcerative colitis.

This would be a distinct intracellular role. How a secretory-pathway protein meets cytosolic NOD2 is an open topological question.

### 4.4 Gut homeostasis

All four *Pglyrp* single-knockout mice are more sensitive to DSS colitis, partly through altered gut microbiota [22]†. This is an organism-level effect and does not define a specific molecular activity.

### 4.5 Hsp70, TNFR1 and S100A4 complexes

Work on "Tag7" comes largely from one group at the Institute of Gene Biology, Moscow:

- **Hsp70 complex.** Tag7 and Hsp70 form a stable 1:1 complex that kills several tumour lines at subnanomolar concentrations, although neither protein is cytotoxic alone. Lymphokine-activated killer cells release the complex through the Golgi [23].
- **Death receptor.** The complex acts through TNFR1, causing caspase-dependent apoptosis or, if that is blocked, RIP1-dependent necroptosis [24].
- **TNF antagonism.** Free Tag7 competes with TNFα for TNFR1 [25]†.
- **Inhibitor.** HspBP1 binds and blocks the cytotoxic complex (UniProt, citing PMID:21247889).
- **Chemotaxis.** A complex with S100A4 (Mts1) attracts lymphocytes, preferentially NK cells [26], through CCR5 and CXCR3 [27].

These are direct biochemical and cellular experiments, but I found little independent replication. They are better treated as secondary functions than as the core role.

### 4.6 T-cell regulation and cancer (2023)

Schnell et al. (Nature Immunology, 2023) found *Pglyrp1* co-expressed with co-inhibitory genes in tumour-infiltrating CD8⁺ T cells [28]†:
- Deletion reduced tumour growth in mice and increased CD8⁺ T-cell activation, suggesting an inhibitory role.
- Deletion also protected against experimental autoimmune encephalomyelitis, linked to defective antigen presentation by myeloid cells.

The evidence is mainly from mouse, and the T-cell receptor for this effect was not identified in the material I saw.

## 5. Clinical and applied relevance

- **Cardiovascular biomarker.** In 3,222 Dallas Heart Study participants, plasma PGLYRP1 was independently associated with atherosclerosis across vascular beds [29]†. This is an association and does not show causation.
- **Therapeutics.** Anti-PGLYRP1 antibodies have been patented as a way to block TREM-1 activation†. PGLYRP1-derived peptides that block TREM-1 or TNFR1 have been tested in mouse arthritis and lung injury models†. I found no evidence of an approved therapy.

## 6. Implications for GO annotation

| Term | Assessment |
|---|---|
| Peptidoglycan binding | Strongly supported; core |
| Defense response to Gram-positive bacterium; killing of cells of another organism | Strongly supported; core |
| Antimicrobial humoral response; innate immune response | Supported |
| Defense response to Gram-negative bacterium | Supported by in vitro killing and growth inhibition [11,12]; absent from the current annotation file |
| Receptor ligand activity | Supported through TREM-1 [2]; core or near-core |
| Peptidoglycan immune receptor activity | Supported as soluble pattern recognition; does not imply a membrane receptor |
| N-acetylmuramoyl-L-alanine amidase activity | **Contradicted** by direct assay and mutagenesis [1] |
| Peptidoglycan catabolic process | Not supported; follows from the amidase inference |
| Zinc ion binding | Plausible, but the domain-based rationale is weak |
| Hsp70 protein binding; molecular adaptor activity | Experimentally reported; non-core |
| Extracellular region; granule lumens | Supported |

**Citation caution.** The abstract of PMID:16354652 describes only PGLYRP3 and PGLYRP4. UniProt cites the full paper for PGLYRP1 dimerization, glycosylation and secretion. The abstract alone neither confirms nor refutes PGLYRP1 claims, so the full text is needed.

## 7. Open questions

1. Is the CssR-CssS/CpxA-CpxR stress mechanism fully the same for PGLYRP1 as for PGLYRP4?
2. Where does the zinc needed for killing bind?
3. What multimeric state activates TREM-1 in vivo without bacteria?
4. How does PGLYRP1 reach NOD2 from the secretory pathway?
5. Which receptor mediates its inhibitory effect in CD8⁺ T cells?
6. Can the Hsp70 and S100A4 activities be independently reproduced at physiological concentrations?

## References

1. Wang ZM et al. Human peptidoglycan recognition protein-L is an N-acetylmuramoyl-L-alanine amidase. *J Biol Chem* 2003;278:49044–52. PMID:14506276. https://doi.org/10.1074/jbc.M307758200
2. Read CB et al. Identification of neutrophil PGLYRP1 as a ligand for TREM-1. *J Immunol* 2015;194:1417–21. PMID:25595774. https://pmc.ncbi.nlm.nih.gov/articles/PMC4319313
3. Guan R et al. Crystal structure of human PGRP-S at 1.70 Å resolution. *J Mol Biol* 2005;347:683–91. PMID:15769462. https://www.rcsb.org/structure/1YCK
4. Lu X et al. Peptidoglycan recognition proteins are a new class of human bactericidal proteins. *J Biol Chem* 2006;281:5895–907. PMID:16354652. https://doi.org/10.1074/jbc.M511631200
5. Dziarski R, Gupta D. Protein family review of the PGRPs. *Genome Biol* 2006;7:232. https://genomebiology.biomedcentral.com/articles/10.1186/gb-2006-7-8-232. See also Royet J, Dziarski R. *Nat Rev Microbiol* 2007. https://doi.org/10.1038/nrmicro1620
6. Kang D et al. A peptidoglycan recognition protein in innate immunity conserved from insects to humans. *PNAS* 1998;95:10078–82. PMID:9707603. https://pmc.ncbi.nlm.nih.gov/articles/PMC21464
7. Liu C et al. Peptidoglycan recognition proteins: a novel family of four human innate immunity pattern recognition molecules. *J Biol Chem* 2001;276:34686–94. PMID:11461926. https://doi.org/10.1074/jbc.M105566200
8. Swaminathan CP et al. Dual strategies for peptidoglycan discrimination by PGRPs. *PNAS* 2006;103:684–9. https://pmc.ncbi.nlm.nih.gov/articles/PMC1334652
9. Kumar et al. Selective recognition of synthetic lysine and *meso*-diaminopimelic acid-type peptidoglycan fragments by human PGRP-Iα and S (year not confirmed). https://research-portal.uu.nl/en/publications/selective-recognition-of-synthetic-lysine-and-meso-diaminopimelic/
10. Guan et al. 2006 structural study, as reported in a search extract; full citation not confirmed. Possibly https://pmc.ncbi.nlm.nih.gov/articles/PMC2242522
11. Wang M et al. Human PGRPs require zinc to kill both gram-positive and gram-negative bacteria and are synergistic with antibacterial peptides. *J Immunol* 2007;178:3116–25. https://doi.org/10.4049/jimmunol.178.5.3116
12. Cho JH et al. Human PGRP-S is an effector of neutrophil-mediated innate immunity. *Blood* 2005;106:2551–8. https://pmc.ncbi.nlm.nih.gov/articles/PMC1895263
13. Cho S et al. Structural insights into the bactericidal mechanism of human PGRPs. *PNAS* 2007;104:8761–6. PMID:17502600. https://pmc.ncbi.nlm.nih.gov/articles/PMC1885576
14. Kashyap DR et al. PGRPs kill bacteria by activating protein-sensing two-component systems. *Nat Med* 2011;17:676–83. https://pmc.ncbi.nlm.nih.gov/articles/PMC3176504
15. PGRPs kill bacteria by inducing oxidative, thiol, and metal stress. *PLoS Pathog* 2014. https://pmc.ncbi.nlm.nih.gov/articles/PMC4102600
16. Study of formate dehydrogenase, ubiquinone and cytochrome bd-I in PGRP-induced killing of *E. coli* (year not confirmed). https://pmc.ncbi.nlm.nih.gov/articles/PMC7005000. Related 2020 *Sci Rep* paper on thiol depletion: https://www.nature.com/articles/s41598-020-79811-z
17. N-Terminal Peptide of PGLYRP1/Tag7 Is a Novel Ligand for TREM-1 Receptor. *Int J Mol Sci* 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9144885
18. Dziarski R et al. PGRP-S-deficient mice and neutrophil killing. *Blood* 2003;102. PMID:12649138. https://pubmed.ncbi.nlm.nih.gov/12649138/
19. Chen, Putnik, Li et al. PGLYRP1-mediated intracellular peptidoglycan detection promotes intestinal mucosal protection. *Nat Commun* 2025;16:1864. https://doi.org/10.1038/s41467-025-57126-9
20. 2004 study of PGRP-L-deficient mice that also discusses the PGRP-S null. https://pmc.ncbi.nlm.nih.gov/articles/PMC515053
21. Rickert et al. A dual role for PGLYRP1 in host defense and immune regulation during *B. pertussis* infection. *eLife* RP108947 (preprint 2025; version of record 2026). https://elifesciences.org/articles/108947
22. Pglyrp-regulated gut microflora and colitis in mice. https://pmc.ncbi.nlm.nih.gov/articles/PMC4699708
23. Sashchenko LP et al. Tag7 forms a cytotoxic complex with Hsp70. *J Biol Chem* 2004;279:2117–24. PMID:14585845. https://doi.org/10.1074/jbc.M307513200
24. Yashin DV et al. Tag7 (PGLYRP1) in complex with Hsp70 induces alternative cytotoxic processes via TNFR1. *J Biol Chem* 2015;290:21724–31. PMID:26183779. https://pmc.ncbi.nlm.nih.gov/articles/PMC4571894
25. A 12-mer Peptide of Tag7 (PGLYRP1) Forms a Cytotoxic Complex with Hsp70 and Inhibits TNF-Alpha Induced Cell Death. *Cells* 2020;9:488. https://pmc.ncbi.nlm.nih.gov/articles/PMC7072780
26. Dukhanina EA et al. A chemoattractant complex of Tag7 with Mts1. *Cell Cycle* 2015;14:3635–43. PMID:26654597. https://pmc.ncbi.nlm.nih.gov/articles/PMC4825719
27. Sharapova TN et al. Tag7-Mts1 complex induces lymphocytes migration via CCR5 and CXCR3. *Acta Naturae* 2018;10:115–20. PMID:30713770. https://pubmed.ncbi.nlm.nih.gov/30713770/
28. Schnell A et al. Targeting PGLYRP1 promotes antitumor immunity while inhibiting autoimmune neuroinflammation. *Nat Immunol* 2023;24:1908–20. https://www.nature.com/articles/s41590-023-01645-4
29. Dallas Heart Study analysis of PGLYRP-1 and atherosclerosis. *Atherosclerosis* 2009. Seen in a search extract only; direct URL not confirmed.

**Database sources:** UniProt O75594 (entry version 193, 4 November 2026), https://www.uniprot.org/uniprotkb/O75594; PANTHER 19.0 family PTHR11022, from the repository's derived phylogeny file.

## Citations

1. https://doi.org/10.1074/jbc.M307758200
2. https://pmc.ncbi.nlm.nih.gov/articles/PMC4319313
3. https://www.rcsb.org/structure/1YCK
4. https://doi.org/10.1074/jbc.M511631200
5. https://genomebiology.biomedcentral.com/articles/10.1186/gb-2006-7-8-232
6. https://doi.org/10.1038/nrmicro1620
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC21464
8. https://doi.org/10.1074/jbc.M105566200
9. https://pmc.ncbi.nlm.nih.gov/articles/PMC1334652
10. https://research-portal.uu.nl/en/publications/selective-recognition-of-synthetic-lysine-and-meso-diaminopimelic/
11. https://pmc.ncbi.nlm.nih.gov/articles/PMC2242522
12. https://doi.org/10.4049/jimmunol.178.5.3116
13. https://pmc.ncbi.nlm.nih.gov/articles/PMC1895263
14. https://pmc.ncbi.nlm.nih.gov/articles/PMC1885576
15. https://pmc.ncbi.nlm.nih.gov/articles/PMC3176504
16. https://pmc.ncbi.nlm.nih.gov/articles/PMC4102600
17. https://pmc.ncbi.nlm.nih.gov/articles/PMC7005000
18. https://www.nature.com/articles/s41598-020-79811-z
19. https://pmc.ncbi.nlm.nih.gov/articles/PMC9144885
20. https://pubmed.ncbi.nlm.nih.gov/12649138/
21. https://doi.org/10.1038/s41467-025-57126-9
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC515053
23. https://elifesciences.org/articles/108947
24. https://pmc.ncbi.nlm.nih.gov/articles/PMC4699708
25. https://doi.org/10.1074/jbc.M307513200
26. https://pmc.ncbi.nlm.nih.gov/articles/PMC4571894
27. https://pmc.ncbi.nlm.nih.gov/articles/PMC7072780
28. https://pmc.ncbi.nlm.nih.gov/articles/PMC4825719
29. https://pubmed.ncbi.nlm.nih.gov/30713770/
30. https://www.nature.com/articles/s41590-023-01645-4
31. https://www.uniprot.org/uniprotkb/O75594
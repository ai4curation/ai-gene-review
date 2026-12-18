---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T04:09:12.866055'
end_time: '2026-12-05T05:56:37.152353'
duration_seconds: 6444.29
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: SYCP3
  gene_symbol: SYCP3
  uniprot_accession: Q8IZU3
  protein_description: 'RecName: Full=Synaptonemal complex protein 3; Short=SCP-3;'
  gene_info: Name=SYCP3; Synonyms=SCP3;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the XLR/SYCP3 family. .
  protein_domains: XLR/SYCP3. (IPR051443); XLR/SYCP3/FAM9_dom. (IPR006888); Cor1 (PF04803)
provider_config:
  timeout: 3600
  max_retries: 3
  parameters:
    allowed_domains: []
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
    save_artifacts: true
    artifact_max_bytes: 5242880
citation_count: 36
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: SYCP3-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: SYCP3-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: SYCP3-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: SYCP3-deep-research-openscientist_artifacts/provenance_plot_7.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q8IZU3
- **Protein Description:** RecName: Full=Synaptonemal complex protein 3; Short=SCP-3;
- **Gene Information:** Name=SYCP3; Synonyms=SCP3;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the XLR/SYCP3 family. .
- **Key Domains:** XLR/SYCP3. (IPR051443); XLR/SYCP3/FAM9_dom. (IPR006888); Cor1 (PF04803)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "SYCP3" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'SYCP3' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **SYCP3** (gene ID: SYCP3, UniProt: Q8IZU3) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# SYCP3 (Q8IZU3, human): a fixed-length DNA-bridging rod that builds the meiotic chromosome axis

## Summary

Human SYCP3 is a structural protein with a single biochemical activity: sequence-non-specific double-stranded DNA binding, carried out by two short basic motifs displayed on a long self-assembling helical rod. It is not an enzyme, not a transporter and not a signalling molecule. It works inside the nucleus of prophase I germ cells, on chromatin, where it is the main determinant of the axial element and lateral element of the synaptonemal complex. Its mechanism is geometric. A rigid rod of defined length holds two DNA duplexes a fixed distance apart, and head-to-tail polymerisation of those rods turns that local bridge into a continuous chromosome axis that organises chromatin into a loop array.

I verified the target identity computationally before any literature was used, as the research question required. UniProt Q8IZU3 returns SYCP3_HUMAN, "Synaptonemal complex protein 3", short name SCP-3, gene SYCP3 with synonym SCP3, organism *Homo sapiens*, 236 residues, 27,729 Da, chromosome 12q23, Ensembl ENSG00000139351, family XLR/SYCP3 with Pfam PF04803 (Cor1) and InterPro IPR006888/IPR051443. This matches the supplied identity on symbol, description, organism and domain. A UniProt query for `xref:pfam-PF04803` restricted to human returns exactly three proteins: SYCP3, FAM9B and FAM9C. There is no competing human gene with this symbol, and every paper retrieved for "SYCP3" describes the synaptonemal complex protein. The gene symbol is not ambiguous. One naming point matters when reading the older literature: SYCP3, SCP3 and COR1 are the same protein, and the rodent work from the 1990s uses the latter two names.

The most direct new evidence in this report comes from measuring the deposited structure rather than quoting it. Geometric analysis of the eight chains in PDB 4CPC shows two discrete 2:2 antiparallel tetramers, each a near-straight helical rod 21.8 nm long (rise 1.49 Å per residue, deviation from a straight line 3.5-5.2 Å RMS over 20 nm). The antiparallel register places two copies of the KRKR motif at residues 88-91 at each pole of the rod, 19 nm apart, and places two disordered 1-65 tails, each carrying the KRRKKR patch at 52-57, at each pole as well. Evolution reinforces this: the coiled-coil core 66-223 is 14.7 to 17.7 percentage points more conserved than the N-terminal tail across cow, hamster, rat and mouse, and KRKR 88-91 is invariant. Expression is the tightest of the eight synaptonemal complex genes, with a Human Protein Atlas tissue specificity score of 110 and a single-cell peak of 1019.5 nCPM in early primary spermatocytes, exactly the stage at which axial elements are built.

{{figure:plot_7.png|caption=Consolidated model of SYCP3. A, domain architecture of the 236-residue protein, with the coiled coil 66-223, the two 100% basic motifs KRRKKR 52-57 and KRKR 88-91, the terminal self-association segments 69-74 and 231-236, and the three annotated phosphoserines. B, Needleman-Wunsch identity to human, partitioned into the helical core and the N-terminal tail. C, Human Protein Atlas RNA tissue specificity score for SYCP3 against other synaptonemal complex proteins and GAPDH. D, the measured mechanism: a 21.8 nm antiparallel 2:2 tetramer with a sequence-non-specific DNA grip at each pole, 19 nm apart, capturing two chromatin loop bases.}}

## Key findings

### <i class="fa-solid fa-circle-check"></i> Identity verified, and the architecture predicts the function

UniProt Q8IZU3 is human SYCP3, 236 residues, with these annotated features: a disordered region 1-40, a coiled coil 66-223, DNA-interaction regions 52-57 and 88-91, oligomerisation and fibre-formation regions 69-74 and 231-236, an NLS motif at 88-91, and phosphoserines at S36, S38 and S59. A single PDB entry exists, 4CPC (X-ray, 2.24 Å, chains A to H, residues 66-230).

My own composition analysis of the sequence shows the charge is concentrated, not spread. Region 52-57 is KRRKKR, 100% Lys or Arg, net +6. Region 88-91 is KRKR, 100% Lys or Arg, net +4. The coiled coil 66-223 by contrast is close to neutral (15.8% K/R, 13.9% D/E, net +3) and the N-terminal 1-40 is net −1. Overall the protein is 17.8% K+R. Hydrophobicity autocorrelation across residues 66-223 gives local maxima at lag 7 (r = +0.18) and lag 11 (r = +0.22), with troughs at lags 9, 12, 16 and 20. That pattern is the signature of a coiled coil built from heptad repeats with hendecad insertions, which long rigid rods use to limit supercoiling of the bundle. There are no catalytic residues and no nucleotide-binding fold.

The architecture alone predicts a purely structural, DNA-tethering function: a long helical strut carrying two very basic non-specific DNA grips, plus short terminal segments dedicated to head-to-tail polymerisation.

{{figure:plot_1.png|caption=Sequence architecture of human SYCP3. Sliding-window net charge isolates two sharp basic spikes at 52-57 and 88-91 against a near-neutral coiled-coil body; hydrophobicity autocorrelation over 66-223 peaks at lag 11 with a secondary peak at lag 7, the pattern expected for a heptad coiled coil carrying hendecad insertions.}}

### <i class="fa-solid fa-circle-check"></i> The crystal structure is a 21.8 nm ruler with a DNA grip at each end

I measured the geometry directly from the coordinates of 4CPC rather than taking it from the text of the paper that determined it.

Each chain models a near-continuous single alpha helix over residues 70-224. Along its first principal axis each chain spans 204-224 Å, with first-component variance explained 0.993-0.997 and RMS deviation from a straight line of 3.5-5.2 Å. The rise is 213.7 Å over 143 residues, 1.49 Å per residue, the canonical alpha-helical value. There is effectively no kink over 20 nm.

Interchain CA-CA contacts below 10 Å partition the asymmetric unit into two discrete tetramers, ABCD and EFGH, with within-tetramer contact counts of 194-263 and cross-tetramer counts of at most 119. Within ABCD, the angles between N-to-C chain axes are A-B 177.1°, A-D 174.6°, B-C 174.7°, C-D 177.9°, and B-D 6.1°. That is a 2:2 antiparallel bundle with A and C running one way and B and D the other. EFGH is identical (E-F 177.1°, E-H 174.5°, F-G 175.2°, G-H 178.1°, F-H 6.2°). The assembled rod measures 218.4 Å, 21.8 nm.

The antiparallel register is what makes the protein useful. The KRKR motif at 88-91 sits at +94.6 Å and +93.0 Å in chains A and C, and at −96.0 Å and −94.5 Å in chains B and D. Two copies of the DNA grip are presented at each pole, 190 Å apart. The modelled N-termini follow the same two-up two-down pattern (A res81 at +107.6, C res78 at +109.4, B res81 at −109.0, D res81 at −107.3), so two disordered 1-65 tails, each carrying KRRKKR at 52-57, also emerge at each end. Each pole therefore presents four basic elements, giving roughly +20 of formal charge. Net charge summed in 10 Å axial slices is +0.149 per residue in the outer 30 Å at each end against +0.009 per residue across the central 431 residues, a 16-fold local difference.

This matches the published biophysics for the same protein. SYCP3 forms a highly elongated helical tetramer of 20 nm length with N-terminal sequences extending from each end that bind double-stranded DNA, enabling it to link distant sites along the sister chromatid ([PMID: 24950965](https://pubmed.ncbi.nlm.nih.gov/24950965/)). Single-molecule optical tweezers combined with fluorescence microscopy and microfluidics gave direct visual evidence for this mechanism of SYCP3-mediated chromosome organisation ([PMID: 28287952](https://pubmed.ncbi.nlm.nih.gov/28287952/)). Cryo-electron tomography and atomic force microscopy of the fibre showed that interaction between SYCP3 molecules is driven by the intrinsically disordered tails with no contact between the helical cores, giving a flexible fibre assembly that engages in extensive interactions with DNA ([PMID: 31615332](https://pubmed.ncbi.nlm.nih.gov/31615332/)). Mutating either 69-74 or 231-236 abolishes fibre formation; mutating 52-57 together with 88-91 abolishes DNA binding.

A single tetramer can therefore hold two DNA duplexes at a fixed 19 nm separation without reading any base. The rod length between grips is the functional variable. Because the disordered tails that polymerise the fibre emerge at the same poles as the grips, DNA capture and end-to-end polymerisation are colocalised on the same two faces.

{{figure:plot_5.png|caption=Chain trajectories in PDB 4CPC projected onto the tetramer axis, with the KRKR 88-91 motif marked as circles, above the net charge per 10 Å axial slice. Chains A and C run one way and B and D the other, so the DNA motif appears at both poles; basic charge concentrates in the outer 30 Å at each end.}}

### <i class="fa-solid fa-circle-xmark"></i> DNA engagement is by discrete motifs, not a general polycationic surface

This is a negative result that constrains the mechanism. Testing whether Lys and Arg as a class are displaced toward the poles of the rod, the median axial distance from the tetramer centre is 61.3 Å for the 100 K/R residues against 51.2 Å for the other 472 residues in tetramer ABCD (Mann-Whitney U = 26260, p = 0.076, rank-biserial r = +0.113), and 61.2 Å against 52.3 Å in tetramer EFGH (U = 26273, p = 0.13, r = +0.097). Asp and Glu show no displacement in either tetramer (p = 0.52 and p = 0.50, r = −0.046 and −0.048). The direction agrees between the two tetramers but neither reaches p < 0.05, and the effect size is small.

The rod is not a uniformly cationic filament that would coat DNA along its length. The crystallised core is close to charge neutral overall, with 100 basic and 75 acidic residues spread over 21.8 nm. The strong end signal in the slice analysis comes from KRKR 88-91 and its immediate flank. DNA contact is made by two short, discrete, invariant basic motifs, both duplicated at each pole by the antiparallel 2:2 geometry. This explains why mutations in the terminal self-association regions change fibre assembly rather than DNA affinity: the grips and the polymerisation surfaces are separable elements that happen to sit at the same end.

{{figure:plot_6.png|caption=Cumulative distributions of axial distance from the rod centre for basic residues, acidic residues and all residues, in both independent tetramers of 4CPC. Basic residues are only modestly shifted outward (p = 0.076 and 0.13) and acidic residues not at all, so the end charge comes from discrete motifs and not a bulk gradient.}}

### <i class="fa-solid fa-circle-check"></i> Evolution conserves the rod and the charge of the grips, and lets the tail drift

Global Needleman-Wunsch alignment (BLOSUM62, gap open −11, extend −1) of all reviewed SYCP3 orthologs against human Q8IZU3, partitioned by functional region:

| Species | UniProt | Full protein | Core 66-223 | N-term 1-65 | Core minus tail |
|---|---|---|---|---|---|
| *Macaca fascicularis* | Q4R764 | 98.7% | 99.4% | 96.9% | +2.5 |
| *Bos taurus* | Q3T0E2 | 77.1% | 85.4% | 67.7% | +17.7 |
| *Mesocricetus auratus* | Q60547 | 73.3% | 77.2% | 61.5% | +15.7 |
| *Rattus norvegicus* | Q63520 | 72.5% | 76.6% | 60.0% | +16.6 |
| *Mus musculus* | P70281 | 71.2% | 74.7% | 60.0% | +14.7 |

The coiled-coil core is 14.7 to 17.7 percentage points more conserved than the N-terminal region in every non-primate ortholog. The KRKR motif at 88-91 is 100% identical in mouse, hamster, cow and macaque and is KKKR in rat, a charge-preserving substitution. The 52-57 patch is KRRKKR in human and macaque, KHGKKR in rodents and KQGKKR in cow, so four of six positions are invariant and the substitutions keep a strongly basic patch (net +4 instead of +6).

Purifying selection has acted hardest on exactly what the structural model requires: the length and register of the rod that sets the 19 nm spacing, and the positive charge of the grips. The 52-57 patch is conserved as a charge feature rather than as a sequence, which is the expected signature of sequence-non-specific electrostatic DNA binding. The poorly conserved 1-65 tail is the disordered segment that mediates polymerisation, where length and charge matter more than identity.

The human Cor1 domain family (PF04803) contains only three reviewed members: SYCP3 (236 aa), FAM9B (186 aa) and FAM9C (166 aa). SYCP3 is the only one with a defined meiotic axis function, so no paralogue can compensate for its loss, which fits the severity of the knockout phenotype.

{{figure:plot_3.png|caption=Needleman-Wunsch identity of reviewed SYCP3 orthologs to human Q8IZU3, partitioned into the helical core 66-223 and the N-terminal 1-65 tail. The core is 14.7 to 17.7 percentage points more conserved in cow, hamster, rat and mouse.}}

{{figure:plot_2.png|caption=The human Cor1/XLR (PF04803) family contains only SYCP3, FAM9B and FAM9C, and the basic DNA-binding patches of SYCP3 are retained across orthologs as charge even where the sequence varies.}}

### <i class="fa-solid fa-circle-check"></i> Expression is confined to meiotic cells, more tightly than for any other SC protein

Human Protein Atlas consensus RNA data for ENSG00000139351 classify SYCP3 as "Tissue enriched", "Detected in single" tissue, with an RNA tissue specificity score of 110 and testis the only tissue reported, at 77.5 nTPM. The tissue expression cluster is "Cluster 57: Testis - Spermatogenesis" and the cell-type enrichment is "Testis - Spermatocytes". Benchmarked within the same database against the other axis and SC proteins:

| Gene | Specificity class | Score | Maximum tissue (nTPM) |
|---|---|---|---|
| SYCP3 | tissue enriched, single | 110 | testis 77.5 |
| SYCP1 | tissue enriched, single | 70 | testis 37.6 |
| HORMAD1 | tissue enriched | 17 | testis 110.1 |
| SYCE2 | tissue enriched | 8 | testis 25.3 |
| SYCP2 | group enriched | 4 | breast 13.0, testis 40.2 |
| REC8 | tissue enhanced | - | pituitary gland 64.9 |
| GAPDH | group enriched, all | 4 | skeletal muscle 25,843 |

Single-cell data give stage resolution: early primary spermatocytes 1019.5 nCPM, oocytes 389.9, late primary spermatocytes 291.7, differentiating spermatogonia 197.9, with the single-cell cluster assigned as "Cluster 64: Early primary spermatocytes - Meiotic recombination". Cancer expression is confined to testicular germ cell tumour at 29.3 pTPM.

The profile is itself a prediction of function. Transcript peaks in early primary spermatocytes, which is leptotene to zygotene, when axial elements are built, then falls by late primary spermatocytes. Expression in oocytes at 389.9 nCPM confirms the protein works in female meiosis, matching the oocyte aneuploidy phenotype. Detection in differentiating spermatogonia means transcription starts before meiotic entry, which fits the preleptotene SYCP3 aggregates seen in human oocytes ([PMID: 15235794](https://pubmed.ncbi.nlm.nih.gov/15235794/)). The confinement of somatic expression to testicular germ cell tumour, which are germ-cell derived, means that SYCP3 expression reported in other tumour types is de-repression of a normally silent germline gene.

<i class="fa-solid fa-triangle-exclamation"></i> HPA protein-level tissue data record SYCP3 as "Not detected", which is an antibody limitation rather than evidence of absence, since the overall HPA evidence class for this gene is "Evidence at protein level".

{{figure:plot_4.png|caption=Human Protein Atlas tissue and single-cell specificity for SYCP3 against other synaptonemal complex genes and GAPDH. SYCP3 has the highest tissue specificity score of the set (110) and its single-cell maximum falls in early primary spermatocytes.}}

### <i class="fa-solid fa-circle-check"></i> SYCP3 is the main determinant of axial and lateral element assembly, loaded by SYCP2 onto a cohesin core

Where SYCP3 acts is settled by genetics and super-resolution imaging. SCP3-deficient male mice fail to form axial/lateral elements and synaptonemal complexes, and the chromosomes in mutant spermatocytes do not synapse ([PMID: 10678170](https://pubmed.ncbi.nlm.nih.gov/10678170/)). In Sycp3-null meiocytes a cohesin-containing chromosomal core still forms, recruits recombination proteins and supports some synapsis, which identifies SCP3 as a main determinant of axial-element assembly and of its attachment to meiotic chromosomes, with SCP2 shaping the in vivo structure of the element ([PMID: 11463847](https://pubmed.ncbi.nlm.nih.gov/11463847/)). The loading order runs the other way from what the names suggest: in Sycp2 coiled-coil-deletion mice the mutant SYCP2 protein still localises to axial chromosomal cores in both spermatocytes and fetal oocytes but SYCP3 does not, so SYCP2 is the primary determinant required for incorporation of SYCP3 into the SC ([PMID: 16717126](https://pubmed.ncbi.nlm.nih.gov/16717126/)). Expansion STORM at 10-20 nm resolution shows that SYCP3 and the SYCP2 C terminus form a compact core around which cohesin complexes, HORMADs and the SYCP2 N terminus are arrayed ([PMID: 31444302](https://pubmed.ncbi.nlm.nih.gov/31444302/)).

UniProt records the subcellular location as nucleus, chromosome and chromosome centromere, with testis-specific tissue expression, consistent with all of the above.

### <i class="fa-solid fa-circle-check"></i> From the axis, SYCP3 receives PRDM9-marked hotspots and biases strand invasion toward DMC1

SYCP3 is part of the machinery that brings recombination hotspots from chromatin loops down to the axis. PRDM9-bound complexes associate with the meiotic cohesin REC8 and with the synaptonemal complex proteins SYCP3 and SYCP1, supporting a model in which PRDM9-bound hotspot DNA is brought to the chromosomal axis by the action of these proteins ([PMID: 27932493](https://pubmed.ncbi.nlm.nih.gov/27932493/)). EWSR1 is essential for promoting PRDM9-dependent histone methylation and normal meiotic progress, possibly by facilitating the link between PRDM9-bound hotspots and the nascent chromosome axis through its component cohesin pREC8 ([PMID: 33175657](https://pubmed.ncbi.nlm.nih.gov/33175657/)). FUS/TLS partially colocalises with PRDM9 on meiotic chromosome axes marked by SYCP3, interacts with PRDM9 and REC114, and coimmunoprecipitates with SPO11 ([PMID: 36967403](https://pubmed.ncbi.nlm.nih.gov/36967403/)). UniProt records the complex EWSR1-PRDM9-REC8-SYCP1-SYCP3, dependent on phosphorylated REC8 and on PRDM9 bound to hotspot DNA.

SYCP3 is also an active participant in partner choice at the receiving end. Purified SYCP3 significantly suppresses the RAD51-mediated but not the DMC1-mediated strand invasion reaction, by competing with HOP2-MND1, which activates both recombinases; a SYCP3 mutant defective in RAD51 binding fails to inhibit RAD51-mediated recombination in human cells ([PMID: 28745000](https://pubmed.ncbi.nlm.nih.gov/28745000/)). The reciprocal genetics agrees: the requirement for DMC1 and TRIP13, normally essential for recombination repair of meiotic double-strand breaks, is substantially bypassed in Sycp3 and Sycp2 mutant mice, and the bypass depends on RAD54, which promotes intersister recombination ([PMID: 21750255](https://pubmed.ncbi.nlm.nih.gov/21750255/)).

By holding back RAD51 while leaving DMC1 free, the axis pushes strand invasion toward the homologue instead of the sister chromatid. Removing the axis lets the cell fall back on the intersister route. Reduced crossovers and failed chiasmata in SYCP3-deficient meiosis follow directly from losing this bias.

### <i class="fa-solid fa-circle-check"></i> SYCP3 organises chromatin loops, bouquet exit, cohesin cores and centromere pairing

The same DNA-bridging act applied at different places and times accounts for a set of chromosome-scale phenotypes. In Sycp3-null spermatocytes the axial element is required for chromosome condensation, rapid exit from the bouquet stage and fine-tuning of homolog pairing ([PMID: 14657244](https://pubmed.ncbi.nlm.nih.gov/14657244/)). Chromosome painting in Sycp3-null males separates alignment from synapsis: homologous cores still align, and because alignment is between homologs it is likely mediated by chromatin-chromatin interactions rather than by the core components themselves, while attachment of a 2-Mb exogenous insert to the core becomes aberrant with multiple attachment points ([PMID: 15237206](https://pubmed.ncbi.nlm.nih.gov/15237206/)). In the absence of SYCP3, the cohesin cores associated with female meiotic chromosomes disassemble prematurely at diplotene, so SYCP3 maintains rather than establishes cohesin-core organisation during prophase I ([PMID: 15870106](https://pubmed.ncbi.nlm.nih.gov/15870106/)). SC components persist at centromeres after SC disassembly along the arms and are required for homologous centromere pairing, in a context where chromosome synapsis is not initiated at centromeres and centromeric regions are the last to pair ([PMID: 22761579](https://pubmed.ncbi.nlm.nih.gov/22761579/)). In the Mongolian gerbil, where X and Y do not synapse or recombine, SYCP3 forms a network occupying the Y and the distal X long arm from diplotene onward, and SYCP3 filaments connecting the two chromosomes persist into anaphase I ([PMID: 17983272](https://pubmed.ncbi.nlm.nih.gov/17983272/)).

### <i class="fa-solid fa-circle-check"></i> The axis is a signalling platform, and SYCP3 is what makes it work

Many axis components, including SYCP2, SYCP3, HORMAD1, HORMAD2, SMC3, STAG3 and REC8, are phosphorylated during prophase I, with HORMAD1 and SMC3 phosphorylated at an ATM/ATR consensus site and the phosphorylated forms localising preferentially to unsynapsed regions. BRCA1 and SYCP3 are required for normal levels of phosphorylation of HORMAD1 and HORMAD2 but not of SMC3, and reduced HORMAD1/2 phosphorylation is associated with impaired targeting of the MSUC (meiotic silencing of unsynapsed chromatin) machinery to unsynapsed chromosomes ([PMID: 22346761](https://pubmed.ncbi.nlm.nih.gov/22346761/)). HORMAD1 interacts with the axial element components SYCP2 and SYCP3 as well as with meiotic cohesins ([PMID: 32931493](https://pubmed.ncbi.nlm.nih.gov/32931493/)).

By building a compact core that holds HORMAD1 and HORMAD2 at the right density and geometry, SYCP3 lets ATR mark them as a readout of synapsis status. Phosphorylated HORMADs persist only where synapsis has failed, which is how the cell recognises unsynapsed chromatin, silences it, and triggers the pachytene checkpoint that kills Sycp3-null spermatocytes. SYCP3 carries three annotated phosphoserines of its own, S36, S38 and S59, all in or next to the disordered tail that drives polymerisation. That placement gives a plausible route for kinase control of fibre assembly, which has not been tested directly.

### <i class="fa-solid fa-circle-check"></i> SYCP3 is cleared at meiotic exit by the spermatoproteasome

PSMA8 (alpha4s) localises to the central region of the synaptonemal complex and is delocalised in synapsis-deficient mice. Psma8-deficient mice are proficient in meiotic homologous recombination, yet show altered proteostasis of meiotic proteins that interact with PSMA8 by proteomics, including SYCP3, SYCP1, CDK1 and TRIP13, and accumulate spermatocytes at metaphase I and II that either undergo apoptosis or give rise to aberrant round spermatids ([PMID: 31437213](https://pubmed.ncbi.nlm.nih.gov/31437213/)).

SYCP3 levels are set by regulated proteolysis as well as by assembly. The proteasome activity sits on the central region of the SC, next to the lateral elements it must eventually clear, which couples SC disassembly to prophase exit. Failure to clear SYCP3 does not block recombination, so this step acts after the DNA transactions are complete and is specific to structural dissolution of the axis.

### <i class="fa-scale-balanced"></i> Disease: a confirmed but low-frequency cause of human infertility

The phenotype is sexually dimorphic and matches the structural model. SCP3 is required for chiasmata formation and for the structural integrity of meiotic chromosomes, and altered chromosomal structure triggers nondisjunction, so Sycp3-null females are fertile but produce aneuploid oocytes whose karyotype is inherited by embryos that die in utero ([PMID: 12004129](https://pubmed.ncbi.nlm.nih.gov/12004129/)). Males are sterile from massive apoptosis in meiotic prophase ([PMID: 10678170](https://pubmed.ncbi.nlm.nih.gov/10678170/)).

In humans, 2 of 26 women with unexplained recurrent pregnancy loss carried heterozygous SYCP3 alterations absent from 150 fertile controls; the mutant proteins interact with their wild-type counterpart in vitro and inhibit normal fibre formation of SYCP3 when coexpressed, a dominant-negative mechanism ([PMID: 19110213](https://pubmed.ncbi.nlm.nih.gov/19110213/)). This is independent confirmation that polymerisation, and not mere presence of the protein, is the functional output. A rare heterozygous SYCP3 frameshift of possible clinical relevance was found when screening 1,112 men with idiopathic azoospermia or severe oligozoospermia ([PMID: 28801929](https://pubmed.ncbi.nlm.nih.gov/28801929/)). An NGS panel found missense variants in 16 of 174 men with abnormal sperm count against 0 of 67 normozoospermic men (p = 0.007), across a 9-gene panel that included SYCP3 ([PMID: 32242295](https://pubmed.ncbi.nlm.nih.gov/32242295/)). An azoospermic patient with a complex chromosomal rearrangement had a breakpoint mapping to SYCP3 ([PMID: 28045072](https://pubmed.ncbi.nlm.nih.gov/28045072/)).

<i class="fa-solid fa-circle-xmark"></i> Counter-evidence bounds the contribution. Sequencing all 9 exons of SYCP3 in 75 Turkish non-obstructive azoospermic men against 75 proven-fertile controls detected no mutations ([PMID: 22670862](https://pubmed.ncbi.nlm.nih.gov/22670862/)), and a 15-gene NGS panel applied to 25 patients with idiopathic oligozoospermia or NOA found no alterations in SYCP3 ([PMID: 32655042](https://pubmed.ncbi.nlm.nih.gov/32655042/)). In a mixed cohort, one heterozygous change in a conserved functional domain of SYCP3 was found in a recurrent-miscarriage patient and was absent from over 200 controls, while the changes seen in maturation-arrest patients were present at equal frequency in normozoospermic men and so are polymorphisms ([PMID: 21126912](https://pubmed.ncbi.nlm.nih.gov/21126912/)). SYCP3 is a confirmed disease gene for spermatogenic failure 4 and recurrent pregnancy loss 4, and it explains a small fraction of cases.

### <i class="fa-solid fa-lightbulb"></i> Ectopic SYCP3 in tumours reproduces the RAD51 restraint as a BRCA-like defect

SYCP3 is expressed in a range of primary tumours. Expressing it in mitotic cells inhibits the homologous recombination pathway mediated by RAD51, inducing hypersensitivity to DNA-damaging agents including a PARP inhibitor, and causing chromosomal instability; SYCP3 forms a complex with BRCA2 and inhibits its role in HR ([PMID: 22116401](https://pubmed.ncbi.nlm.nih.gov/22116401/)). Because the SC is required only for meiotic recombination, its constituent proteins are almost undetectable in normal somatic cells but can be expressed where the transcriptional machinery is deregulated ([PMID: 33382503](https://pubmed.ncbi.nlm.nih.gov/33382503/)).

This is the same biochemistry read out in the wrong cell type. SYCP3 normally restrains RAD51 so that meiotic breaks go to the homologue. In a tumour cell there is no homologue, so the restraint, now exerted through BRCA2, produces a BRCA-like HR defect with genomic instability and PARP-inhibitor sensitivity. It supports the meiotic mechanism from an independent direction: the RAD51-suppressing activity is intrinsic to the protein and does not need a meiotic context. Separate cancer observations, including SCP3 binding JAB1 and inducing EGF transcription to activate EGFR-AKT ([PMID: 34445562](https://pubmed.ncbi.nlm.nih.gov/34445562/)) and the correlation of SCP3 with VEGF-C and VEGF-D in 89 NSCLC patients with lymph node metastasis, where high SCP3 predicted worse overall survival (hazard ratio 1.86, P = 0.008) ([PMID: 28623914](https://pubmed.ncbi.nlm.nih.gov/28623914/)), are correlative and secondary to the structural DNA-binding function.

## Mechanistic model

SYCP3 has one activity and one geometry, and everything else follows from where and when that geometry is deployed.

```dot
digraph sycp3 {
  rankdir=TB;
  "SYCP3 monomer\n236 aa, coiled coil 66-223" -> "2:2 antiparallel tetramer\n21.8 nm rod (4CPC)";
  "2:2 antiparallel tetramer\n21.8 nm rod (4CPC)" -> "Two DNA grips per pole\nKRKR 88-91 + KRRKKR 52-57\n19 nm apart";
  "2:2 antiparallel tetramer\n21.8 nm rod (4CPC)" -> "Head-to-tail polymerisation\nvia disordered tails";
  "Two DNA grips per pole\nKRKR 88-91 + KRRKKR 52-57\n19 nm apart" -> "Lateral element fibre\non chromatin";
  "Head-to-tail polymerisation\nvia disordered tails" -> "Lateral element fibre\non chromatin";
  "Cohesin core\nREC8, RAD21L, SMC1b, SMC3, STAG3" -> "SYCP2 loading" -> "SYCP3 monomer\n236 aa, coiled coil 66-223";
  "Lateral element fibre\non chromatin" -> "Chromatin loop anchoring\nand bivalent compaction";
  "Lateral element fibre\non chromatin" -> "PRDM9 hotspot delivery\nvia EWSR1 + phospho-REC8";
  "Lateral element fibre\non chromatin" -> "RAD51 restraint\n(competes with HOP2-MND1)";
  "Lateral element fibre\non chromatin" -> "HORMAD1/2 phosphorylation\nATR, MSUC, pachytene checkpoint";
  "PRDM9 hotspot delivery\nvia EWSR1 + phospho-REC8" -> "SPO11/TOPOVIBL DSB";
  "SPO11/TOPOVIBL DSB" -> "DMC1 strand invasion\ntoward the homologue";
  "RAD51 restraint\n(competes with HOP2-MND1)" -> "DMC1 strand invasion\ntoward the homologue";
  "DMC1 strand invasion\ntoward the homologue" -> "Crossover and chiasma";
  "Chromatin loop anchoring\nand bivalent compaction" -> "Bouquet exit, cohesin core\nmaintained to diplotene";
  "Crossover and chiasma" -> "Accurate segregation at MI";
  "Bouquet exit, cohesin core\nmaintained to diplotene" -> "Accurate segregation at MI";
  "Lateral element fibre\non chromatin" -> "PSMA8 spermatoproteasome\nclearance at meiotic exit" [style=dashed];
}
```

The life cycle of the protein runs: transcription begins in differentiating spermatogonia; cohesins lay down the axis core; SYCP2 recruits SYCP3; SYCP3 polymerises into the axial element through leptotene and zygotene, peaking at 1019.5 nCPM in early primary spermatocytes; synapsis converts axial elements into lateral elements; the fibre is maintained through pachytene while recombination completes; cohesin cores are held to diplotene; SYCP3 is retained at centromeres after arm SC disassembly; and the spermatoproteasome clears it before the meiotic divisions.

What fails when SYCP3 is absent maps cleanly onto the model:

| Lost function | Observed consequence | Evidence |
|---|---|---|
| Axial element polymerisation | No AE/LE, no SC, no synapsis | [PMID: 10678170](https://pubmed.ncbi.nlm.nih.gov/10678170/) |
| Loop-base anchoring and compaction | Defective condensation, slow bouquet exit, aberrant loop attachment | [PMID: 14657244](https://pubmed.ncbi.nlm.nih.gov/14657244/), [PMID: 15237206](https://pubmed.ncbi.nlm.nih.gov/15237206/) |
| Cohesin-core maintenance | Premature core disassembly at diplotene in oocytes | [PMID: 15870106](https://pubmed.ncbi.nlm.nih.gov/15870106/) |
| RAD51 restraint | DMC1/TRIP13 requirement bypassed via RAD54 intersister repair | [PMID: 21750255](https://pubmed.ncbi.nlm.nih.gov/21750255/) |
| HORMAD platform | Reduced HORMAD1/2 phosphorylation, impaired MSUC targeting | [PMID: 22346761](https://pubmed.ncbi.nlm.nih.gov/22346761/) |
| Chiasma formation | Aneuploid oocytes, embryo death, recurrent pregnancy loss | [PMID: 12004129](https://pubmed.ncbi.nlm.nih.gov/12004129/), [PMID: 19110213](https://pubmed.ncbi.nlm.nih.gov/19110213/) |

## Evidence base

### Structure and biophysics

[PMID: 24950965](https://pubmed.ncbi.nlm.nih.gov/24950965/), *A molecular model for the role of SYCP3 in meiotic chromosome organisation*, determined the structure behind PDB 4CPC and states that human SYCP3 forms a highly elongated helical tetramer of 20 nm length, with N-terminal sequences extending from each end of the rod-like structure that bind double-stranded DNA, enabling SYCP3 to link distant sites along the sister chromatid. My independent measurement of the coordinates gives 21.8 nm and resolves the arrangement as 2:2 antiparallel with the KRKR motifs at both poles, which supplies the geometric reason the grips appear at both ends.

[PMID: 28287952](https://pubmed.ncbi.nlm.nih.gov/28287952/), *Single-molecule observation of DNA compaction by meiotic protein SYCP3*, used optical tweezers with fluorescence microscopy and microfluidics to provide direct visual evidence for the proposed mechanism of SYCP3-mediated chromosome organisation. This converts the static structure into a demonstrated activity on DNA.

[PMID: 31615332](https://pubmed.ncbi.nlm.nih.gov/31615332/), *Molecular architecture of the SYCP3 fibre and its interaction with DNA*, showed that interaction between SYCP3 molecules is driven by the intrinsically disordered tails with no contact between the helical cores, giving a flexible fibre assembly, and that the fibre engages in extensive interactions with DNA. This defines the polymerisation surface as the tail and confirms that the polymer itself binds DNA.

### Axis assembly genetics

[PMID: 10678170](https://pubmed.ncbi.nlm.nih.gov/10678170/) established that SCP3-deficient male mice fail to form axial/lateral elements and SCs and that chromosomes in the mutant spermatocytes do not synapse. [PMID: 11463847](https://pubmed.ncbi.nlm.nih.gov/11463847/) refined this by showing a cohesin core still assembles without SCP3, identifying SCP3 as a main determinant of axial-element assembly and of its attachment to meiotic chromosomes while SCP2 shapes the element. [PMID: 16717126](https://pubmed.ncbi.nlm.nih.gov/16717126/) fixed the loading hierarchy: mutant SYCP2 still localises to axial cores but SYCP3 does not, so SYCP2 is required for incorporation of SYCP3. [PMID: 31444302](https://pubmed.ncbi.nlm.nih.gov/31444302/) placed SYCP3 and the SYCP2 C terminus in a compact core with cohesins, HORMADs and the SYCP2 N terminus arrayed around it.

### Recombination pathway

[PMID: 27932493](https://pubmed.ncbi.nlm.nih.gov/27932493/) detected association of PRDM9-bound complexes with REC8, SYCP3 and SYCP1 and proposed the hotspot-to-axis tethering model. [PMID: 33175657](https://pubmed.ncbi.nlm.nih.gov/33175657/) gave the genetic test, showing EWSR1 is essential for PRDM9-dependent histone methylation and normal meiotic progress through linking hotspots to the axis via pREC8. [PMID: 36967403](https://pubmed.ncbi.nlm.nih.gov/36967403/) added FUS/TLS colocalising with PRDM9 on SYCP3-marked axes and interacting with REC114 and SPO11. [PMID: 28745000](https://pubmed.ncbi.nlm.nih.gov/28745000/) provided the biochemistry: SYCP3 suppresses RAD51-mediated but not DMC1-mediated strand invasion by competing with HOP2-MND1. [PMID: 21750255](https://pubmed.ncbi.nlm.nih.gov/21750255/) supplied the reciprocal genetics: the DMC1 and TRIP13 requirement is substantially bypassed in Sycp3 and Sycp2 mutants.

### Chromosome organisation

[PMID: 14657244](https://pubmed.ncbi.nlm.nih.gov/14657244/) concluded that the AE is required for chromosome condensation, rapid exit from the bouquet stage and fine-tuning of homolog pairing. [PMID: 15237206](https://pubmed.ncbi.nlm.nih.gov/15237206/) separated alignment from synapsis and noted that alignment between homologs is likely mediated by chromatin-chromatin interactions rather than by the core components. [PMID: 15870106](https://pubmed.ncbi.nlm.nih.gov/15870106/) showed cohesin cores disassemble prematurely at diplotene without SYCP3. [PMID: 22761579](https://pubmed.ncbi.nlm.nih.gov/22761579/) covered centromere pairing after arm SC disassembly. [PMID: 17983272](https://pubmed.ncbi.nlm.nih.gov/17983272/) described the SYCP3 network linking achiasmate X and Y in the Mongolian gerbil. [PMID: 15235794](https://pubmed.ncbi.nlm.nih.gov/15235794/) reported SYCP3 aggregates appearing in the preleptotene human oocyte nucleus before SYCP1.

### Checkpoint, silencing and turnover

[PMID: 22346761](https://pubmed.ncbi.nlm.nih.gov/22346761/) showed BRCA1 and SYCP3 are required for normal HORMAD1 and HORMAD2 phosphorylation but not SMC3, and linked reduced phosphorylation to impaired MSUC targeting. [PMID: 32931493](https://pubmed.ncbi.nlm.nih.gov/32931493/) demonstrated HORMAD1 interaction with SYCP2, SYCP3 and meiotic cohesins. [PMID: 31437213](https://pubmed.ncbi.nlm.nih.gov/31437213/) identified SYCP3 among PSMA8-interacting proteins whose proteostasis is altered in Psma8 nulls, which are recombination-proficient but arrest at metaphase I/II.

### Disease and context

[PMID: 12004129](https://pubmed.ncbi.nlm.nih.gov/12004129/), [PMID: 19110213](https://pubmed.ncbi.nlm.nih.gov/19110213/), [PMID: 28801929](https://pubmed.ncbi.nlm.nih.gov/28801929/), [PMID: 32242295](https://pubmed.ncbi.nlm.nih.gov/32242295/) and [PMID: 28045072](https://pubmed.ncbi.nlm.nih.gov/28045072/) support a disease role; [PMID: 22670862](https://pubmed.ncbi.nlm.nih.gov/22670862/), [PMID: 32655042](https://pubmed.ncbi.nlm.nih.gov/32655042/) and [PMID: 21126912](https://pubmed.ncbi.nlm.nih.gov/21126912/) bound its frequency. [PMID: 22116401](https://pubmed.ncbi.nlm.nih.gov/22116401/) and [PMID: 33382503](https://pubmed.ncbi.nlm.nih.gov/33382503/) cover ectopic somatic expression. [PMID: 42059593](https://pubmed.ncbi.nlm.nih.gov/42059593/) defines the archetypal SC as two lateral elements (SYCP2 and SYCP3), a central element (SYCE1/2/3, SIX6OS1, TEX12) and transverse filaments (SYCP1), and states that although the tripartite organisation is evolutionarily conserved, the constituent proteins show little to no sequence homology across species. [PMID: 42097814](https://pubmed.ncbi.nlm.nih.gov/42097814/) describes the SC reorganising chromosomes into a stem-loop structure and acting as a recruitment platform. [PMID: 34006126](https://pubmed.ncbi.nlm.nih.gov/34006126/) places SYCP2-3 in an ancient family with Red1, Rec10 and ASY3-4, which explains why architecture is conserved where sequence is not.

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> The crystallised construct covers residues 70-224, so the 1-65 tail that carries KRRKKR and mediates polymerisation is absent from the coordinates. Placing the tails at the poles is inferred from where the modelled N-termini sit. That inference is sound for direction but gives no information about the tail's conformation or about the geometry of the DNA complex.

<i class="fa-solid fa-triangle-exclamation"></i> There is no structure of SYCP3 bound to DNA. The 19 nm grip spacing is a property of the apo rod, and the actual path of the duplex is unmeasured. Whether the two poles bind two different duplexes or two points on the same loop is open.

<i class="fa-solid fa-triangle-exclamation"></i> The two tetramers in 4CPC are two copies in one crystal, not two independent biological observations, which is why I report their statistics separately rather than pooling them. Crystal packing could in principle influence the rod's straightness. The agreement between the two tetramers and the independently measured 20 nm filament repeat argue against that, but do not exclude it.

<i class="fa-solid fa-triangle-exclamation"></i> Most in vivo genetics is mouse. The human evidence is biochemical, structural, expression-based and clinical-genetic. The human heterozygous SYCP3 alleles reported in azoospermia and recurrent pregnancy loss are rare, and the dominant-negative mechanism rests on a heterologous coexpression assay rather than on patient tissue.

<i class="fa-solid fa-triangle-exclamation"></i> The HPA comparison uses HPA's own summary metrics because per-tissue nTPM vectors were not retrievable from the available endpoints, so I could not compute an independent tau specificity index. The scores are comparable across genes within that database but are not a statistic I derived. HPA protein-level data record SYCP3 as "Not detected", an antibody limitation.

<i class="fa-solid fa-circle-question"></i> The functional consequence of SYCP3 phosphorylation at S36, S38 and S59 has not been tested. All three sit in or adjacent to the disordered polymerisation tail, which makes kinase control of fibre assembly plausible and untested.

<i class="fa-solid fa-circle-question"></i> FAM9B and FAM9C, the only other human Cor1-domain proteins, have no assigned mechanism. Whether they share the DNA-bridging activity is unknown.

<i class="fa-solid fa-triangle-exclamation"></i> No experimental dataset was supplied for this investigation. All quantitative results here come from public structural, sequence and expression resources that I analysed independently.

## Proposed follow-up experiments

<i class="fa-solid fa-flask"></i> **Change the ruler and read the loops.** Insert or delete heptads within the coiled coil to make SYCP3 variants with rods shorter and longer than 21.8 nm, knock them into mouse as the only allele, and measure chromatin loop size and axis length by Hi-C and expansion microscopy. If loop size scales with rod length, the geometric mechanism is established. This is the single most direct test of the model.

<i class="fa-solid fa-microscope"></i> **Solve the DNA complex.** Cryo-EM of the SYCP3 filament bound to DNA would settle whether the two poles grip two separate duplexes or two points on one loop, and whether the 19 nm spacing is preserved in the polymer or is reset by the geometry of head-to-tail stacking.

<i class="fa-solid fa-dna"></i> **Separate the two grips.** Mutate KRKR 88-91 and KRRKKR 52-57 independently in mouse. The structure predicts different outcomes: the ordered motif should affect the fixed-spacing anchor, while the tail motif, which also carries the polymerisation surface, should affect fibre continuity and DNA avidity together.

<i class="fa-solid fa-flask"></i> **Test the phosphoswitch.** Make S36A/S38A/S59A and the corresponding phosphomimetic S36D/S38D/S59D proteins and assay fibre formation and DNA compaction in vitro, then in cells. A difference would identify the kinase input that times assembly and disassembly, which currently has no mechanism beyond the PSMA8 clearance step.

<i class="fa-solid fa-vial"></i> **Map the RAD51 restraint onto the rod.** The SYCP3 mutant that fails to bind RAD51 ([PMID: 28745000](https://pubmed.ncbi.nlm.nih.gov/28745000/)) should be positioned on the 4CPC coordinates. If the RAD51 interface is on the rod body rather than the poles, the DNA-anchoring and recombinase-restraining activities are separable, which is testable by making a DNA-binding-dead, RAD51-binding-competent allele.

<i class="fa-solid fa-magnifying-glass"></i> **Characterise FAM9B and FAM9C.** Determine whether either forms elongated oligomers and binds DNA. They are the only other human Cor1 proteins and would show whether the bridging architecture is specific to meiosis or is a general property of the domain.


## Artifacts

- [OpenScientist final report](SYCP3-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](SYCP3-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](SYCP3-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](SYCP3-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](SYCP3-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](SYCP3-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](SYCP3-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](SYCP3-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](SYCP3-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](SYCP3-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](SYCP3-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](SYCP3-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](SYCP3-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](SYCP3-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](SYCP3-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](SYCP3-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](SYCP3-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Citations

1. PMID:24950965
2. PMID:28287952
3. PMID:31615332
4. PMID:15235794
5. PMID:10678170
6. PMID:11463847
7. PMID:16717126
8. PMID:31444302
9. PMID:27932493
10. PMID:33175657
11. PMID:36967403
12. PMID:28745000
13. PMID:21750255
14. PMID:14657244
15. PMID:15237206
16. PMID:15870106
17. PMID:22761579
18. PMID:17983272
19. PMID:22346761
20. PMID:32931493
21. PMID:31437213
22. PMID:12004129
23. PMID:19110213
24. PMID:28801929
25. PMID:32242295
26. PMID:28045072
27. PMID:22670862
28. PMID:32655042
29. PMID:21126912
30. PMID:22116401
31. PMID:33382503
32. PMID:34445562
33. PMID:28623914
34. PMID:42059593
35. PMID:42097814
36. PMID:34006126
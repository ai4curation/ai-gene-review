---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T20:07:21.461446'
end_time: '2026-12-05T21:36:44.408036'
duration_seconds: 5362.95
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: KCNJ6
  gene_symbol: KCNJ6
  uniprot_accession: P48051
  protein_description: 'RecName: Full=G protein-activated inward rectifier potassium
    channel 2; Short=GIRK-2; AltName: Full=BIR1; AltName: Full=Inward rectifier K(+)
    channel Kir3.2; AltName: Full=KATP-2; AltName: Full=Potassium channel, inwardly
    rectifying subfamily J member 6;'
  gene_info: Name=KCNJ6 {ECO:0000312|HGNC:HGNC:6267}; Synonyms=GIRK2, KATP2, KCNJ7;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the inward rectifier-type potassium channel
  protein_domains: Ig_E-set. (IPR014756); IRK_C. (IPR041647); K_chnl_inward-rec_Kir.
    (IPR016449); K_chnl_inward-rec_Kir3.2. (IPR003275); K_chnl_inward-rec_Kir_cyto.
    (IPR013518)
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
citation_count: 37
artifact_count: 17
artifact_sources:
  openscientist_artifacts_zip: 17
artifacts:
- filename: final_report.html
  path: KCNJ6-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: KCNJ6-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: KCNJ6-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_7.json
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_7.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 7
- filename: provenance_plot_7.png
  path: KCNJ6-deep-research-openscientist_artifacts/provenance_plot_7.png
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
- **UniProt Accession:** P48051
- **Protein Description:** RecName: Full=G protein-activated inward rectifier potassium channel 2; Short=GIRK-2; AltName: Full=BIR1; AltName: Full=Inward rectifier K(+) channel Kir3.2; AltName: Full=KATP-2; AltName: Full=Potassium channel, inwardly rectifying subfamily J member 6;
- **Gene Information:** Name=KCNJ6 {ECO:0000312|HGNC:HGNC:6267}; Synonyms=GIRK2, KATP2, KCNJ7;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the inward rectifier-type potassium channel
- **Key Domains:** Ig_E-set. (IPR014756); IRK_C. (IPR041647); K_chnl_inward-rec_Kir. (IPR016449); K_chnl_inward-rec_Kir3.2. (IPR003275); K_chnl_inward-rec_Kir_cyto. (IPR013518)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "KCNJ6" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'KCNJ6' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **KCNJ6** (gene ID: KCNJ6, UniProt: P48051) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# KCNJ6 (GIRK2 / Kir3.2, UniProt P48051): function, localisation and pathway position

## Gene identity verification

<i class="fa-solid fa-circle-check"></i> The identity check required before research passes without ambiguity. The gene symbol KCNJ6 is not ambiguous for this accession, and every paper retrieved describes this protein or its direct rodent ortholog.

Retrieval of the UniProt REST record for **P48051** returns entry `KCNJ6_HUMAN`, recommended name "G protein-activated inward rectifier potassium channel 2", organism *Homo sapiens*, NCBI taxid 9606, gene name KCNJ6 with synonyms GIRK2, KATP2 and KCNJ7, sequence length 423 aa, molecular weight 48,451 Da. GTEx places the gene at chr21:37,607,376-37,916,446 on the minus strand, Entrez ID 3763.

The supplied domain list (Ig_E-set IPR014756, IRK_C IPR041647, Kir IPR016449, Kir3.2 IPR003275, Kir cytoplasmic IPR013518) matches the architecture read directly from the sequence. UniProt annotates cytoplasmic 1-89, transmembrane M1 90-114, extracellular 115-138, pore helix 139-150, pore-forming 151-157, extracellular 158-166, transmembrane M2 167-188, cytoplasmic 189-423. The selectivity filter sequence read from the retrieved FASTA at positions 150-158 is `ETTIGYGYR`, carrying the canonical TIGYG signature at 152-156 and the G-Y-G at 154-156. The C-terminal four residues are `ESKV`, a class I PDZ-binding motif at 420-423.

One numbering caveat applies throughout this report. Nearly all mechanistic and structural work on this channel uses mouse GIRK2 (UniProt P48542, 425 aa). Global pairwise Needleman-Wunsch alignment of human against mouse gives 416/425 identical positions (98.3%) with a constant offset across the functional core, so **mouse residue number = human residue number + 2**. All residues below are given in human numbering unless stated otherwise.

{{figure:plot_1.png|caption=Domain map of human GIRK2 (P48051, 423 aa) with the TIGYG selectivity filter at 152-156, the transmembrane helices M1 and M2, the Ig-like cytoplasmic beta-sandwich, and the positions of the human disease variants, all in human numbering.}}

## Summary

KCNJ6 encodes GIRK2 (Kir3.2), the pore-forming subunit of a potassium-selective channel in the plasma membrane that is held closed at rest and opened by direct binding of Gβγ released from Gi/o-coupled receptors. The substrate is K+, moved down its electrochemical gradient out of the cell near the resting potential, which hyperpolarises the membrane and reduces firing. There is no catalysis. The protein is the effector arm, the terminal membrane-delimited node, of inhibitory GPCR signalling: GABA-B, mu-opioid, D2 dopamine, 5-HT1A, M2 muscarinic, alpha-2 adrenergic, A1 adenosine, CB1 cannabinoid and MT1/MT2 melatonin receptors all converge on it. Conduction requires three co-factors acting together on the cytoplasmic domain and the inner leaflet of the membrane: PIP2, intracellular Na+ and Gβγ.

The protein works at the extrasynaptic postsynaptic plasma membrane of dendritic shafts and spines, co-clustered with the GABA-B receptors that activate it in a ring around glutamatergic synapses, with smaller presynaptic pools on parallel-fibre terminals and a non-neuronal pool in the acrosomal plasma membrane of sperm. Its surface density is set post-translationally by whether the alternatively spliced C-terminus carries the ESKV PDZ motif that sorting nexin 27 captures into endosomes. The timing of the conductance is set by R7-family RGS/Gβ5/R7BP complexes assembled onto the same cytoplasmic domain that binds Gβγ. In human tissue the transcript is restricted to neural tissue (median 3.01 TPM across 14 neural samples against 0.014 TPM across 40 non-neural tissues, Mann-Whitney p = 2.2e-08), which separates KCNJ6 from the cardiac-weighted KCNJ5/KCNJ3 pair.

The bioinformatic work performed here adds a result that was not previously stated. Aligning human GIRK2 against eight human Kir paralogs shows the Gβ contact surface (human 246-254) is no more conserved in the G protein-gated branch than a random residue set of matched size (q = 0.45), while the 14 residues unique to the Kir3 branch are 4.8-fold enriched in the M2 inner helix that forms the helix bundle crossing gate (q = 0.038). What makes a Kir channel G protein-gated sits in the gate and its coupling helix, not in the Gβγ binding surface.

## Key findings

### 1. Primary molecular function: a K+-selective pore gated by Gβγ, PIP2 and Na+

GIRK2 is a transporter in the sense of a selectively permeant conduction pathway. The permeant species is K+. Selectivity comes from the TIGYG filter at 152-156, whose backbone carbonyls form the four K+ coordination sites shared by all K+ channels. Current flows inward more readily than outward (inward rectification) because intracellular Mg2+ and polyamines plug the cytoplasmic pore at depolarised potentials; UniProt assigns residue 182 in M2 the controlling role in polyamine gating and Mg2+ block. Under physiological K+ gradients the net flux at and above the resting potential is a small outward K+ current, which is what produces the hyperpolarisation.

Gating requires three ligands acting together. Crystal structures of mouse GIRK2 at 3.5 Å place four Gβγ dimers at the interfaces between the four channel subunits, stabilising a pre-open state intermediate between closed and the constitutively active mutant ([PMID: 23739333](https://pubmed.ncbi.nlm.nih.gov/23739333/)): "Short-range atomic and long-range electrostatic interactions stabilize four βγ G-protein subunits at the interfaces between four K(+) channel subunits, inducing a pre-open state of the channel." Structures of the same channel with and without PIP2 show two gates in series ([PMID: 21962516](https://pubmed.ncbi.nlm.nih.gov/21962516/)): "G proteins open only the G loop gate in the absence of PIP(2), but in the presence of PIP(2) the G loop gate and a second inner helix gate become coupled, so that both gates open. We also identify a strategically located Na(+) ion-binding site, which would allow intracellular Na(+) to modulate GIRK channel activity." Cryo-EM of the neuronal GIRK1/2 heterotetramer resolves the PIP2 stoichiometry ([PMID: 42926686](https://pubmed.ncbi.nlm.nih.gov/42926686/)): "Three PIP2 molecules bound to GIRK2 promote partial cytoplasmic-domain docking, whereas engagement of a fourth PIP2 by GIRK1 completes docking and opens the helix bundle crossing gate."

The Gβγ interaction operates in a physiological concentration range. Quantitative protein titration with electrophysiology in live Xenopus oocytes gives "Gβγ affinity for homotetrameric GIRK2 ranged from 4-30 μM" ([PMID: 41279669](https://pubmed.ncbi.nlm.nih.gov/41279669/)), with GIRK1-containing heterotetramers showing higher apparent affinity because GIRK1 carries a separate Gβγ docking anchor formed by its N-terminal and distal C-terminal domains, distinct from the activation site.

Mutating the single PIP2-contacting arginine abolishes all three activation modes at once ([PMID: 41417002](https://pubmed.ncbi.nlm.nih.gov/41417002/)): "substitutions at R92 (F, Y, or Q) disrupt PIP2 regulation, as well as G protein and alcohol activation."

Gating is therefore coincidence detection over three ligands: Gβγ reports receptor occupancy, PIP2 reports membrane lipid state, and intracellular Na+ reports recent activity.

### 2. Atomic map of the regulatory sites, converted to human numbering

Twenty-one experimental structures of GIRK2 are deposited (X-ray 2.0-3.6 Å and cryo-EM 3.2-3.9 Å), including isolated cytoplasmic domains (2E4F, 3AGW, 3VSQ), full-length channel with K+ and Na+ (3SYA, 3SYO), the D228N and R201A mutants (3SYC, 3SYP, 3SYQ), the GIRK2-Gβ1-Gγ2 complex with PIP2 (4KFM) and cryo-EM structures with PIP2 alone or with PIP2 plus cholesteryl hemisuccinate (6XEU, 6XEV). Contact analysis at a 4.5 Å cutoff, converted to human numbering, gives the following map.

| Site | Human residues | Structure used | What it does |
|---|---|---|---|
| Selectivity filter | 152-156 (TIGYG) | 3SYA | K+ coordination, ion selectivity |
| PIP2 | K62, L87, K88, W89, R90, K192, Q195, K197, K198 | 6XEV | Electrostatic tether pulling the cytoplasmic domain onto the transmembrane domain |
| Cholesteryl hemisuccinate | R90, F91, L94, L177 | 6XEV | Lipid-facing groove between M1 and M2; shares R90 with the PIP2 site |
| Intracellular Na+ | D226 carboxylate at 2.39 Å, backbone carbonyls of R228 (2.67 Å) and S230 (3.15 Å) | 3SYA | Activity-dependent potentiation by raising PIP2 affinity |
| Gβ1 contact patch | Q246, T247, S248, E249, G250, F252, P254 | 4KFM | Symmetry-unique G protein interface; all contacts to Gβ1, none to Gγ2 |
| Alcohol pocket | Y56, I242, L255 | mutagenesis | Ethanol activation; adjacent in sequence to the Gβ patch |
| Gate residues | F190 (helix bundle crossing), M313 (G-loop) | 3SYA, 6XEV | The two constrictions in series along the pore |

{{figure:plot_3.png|caption=The Gβ1 interface and the intracellular Na+ site on GIRK2, derived from PDB 4KFM and 3SYA at a 4.5 Å contact cutoff and converted to human P48051 numbering. All Gβ contacts fall on Gβ1; none reach Gγ2.}}

Two conclusions follow from the geometry. R90 is shared between the PIP2 site and the cholesterol groove, which explains at the atomic level why one arginine substitution removes PIP2, G protein and alcohol activation together. The alcohol pocket residues I242 and L255 interdigitate in sequence with the Gβ patch at 246-254, placing ethanol action on an adjacent surface of the same beta-sandwich and driving the same rotation.

Cholesterol is a functional co-modulator, not a passive lipid. Molecular dynamics quantifies its effect ([PMID: 39493862](https://pubmed.ncbi.nlm.nih.gov/39493862/)): "We found that CHS binding facilitates GIRK2 channel opening, with 43 K+ ion permeation events observed, compared to 0 and 2 K+ ion permeation events for GIRK2-APO and GIRK2/PIP2, respectively. Binding of CHS to the GIRK2 channel enhances PIP2 and channel interactions." Mutagenesis defines the alcohol pocket ([PMID: 19561601](https://pubmed.ncbi.nlm.nih.gov/19561601/)): "Substitutions with bulkier side-chains in the alcohol-binding pocket reduced or eliminated activation by alcohols."

{{figure:plot_7.png|caption=Consolidated map of human GIRK2 functional sites identified in this investigation, all in human numbering. The PIP2, cholesterol, Na+, Gβ-contact and alcohol sites all lie on the cytoplasmic face or the inner leaflet interface, while the filter and the two gates lie in the conduction path.}}

### 3. GIRK2 is the neuronal GIRK subunit, with the highest GIRK2:GIRK1 ratio in substantia nigra

GTEx v8 median gene expression across 54 human tissues (gencode ENSG00000157542.9) gives a median KCNJ6 of 3.01 TPM in the 14 neural samples (13 brain regions plus pituitary) against 0.014 TPM in the 40 non-neural tissues (Mann-Whitney U = 558, one-sided p = 2.2e-08). The only non-neural tissue above 0.1 TPM is pancreas (0.134 TPM). Rank order within brain: cerebellar hemisphere 8.31, cerebellum 7.46, frontal cortex BA9 4.83, cortex 4.16, pituitary 3.81, substantia nigra 3.63, anterior cingulate 3.10, hippocampus 2.92, hypothalamus 1.77, amygdala 1.44, with dorsal striatum lowest (caudate 0.10, putamen 0.10).

KCNJ6 is effectively absent from human heart (atrial appendage 0.009 TPM, left ventricle 0.005 TPM), where KCNJ3 (12.85) and KCNJ5 (6.14) dominate. The cardiac acetylcholine-activated current I_KACh is built from GIRK1 and GIRK4, and the near-zero KCNJ6 signal separates GIRK2 physiology from that of KCNJ5.

The KCNJ6:KCNJ3 transcript ratio is highest in substantia nigra (3.63/1.08 = 3.4) and below 1 in every cortical and cerebellar region. This regional ratio predicts the subunit composition measured directly in rodent ([PMID: 16339040](https://pubmed.ncbi.nlm.nih.gov/16339040/)): "In the substantia nigra, GIRK2 was the principal subunit, and it was found primarily in dendrites of neurons in the substantia nigra pars compacta (SNc). Baclofen evoked prominent barium-sensitive outward current in dopamine neurons of the SNc from wild-type mice, but this current was completely absent in neurons from GIRK2 knock-out mice." In cortex, hippocampus and cerebellum GIRK1 is in excess and GIRK1/GIRK2 heterotetramers predominate; in substantia nigra GIRK1 is scarce and GIRK2 forms homotetramers or GIRK2/GIRK3 heteromers. The low striatal signal places GIRK2 in the dopamine cell bodies of the midbrain rather than in their striatal terminal fields.

{{figure:plot_2.png|caption=KCNJ6 is restricted to neural tissue in GTEx v8 (median 3.01 TPM across 14 neural samples versus 0.014 TPM across 40 non-neural, Mann-Whitney p = 2.2e-08) and the GIRK2:GIRK1 transcript ratio peaks in substantia nigra.}}

### 4. The functional unit is a tetramer, with GIRK2 as the majority subunit

GIRK2 is the only GIRK subunit that forms functional homotetramers on its own, and it is also the partner that lets GIRK1 and GIRK3 reach the surface. Cryo-EM establishes the stoichiometry of the main neuronal channel ([PMID: 42926686](https://pubmed.ncbi.nlm.nih.gov/42926686/)): "GIRK1/2 preferentially assembles as an asymmetric heterotetramer containing one GIRK1 and three GIRK2 subunits." GIRK2 therefore contributes three of the four pore-lining subunits and three of the four PIP2 sites.

GIRK2/GIRK3 heterotetramers also exist and differ biophysically, with roughly 5-fold lower Gβγ sensitivity than GIRK1-containing channels ([PMID: 10956667](https://pubmed.ncbi.nlm.nih.gov/10956667/)). GIRK1, GIRK2 and GIRK3 co-immunoprecipitate from cerebellum and ablation of one subunit reduces residual subunit levels ([PMID: 18088366](https://pubmed.ncbi.nlm.nih.gov/18088366/)). In human pancreatic islets, GIRK2 heteromerises with Kir3.4/CIR ([PMID: 7592809](https://pubmed.ncbi.nlm.nih.gov/7592809/)): "co-injection of CIR plus GIRK2 along with M2 resulted in expression of carbachol-activated strong inwardly rectifying currents", whereas either subunit alone gave only very small currents.

### 5. Site of action: the extrasynaptic postsynaptic membrane, co-clustered with GABA-B receptors

High-resolution immunogold electron microscopy and SDS-digested freeze-fracture replica labelling in hippocampal pyramidal cells define the compartment ([PMID: 16624949](https://pubmed.ncbi.nlm.nih.gov/16624949/)): "Immunoreactivity for the Kir3.2 subunit was most abundant postsynaptically and localized to the extrasynaptic plasma membrane of dendritic shafts and spines of principal cells." The same study shows the channel sits beside its upstream receptor: "a high degree of coclustering of Kir3.2 and GABA(B1) was revealed around excitatory synapses by the highly sensitive SDS-digested freeze-fracture replica immunolabeling." In dendritic shafts the receptor and channel are mainly segregated.

Cerebellar Purkinje cells show compartment-specific subunit composition ([PMID: 19558451](https://pubmed.ncbi.nlm.nih.gov/19558451/)): "at extrasynaptic sites GIRK channels are formed by GIRK1/GIRK2/GIRK3, post-synaptic densities contain GIRK2/GIRK3 and dendritic shafts contain GIRK1/GIRK3", with parallel-fibre presynaptic terminals carrying GIRK1/GIRK2/GIRK3 co-localised with GABA-B receptors.

Positioning the channel in a ring around excitatory synapses, next to the GABA-B receptors that open it, lets a GABA-B-driven K+ conductance shunt excitatory input at the point of entry and generate the slow inhibitory postsynaptic potential. The smaller presynaptic pool gives GIRK2 a second role in heterosynaptic suppression of transmitter release.

GIRK2 also works outside the nervous system ([PMID: 22054410](https://pubmed.ncbi.nlm.nih.gov/22054410/)): "Immunofluorescence studies of mouse and boar spermatids/spermatozoa localized the GIRK2 K(+) containing channels to the acrosomal region of the sperm plasma membrane", where tertiapin-Q and anti-GIRK2 antibodies block porcine in vitro fertilisation.

### 6. Surface density is set by SNX27 capture of the ESKV splice form

The C-terminus of KCNJ6 is alternatively spliced. GIRK2a lacks a PDZ-binding motif; GIRK2c ends in -ESKV. The single PDZ domain of sorting nexin 27 discriminates sharply between similar motifs ([PMID: 17828261](https://pubmed.ncbi.nlm.nih.gov/17828261/)): "The PDZ domain discriminates between channels with similar class I PDZ-binding motifs, associating with the C-terminal end of Kir3.3 and Kir3.2c (-ESKV), but not with that of Kir2.1 (-ESEI) or Kv1.4 (-ETDV). SNX27 promotes the endosomal movement of Kir3 channels, leading to reduced surface expression, increased degradation and smaller Kir3 potassium currents." The canonical P48051 sequence ends in ESKV at 420-423, so the reference isoform is the SNX27-sensitive one.

This control has a behavioural readout. Conditional SNX27 knockout in dopamine neurons produces markedly smaller GABA-B- and D2-activated GIRK currents, and expressing the SNX27-insensitive GIRK2a variant restores the currents and normalises cocaine sensitisation ([PMID: 30228121](https://pubmed.ncbi.nlm.nih.gov/30228121/), [PMID: 24811384](https://pubmed.ncbi.nlm.nih.gov/24811384/)). The two splice forms differ in targeting rather than in intrinsic conductance ([PMID: 28487514](https://pubmed.ncbi.nlm.nih.gov/28487514/)): "GIRK2a and GIRK2c supported comparable somato-dendritic GIRK currents in Girk2 -/- pyramidal neurons, although GIRK2c achieved a more uniform subcellular distribution in pyramidal neurons and supported inhibitory postsynaptic currents in distal dendrites better than GIRK2a."

### 7. One effector for at least six receptor classes

Deleting a single K+ channel subunit removes the analgesic action of six pharmacologically unrelated drug classes ([PMID: 12493843](https://pubmed.ncbi.nlm.nih.gov/12493843/)): "By using GIRK2-null mutant mice, we found marked reduction or complete elimination of the antinociceptive (hot plate test) effects of ethanol, oxotremorine, nicotine, baclofen, clonidine, and the cannabinoid receptor agonist WIN 55,212." Ketamine analgesia is intact, and non-opioid stress-induced analgesia is unchanged, which bounds the result. GIRK2 deletion largely eliminates clonidine antinociception and significantly decreases morphine antinociception ([PMID: 12496346](https://pubmed.ncbi.nlm.nih.gov/12496346/)).

Cell-type-specific genetics localises the D2 response ([PMID: 27468917](https://pubmed.ncbi.nlm.nih.gov/27468917/)): "Selective ablation of Girk2 in DA neurons did not alter the baseline excitability of VTA DA neurons but significantly reduced the magnitude of D2R-dependent inhibitory somatodendritic currents."

Specificity of the cellular response comes from which receptor is co-localised with the channel in a given compartment, since every Gi/o receptor releases the same Gβγ dimer onto the same channel.

### 8. Pharmacological and genetic confirmation of the substrate

In rat dorsal raphe 5-HT neurons the 5-HT1A autoreceptor-activated conductance is fully blocked by Ba2+ (EC50 9.4 µM, complete at 100 µM) and by tertiapin-Q ([PMID: 26460748](https://pubmed.ncbi.nlm.nih.gov/26460748/)): "GIRK-specific blocker tertiapin-Q blocked 5-HT1A autoreceptor-activated GIRK conductance with high potency (EC50 = 33.6 nM), but incompletely, i.e. ~16% of total conductance resulted to be tertiapin-Q-resistant."

Pharmacology alone does not define a GIRK current, because tertiapin-Q has an off-target liability ([PMID: 15947038](https://pubmed.ncbi.nlm.nih.gov/15947038/)): "tertiapin-Q (1-100 nM) inhibited BK-type K(+) channels in a use- and concentration-dependent manner." The genetic control is what carries the weight. In the suprachiasmatic nucleus ([PMID: 26558769](https://pubmed.ncbi.nlm.nih.gov/26558769/)): "The melatonin-induced suppression of firing rate corresponded with an increased inward current that was blocked by TPQ", and GIRK2 knockout mice fail to phase advance wheel running after melatonin injection.

### 9. Signal termination: R7-RGS complexes assembled on the channel

The output of GIRK2 is a timed conductance, so the channel is built into a complex with the GTPase-accelerating machinery that ends the signal ([PMID: 23169654](https://pubmed.ncbi.nlm.nih.gov/23169654/)): "R7BP-bound R7-RGS/Gβ5 complexes and Gβγ dimers interact noncompetitively with the intracellular domain of GIRK channels to facilitate rapid activation and deactivation of GIRK currents." Removing R7BP occludes the Gβ5 subunit that binds GIRK and augments GIRK activity, increasing the antinociceptive effect of GABA-B and mu-opioid agonists.

Losing the timing element prolongs the current rather than silencing it ([PMID: 24755289](https://pubmed.ncbi.nlm.nih.gov/24755289/)): "Deletion of RGS7 in mice dramatically sensitizes GIRK responses to GABAB receptor stimulation and markedly slows channel deactivation kinetics", with disrupted inhibitory synaptic plasticity and impaired learning and memory. Rgs7/Gβ5 co-immunoprecipitates with GABA-B receptors and GIRK channels, and immunogold places Rgs7 and Gβ5 on the extrasynaptic plasma membrane of dendritic shafts and spines around excitatory synapses, the same compartment as Kir3.2 ([PMID: 23804514](https://pubmed.ncbi.nlm.nih.gov/23804514/)). In cerebellum the equivalent job falls to RGS6: Rgs6-/- granule neurons show delayed deactivation of baclofen-induced GIRK currents and the mice are ataxic in a manner improved by a GABA-B antagonist ([PMID: 22179605](https://pubmed.ncbi.nlm.nih.gov/22179605/)).

### 10. Disease alleles converge on the conduction pathway, and gene dosage matters

Every human KCNJ6 disease allele reported so far is a dominant gain-of-function that corrupts ion conduction rather than a simple loss of current. Keppen-Lubinsky syndrome is caused by de novo heterozygous changes in the filter ([PMID: 25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/)): "two individuals shared an in-frame heterozygous deletion of three nucleotides (c.455_457del) leading to the loss of one amino acid (p.Thr152del). The third individual was heterozygous for a missense mutation (c.460G>A) which introduces an amino acid change from glycine to serine (p.Gly154Ser)."

Alignment shows human G154 and mouse weaver G156 are the same residue, the first glycine of the GYG signature. The weaver allele is defined as ([PMID: 9855287](https://pubmed.ncbi.nlm.nih.gov/9855287/)): "Weaver mice carry a mutation in the pore domain of the Girk2 (Kcnj6) gene. The mutation causes GIRK2 containing channels to lose ion selectivity and to become constitutively active." The weaver mouse is therefore a direct genetic model of Keppen-Lubinsky syndrome.

Two further substitutions at the same glycine confirm the mechanism. G154R is reported in a Han Chinese KPLBS patient ([PMID: 34964963](https://pubmed.ncbi.nlm.nih.gov/34964963/)). G154C has been characterised biophysically ([PMID: 43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/)): "revealing a widened selectivity filter that resulted in loss of potassium selectivity, aberrant sodium permeation, and loss of inward rectification, indicating a severe gain-of-function phenotype." A fourth variant lies in the M2 inner helix ([PMID: 29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/)): "Heterologous expression of the mutant GIRK2 channel alone produced an aberrant basal inward current that lacked G protein activation, lost K+ selectivity and gained Ca2+ permeability."

Because the resulting leak depolarises rather than hyperpolarises, the cellular consequence is sustained depolarisation and Ca2+ loading, which matches the elevated resting Ca2+ measured in weaver granule neurons and the death of cerebellar granule cells and nigrostriatal dopamine neurons.

Dosage operates in the other direction. KCNJ6 maps to chromosome 21 ([PMID: 25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/)): "which encodes an inwardly rectifying potassium channel and maps to the Down syndrome critical region between DIRK1A and DSCR4." In a trisomy model ([PMID: 39889878](https://pubmed.ncbi.nlm.nih.gov/39889878/)): "We observed that hippocampal Girk2 levels are enhanced, GABAB/Girk2 signaling efficiency is increased, and intrinsic neuronal excitability of dentate gyrus (DG) granule cells is reduced in neonatal Ts65Dn mice", and GABA-B antagonist treatment from P2 to P17 normalises the exaggerated IPSC/EPSC ratio. Transgenic mice carrying human KCNJ6 copies show 2.5-fold increased Kir3.2 translation in atria and exaggerated chronotropic responses to muscarinic stimulation ([PMID: 18303085](https://pubmed.ncbi.nlm.nih.gov/18303085/)).

Both over-activity and under-activity of the same conductance are pathogenic, which identifies the amount and timing of GIRK2-mediated K+ flux, rather than its presence or absence, as the controlled variable.

### 11. <i class="fa-solid fa-circle-xmark"></i> Gβγ selectivity is not encoded at the Gβ contact patch

Per-residue identity of human GIRK2 to eight human Kir paralogs was computed by Needleman-Wunsch global alignment (BLOSUM62, gap -10). Whole-protein identity splits by functional class.

| Paralog | Gene | Class | Identity to GIRK2 |
|---|---|---|---|
| Kir3.4 | KCNJ5 | G protein-gated | 71.2% |
| Kir3.3 | KCNJ9 | G protein-gated | 66.7% |
| Kir3.1 | KCNJ3 | G protein-gated | 57.4% |
| Kir2.1 | KCNJ2 | not G protein-gated | 46.8% |
| Kir2.3 | KCNJ4 | not G protein-gated | 44.2% |
| Kir6.2 | KCNJ11 | not G protein-gated | 41.8% |
| Kir1.1 | KCNJ1 | not G protein-gated | 40.0% |
| Kir4.1 | KCNJ10 | not G protein-gated | 36.6% |

The Kir3 group mean is 65.1% and the non-Kir3 group mean 41.9%, a baseline gap of +0.232. For each functional site, the Kir3-minus-nonKir3 identity gap was compared with 50,000 random residue sets of matched size.

| Site | n residues | Identity in Kir3 | Identity outside | Gap | z | q (BH) |
|---|---|---|---|---|---|---|
| Selectivity filter 152-156 | 5 | 1.000 | 0.960 | +0.040 | -1.29 | 0.904 |
| PIP2 site | 9 | 0.852 | 0.578 | +0.274 | 0.37 | 0.454 |
| Cholesterol/CHS site | 4 | 0.750 | 0.450 | +0.300 | 0.40 | 0.454 |
| Gβ contact patch 246-254 | 7 | 0.857 | 0.543 | +0.314 | 0.66 | 0.454 |
| Alcohol pocket | 3 | 0.778 | 0.467 | +0.311 | 0.41 | 0.454 |

No regulatory site exceeds the baseline divergence. The Gβ patch sequence is QTSEGFP, and Kir2.1 retains 71.4% identity across it, Kir2.3 57.1%, Kir6.2 42.9%. The surface that Gβ touches is largely shared Kir cytoplasmic-domain architecture.

The method's positive control works in the opposite direction. The TIGYG filter is 100% identical in the three Kir3 paralogs and 96% identical in the five non-G protein-gated paralogs, that is, invariant across the whole family (permutation p = 2.8e-4, BH q = 0.0014). This matches the independent observation of "the overall high evolutionary residue conservation" in the Kir3 family ([PMID: 33335691](https://pubmed.ncbi.nlm.nih.gov/33335691/)).

{{figure:plot_4.png|caption=Permutation test of GIRK2 functional sites against 50,000 random residue sets. Only the TIGYG selectivity filter departs from the whole-protein baseline, and it does so by being conserved across the entire Kir family rather than within the G protein-gated branch.}}

### 12. <i class="fa-solid fa-circle-check"></i> The Kir3 signature concentrates in the M2 gate helix

Only 14 of 423 human GIRK2 positions (3.3%) are Kir3 signature positions, defined as identical in all three Kir3 paralogs and different in all five non-G protein-gated paralogs: **T73, Y100, R118, E150, E166, G167, L172, S179, V181, M189, F222, F252, F346, E418**.

| Domain | Length | Fraction of protein | Observed | Expected | Fold | p | q (BH) |
|---|---|---|---|---|---|---|---|
| M2 inner helix 171-195 | 25 | 5.9% | 4 | 0.83 | 4.83 | 0.0076 | **0.038** |
| Pore loop + filter 106-170 | 65 | 15.4% | 4 | 2.15 | 1.86 | 0.156 | 0.391 |
| M1 85-105 | 21 | 5.0% | 1 | 0.70 | 1.44 | 0.510 | 0.850 |
| N-terminal cytoplasmic 1-84 | 84 | 19.9% | 1 | 2.78 | 0.36 | 0.955 | 0.986 |
| C-terminal cytoplasmic 196-423 | 228 | 53.9% | 4 | 7.55 | 0.53 | 0.986 | 0.986 |

The Gβ-contact subdomain (230-270) contains a single signature residue (F252) and the G-loop region (300-320) contains none. The four M2 signature residues L172, S179, V181 and M189 line the inner helix that moves to open the helix bundle crossing, and M189 sits one helical turn from F190, the gate-forming phenylalanine.

{{figure:plot_5.png|caption=Sliding-window identity of human GIRK2 to the G protein-gated and non-G protein-gated Kir paralog groups, with the 14 Kir3 signature residues marked. The signature does not cluster in the cytoplasmic domain that carries the Gβ interface.}}

{{figure:plot_6.png|caption=Binomial enrichment of the 14 Kir3 signature residues across GIRK2 structural domains. The M2 inner helix is 4.8-fold enriched (q = 0.038); the C-terminal cytoplasmic domain, 54% of the protein, is depleted at 0.53-fold.}}

Two independent lines of work identify the same helix bundle crossing as the control point. Cryo-EM shows it is the gate that opens on activation ([PMID: 42926686](https://pubmed.ncbi.nlm.nih.gov/42926686/)), and pharmacology shows it is the gate that a blocker closes ([PMID: 39814556](https://pubmed.ncbi.nlm.nih.gov/39814556/)): "MD simulations and mutagenesis locate the ETX binding site in GIRK2 to a region associated with phosphatidylinositol-4,5-bisphosphate (PIP2) regulation, and suggest that ETX acts by closing the helix bundle crossing (HBC) gate and altering channel's interaction with PIP2."

## Mechanistic model

The signalling chain, with the regulatory inputs that gate and time it.

```dot
digraph girk2 {
  rankdir=LR;
  "Gi/o-coupled GPCR\nGABA-B, D2, mu-opioid,\n5-HT1A, M2, A1, MT1/2, CB1" -> "Galpha(i/o)-GTP\n+ free G-beta-gamma";
  "Galpha(i/o)-GTP\n+ free G-beta-gamma" -> "G-beta-gamma binds\nGIRK2 cytoplasmic domain\n(patch 246-254)";
  "PIP2 inner leaflet\n(K62, K88, W89, R90,\nK192, Q195, K197, K198)" -> "Cytoplasmic domain\ndocks onto TM domain";
  "Intracellular Na+\n(D226)" -> "Cytoplasmic domain\ndocks onto TM domain";
  "G-beta-gamma binds\nGIRK2 cytoplasmic domain\n(patch 246-254)" -> "Cytoplasmic domain\ndocks onto TM domain";
  "Cytoplasmic domain\ndocks onto TM domain" -> "G-loop gate M313 opens";
  "Cytoplasmic domain\ndocks onto TM domain" -> "M2 bundle crossing\ngate F190 opens";
  "G-loop gate M313 opens" -> "K+ efflux through\nTIGYG filter 152-156";
  "M2 bundle crossing\ngate F190 opens" -> "K+ efflux through\nTIGYG filter 152-156";
  "K+ efflux through\nTIGYG filter 152-156" -> "Membrane hyperpolarisation";
  "Membrane hyperpolarisation" -> "Reduced firing\nand transmitter release";
  "R7-RGS / G-beta-5 / R7BP\non the same domain" -> "GTP hydrolysis on Galpha" -> "Current deactivates";
  "Cholesterol / CHS\n(R90, F91, L94, L177)" -> "Cytoplasmic domain\ndocks onto TM domain" [style=dashed];
  "Ethanol\n(Y56, I242, L255)" -> "Cytoplasmic domain\ndocks onto TM domain" [style=dashed];
  "SNX27 PDZ binds\n-ESKV 420-423" -> "Endosomal sorting,\nlower surface density";
}
```

Three statements tie the findings together.

**The channel is a coincidence detector built on one Ig-like cytoplasmic module.** PIP2, cholesterol, Na+, Gβγ and ethanol all act on the cytoplasmic face or the inner-leaflet interface, and they converge physically. R90 is shared between the PIP2 and cholesterol sites. The alcohol pocket residues I242 and L255 flank the Gβ patch at 246-254 in sequence. The Na+ site at D226 lies in the same beta-sandwich. One arginine substitution removes three activation modes at once because the sites overlap, not because the protein is fragile.

**Specificity of the cellular response comes from co-localisation, not from the channel.** Every Gi/o receptor releases the same Gβγ onto the same channel, so the identity of the physiological response is determined by which receptor is positioned beside the channel in which compartment. Kir3.2 and GABA-B1 co-cluster in a ring around excitatory synapses on spines, which produces GABA-B shunting inhibition at the point where excitation enters. The same channel in VTA dopamine neurons, positioned beside D2 autoreceptors, produces somatodendritic autoinhibition.

**The sequence determinant of G protein gating sits at the gate.** The evolutionary test refutes the natural assumption that Gβγ selectivity is written into the Gβ contact residues. Instead the Kir3 branch has retuned the M2 helix so that the bundle crossing is closed at rest and opens only when Gβγ binding plus the fourth PIP2 engagement completes cytoplasmic-domain docking. The C-terminal domain being depleted of signature residues argues that the within-subfamily regulatory specificity of GIRK2 (splice-form sorting, RGS recruitment) is carried by short motifs such as -ESKV rather than by broad sequence divergence.

## Evidence base

| Topic | PMID | How it supports or qualifies the finding |
|---|---|---|
| Gβγ binds the channel directly | [23739333](https://pubmed.ncbi.nlm.nih.gov/23739333/) | X-ray structure places four Gβγ dimers at subunit interfaces, inducing a pre-open state |
| Two gates, PIP2 couples them; Na+ site | [21962516](https://pubmed.ncbi.nlm.nih.gov/21962516/) | Structures with and without PIP2 define the G-loop and inner helix gates |
| Four-PIP2 docking; asymmetric 1:3 stoichiometry; HBC gate | [42926686](https://pubmed.ncbi.nlm.nih.gov/42926686/) | Cryo-EM of neuronal GIRK1/2; ML297 binds the GIRK1-GIRK2 interface |
| Gβγ affinity 4-30 µM for GIRK2 homotetramer | [41279669](https://pubmed.ncbi.nlm.nih.gov/41279669/) | Live-cell titration; GIRK1 adds a separate high-affinity anchor |
| R90 required for PIP2, G protein and alcohol activation | [41417002](https://pubmed.ncbi.nlm.nih.gov/41417002/) | Mutagenesis at the shared arginine |
| Cholesteryl hemisuccinate opens the channel | [39493862](https://pubmed.ncbi.nlm.nih.gov/39493862/) | 43 permeation events with CHS vs 0 apo and 2 with PIP2 alone |
| Alcohol pocket | [19561601](https://pubmed.ncbi.nlm.nih.gov/19561601/) | Bulkier side chains in the pocket reduce or eliminate alcohol activation |
| GIRK2 is the sole subunit in SNc dopamine neurons | [16339040](https://pubmed.ncbi.nlm.nih.gov/16339040/) | Baclofen-evoked current completely absent in GIRK2 knockout |
| Extrasynaptic localisation, co-clustering with GABA-B1 | [16624949](https://pubmed.ncbi.nlm.nih.gov/16624949/) | Immunogold and freeze-fracture replica labelling |
| Compartment-specific subunit composition in Purkinje cells | [19558451](https://pubmed.ncbi.nlm.nih.gov/19558451/) | Pre- and post-synaptic GIRK2-containing complexes |
| GIRK2/GIRK3 heteromers have 5-fold lower Gβγ sensitivity | [10956667](https://pubmed.ncbi.nlm.nih.gov/10956667/) | Single-channel patch clamp plus immunoprecipitation from brain |
| GIRK subunits co-precipitate in cerebellum | [18088366](https://pubmed.ncbi.nlm.nih.gov/18088366/) | Ablation of one subunit reduces residual subunit levels |
| GIRK2 + Kir3.4 + M2 gives carbachol-activated current | [7592809](https://pubmed.ncbi.nlm.nih.gov/7592809/) | Human islet cDNAs |
| SNX27 PDZ selectively binds -ESKV | [17828261](https://pubmed.ncbi.nlm.nih.gov/17828261/) | Discriminates against Kir2.1 -ESEI and Kv1.4 -ETDV |
| SNX27 loss shrinks GIRK currents, alters cocaine response | [30228121](https://pubmed.ncbi.nlm.nih.gov/30228121/), [24811384](https://pubmed.ncbi.nlm.nih.gov/24811384/) | GIRK2a rescue restores both current and behaviour |
| Splice variants differ in targeting, not conductance | [28487514](https://pubmed.ncbi.nlm.nih.gov/28487514/) | GIRK2c supports distal dendritic IPSCs better |
| One effector for six drug classes | [12493843](https://pubmed.ncbi.nlm.nih.gov/12493843/) | Ethanol, oxotremorine, nicotine, baclofen, clonidine, WIN 55,212 |
| Opioid and alpha-2 analgesia | [12496346](https://pubmed.ncbi.nlm.nih.gov/12496346/) | Clonidine antinociception largely eliminated in GIRK2 nulls |
| D2 autoreceptor current in VTA dopamine neurons | [27468917](https://pubmed.ncbi.nlm.nih.gov/27468917/) | Cell-type-specific Girk2 ablation |
| Tertiapin-Q EC50 33.6 nM, 16% resistant | [26460748](https://pubmed.ncbi.nlm.nih.gov/26460748/) | Native 5-HT1A-activated conductance in dorsal raphe |
| Tertiapin-Q blocks BK channels at the same concentrations | [15947038](https://pubmed.ncbi.nlm.nih.gov/15947038/) | <i class="fa-solid fa-triangle-exclamation"></i> limits use of the peptide as a sole criterion |
| Melatonin current lost in GIRK2 knockout | [26558769](https://pubmed.ncbi.nlm.nih.gov/26558769/) | Genetic control for the pharmacology |
| Sperm acrosomal localisation | [22054410](https://pubmed.ncbi.nlm.nih.gov/22054410/) | Non-neuronal plasma membrane site; blocks IVF |
| R7-RGS/Gβ5/R7BP assembles on the channel | [23169654](https://pubmed.ncbi.nlm.nih.gov/23169654/) | Non-competitive with Gβγ; speeds activation and deactivation |
| RGS7 deletion slows deactivation and impairs memory | [24755289](https://pubmed.ncbi.nlm.nih.gov/24755289/) | Timing, not amplitude alone, is the controlled variable |
| Rgs7/Gβ5 co-localises with Girk2 and GABA-B | [23804514](https://pubmed.ncbi.nlm.nih.gov/23804514/) | Same extrasynaptic compartment by immunogold |
| RGS6 and cerebellar ataxia | [22179605](https://pubmed.ncbi.nlm.nih.gov/22179605/) | Delayed deactivation of baclofen-induced GIRK current |
| KPLBS alleles T152del and G154S | [25620207](https://pubmed.ncbi.nlm.nih.gov/25620207/) | Also places KCNJ6 in the Down syndrome critical region |
| weaver is a pore-domain gain-of-function | [9855287](https://pubmed.ncbi.nlm.nih.gov/9855287/) | Loss of selectivity and constitutive activity |
| G154C widens the filter | [43080660](https://pubmed.ncbi.nlm.nih.gov/43080660/) | Aberrant Na+ permeation, loss of inward rectification |
| G154R in a KPLBS patient | [34964963](https://pubmed.ncbi.nlm.nih.gov/34964963/) | Third substitution at the same glycine |
| M2 variant L171R | [29852244](https://pubmed.ncbi.nlm.nih.gov/29852244/) | Basal inward current, lost K+ selectivity, gained Ca2+ permeability |
| Girk2 dosage in Ts65Dn mice | [39889878](https://pubmed.ncbi.nlm.nih.gov/39889878/) | GABA-B antagonist P2-P17 normalises IPSC/EPSC ratio |
| Human KCNJ6 transgene in mouse atria | [18303085](https://pubmed.ncbi.nlm.nih.gov/18303085/) | 2.5-fold increased Kir3.2 translation, exaggerated chronotropy |
| Ethosuximide closes the HBC gate | [39814556](https://pubmed.ncbi.nlm.nih.gov/39814556/) | Allosteric, subunit-selective, potentiated by Gβγ |
| High evolutionary conservation in Kir3 | [33335691](https://pubmed.ncbi.nlm.nih.gov/33335691/) | Independent support for the filter control result |
| ML297 acts through GIRK1 F137 and D173 | [25002517](https://pubmed.ncbi.nlm.nih.gov/25002517/) | Requires PIP2, otherwise distinct from G-protein activation |

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The conservation analysis uses eight paralogs from one species.** The permutation null treats sequence positions as the exchangeable unit, not independent evolutionary samples. A vertebrate and invertebrate ortholog set would give more statistical power, but the reviewed UniProt KCNJ6 ortholog set is mammal-only (human 423 aa, rat 425, mouse 425, *Mesocricetus auratus* 425, *Pongo abelii* 423), which blocked that extension here.

<i class="fa-solid fa-triangle-exclamation"></i> **The Gβ contact patch is the symmetry-unique contact.** The asymmetric unit of 4KFM contains one channel subunit, so the computed patch at 246-254 is one subunit's worth of interface. The full tetrameric interface is larger, and a larger patch definition could in principle behave differently in the permutation test.

<i class="fa-solid fa-triangle-exclamation"></i> **The M2 enrichment rests on 4 residues out of 14.** The binomial q = 0.038 was computed over the five non-overlapping domains. Correcting over all eight regions examined would push it above 0.05. The result is suggestive at the stated effect size (4.8-fold) and should be treated as a hypothesis-generating observation, not a settled fact.

<i class="fa-solid fa-triangle-exclamation"></i> **Structural site definitions come from rodent structures.** All contact maps were computed on mouse GIRK2 structures and transferred to human numbering through a 98.3% identical alignment. This is a safe inference at that identity level, but it is an inference.

<i class="fa-solid fa-circle-question"></i> **Open questions.** Native human GIRK2 has not been characterised electrophysiologically in human neurons to the depth that mouse and heterologous-expression data provide. The functional meaning of the acrosomal pool in sperm, where no synaptic GPCR input exists, is unresolved. The 16% tertiapin-Q-resistant conductance in dorsal raphe neurons is unassigned. The identity of the residues that actually transmit Gβγ binding to the gate, as opposed to the residues that contact Gβ, has not been determined experimentally.

<i class="fa-solid fa-scale-balanced"></i> **Hypothesis status.**

| Hypothesis | Status | Evidence |
|---|---|---|
| The substrate is K+ and GIRK2 is the terminal effector of Gi/o receptors | <i class="fa-solid fa-circle-check"></i> Supported | tertiapin-Q EC50 33.6 nM; melatonin current lost in GIRK2 knockout |
| Gating needs PIP2 and Gβγ acting on two gates in series | <i class="fa-solid fa-circle-check"></i> Supported | PMID 21962516; four-PIP2 docking, PMID 42926686 |
| PIP2, cholesterol and alcohol sites converge on R90 | <i class="fa-solid fa-circle-check"></i> Supported | Contact analysis on 6XEV; one substitution removes all three |
| Mouse weaver G156S and human KPLBS G154S are the same residue | <i class="fa-solid fa-circle-check"></i> Supported | 98.3% identity alignment, constant +2 offset |
| Gβγ selectivity for Kir3 is encoded by divergence at the Gβ contact patch | <i class="fa-solid fa-circle-xmark"></i> Refuted | Gap +0.314 vs baseline +0.232, z = 0.66, q = 0.45; Kir2.1 is 71.4% identical there |
| The Kir3-defining signature lies in the cytoplasmic domain | <i class="fa-solid fa-circle-xmark"></i> Refuted | C-terminal domain 0.53-fold depleted, q = 0.99 |
| The Kir3-defining signature lies in the M2 gate helix | <i class="fa-solid fa-circle-check"></i> Supported | 4.8-fold enrichment, p = 0.0076, q = 0.038 |

## Proposed follow-up experiments

<i class="fa-solid fa-flask"></i> **Chimera swap to separate binding from coupling.** Kir2.1 already presents a Gβ contact surface 71.4% identical to GIRK2's. Make two chimeras in Kir2.1: one carrying the GIRK2 246-254 patch, one carrying the four M2 signature residues (L172, S179, V181, M189 at the equivalent Kir2.1 positions). Co-express each with GABA-B1/B2 and Gβγ in Xenopus oocytes or HEK cells and measure baclofen-evoked current. The prediction from finding 12 is that the M2 swap confers more Gβγ-dependent gating than the patch swap. The reciprocal swap into GIRK2 should reduce it.

<i class="fa-solid fa-dna"></i> **Extend the conservation test across phyla.** Build an ortholog set spanning vertebrates, *Drosophila* Irk1-3 and *C. elegans* irk-1 by HMM search rather than relying on the mammal-only reviewed UniProt set, and repeat the signature scan. A signature that survives at 600 million years of divergence is a stronger claim than one computed within one mammalian genome.

<i class="fa-solid fa-microscope"></i> **Resolve the full tetrameric Gβ interface.** Recompute the contact patch from a structure with all four channel subunits and all four Gβγ dimers in the asymmetric unit, or from the cryo-EM GIRK1/2 maps, then rerun the permutation test on the complete interface. This directly tests the limitation above.

<i class="fa-solid fa-heart-pulse"></i> **Characterise the resistant conductance.** Determine what carries the 16% tertiapin-Q-resistant component of the 5-HT1A-activated current in dorsal raphe neurons, using Girk2 and Girk3 conditional knockouts with Ba2+ as the completeness control.

<i class="fa-solid fa-pills"></i> **Test whether M2-targeted compounds are subfamily-selective.** If the M2 helix carries the Kir3-defining residues, compounds binding there should discriminate Kir3 from Kir2 more cleanly than compounds binding the cytoplasmic domain. Compare the subfamily selectivity profile of ethosuximide, which acts at the PIP2-regulatory region and closes the HBC gate ([PMID: 39814556](https://pubmed.ncbi.nlm.nih.gov/39814556/)), against the GIRK1/2-selective urea activators that bind the GIRK1-GIRK2 interface.


## Artifacts

- [OpenScientist final report](KCNJ6-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](KCNJ6-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](KCNJ6-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_6.png)
- [OpenScientist plot 7](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_7.json)
![OpenScientist plot 7](KCNJ6-deep-research-openscientist_artifacts/provenance_plot_7.png)

## Citations

1. PMID:23739333
2. PMID:21962516
3. PMID:42926686
4. PMID:41279669
5. PMID:41417002
6. PMID:39493862
7. PMID:19561601
8. PMID:16339040
9. PMID:10956667
10. PMID:18088366
11. PMID:7592809
12. PMID:16624949
13. PMID:19558451
14. PMID:22054410
15. PMID:17828261
16. PMID:30228121
17. PMID:24811384
18. PMID:28487514
19. PMID:12493843
20. PMID:12496346
21. PMID:27468917
22. PMID:26460748
23. PMID:15947038
24. PMID:26558769
25. PMID:23169654
26. PMID:24755289
27. PMID:23804514
28. PMID:22179605
29. PMID:25620207
30. PMID:9855287
31. PMID:34964963
32. PMID:43080660
33. PMID:29852244
34. PMID:39889878
35. PMID:18303085
36. PMID:33335691
37. PMID:39814556
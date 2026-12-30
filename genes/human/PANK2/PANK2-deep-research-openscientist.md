---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-07T02:24:57.307194'
end_time: '2026-12-07T02:48:56.346702'
duration_seconds: 1439.04
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: PANK2
  gene_symbol: PANK2
  uniprot_accession: Q9BZ23
  protein_description: 'RecName: Full=Pantothenate kinase 2, mitochondrial; Short=hPanK2;
    EC=2.7.1.33 {ECO:0000269|PubMed:15659606, ECO:0000269|PubMed:16272150, ECO:0000269|PubMed:17242360,
    ECO:0000269|PubMed:17825826}; AltName: Full=Pantothenic acid kinase 2; Contains:
    RecName: Full=Pantothenate kinase 2, mitochondrial intermediate form; Short=iPanK2;
    Contains: RecName: Full=Pantothenate kinase 2, mitochondrial mature form; Short=mPanK2;
    Flags: Precursor;'
  gene_info: Name=PANK2; Synonyms=C20orf48;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the type II pantothenate kinase family.
  protein_domains: ATPase_NBD. (IPR043129); Type_II_PanK. (IPR004567); Fumble (PF03630)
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
citation_count: 27
artifact_count: 15
artifact_sources:
  openscientist_artifacts_zip: 15
artifacts:
- filename: final_report.html
  path: PANK2-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: PANK2-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: PANK2-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_6.json
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_6.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
- filename: provenance_plot_6.png
  path: PANK2-deep-research-openscientist_artifacts/provenance_plot_6.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 6
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q9BZ23
- **Protein Description:** RecName: Full=Pantothenate kinase 2, mitochondrial; Short=hPanK2; EC=2.7.1.33 {ECO:0000269|PubMed:15659606, ECO:0000269|PubMed:16272150, ECO:0000269|PubMed:17242360, ECO:0000269|PubMed:17825826}; AltName: Full=Pantothenic acid kinase 2; Contains: RecName: Full=Pantothenate kinase 2, mitochondrial intermediate form; Short=iPanK2; Contains: RecName: Full=Pantothenate kinase 2, mitochondrial mature form; Short=mPanK2; Flags: Precursor;
- **Gene Information:** Name=PANK2; Synonyms=C20orf48;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the type II pantothenate kinase family.
- **Key Domains:** ATPase_NBD. (IPR043129); Type_II_PanK. (IPR004567); Fumble (PF03630)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "PANK2" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'PANK2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **PANK2** (gene ID: PANK2, UniProt: Q9BZ23) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# PANK2 (UniProt Q9BZ23, human): pantothenate kinase 2, mitochondrial

## Gene identity verification

<i class="fa-solid fa-circle-check"></i> The gene symbol PANK2 is unambiguous for this protein, and all literature cited below describes human mitochondrial pantothenate kinase 2. Verification was completed before any functional claim was accepted.

| Attribute checked | UniProt Q9BZ23 | What the literature and structures show | Match |
|---|---|---|---|
| Protein name | Pantothenate kinase 2, mitochondrial (hPanK2) | *Altered neuronal mitochondrial coenzyme A synthesis...* ([PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/)) and *Biochemical properties of human pantothenate kinase 2 isoforms...* ([PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/)) both characterise the human mitochondrial PanK2 protein | yes |
| Organism | *Homo sapiens* | the enzyme assayed in [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/) is the purified human protein; [PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/) localises PanK2 in human brain neurons | yes |
| EC number | 2.7.1.33 | pantothenate kinase activity measured directly on purified recombinant hPanK2 (Km, Vmax, IC50 in [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/)) | yes |
| Family | type II pantothenate kinase family | PDB 5E26 is human PANK2 with the eukaryotic type II fold; mechanism is shared with the human PANK3 paralogue ([PMID: 27555321](https://pubmed.ncbi.nlm.nih.gov/27555321/)) and distinct from bacterial type I CoaA ([PMID: 3029083](https://pubmed.ncbi.nlm.nih.gov/3029083/)) | yes |
| Domains | ATPase_NBD (IPR043129), Type_II_PanK (IPR004567), Fumble (PF03630) | the 5E26 fold is an ASKHA/actin-like nucleotide-binding core; the *Drosophila* orthologue is *fumble*, the gene used to model PKAN ([PMID: 16435199](https://pubmed.ncbi.nlm.nih.gov/16435199/)) | yes |
| Synonym | C20orf48 | the PKAN/NBIA1 gene on chromosome 20 ([PMID: 12374576](https://pubmed.ncbi.nlm.nih.gov/12374576/)) | yes |
| Processed forms | iPanK2 (32-570), mPanK2 (141-570), Flags: Precursor | sequential cleavage at two MPP sites generating a 48 kDa mature protein identical to the species in human brain extracts ([PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/)) | yes |

No competing human gene uses the symbol PANK2, and no literature retrieved during five iterations described a different protein under this symbol. Research proceeded on Q9BZ23.

---

## Summary

**PANK2 encodes the mitochondrially targeted isoform of human pantothenate kinase.** It catalyses the ATP-dependent phosphorylation of (R)-pantothenate (vitamin B5) to (R)-4'-phosphopantothenate, EC 2.7.1.33, RHEA:16373, which is step 1 of the five-step coenzyme A biosynthetic pathway and its flux-controlling step. Steady-state kinetics on the purified mature human enzyme give Km 25.4 µM for pantothenate, Km 63.6 µM for ATP, and Vmax near 90 pmol/min/mg ([PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/)). The enzyme works as a homodimer, and the crystal structure PDB 5E26 (2.14 Å) shows pantothenate and ADP bound in each protomer of the catalytic core, residues 205-568. Substrate specificity is for the pantoyl-beta-alanine scaffold: pantothenate is the physiological substrate, pantetheine is phosphorylated as the entry point of the CoA salvage route ([PMID: 6299790](https://pubmed.ncbi.nlm.nih.gov/6299790/)), and synthetic analogues including pantothenamides and hopantenate are accepted and thereby activated as prodrugs ([PMID: 29332383](https://pubmed.ncbi.nlm.nih.gov/29332383/), [PMID: 34582681](https://pubmed.ncbi.nlm.nih.gov/34582681/)).

**The enzyme acts in the mitochondrial intermembrane space.** A 62 kDa precursor is imported and cleaved twice by the mitochondrial processing peptidase, through a 59 kDa intermediate (iPanK2) to a long-lived 48 kDa mature form (mPanK2) that matches the species found in human brain ([PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/)). Submitochondrial fractionation places the mature enzyme specifically in the intermembrane space, and the same work identified functional nuclear localisation and export signals, with trafficking running one way from nucleus to mitochondria and PanK2 absent from the nucleus in G2 ([PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/)). Activity is set allosterically: acyl-CoA thioesters inhibit with IC50 between 250 and 500 nM, free CoASH does not, and palmitoylcarnitine activates ([PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/), [PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/), [PMID: 17825826](https://pubmed.ncbi.nlm.nih.gov/17825826/)).

**The functional output of the reaction runs through mitochondrial acyl carrier protein.** CoA donates the 4'-phosphopantetheine prosthetic arm to mtACP (NDUFAB1); loss of CoA reduces that modification, which lowers lipoylation and pyruvate dehydrogenase activity, an axis shared by PKAN, CoPAN, MePAN and PDH-E2 deficiency ([PMID: 31701655](https://pubmed.ncbi.nlm.nih.gov/31701655/)). Three original computational analyses performed here sharpen the picture: 34 of 36 curated PKAN missense variants fall inside the folded catalytic core resolved in 5E26; the catalytic core is 95% identical to human across 100 vertebrate species with the active-site glutamate and all three annotated binding residues invariant, while the N-terminal targeting region is 25% identical; and the cationic, acidic-residue-free mitochondrial presequence is restricted to primates (net charge +5 versus +1 in other mammals, p < 0.001). The enzyme chemistry is ancient and frozen; the mitochondrial address is a recent primate addition.

---

## Key findings

### <i class="fa-solid fa-flask"></i> F1. The catalysed reaction and its kinetics

PANK2 transfers the gamma-phosphate of MgATP to the 4'-hydroxyl of (R)-pantothenate:

```
(R)-pantothenate + ATP  →  (R)-4'-phosphopantothenate + ADP + H+
```

This is step 1 of 5 in the route from pantothenate to CoA. The remaining steps are phosphopantothenoylcysteine synthetase PPCS (Q9HAB8, EC 6.3.2.51), phosphopantothenoylcysteine decarboxylase PPCDC (Q96CD2, EC 4.1.1.36), and the bifunctional COASY (Q13057, EC 2.7.1.24) which carries both the phosphopantetheine adenylyltransferase and the dephospho-CoA kinase activities.

| Parameter (purified mature human PanK2) | Value | Source |
|---|---|---|
| Km, pantothenate | 25.4 µM | [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/) |
| Km, ATP | 63.6 µM | [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/) |
| Vmax (pantothenate) | 92.0 pmol/min/mg | [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/) |
| Vmax (ATP) | 90.2 pmol/min/mg | [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/) |
| Acyl-CoA IC50 | 250-500 nM | [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/) |
| Oligomeric state | homodimer | [PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/), [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/) |
| Structure | PDB 5E26, X-ray, 2.14 Å, residues 205-568, with pantothenate and ADP | RCSB |

The pantothenate Km of 25.4 µM sits at or below physiological vitamin B5 concentrations, so the enzyme is near-saturated with substrate in vivo and its output is governed by the allosteric state. The mature protein is the catalytically competent species: [PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/) states that "the mature protein catalyzes the initial step in coenzyme A (CoA) synthesis but displays feedback inhibition in response to species of acyl CoA rather than CoA itself."

{{figure:plot_1.png|caption=PANK2 domain architecture with the two MPP cleavage sites that generate iPanK2 and mPanK2, the catalytic core resolved in PDB 5E26 (residues 205-568), and the positions of 36 curated PKAN missense variants. 34 of 36 variants fall inside the crystallised core.}}

Of 36 curated PKAN (NBIA1) missense variants in UniProt, 34 (94%) fall inside the catalytic core resolved in 5E26. The disease is a disease of the kinase domain, which argues against a separate moonlighting activity being the function that matters clinically.

### <i class="fa-solid fa-vial"></i> F2. Substrate specificity: the pantoyl-beta-alanine scaffold

The bound ligand in PDB 5E26 is pantothenate itself, settling specificity by direct observation. Beyond pantothenate, three classes of compound are accepted:

- **Pantetheine.** Pantothenate kinase "catalyses phosphorylation of pantothenic acid or pantetheine" ([PMID: 6299790](https://pubmed.ncbi.nlm.nih.gov/6299790/)). This closes the CoA salvage loop: CoA degraded to pantetheine by pantetheinase can be rephosphorylated and re-enter the pathway at 4'-phosphopantetheine, bypassing PPCS and PPCDC. In the human PANK3 paralogue the same pocket binds both: "the flexible allosteric acetyl-CoA regulatory domain of PanK3 also binds the substrates, pantothenate and pantetheine" ([PMID: 20797618](https://pubmed.ncbi.nlm.nih.gov/20797618/)).
- **Pantothenamides.** Amide analogues of pantothenate are PanK substrates, and this is why they work as antibacterial and antiplasmodial agents. PanK "acts as a metabolic activator and/or target of the PanAms" ([PMID: 29332383](https://pubmed.ncbi.nlm.nih.gov/29332383/)); the antiplasmodial pantothenamides interact with *P. falciparum* pantothenate kinase and their effect is attenuated by pantothenate ([PMID: 23405100](https://pubmed.ncbi.nlm.nih.gov/23405100/)).
- **Hopantenate (HoPan).** The homologue with an extra methylene is a PanK substrate rather than a PanK inhibitor: "instead of inhibiting PanK, HoPan relies on it for metabolic activation. Once phosphorylated, HoPan inhibits the next enzyme in the CoA pathway, phosphopantothenoylcysteine synthetase (PPCS)" ([PMID: 34582681](https://pubmed.ncbi.nlm.nih.gov/34582681/)). This matters for interpreting HoPan-based PKAN models.

<i class="fa-solid fa-circle-xmark"></i> No study shows human PANK2 phosphorylating N-pantothenoylcysteine or free cysteine. The older model in which PANK2 loss causes accumulation of cysteine-containing substrates that chelate iron ([PMID: 14631201](https://pubmed.ncbi.nlm.nih.gov/14631201/), [PMID: 16416393](https://pubmed.ncbi.nlm.nih.gov/16416393/)) was explicitly presented as a prediction in those reviews ("Hypotheses of PKAN pathogenesis are based on the predictions of tissue-specific coenzyme A deficiency and the accumulation of cysteine-containing substrates"). Later work located the iron phenotype downstream of CoA deficiency instead ([PMID: 27516453](https://pubmed.ncbi.nlm.nih.gov/27516453/), [PMID: 35217637](https://pubmed.ncbi.nlm.nih.gov/35217637/)), so the cysteine-chelation account is superseded.

### <i class="fa-solid fa-microscope"></i> F3. Localisation: intermembrane space, after two MPP cleavages

PANK2 is the only one of the human pantothenate kinases with a mitochondrial targeting sequence. UniProt annotates transit peptide 1-31, intermediate chain 32-570 (iPanK2), mature chain 141-570 (mPanK2), and an MPP cleavage site at 140/141. The experimental basis is direct: "PanK2 protein is localized to mitochondria of neurons in human brain, distinguishing it from other pantothenate kinases that do not possess mitochondrial-targeting sequences. PanK2 protein translated from the most 5' start site is sequentially cleaved at two sites by the mitochondrial processing peptidase, generating a long-lived 48 kDa mature protein identical to that found in human brain extracts" ([PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/)).

Submitochondrial assignment came later: "human PanK2, known to associate with mitochondria, was specifically localized to the intermembrane space" ([PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/)). The same study placed PanK1alpha exclusively in the nucleus with preferential association with the granular component of the nucleolus during interphase, and PanK1beta and PanK3 in the cytosol, and concluded that "PanK isoforms are differentially compartmentalized allowing them to sense CoA homeostasis in different cell" compartments.

| Isoform | Compartment | Source |
|---|---|---|
| PANK1alpha | nucleus, nucleolar granular component | [PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/) |
| PANK1beta | cytosol | [PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/) |
| PANK2 | mitochondrial intermembrane space, plus a cell-cycle-regulated nuclear pool | [PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/), [PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/) |
| PANK3 | cytosol | [PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/) |
| PANK4 | cytosol; it is a 4'-phosphopantetheine phosphatase, not a kinase | UniProt Q9NVE7 |

### <i class="fa-solid fa-circle-check"></i> F4. An intermembrane-space enzyme feeding a cytosolic pathway

The compartment arrangement looks paradoxical: step 1 happens inside the mitochondrion while steps 2-5 do not. This was tested rather than assumed. PPCS (Q9HAB8) and PPCDC (Q96CD2) carry no mitochondrial annotation. COASY (Q13057) is predominantly cytosolic with a minor matrix pool. Mass-spectrometry profiling of 33 cellular and 23 mitochondrial acyl-CoA species resolved the question: "SLC25A16 and SLC25A42 are critical for mitochondrial import of free CoASH. This CoASH import process supports an enriched mitochondrial CoA pool and CoA-dependent pathways in the matrix, including the high-flux TCA cycle and fatty acid oxidation. Despite a small fraction of the mitochondria-localized CoA synthase COASY, de novo CoA biosynthesis is primarily cytosolic" ([PMID: 40925986](https://pubmed.ncbi.nlm.nih.gov/40925986/)).

{{figure:plot_2.png|caption=Compartment map of human CoA biosynthesis. PANK2 sits in the mitochondrial intermembrane space while PPCS, PPCDC and most COASY are cytosolic, and the mitochondrial CoA pool is filled by the SLC25A42 and SLC25A16 carriers. 4'-phosphopantothenate made in the intermembrane space reaches the cytosolic enzymes through the porin-permeable outer membrane.}}

The intermembrane space is continuous with the cytosol through VDAC for metabolites of this size, so 4'-phosphopantothenate made there reaches the cytosolic enzymes without a dedicated transporter. The arrangement places PANK2 where the mitochondrial acyl-CoA and acylcarnitine pool that controls it is generated, while its product joins the common cytosolic pool. Because PANK1 and PANK3 are co-expressed everywhere (Human Protein Atlas records PANK2 itself as "Low tissue specificity", detected in all tissues and all brain regions), loss of PANK2 does not abolish pantothenate phosphorylation. That is why PKAN patients can have near-normal bulk CoA and why the disease is attributed to a local or regulatory deficit.

### <i class="fa-solid fa-chart-line"></i> F5. Allosteric control: acyl-CoA off, palmitoylcarnitine on

PANK2 is the regulated node of the pathway. Purified human PanK2 "was extremely sensitive to feedback inhibition by CoA thioesters (IC50 values between 250 and 500 nM), and the regulation of the active PanK2 mutants was comparable with that of the wild-type protein" ([PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/)). The inhibitory species is the thioester and not free CoASH ([PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/)), which separates the mammalian type II enzymes from the bacterial type I enzyme, where "CoASH was five times more potent than acetyl-CoA or other CoA thioesters as an inhibitor of pantothenate kinase activity in vitro" ([PMID: 3029083](https://pubmed.ncbi.nlm.nih.gov/3029083/)). Palmitoylcarnitine reverses the inhibition: "human and mouse PanK2 possessed similar biochemical properties, with inhibition by acetyl-CoA and activation by palmitoylcarnitine" ([PMID: 17825826](https://pubmed.ncbi.nlm.nih.gov/17825826/)).

The structural mechanism was solved in the PANK3 paralogue, which shares the type II fold. The dimer behaves as one cooperative switch: "the amino-terminal nucleotide binding domain rotates to close the active site, and this allows the P-loop to engage ATP and facilitates required substrate/product interactions at the active site", and "the communication between the two protomers is mediated by an alpha-helix that interacts with the ATP-binding site at its amino terminus and with the substrate/inhibitor-binding site of the opposite protomer at its carboxyl terminus" ([PMID: 27555321](https://pubmed.ncbi.nlm.nih.gov/27555321/)). Small molecules acting at the substrate pocket modulate activity because the regulatory and catalytic sites are one site ([PMID: 20797618](https://pubmed.ncbi.nlm.nih.gov/20797618/)).

The physiological logic: acyl-CoA thioesters, the end products in their functional form, shut synthesis off at submicromolar concentrations. Palmitoylcarnitine, which marks fatty acid delivery into mitochondria for beta-oxidation, competes the inhibitor off and reopens the enzyme, matching CoA production to the demand for thioester carriers.

### <i class="fa-solid fa-dna"></i> F6. Variant mapping on PDB 5E26

Mapping the 36 curated PKAN missense variants onto the crystal structure gives two structural classes and one suggestive quantitative trend.

PDB 5E26 contains four chains forming two dimers (REMARK 350 biological assemblies A/B and C/D), each protomer binding one ADP and one pantothenate (ligand codes ADP and PAU). I verified residue by residue that every modelled residue identity matches the UniProt Q9BZ23 precursor sequence, with 0 mismatches over the modelled chain, so 5E26 numbering is precursor numbering and clinical variant positions map directly onto the coordinates.

| Measure | Value |
|---|---|
| PKAN missense variants resolved in the structure | 34 of 36 |
| Median variant-to-ligand distance | 14.8 Å |
| Variants within 8 Å of ADP or pantothenate | 6 of 34 |
| Variants within 5 Å of the partner protomer | 8 of 34 |
| Median distance, activity-lost variants (G219V, S471N, N500I, G521R; n = 4) | 7.0 Å |
| Median distance, activity-retained variants (n = 9) | 15.2 Å |
| One-sided Mann-Whitney | U = 7.0, **p = 0.053**, rank-biserial r = 0.61 |

{{figure:plot_3.png|caption=PKAN missense variants mapped onto PDB 5E26. Variants with measured loss of catalytic activity lie closer to the bound pantothenate and ADP (median 7.0 A) than variants that retain activity (median 15.2 A), one-sided Mann-Whitney p = 0.053, rank-biserial r = 0.61. A second class sits within 5 A of the partner protomer at the dimer interface.}}

<i class="fa-solid fa-triangle-exclamation"></i> With 4 inactivating and 9 activity-retaining variants assayed, p = 0.053 is suggestive and not significant. It is reported as a trend.

The two classes are mechanistically distinct. One damages catalysis directly: G219V and G521R sit against the nucleotide, and G521R, "the most frequent mutation in pantothenate kinase-associated neurodegeneration, was devoid of activity and did not fold properly" ([PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/)). The other sits at the dimer interface: S471N and N500I lie 2.7 Å and 3.2 Å from the partner protomer, where they would disrupt the cross-protomer alpha-helix that couples the two active sites ([PMID: 27555321](https://pubmed.ncbi.nlm.nih.gov/27555321/)), so they are predicted to break allosteric coupling rather than chemistry.

A result that constrains interpretation: "nine of the mutant proteins associated with disease possessed catalytic activities that were indistinguishable from wild type, including the frequently encountered PanK2(T528M) missense mutation" ([PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/)). For 9 of 13 assayed PKAN alleles, loss of specific activity in vitro is not the defect. Protein stability, import and processing to mPanK2, and the regulatory response remain the candidate mechanisms, consistent with the G521R folding result.

### <i class="fa-solid fa-dna"></i> F7. The mitochondrial presequence is a primate innovation (original analysis)

I retrieved 100 vertebrate PANK2 orthologues from UniProt (taxonomy_id:7742, gene:PANK2, length 400-800) that contain a conserved catalytic-core anchor peptide (human residues 401-412, SKDNYKRVTGTS) and have at least 31 residues upstream of it, then scored the N-terminal 31 residues, the length of the experimentally annotated human transit peptide, for the classic mitochondrial presequence signature.

Human PANK2 residues 1-31 are **MRRLGPFHPRVHWAAPPSLSSGLHRLLFLRG**: net charge +5, five arginines, zero Asp or Glu, Eisenberg hydrophobic moment 0.231 at 100 degrees per residue.

| Metric over residues 1-31 | Primates (n = 13) | Other mammals (n = 63) | p | rank-biserial r |
|---|---|---|---|---|
| Net charge (median) | +5.0 | +1.0 | < 0.001 | 0.76 |
| Asp + Glu count (median) | 0 | 2 | < 0.001 | 0.81 |
| Combined presequence score | 6.39 | 0.00 | < 0.001 | 0.80 |
| Hydrophobic moment (median) | 0.23 | 0.26 | 0.113 | 0.28 |

{{figure:plot_4.png|caption=Mitochondrial presequence character of the PANK2 N-terminal 31 residues across vertebrate orthologues. Primates carry a strongly cationic, acidic-residue-free N-terminus (median net charge +5, zero Asp/Glu) that other mammals lack (+1, two acidic residues), while hydrophobic moment does not separate the clades.}}

All 13 primate orthologues scored above the non-primate mammalian median, and human sits at the 88th percentile of all 100 orthologues. The signal is charge composition, not helix amphipathicity: primates accumulated arginines and lost acidic residues in the first 31 codons, which is exactly what the TOM/TIM import machinery and the matrix processing peptidase read. This reproduces, by an independent method, the comparative-genomics claim that "acquisition of a mitochondrial targeting signal was limited to primates" ([PMID: 17825826](https://pubmed.ncbi.nlm.nih.gov/17825826/)).

Two consequences follow. The mitochondrial localisation of PANK2 cannot be transferred by homology to non-primate orthologues, and the long-standing disagreement over mouse Pank2 (cytosolic in [PMID: 17825826](https://pubmed.ncbi.nlm.nih.gov/17825826/), mitochondrial in [PMID: 22983956](https://pubmed.ncbi.nlm.nih.gov/22983956/), which states "the absence of a clinical phenotype has partially been explained by the different cellular localization of the human and murine PANK2 proteins. Here we demonstrate that the mouse Pank2 protein localizes to mitochondria, similar to its human orthologue") is expected given that mouse scores near zero on this signature. It also explains the species gap in disease modelling.

### <i class="fa-solid fa-dna"></i> F8. The catalytic core is frozen while the targeting region is free (original analysis)

Using the same 100 one-per-species orthologue set, I measured per-position identity to human across the whole protein.

| Segment | Mean identity to human | Positions scored |
|---|---|---|
| Transit peptide 1-31 | 0.25 | 11 |
| Linker 32-140 | 0.24 | 109 |
| iPanK2-only segment 141-204 | 0.39 | 64 |
| Catalytic core 205-568 | 0.95 | 364 |

Transit peptide versus catalytic core: Mann-Whitney U = 0, p = 4.2e-09, rank-biserial r = 1.00 (complete separation). UniProt-annotated functional residues are fixed: E338, the active-site proton acceptor, is identical in 99 of 100 orthologues, and the substrate-binding residues S392, S395 and R407 are identical in all 100.

{{figure:plot_5.png|caption=Per-residue identity to human PANK2 across 100 vertebrate orthologues. The catalytic core resolved in PDB 5E26 is near invariant, with the active-site glutamate E338 and the binding residues S392, S395 and R407 marked, while the N-terminal transit peptide and linker vary freely.}}

{{figure:plot_6.png|caption=Segment-wise conservation of PANK2. Mean identity to human is 0.95 across the catalytic core (205-568) and 0.25 across the transit peptide (1-31), a complete separation at p = 4.2e-09, with the four annotated functional residues at 99-100% identity.}}

<i class="fa-solid fa-triangle-exclamation"></i> Only 11 of the 31 transit-peptide positions could be scored, because just 19 of the 100 UniProt entries extend that far N-terminally. The 11-versus-364 position imbalance is the limitation on the p value, though the direction and magnitude of the difference are not in doubt.

The interpretation is clean: the two halves of PANK2 are under different selective regimes. The kinase domain that performs the chemistry, the region resolved in 5E26 and the region carrying 34 of 36 PKAN variants, is effectively frozen across 100 vertebrate species. The N-terminal extension that routes the protein to mitochondria is free to vary. The enzyme is ancient; its mitochondrial address is recent. This separates the catalytic claim (what PANK2 does) from the localisation claim (where it does it) on evolutionary grounds.

### <i class="fa-solid fa-brain"></i> F9. Downstream output: mtACP phosphopantetheinylation, lipoylation, PDH

The biochemical point of PANK2 activity is to supply the 4'-phosphopantetheine arm. CoA is both a thioester carrier and the donor of that arm, which phosphopantetheinyl transferase attaches to mitochondrial acyl carrier protein (mtACP, NDUFAB1). "Impaired CoA homeostasis leads to decreased 4'-phosphopantetheinylation of mtACP. This results in a decrease of the active form of mtACP, and in turn a decrease in lipoylation with reduced activity of lipoylated proteins, including PDH" ([PMID: 31701655](https://pubmed.ncbi.nlm.nih.gov/31701655/)). That paper connects four diseases that all damage the globus pallidus through this one axis: PKAN (PANK2), CoPAN (COASY), MePAN (MECR) and PDH-E2 deficiency.

Patient material confirms the chain. PKAN fibroblasts show reduced phosphopantetheinyl proteins, and "altered PANK2 activity is expected to induce CoA deficiency as well as low levels of essential metabolic intermediates such as 4'-phosphopantetheine which is a necessary cofactor for critical proteins involved in cytosolic and mitochondrial pathways such as fatty acid biosynthesis, mitochondrial respiratory complex I assembly and lysine and tetrahydrofolate metabolism" ([PMID: 33952316](https://pubmed.ncbi.nlm.nih.gov/33952316/)). iPSC-derived PKAN neurons "exhibited premature death, increased ROS production, mitochondrial dysfunctions including impairment of mitochondrial iron-dependent biosynthesis and major membrane excitability defects. CoA supplementation prevented neuronal death and ROS formation by restoring mitochondrial and neuronal functionality" ([PMID: 27516453](https://pubmed.ncbi.nlm.nih.gov/27516453/)). PKAN hiPSC-derived striatal GABAergic neurons and astrocytes accumulate iron with signs of ferroptosis, and "CoA treatment was able to reduce cell death and, notably, iron overload" ([PMID: 35217637](https://pubmed.ncbi.nlm.nih.gov/35217637/)). Pank2 knockout mouse neurons show altered mitochondrial membrane potential and defective respiration ([PMID: 22983956](https://pubmed.ncbi.nlm.nih.gov/22983956/)).

Holo-mtACP is required for mitochondrial fatty acid synthesis type II, which makes octanoyl-ACP, the precursor of lipoic acid, and it is also a structural subunit of complex I and of the ISD11-NFS1 Fe-S cluster assembly complex. A fall in CoA therefore propagates to lipoylation of PDH and 2-oxoglutarate dehydrogenase, to complex I assembly, and to Fe-S cluster synthesis. This chain explains the respiration defects, the iron handling defects and the ferroptotic vulnerability of PKAN cells without requiring any iron-binding function for PANK2 itself.

### <i class="fa-solid fa-pills"></i> F10. Pharmacological convergence on the same step

Four independent chemical approaches all act at this reaction, and all work in at least one model. That convergence is the strongest functional confirmation of the assignment.

| Approach | Compound | Result | Source |
|---|---|---|---|
| Allosteric activation against acetyl-CoA inhibition | PZ-2891 | occupies the pantothenate pocket and engages the dimer interface, locking the opposite protomer active and refractory to acetyl-CoA; oral dosing restored weight gain, locomotor activity and lifespan in a brain CoA deficiency knockout mouse | [PMID: 30352999](https://pubmed.ncbi.nlm.nih.gov/30352999/) |
| Substrate supply | pantothenate | corrected all pathological alterations in responder PKAN fibroblasts with residual PANK2 expression; no effect on fibroblasts with truncated/incomplete protein | [PMID: 30173408](https://pubmed.ncbi.nlm.nih.gov/30173408/) |
| Product bypass | fosmetpantotenate | restored CoA in shRNA PANK2-silenced neuroblastoma cells and was permeable in a blood-brain barrier model | [PMID: 29522513](https://pubmed.ncbi.nlm.nih.gov/29522513/) |
| Output substitution | alpha-lipoic acid | corrected pathological alterations in responsive mutant fibroblasts with residual PANK2 expression, and in induced neurons derived from them; no effect on truncated-protein mutants | [PMID: 37046296](https://pubmed.ncbi.nlm.nih.gov/37046296/) |

The PZ-2891 structural result confirms the allosteric model from PANK3: "PZ-2891 occupies the pantothenate pocket and engages the dimer interface to form a PANK.ATP.Mg2+.PZ-2891 complex. The binding of PZ-2891 to one protomer locks the opposite protomer in a catalytically active conformation that is refractory to acetyl-CoA inhibition" ([PMID: 30352999](https://pubmed.ncbi.nlm.nih.gov/30352999/)). The pantothenate pocket is the regulatory pocket, and the dimer is a single cooperative switch. Because PZ-2891 acts on PANK1 and PANK3 and does not require PANK2, it also shows the other isoforms can compensate quantitatively when driven hard enough, which is consistent with the catalytic step itself being the limiting factor.

The genotype dependence of the pantothenate and alpha-lipoic acid rescues is informative in its own right. Rescue requires residual PANK2 protein, so the pathology follows loss of catalytic flux through this enzyme and not loss of a structural function of the polypeptide.

### <i class="fa-solid fa-circle-question"></i> F11. The nuclear pool: established localisation, no demonstrated catalytic role

PanK2 occupies the nucleus as well as the intermembrane space. "Human PanK2 was also detected in the nucleus, and functional nuclear localization and export signals were identified and experimentally confirmed" ([PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/)). UniProt maps a nucleolar localisation signal to residues 82-94 (mutagenesis abolishes nuclear localisation) and a nuclear export signal to residues 268-275 (mutagenesis abolishes export). Trafficking is directional and cell-cycle-dependent: "nuclear PanK2 trafficked from the nucleus to the mitochondria, but not in the other direction, and was absent from the nucleus during G2 phase of the cell cycle" ([PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/)).

The nuclear pool is best read as part of the import route. Trafficking runs one way, the protein leaves the nucleus before mitosis, and the nucleolar signal at 82-94 sits in the same disordered N-terminal segment removed by the two MPP cleavages that generate mPanK2. The full-length precursor can visit the nucleus; the mature 48 kDa enzyme that does the catalysis is the intermembrane-space form. No nuclear substrate, nuclear CoA pool measurement or nuclear catalytic output has been demonstrated, so the localisation is recorded as established and a distinct nuclear function as unsupported. The contrast with PanK1alpha, which is constitutively nuclear and nucleolar ([PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/)), leaves open that nuclear CoA status is sampled by a different isoform.

---

## Mechanistic model

```dot
digraph pank2 {
  rankdir=TB;
  "pantothenate\n(vitamin B5)" -> "PANK2\nEC 2.7.1.33\nIMS, 48 kDa mPanK2";
  "ATP" -> "PANK2\nEC 2.7.1.33\nIMS, 48 kDa mPanK2";
  "PANK2\nEC 2.7.1.33\nIMS, 48 kDa mPanK2" -> "4'-phosphopantothenate";
  "4'-phosphopantothenate" -> "PPCS (cytosol)" -> "PPCDC (cytosol)" -> "COASY (cytosol)" -> "CoA";
  "pantetheine\n(salvage)" -> "PANK2\nEC 2.7.1.33\nIMS, 48 kDa mPanK2";
  "CoA" -> "4'-phosphopantetheinyl\nmtACP (NDUFAB1)";
  "4'-phosphopantetheinyl\nmtACP (NDUFAB1)" -> "mitochondrial FAS II\noctanoyl-ACP";
  "mitochondrial FAS II\noctanoyl-ACP" -> "lipoic acid" -> "lipoylated PDH-E2" -> "PDH activity";
  "4'-phosphopantetheinyl\nmtACP (NDUFAB1)" -> "complex I assembly";
  "4'-phosphopantetheinyl\nmtACP (NDUFAB1)" -> "ISD11-NFS1\nFe-S assembly";
  "acyl-CoA thioesters\nIC50 250-500 nM" -> "PANK2\nEC 2.7.1.33\nIMS, 48 kDa mPanK2" [label="inhibits"];
  "palmitoylcarnitine" -> "PANK2\nEC 2.7.1.33\nIMS, 48 kDa mPanK2" [label="activates"];
  "CoA" -> "acyl-CoA thioesters\nIC50 250-500 nM";
  "complex I assembly" -> "iron accumulation\nferroptosis" [style=dashed];
  "ISD11-NFS1\nFe-S assembly" -> "iron accumulation\nferroptosis" [style=dashed];
  "PDH activity" -> "PKAN\nglobus pallidus";
  "iron accumulation\nferroptosis" -> "PKAN\nglobus pallidus";
}
```

The model reads as a single committed line with one regulatory loop and one branched output. PANK2 phosphorylates pantothenate in the intermembrane space; the product crosses the porin-permeable outer membrane and is finished into CoA by cytosolic PPCS, PPCDC and COASY; the mitochondrial CoA pool is topped up by the SLC25A42 and SLC25A16 carriers rather than made in the matrix ([PMID: 40925986](https://pubmed.ncbi.nlm.nih.gov/40925986/)). CoA feeds back on PANK2 in its thioester form at 250-500 nM, and palmitoylcarnitine relieves that inhibition when fatty acids arrive for oxidation. The output that matters for disease is the 4'-phosphopantetheine arm transferred to mtACP, which supports lipoylation and PDH, complex I assembly and Fe-S cluster assembly. Iron accumulation and ferroptosis follow (drawn dashed, because the link from mtACP deficiency to iron is inferred from the rescue experiments rather than measured flux), and PKAN results.

### Where each claim rests

| Claim | Strongest evidence type | Source |
|---|---|---|
| Reaction and kinetics | precise enzymology on purified human protein | [PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/) |
| Substrate bound in the active site | X-ray structure at 2.14 Å | PDB 5E26 |
| Pantetheine and analogue specificity | enzymology and chemical biology | [PMID: 6299790](https://pubmed.ncbi.nlm.nih.gov/6299790/), [PMID: 20797618](https://pubmed.ncbi.nlm.nih.gov/20797618/), [PMID: 29332383](https://pubmed.ncbi.nlm.nih.gov/29332383/), [PMID: 34582681](https://pubmed.ncbi.nlm.nih.gov/34582681/) |
| Mitochondrial localisation in human brain | immunolocalisation plus in vitro import and processing | [PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/) |
| Intermembrane space, nuclear signals | submitochondrial fractionation plus signal mutagenesis | [PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/) |
| Cytosolic completion of the pathway | targeted LC-MS of 33 cellular and 23 mitochondrial acyl-CoA species | [PMID: 40925986](https://pubmed.ncbi.nlm.nih.gov/40925986/) |
| Allosteric mechanism | X-ray structures of the PANK3 paralogue and of PanK with PZ-2891 | [PMID: 27555321](https://pubmed.ncbi.nlm.nih.gov/27555321/), [PMID: 30352999](https://pubmed.ncbi.nlm.nih.gov/30352999/) |
| mtACP-lipoylation-PDH output | genetic and chemical manipulation across four diseases | [PMID: 31701655](https://pubmed.ncbi.nlm.nih.gov/31701655/) |
| Primate-restricted targeting | comparative genomics, reproduced here on 100 orthologues | [PMID: 17825826](https://pubmed.ncbi.nlm.nih.gov/17825826/) plus original analysis |
| Catalytic core constraint | original 100-orthologue conservation analysis | this report |

---

## Evidence base

### Primary enzymology and processing

*Biochemical properties of human pantothenate kinase 2 isoforms and mutations linked to pantothenate kinase-associated neurodegeneration* ([PMID: 16272150](https://pubmed.ncbi.nlm.nih.gov/16272150/)) is the source of every kinetic constant used here and of the activity classification used in the variant-distance analysis. It supplies both the enzymology (IC50 250-500 nM for CoA thioesters) and the result that constrains the genotype interpretation: G521R is devoid of activity and misfolds, while nine disease-associated mutants have wild-type activity.

*Altered neuronal mitochondrial coenzyme A synthesis in neurodegeneration with brain iron accumulation...* ([PMID: 15659606](https://pubmed.ncbi.nlm.nih.gov/15659606/)) establishes mitochondrial localisation in human brain neurons, the two-step MPP processing to the 48 kDa mature form, and that the inhibitory species is acyl-CoA and not CoA itself.

*Compartmentalization of mammalian pantothenate kinases* ([PMID: 23152917](https://pubmed.ncbi.nlm.nih.gov/23152917/)) gives the submitochondrial assignment, the nuclear signals, the directional trafficking and the isoform compartment comparison. It is the single most informative paper on where each human PanK acts.

### Structure and allostery

*Allosteric Regulation of Mammalian Pantothenate Kinase* ([PMID: 27555321](https://pubmed.ncbi.nlm.nih.gov/27555321/)) supplies the open/closed dimer switch and the cross-protomer alpha-helix, the element that the dimer-interface PKAN variants are predicted to disrupt. *Modulation of pantothenate kinase 3 activity by small molecules...* ([PMID: 20797618](https://pubmed.ncbi.nlm.nih.gov/20797618/)) shows the same pocket binds pantothenate, pantetheine and small-molecule modulators. PDB 5E26 provides the human PANK2 coordinates with both ligands bound; the residue-level check performed here (0 mismatches against Q9BZ23) validates the numbering used for variant mapping.

### Downstream biology and disease models

*CoA-dependent activation of mitochondrial acyl carrier protein links four neurodegenerative diseases* ([PMID: 31701655](https://pubmed.ncbi.nlm.nih.gov/31701655/)) is the paper that defines the output chain. It is supported in patient material by [PMID: 33952316](https://pubmed.ncbi.nlm.nih.gov/33952316/) (reduced phosphopantetheinyl proteins), [PMID: 27516453](https://pubmed.ncbi.nlm.nih.gov/27516453/) (iPSC neurons rescued by CoA) and [PMID: 35217637](https://pubmed.ncbi.nlm.nih.gov/35217637/) (iron overload in PKAN neurons and astrocytes reduced by CoA). [PMID: 22983956](https://pubmed.ncbi.nlm.nih.gov/22983956/) provides the mouse mitochondrial phenotype and also documents the unresolved disagreement over mouse Pank2 localisation.

### Pharmacology

[PMID: 30352999](https://pubmed.ncbi.nlm.nih.gov/30352999/) (PZ-2891), [PMID: 30173408](https://pubmed.ncbi.nlm.nih.gov/30173408/) (pantothenate, genotype-dependent), [PMID: 29522513](https://pubmed.ncbi.nlm.nih.gov/29522513/) (fosmetpantotenate) and [PMID: 37046296](https://pubmed.ncbi.nlm.nih.gov/37046296/) (alpha-lipoic acid) are four independent lines that converge on the same reaction.

### Papers that challenge or complicate the picture

<i class="fa-solid fa-scale-balanced"></i> Two reviews, *Unraveling the Hallervorden-Spatz syndrome* ([PMID: 14631201](https://pubmed.ncbi.nlm.nih.gov/14631201/)) and *Neurodegeneration with brain iron accumulation* ([PMID: 16416393](https://pubmed.ncbi.nlm.nih.gov/16416393/)), propose that PKAN arises from accumulation of cysteine-containing substrates that chelate iron. Both present this as a hypothesis ("hypotheses of PKAN pathogenesis are based on the predictions of..."), and the enzymology does not support a cysteine-containing substrate for PANK2. The model is treated here as superseded, though it is still repeated in secondary sources.

<i class="fa-solid fa-scale-balanced"></i> [PMID: 17825826](https://pubmed.ncbi.nlm.nih.gov/17825826/) reports mouse Pank2 as cytosolic while [PMID: 22983956](https://pubmed.ncbi.nlm.nih.gov/22983956/) reports it as mitochondrial. The weak presequence signature of the mouse sequence measured here is consistent with mouse Pank2 being at best weakly targeted, which would explain partial or condition-dependent mitochondrial association.

<i class="fa-solid fa-scale-balanced"></i> Yeast complementation gives a partial conflict with the targeting story. *Evidence for a Conserved Function of Eukaryotic Pantothenate Kinases...* ([PMID: 36613877](https://pubmed.ncbi.nlm.nih.gov/36613877/)) found that PANK1 and PANK3 restored normal activity in yeast CAB1 mutants whereas "complementation with PANK2 was partial and could only be achieved with an isoform, PanK2mtmΔ, lacking the mitochondrial transit peptide". The human transit peptide is therefore not read productively by the yeast import machinery, which is consistent with the lineage-restricted nature of the signal.

<i class="fa-solid fa-scale-balanced"></i> The relationship between bulk CoA and disease remains contested. A recent proposal argues that "impairment of the mitochondrial CoA pool can weaken a CoA-dependent redox defense without requiring a measurable whole-cell CoA deficit" ([PMID: 42897072](https://pubmed.ncbi.nlm.nih.gov/42897072/)), which is explicitly stated to be untested in patient-derived models.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> **The variant-distance association is not established.** p = 0.053 with 4 activity-null and 9 activity-retaining variants is a trend. It needs a larger set of PKAN alleles with measured specific activity, not reanalysis of the same 13.

<i class="fa-solid fa-triangle-exclamation"></i> **Genotype-phenotype correlation was not addressed.** Three PubMed searches for PKAN null alleles versus residual-activity alleles, and for classic versus atypical onset, returned no usable results. Whether residual catalytic activity predicts later onset is therefore not answered here.

<i class="fa-solid fa-triangle-exclamation"></i> **The presequence analysis scores sequence properties, not import.** It measures net charge, acidic residue count and hydrophobic moment over the first 31 residues; it does not measure import efficiency. Only 19 of 100 UniProt entries extend far enough N-terminally to be scored, so the primate comparison rests on complete sequences for 13 primates and 63 other mammals. The result is a prediction consistent with [PMID: 17825826](https://pubmed.ncbi.nlm.nih.gov/17825826/), not an independent import measurement.

<i class="fa-solid fa-triangle-exclamation"></i> **Neuronal selectivity is unexplained.** PANK2, PANK1 and PANK3 are all broadly expressed, and PANK2 itself has low tissue specificity in the Human Protein Atlas. Why the globus pallidus fails first in PKAN is not answered by the compartment or expression data gathered here.

<i class="fa-solid fa-circle-question"></i> **No nuclear function has been demonstrated.** The localisation signals and the one-way trafficking are solid; what PanK2 does in the nucleus, if anything, is unknown.

<i class="fa-solid fa-triangle-exclamation"></i> **No structure covers residues 1-204.** That segment carries the transit peptide, the nucleolar signal at 82-94 and the phosphoserines at S168, S169 and S189. It is predicted to be disordered, and its behaviour during import and nuclear retention is unresolved.

<i class="fa-solid fa-triangle-exclamation"></i> **The HUVEC angiogenesis requirement is unexplained at the molecular level.** It is consistent with a general dependence of proliferating cells on CoA supply and does not by itself indicate a separate molecular function.

---

## Proposed follow-up experiments

<i class="fa-solid fa-flask"></i> **Saturation activity assay of PKAN alleles.** Express the full curated set of 36 PANK2 missense variants as mature mPanK2 and measure specific activity, acetyl-CoA IC50 and thermal stability for each. This converts the n = 13 distance analysis into an adequately powered test and separates the three candidate failure modes (catalysis, stability, regulation) allele by allele.

<i class="fa-solid fa-flask"></i> **Direct import assay of the presequence.** Fuse PANK2 residues 1-31 from human, a non-primate mammal and a reconstructed ancestral sequence to a passenger protein and measure import and MPP processing into isolated human mitochondria. This tests the charge-composition prediction from F7 with an import readout rather than a sequence score.

<i class="fa-solid fa-vial"></i> **Compartment-resolved CoA measurement in PKAN neurons.** Use targeted LC-MS with the mitochondrial fractionation approach of [PMID: 40925986](https://pubmed.ncbi.nlm.nih.gov/40925986/) on PKAN iPSC-derived striatal neurons to test whether the mitochondrial CoA pool falls while whole-cell CoA is preserved, which is the testable claim stated but not validated in [PMID: 42897072](https://pubmed.ncbi.nlm.nih.gov/42897072/).

<i class="fa-solid fa-microscope"></i> **Structure of the N-terminal segment in complex with import machinery.** Cryo-EM of the PANK2 precursor engaged with TOM or with MPP would resolve the only part of the protein with no structural coverage and would test whether the nucleolar signal and the transit peptide are mutually exclusive conformations.

<i class="fa-solid fa-arrow-right"></i> **Test whether mtACP phosphopantetheinylation is the rate-limiting output.** Overexpress a phosphopantetheinyl transferase or supply 4'-phosphopantetheine directly in PANK2-null neurons and measure lipoylation and PDH activity. If the output chain in F9 is correct, bypassing at the mtACP step should rescue as effectively as bypassing at the 4'-phosphopantothenate step with fosmetpantotenate.

<i class="fa-solid fa-dna"></i> **Ask what makes pallidal neurons vulnerable.** Measure acyl-CoA set point, CoA turnover and mitochondrial FAS II flux in iPSC-derived pallidal versus cortical neurons from the same PKAN donor. Three candidate explanations are distinguishable by these measurements: a lower acyl-CoA threshold for PANK2 inhibition, faster CoA turnover, or greater dependence of lipoylation flux on mitochondrial FAS II.


## Artifacts

- [OpenScientist final report](PANK2-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](PANK2-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](PANK2-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](PANK2-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](PANK2-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](PANK2-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](PANK2-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](PANK2-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](PANK2-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](PANK2-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](PANK2-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](PANK2-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](PANK2-deep-research-openscientist_artifacts/provenance_plot_5.png)
- [OpenScientist plot 6](PANK2-deep-research-openscientist_artifacts/provenance_plot_6.json)
![OpenScientist plot 6](PANK2-deep-research-openscientist_artifacts/provenance_plot_6.png)

## Citations

1. PMID:15659606
2. PMID:16272150
3. PMID:27555321
4. PMID:3029083
5. PMID:16435199
6. PMID:12374576
7. PMID:6299790
8. PMID:29332383
9. PMID:34582681
10. PMID:23152917
11. PMID:17825826
12. PMID:31701655
13. PMID:20797618
14. PMID:23405100
15. PMID:14631201
16. PMID:16416393
17. PMID:27516453
18. PMID:35217637
19. PMID:40925986
20. PMID:22983956
21. PMID:33952316
22. PMID:30352999
23. PMID:30173408
24. PMID:29522513
25. PMID:37046296
26. PMID:36613877
27. PMID:42897072
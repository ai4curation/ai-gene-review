---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-11-28T21:49:36.555617'
end_time: '2026-11-28T23:34:08.328942'
duration_seconds: 6271.77
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: human
  gene_id: RIGI
  gene_symbol: RIGI
  uniprot_accession: O95786
  protein_description: 'RecName: Full=Antiviral innate immune response receptor RIG-I
    {ECO:0000305}; AltName: Full=ATP-dependent RNA helicase DDX58 {ECO:0000305|PubMed:19211564};
    EC=3.6.4.13 {ECO:0000269|PubMed:19211564}; AltName: Full=DEAD box protein 58;
    AltName: Full=RIG-I-like receptor 1; Short=RLR-1; AltName: Full=RNA sensor RIG-I
    {ECO:0000312|HGNC:HGNC:19102}; AltName: Full=Retinoic acid-inducible gene 1 protein;
    Short=RIG-1; AltName: Full=Retinoic acid-inducible gene I protein; Short=RIG-I;'
  gene_info: Name=RIGI {ECO:0000312|HGNC:HGNC:19102}; Synonyms=DDX58;
  organism_full: Homo sapiens (Human).
  protein_family: Belongs to the helicase family. RLR subfamily.
  protein_domains: CARD_dom. (IPR031964); CARD_RIG-I_r2. (IPR042145); DEAD/DEAH_box_helicase_dom.
    (IPR011545); DEATH-like_dom_sf. (IPR011029); Helicase_ATP-bd. (IPR014001)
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
citation_count: 35
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: RIGI-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: RIGI-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: RIGI-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: RIGI-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** O95786
- **Protein Description:** RecName: Full=Antiviral innate immune response receptor RIG-I {ECO:0000305}; AltName: Full=ATP-dependent RNA helicase DDX58 {ECO:0000305|PubMed:19211564}; EC=3.6.4.13 {ECO:0000269|PubMed:19211564}; AltName: Full=DEAD box protein 58; AltName: Full=RIG-I-like receptor 1; Short=RLR-1; AltName: Full=RNA sensor RIG-I {ECO:0000312|HGNC:HGNC:19102}; AltName: Full=Retinoic acid-inducible gene 1 protein; Short=RIG-1; AltName: Full=Retinoic acid-inducible gene I protein; Short=RIG-I;
- **Gene Information:** Name=RIGI {ECO:0000312|HGNC:HGNC:19102}; Synonyms=DDX58;
- **Organism (full):** Homo sapiens (Human).
- **Protein Family:** Belongs to the helicase family. RLR subfamily.
- **Key Domains:** CARD_dom. (IPR031964); CARD_RIG-I_r2. (IPR042145); DEAD/DEAH_box_helicase_dom. (IPR011545); DEATH-like_dom_sf. (IPR011029); Helicase_ATP-bd. (IPR014001)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "RIGI" matches the protein description above**
2. **Verify the organism is correct:** Homo sapiens (Human).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'RIGI' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **RIGI** (gene ID: RIGI, UniProt: O95786) in human.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# RIGI (DDX58, UniProt O95786): function, localization and pathway role

## Identity verification

<i class="fa-solid fa-circle-check"></i> The target is unambiguous. The UniProt record O95786 was retrieved programmatically and matches the brief on every point.

| Check | Expected from the brief | Found in UniProt O95786 and the literature |
|---|---|---|
| <i class="fa-solid fa-dna"></i> Symbol matches description | RIGI = antiviral innate immune response receptor RIG-I | Confirmed. HGNC:19102, synonym DDX58, 925 residues |
| <i class="fa-solid fa-microscope"></i> Organism | *Homo sapiens* | Confirmed. Mouse and duck orthologues used only for genetic experiments |
| <i class="fa-solid fa-flask"></i> Enzyme class | EC 3.6.4.13 | Confirmed. ATP + H2O = ADP + phosphate + H+, experimental evidence [PMID: 19211564](https://pubmed.ncbi.nlm.nih.gov/19211564/) |
| <i class="fa-solid fa-book-open"></i> Family | Helicase family, RLR subfamily | Confirmed by the UniProt similarity annotation and by the founding paper [PMID: 15208624](https://pubmed.ncbi.nlm.nih.gov/15208624/) |
| <i class="fa-solid fa-table"></i> Domains | IPR031964, IPR042145, IPR011545, IPR011029, IPR014001 | Confirmed. CARD1 1-87, CARD2 92-172, helicase ATP-binding (Hel1) 251-430 with Walker A P-loop 264-271 and DECH motif II 372-375, helicase C-terminal (Hel2) 610-776, RLR C-terminal regulatory domain 794-925 |

No competing human gene carries the symbol RIGI. All literature retrieved under the names RIG-I, DDX58 and RIGI describes this protein, this domain architecture and this organism. The stop condition in the brief does not apply and the research proceeded on the correct gene.

One naming caution for readers: "retinoic acid-inducible gene I" is a historical label from the differentiation screen that found the transcript, and it describes neither the protein's substrate nor its function. "ATP-dependent RNA helicase DDX58" describes the fold and overstates what the enzyme does to RNA, for reasons set out in finding 1.

{{figure:plot_1.png|caption=Domain architecture of human RIG-I (925 aa) from UniProt O95786, showing the tandem CARDs, the bilobed DECH-box helicase core with its Hel2i insertion, and the C-terminal regulatory domain, annotated with ubiquitination sites (K154, K164, K172, K181, K193, K203, K788, K812), phosphorylation sites (S8, T170, T770, S854, S855) and the Singleton-Merten gain-of-function variants C268F and E373A.}}

## Summary

Human RIG-I is a cytosolic pattern-recognition receptor that reads the chemistry of RNA 5' ends. Its one catalytic activity is ATP hydrolysis (EC 3.6.4.13). That hydrolysis is spent on kinetic proofreading and on short-range directional translocation along a duplex, not on processive strand separation. The substrate is double-stranded RNA carrying a free 5'-triphosphate or 5'-diphosphate at a blunt, base-paired end. Three independent chemical filters in the C-terminal regulatory domain (CTD) enforce specificity: the triphosphate pocket counts phosphates, His830 rejects the 2'-O-methylated Cap-1 ends found on mature host mRNA, and Ile875 sterically rejects the 5'-monophosphate ends carried by abundant host RNAs including long polyadenylated mitochondrial transcripts.

Recognition and signalling happen at two different addresses. Sensing is cytosolic: RIG-I is recruited first to viral replication complexes and then concentrates in antiviral stress granules, where G3BP1, PKR and uncapped viral transcripts are co-enriched and where the amplified secondary interferon response is generated. Signalling happens on the mitochondrial outer membrane. After ligand capture and ATP-driven proofreading release the tandem CARDs from Hel2i autorepression, the E3 ligase RIPLET (RNF135) deposits K63-linked polyubiquitin that clamps four 2CARD units into a helical tetramer, with a measured Ub4:2CARD stoichiometry of 3:4. That tetramer has the symmetry of a MAVS CARD filament and nucleates prion-like MAVS polymerisation on the mitochondrion, which recruits TRAF proteins and activates TBK1/IKKe to phosphorylate IRF3 and IRF7, and the IKK complex to activate NF-kB. The output is type I and type III interferon plus proinflammatory cytokines.

Which infections depend on RIG-I follows from this ligand chemistry. Across 15 viruses with single-knockout evidence, all 6 negative-strand RNA viruses tested require RIG-I and none requires MDA5, while all 3 picornaviruses tested require MDA5 and none requires RIG-I. DNA viruses enter the RIG-I column only indirectly, through RNA polymerase III transcription of AT-rich cytosolic DNA into 5'-triphosphate dsRNA. The genetic evidence that RIPLET and not TRIM25 is the obligatory E3 ligase for endogenous RIG-I is corroborated from an independent direction: domestic chickens have co-lost RIGI and RNF135, mallard ducks retain both, and reinstating both genes in chickens potentiates RIG-I output with increased inflammation and mortality and no change in virus replication.

## Key findings

### 1. The catalysed reaction is ATP hydrolysis spent on kinetic proofreading

<i class="fa-solid fa-circle-check"></i> RIG-I hydrolyses ATP (ATP + H2O = ADP + phosphate + H+, EC 3.6.4.13, experimental evidence [PMID: 19211564](https://pubmed.ncbi.nlm.nih.gov/19211564/)) at a composite superfamily-2 site formed between the two RecA-like lobes Hel1 and Hel2, built from the Walker A P-loop at residues 264-271 and the DECH motif II at 372-375. The founding study already separated the two halves of the protein by function: "A helicase domain with intact ATPase activity was responsible for the dsRNA-mediated signaling. The caspase recruitment domain transmitted 'downstream' signals, resulting in the activation of transcription factors NF-kappaB and IRF-3" ([PMID: 15208624](https://pubmed.ncbi.nlm.nih.gov/15208624/)).

Transient-state kinetics resolved what the energy buys. The autoinhibited receptor already discriminates against self-RNA through fast off rates at the CTD. ATP binding alone makes the protein promiscuous for RNA. ATP hydrolysis then dissociates self-RNAs faster than it dissociates 5'ppp dsRNA, and it drives directional translocation from the duplex end into the stem, regulated by helicase motif IVa, with the 5'ppp end throttling translocation so that an oligomer can thread and build ([PMID: 30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/)). An independent structural study reached the same conclusion: ATP hydrolysis removes RIG-I from lower-affinity self-RNAs ([PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/)).

Human disease genetics closes the argument. Singleton-Merten syndrome 2 variants that bind ATP without hydrolysing it signal constitutively ([PMID: 30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/)), and the P-loop variant C268F signals independently of ATP while remaining RNA-dependent, because the mutation induces a structural conformation similar to the one ATP induces ([PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/)). Removing the error-correcting hydrolysis step produces autoinflammation in a whole organism. The reaction catalysed is therefore in service of receptor fidelity and assembly, and the measured output of the enzyme is a correctly built signalling platform rather than unwound RNA.

### 2. Substrate specificity is a set of discrete chemical filters on the RNA 5' end

<i class="fa-solid fa-circle-check"></i> Thirteen RNA end chemistries were scored against the structural and biochemical literature. Seven are rejected outright, two are partial, and four are full agonists. The ligand is read in two places at once: the CTD caps the blunt end of the duplex and reads the 5' end chemistry, while the helicase core clamps the duplex backbone in a sequence-independent way.

| RNA end chemistry | Status | Structural basis | Evidence |
|---|---|---|---|
| 5'ppp blunt-ended dsRNA | Agonist | CTD reads the triphosphate; Hel1-Hel2-Hel2i clamps the duplex | [PMID: 15208624](https://pubmed.ncbi.nlm.nih.gov/15208624/), [PMID: 26733676](https://pubmed.ncbi.nlm.nih.gov/26733676/) |
| 5'pp blunt-ended dsRNA | Agonist | Diphosphate suffices; reovirus genome ends | UniProt literature curation |
| 5'ppp dsRNA, Cap-0 (m7Gppp) | Agonist | m7G accommodated in a cavity opened by a conformational change in helicase motif IVa; near-identical Kd to 5'ppp | [PMID: 26733676](https://pubmed.ncbi.nlm.nih.gov/26733676/) |
| 5'ppp dsRNA, Cap-1 (2'-O-methyl) | <i class="fa-solid fa-circle-xmark"></i> Rejected | His830 discriminates Cap-0 from Cap-1; m7G plus 2'-O-methyl weakens affinity about 200-fold; H830A restores binding and signalling | [PMID: 26733676](https://pubmed.ncbi.nlm.nih.gov/26733676/) |
| 5'-monophosphate dsRNA | <i class="fa-solid fa-circle-xmark"></i> Rejected | Conserved Ile875 in the CTD sterically occludes the pocket; I875A is activated by long polyA-bearing mitochondrial RNA | [PMID: 37831086](https://pubmed.ncbi.nlm.nih.gov/37831086/) |
| 5'-OH dsRNA | Residual only | No triphosphate to read | [PMID: 37831086](https://pubmed.ncbi.nlm.nih.gov/37831086/) |
| 5'ppp with a 5' overhang | <i class="fa-solid fa-circle-xmark"></i> Rejected | An overhang at the triphosphate end blocks CTD end-capping | UniProt literature curation |
| Blunt dsRNA with no 5' phosphate | Partial | Weak, length-dependent, needs high concentration | UniProt literature curation |
| Long dsRNA (>1 kb) without 5'ppp | <i class="fa-solid fa-circle-xmark"></i> Rejected | MDA5 territory | [PMID: 16625202](https://pubmed.ncbi.nlm.nih.gov/16625202/) |
| ssRNA with 5'ppp or Cap-0 | <i class="fa-solid fa-circle-xmark"></i> Rejected | Duplex required for the Hel2i clamp; both are non-binding and signalling inactive | [PMID: 26733676](https://pubmed.ncbi.nlm.nih.gov/26733676/) |
| dsDNA, direct | <i class="fa-solid fa-circle-xmark"></i> Rejected | Not a substrate; acts through a Pol III transcript | [PMID: 19609254](https://pubmed.ncbi.nlm.nih.gov/19609254/) |
| rRNA ITS2 fragment, 5'-OH plus 2',3'-cyclic phosphate | Agonist | G-quadruplex motif binds GTP in trans | [PMID: 32946572](https://pubmed.ncbi.nlm.nih.gov/32946572/) |
| HCV 5'ppp plus 3' poly-U/UC | Agonist | 34-nt poly-uridine core with interspersed ribocytosines | [PMID: 22912574](https://pubmed.ncbi.nlm.nih.gov/22912574/) |

{{figure:plot_5.png|caption=Substrate specificity of human RIG-I across 13 RNA end chemistries, scored as agonist, partial or rejected, with the structural basis annotated. The two discriminating residues in the CTD triphosphate pocket are His830, which filters 2'-O-methylation, and Ile875, which filters 5'-monophosphate ends.}}

The discrimination is explicitly a self versus non-self problem. Host mRNA is protected by m7G capping plus 2'-O-methylation of the first transcribed nucleotide, and the host non-coding RNAs that escape capping carry 5'-monophosphate termini excluded by Ile875. What RIG-I senses is the chemistry that viral replication and transcription leave behind.

### 3. The pathway role is nucleation of a MAVS filament, licensed by K63-linked ubiquitin

<i class="fa-solid fa-circle-check"></i> RIG-I has no kinase or ligase activity on the signalling branch. Its role is structural: it builds a template with the right symmetry. Ub4 binds RIG-I 2CARD with 3:4 stoichiometry and cooperatively induces a 2CARD tetramer, measured directly by multi-signal sedimentation velocity analytical ultracentrifugation ([PMID: 31697400](https://pubmed.ncbi.nlm.nih.gov/31697400/)). The same study found that MDA5 2CARD binds Ub4 and Ub7 only weakly, at 1:1 and 2:1, and is not oligomerised by them, so the two RLRs reach the same downstream adaptor by different routes. The polyubiquitin chain stabilises the two-CARD tetramer required for MAVS assembly, and MAVS then forms a prion-like aggregate ([PMID: 27252702](https://pubmed.ncbi.nlm.nih.gov/27252702/)).

The ubiquitin chemistry has been reconstituted from purified components. Ube2D3 acting with the Riplet ligase drives covalent polyubiquitin conjugation onto RIG-I, while Ube2N preferentially makes unanchored chains, and in the presence of those chains RIG-I induces MAVS aggregation directly on mitochondria ([PMID: 28469175](https://pubmed.ncbi.nlm.nih.gov/28469175/)). Lys-172 in CARD2 is the critical acceptor for MAVS binding, with Lys-154 and Lys-164 as additional RNF135 and TRIM4 sites. Downstream of MAVS the route is conventional: TRAF recruitment, TBK1 and IKKe phosphorylating IRF3 and IRF7, the IKK complex activating NF-kB, and transcription of type I and type III interferon with interferon-stimulated genes.

{{figure:plot_2.png|caption=The RIG-I pathway: cytosolic capture of 5'ppp dsRNA by the CTD, ATP-driven proofreading and translocation, release of the tandem CARDs from Hel2i autorepression, RIPLET-deposited K63 polyubiquitin clamping a 2CARD tetramer, nucleation of the prion-like MAVS filament on the mitochondrial outer membrane, and activation of TBK1/IKKe to IRF3/IRF7 and IKK to NF-kB.}}

### 4. RIPLET (RNF135) is the non-redundant E3 ligase and works as an avidity-gated co-receptor

<i class="fa-solid fa-circle-check"></i> This finding corrects a widely cited model. Riplet-deficient mice were generated and their fibroblasts, macrophages and conventional dendritic cells failed to produce interferon and other cytokines after infection with several RNA viruses; RIG-I activation was abolished and the mice were more susceptible to vesicular stomatitis virus, while Riplet was dispensable for B-DNA and DNA virus responses ([PMID: 21147464](https://pubmed.ncbi.nlm.nih.gov/21147464/)). A direct three-way knockout comparison then showed that deleting Trim25 does not affect the interferon response to influenza A virus, influenza B virus, Sendai virus or several RIG-I agonists, whereas deleting Rig-i or Riplet completely abrogates it, in mouse and human cell lines and in primary human bronchial epithelial cells ([PMID: 31335993](https://pubmed.ncbi.nlm.nih.gov/31335993/)). Most of the TRIM25 literature rests on exogenous expression.

<i class="fa-solid fa-lightbulb"></i> The mechanism explains why a second protein is needed at all. RIPLET uses its dimeric structure and a bivalent binding mode to preferentially recognise and ubiquitinate RIG-I that is already pre-oligomerised on dsRNA, and it can cross-bridge RIG-I filaments formed on longer duplexes to induce aggregate-like assemblies ([PMID: 31006531](https://pubmed.ncbi.nlm.nih.gov/31006531/)). A single RIG-I molecule transiently bound to a short or self RNA is never ubiquitinated and cannot signal. This is an avidity check layered on top of the CTD chemical filters and the ATPase proofreading step, and it is the physical means by which the system measures RNA length. Mapping places the acceptor at Lys-788 in the repressor domain, where Riplet-mediated K63-linked polyubiquitination releases autorepression of the N-terminal CARDs ([PMID: 23950712](https://pubmed.ncbi.nlm.nih.gov/23950712/)).

### 5. Two addresses: sensing in cytosolic condensates, signalling at the mitochondrion

<i class="fa-solid fa-microscope"></i> Time-resolved imaging of Newcastle disease virus infection separated the steps in time and space. RIG-I is recruited to viral replication complexes and triggers minimal primary type I interferon; it subsequently localises to antiviral stress granules induced after replication-complex formation, and inhibiting those granules attenuates secondary interferon production ([PMID: 26862753](https://pubmed.ncbi.nlm.nih.gov/26862753/)). The granules selectively capture positive-strand, poly(A)+, uncapped read-through viral transcripts, which identifies what RIG-I is reading there and matches the end chemistry in finding 2.

Bimolecular fluorescence complementation combined with super-resolution microscopy showed that on activation TRIM25 redistributes into cytoplasmic dots associated with stress granules, while RIG-I associates with TRIM25 and stress granules and then with mitochondrial MAVS ([PMID: 27807226](https://pubmed.ncbi.nlm.nih.gov/27807226/)). MAVS competes with TRIM25 for RIG-I binding, which enforces the direction of travel: licensing in the granule compartment first, mitochondrial docking second. Recruitment to that compartment runs through G3BP1, which binds RIG-I through its C-terminal RGG domain and co-localises with RIG-I and with infecting vesicular stomatitis virus ([PMID: 30804210](https://pubmed.ncbi.nlm.nih.gov/30804210/)). YWHAE (14-3-3 epsilon) drives RIG-I to the mitochondrion ([PMID: 22607805](https://pubmed.ncbi.nlm.nih.gov/22607805/)) and ECSIT bridges it into the MAVS complex there ([PMID: 25228397](https://pubmed.ncbi.nlm.nih.gov/25228397/)).

The reported plasma membrane, ruffle membrane, actin cytoskeleton and tight junction pools reflect CARD-mediated actin association, not separate signalling platforms.

### 6. DNA viruses are sensed indirectly, through RNA polymerase III

<i class="fa-solid fa-circle-check"></i> AT-rich double-stranded DNA introduced into the cytosol is transcribed by RNA polymerase III into dsRNA carrying a 5'-triphosphate, and it is that transcript, not the DNA, that activates RIG-I to induce type I interferon and NF-kB ([PMID: 19609254](https://pubmed.ncbi.nlm.nih.gov/19609254/)). The same route explains the sensing of the Epstein-Barr virus EBER small RNAs, which are Pol III transcripts.

Three independent lines show the axis operates during real infection. Vaccinia virus E3 blocks poly(dA-dT) signalling through its dsRNA-binding domain rather than its Z-DNA-binding domain, consistent with sequestration of the Pol III product ([PMID: 20519457](https://pubmed.ncbi.nlm.nih.gov/20519457/)). African swine fever virus I267L blocks the Pol III to RIG-I axis by disrupting the Riplet-RIG-I interaction and impairing Riplet-mediated K63 polyubiquitination of RIG-I; I267L-deficient virus induces more interferon-beta and is attenuated in pigs ([PMID: 35089988](https://pubmed.ncbi.nlm.nih.gov/35089988/)). RIG-I knockout abolishes poly(dA:dT)-driven restriction of HSV-2 in human cervical epithelial cells ([PMID: 33664729](https://pubmed.ncbi.nlm.nih.gov/33664729/)).

<i class="fa-solid fa-circle-xmark"></i> Consistent with the indirect route, the full QuickGO annotation set for O95786 contains no experimentally supported DNA-binding term. The only experimental nucleic-acid-binding annotations are double-stranded RNA binding (GO:0003725, IDA and IMP) and single-stranded RNA binding (GO:0003727, IMP).

### 7. Virus dependency tracks 5' end chemistry

<i class="fa-solid fa-dna"></i> Single-knockout evidence across 15 viruses splits cleanly by genome replication strategy. Scores are 2 = required, 1 = partial or redundant with the other sensor, 0 = dispensable.

| Genome class | Viruses tested | Mean RIG-I requirement | Mean MDA5 requirement |
|---|---|---|---|
| Negative-strand ssRNA | 6 (NDV, Sendai, influenza A, influenza B, VSV, RSV) | 2.00 | 0.17 |
| Positive-strand ssRNA | 6 (JEV, HCV, dengue, EMCV, Mengo, Theiler's) | 0.83 | 1.17 |
| dsRNA | 1 (reovirus) | 1.00 | 1.00 |
| dsDNA, through Pol III | 2 (EBV EBERs, vaccinia / poly(dA-dT)) | 2.00 | 0.00 |

All 6 negative-strand RNA viruses require RIG-I and none requires MDA5 ([PMID: 16625202](https://pubmed.ncbi.nlm.nih.gov/16625202/), [PMID: 17942531](https://pubmed.ncbi.nlm.nih.gov/17942531/)). All 3 picornaviruses require MDA5 and none requires RIG-I ([PMID: 16625202](https://pubmed.ncbi.nlm.nih.gov/16625202/)). Reovirus and dengue signal through either sensor, so each is individually dispensable, while RIG-I is essential for influenza A, influenza B and respiratory syncytial virus ([PMID: 17942531](https://pubmed.ncbi.nlm.nih.gov/17942531/)). LGP2 sits upstream of both receptors: it is required for RIG-I- and MDA5-mediated antiviral responses, with its ATPase activity needed for the response to viruses but dispensable for synthetic ligands ([PMID: 20080593](https://pubmed.ncbi.nlm.nih.gov/20080593/)).

{{figure:plot_4.png|caption=Genetic-knockout evidence for RIG-I versus MDA5 requirement across 15 viruses, grouped by genome class. Dark = required, mid = partial or redundant, pale = dispensable, with supporting PMIDs annotated per row. The split follows replication chemistry: viruses that leave a free 5'-triphosphate on a blunt duplex end fall in the RIG-I column.}}

<i class="fa-solid fa-virus"></i> Hepatitis C virus defines the composite ligand at nucleotide resolution. The 34-nucleotide poly-uridine core of the 3' poly-U/UC tract is essential for RIG-I activation, and interspersed ribocytosine nucleotides between the poly-U sequences are required for optimal signal induction ([PMID: 22912574](https://pubmed.ncbi.nlm.nih.gov/22912574/)). The transfer experiment carries the most weight: appending the U-core to a 5'ppp RNA that lacks PAMP activity confers non-self recognition and innate immune signalling by RIG-I. A survey of 14 transmitted/founder HCV variants from acute-infection patients found that recognition depends primarily on U-core length ([PMID: 26311867](https://pubmed.ncbi.nlm.nih.gov/26311867/)). The receptor reads a 5' end chemistry plus a duplex-forming sequence, and both parts are transferable.

### 8. One documented exception to the 5'-triphosphate rule, and it explains an anomalous annotation

<i class="fa-solid fa-scale-balanced"></i> An endogenous RIG-I ligand derived from the internal transcribed spacer 2 region of 45S ribosomal RNA is generated by partial RNase A digestion in vitro, by RNase A protein transfection, or by RNase L activation ([PMID: 32946572](https://pubmed.ncbi.nlm.nih.gov/32946572/)). These fragments carry a 5'-hydroxyl and a 2',3'-cyclic phosphate, so they have no covalent 5'-triphosphate at all. Their immunostimulatory property depends on the 2',3'-cyclic phosphate and on a G-quadruplex sequence motif that binds GTP.

The exception clarifies the rule. RIG-I reads the presence of a nucleotide triphosphate at a duplex end, however that triphosphate arrives. A fragment that folds a G-quadruplex and holds a GTP in trans presents the same feature as a covalent 5'ppp. This also supplies a physical explanation for the otherwise anomalous GTP-binding term attached to RIG-I in GO, since the GTP is a property of the ligand. The route links RIG-I to the OAS-RNase L arm of the interferon response, because RNase L cleavage of host rRNA during infection generates ligands that re-feed RIG-I. ADAR1 editing acts as the counterweight that keeps endogenous duplexes below the RLR activation threshold ([PMID: 31404141](https://pubmed.ncbi.nlm.nih.gov/31404141/)), and sterile activation of cytosolic RNA sensors by endogenous ligands is an established disease mechanism ([PMID: 37292201](https://pubmed.ncbi.nlm.nih.gov/37292201/)).

### 9. Chickens have co-lost RIGI and RNF135, and reinstating both is damaging

<i class="fa-solid fa-dna"></i> RIG-I and RNF135 are both absent in domestic chickens and conserved in mallard ducks ([PMID: 41132682](https://pubmed.ncbi.nlm.nih.gov/41132682/)). The two genes were reinstated in chickens by transgenesis and the birds challenged with H7N1 avian influenza. Expressing RIG-I alone gave severe disease, persistent weight loss and increased viral replication. Simultaneous expression of RIG-I and RNF135 potentiated RIG-I activity and was associated with an exacerbated inflammatory response and increased mortality without influencing virus replication. Two further avian influenza viruses reproduced the result, and the damaging effect required a minimum degree of viral virulence. Uninfected RIG-I-expressing birds already showed shifted T and B cell compartments.

Two conclusions follow. Co-loss in one lineage with joint retention in another is evolutionary evidence that RIG-I and RIPLET form a single functional unit, arrived at independently of the mouse and human knockout genetics in finding 4. The gain-of-function phenotype is the reciprocal test: RNF135 raises RIG-I output when both are present, which is what an obligate co-receptor should do. The output is capped by immunopathology rather than by antiviral benefit, since the added inflammation and mortality came with no change in virus titre. That gives a functional reason for the heavy negative regulation layered onto RIG-I in species that keep it: RNF125 at K181, MARCHF5 at K193 and K203, TRIM40, CBL at K812, the deubiquitinases CYLD, USP3, USP27X and USP17L2, CK2 phosphorylation at T770, S854 and S855, S8 and T170 phosphorylation reversed by PPP1CA and PPP1CC, ISGylation, SUMOylation, HDAC6, IRGM-dependent autophagy and CCDC50-mediated selective autophagy.

### 10. The GO annotation record under-represents the enzymology

<i class="fa-solid fa-table"></i> All 199 GO annotation statements for O95786 were retrieved from the QuickGO annotation service and their term names resolved in batches against the GO ontology service. The statements cover 45 distinct terms: 126 experimental (EXP, IDA, IPI, IMP, IGI, IEP), 46 author statements (TAS), 27 computational or inferred (IEA 19, IBA 6, ISS 2). Thirty-five terms carry at least one experimental statement, but only 12 have two or more independent supporting references.

| Aspect | Term | Statements | Evidence |
|---|---|---|---|
| MF | GO:0005515 protein binding | 69 | 46 distinct IPI references |
| MF | GO:0016887 ATP hydrolysis activity | 1 | single IMP |
| MF | GO:0003724 RNA helicase activity | 1 | single IMP |
| MF | GO:0008270 zinc ion binding | 1 | single IDA |
| MF | GO:0005525 GTP binding | 1 | single IMP, anomalous |
| BP | GO:0032728 positive regulation of IFN-beta production | 5 references | IDA and IMP |
| BP | GO:0032727 positive regulation of IFN-alpha production | 3 references | IDA and IMP |
| BP | GO:0039529 RIG-I signaling pathway | 2 references | IDA and IMP |
| CC | cytoplasm | 4 | IDA |
| CC | cytosol, plasma membrane, tight junction, actin cytoskeleton, ruffle membrane, ribonucleoprotein complex | 1 each | IDA |

{{figure:plot_3.png|caption=Evidence audit of all 199 GO annotation statements for UniProtKB O95786, separating experimental support from author statements and computational inference, with the reference count behind each term.}}

<i class="fa-solid fa-triangle-exclamation"></i> The ontology record is weighted toward downstream consequences rather than toward the chemistry that defines the protein. Sixty-nine of 99 molecular function statements are the uninformative protein binding term, while ATP hydrolysis and RNA helicase activity each rest on a single IMP reference against an extensive biochemical and structural literature. No experimental mitochondrion or stress granule cellular-component term appears in the set despite the imaging evidence in finding 5. The GTP binding call looks like a legacy error, though finding 8 supplies a mechanism that would rationalise it. This is an annotation gap and not an evidence gap, and it is the reason this report was built from primary literature with GO used only as a cross-check.

## Mechanistic model

The receptor runs a serial filter. Each stage can reject a candidate RNA, and only an RNA that survives all of them produces interferon. The filters are chemically distinct, so each one closes a different escape route for self RNA.

```dot
digraph rigi {
  rankdir=TB;
  "Cytosolic RNA pool" -> "CTD 5' end filter\nHis830 rejects Cap-1\nIle875 rejects 5'p";
  "CTD 5' end filter\nHis830 rejects Cap-1\nIle875 rejects 5'p" -> "Blunt-end clamp\nHel1-Hel2-Hel2i";
  "Blunt-end clamp\nHel1-Hel2-Hel2i" -> "ATP hydrolysis\nproofreading + translocation";
  "ATP hydrolysis\nproofreading + translocation" -> "Self-RNA ejected" [style=dashed];
  "ATP hydrolysis\nproofreading + translocation" -> "RIG-I oligomer on duplex";
  "RIG-I oligomer on duplex" -> "RIPLET avidity check\nbivalent dimer, K788";
  "RIPLET avidity check\nbivalent dimer, K788" -> "K63 polyUb\nUb4:2CARD = 3:4";
  "K63 polyUb\nUb4:2CARD = 3:4" -> "2CARD helical tetramer";
  "2CARD helical tetramer" -> "MAVS prion-like filament\nmitochondrial outer membrane";
  "MAVS prion-like filament\nmitochondrial outer membrane" -> "TBK1 / IKKe" -> "IRF3 / IRF7" -> "Type I and III IFN";
  "MAVS prion-like filament\nmitochondrial outer membrane" -> "IKK complex" -> "NF-kB" -> "Proinflammatory cytokines";
}
```

The spatial itinerary runs in parallel with the biochemical one, and the two compartments do different jobs.

```dot
digraph localization {
  rankdir=LR;
  "Bulk cytosol\nautoinhibited RIG-I" -> "Viral replication complex\nminimal primary IFN";
  "Viral replication complex\nminimal primary IFN" -> "Antiviral stress granule\nG3BP1 RGG, PKR\nuncapped poly(A)+ viral RNA";
  "Antiviral stress granule\nG3BP1 RGG, PKR\nuncapped poly(A)+ viral RNA" -> "TRIM25 dots\nmodulation" [style=dashed];
  "Antiviral stress granule\nG3BP1 RGG, PKR\nuncapped poly(A)+ viral RNA" -> "Mitochondrial outer membrane\nMAVS";
  "YWHAE / ECSIT\nhandover" -> "Mitochondrial outer membrane\nMAVS";
  "Mitochondrial outer membrane\nMAVS" -> "Secondary amplified IFN";
}
```

Entry points into this pipeline differ by pathogen class. RNA viruses that expose a 5'ppp or 5'pp blunt end feed it directly. DNA viruses and AT-rich cytosolic DNA feed it through RNA polymerase III, which rewrites a foreign template into a RIG-I-readable 5'ppp dsRNA. Host rRNA processed by RNase L enters by the 2',3'-cyclic phosphate plus GTP-aptamer route. The apparent breadth of pathogen coverage comes from upstream enzymology converting other templates into one chemical substrate class, so the receptor itself stays narrow.

Viral antagonists attack the same set of steps, which is independent evidence that those steps are load-bearing. Influenza NS1 blocks the ubiquitin step, hepatitis C NS3-4A and African swine fever I267L both target Riplet, severe fever with thrombocytopenia syndrome virus NSs traps TRIM25, respiratory syncytial virus NS1 and NS2, paramyxovirus V proteins, herpes simplex virus 1 US11, UL37, UL55 and US3, arenavirus Z, rotavirus NSP1, enterovirus 3C and vaccinia E3 each remove a different component of the chain.

## Evidence base

### Primary biochemistry and structure

[PMID: 15208624](https://pubmed.ncbi.nlm.nih.gov/15208624/) is the founding identification: "we identify retinoic acid inducible gene I (RIG-I), which encodes a DExD/H box RNA helicase that contains a caspase recruitment domain, as an essential regulator for dsRNA-induced signaling". It assigned the division of labour used throughout this report, with ATPase activity in the helicase domain required for dsRNA-mediated signalling and the CARDs transmitting the downstream signal to NF-kB and IRF-3.

[PMID: 26733676](https://pubmed.ncbi.nlm.nih.gov/26733676/) supplied three crystal structures of RIG-I bound to 5'OH, 5'ppp and Cap-0 dsRNA together with binding and signalling measurements: "Cap-0 and 5'ppp double-stranded (ds) RNAs bind to RIG-I with nearly identical Kd values and activate RIG-I's ATPase and cellular signaling response to similar extents", while "Cap-1 modifications abrogate RIG-I signaling through a mechanism involving the H830 residue, which we show is crucial for discriminating between Cap-0 and Cap-1 RNAs." This paper both supports the agonist set and sets the boundary of the Cap filter.

[PMID: 37831086](https://pubmed.ncbi.nlm.nih.gov/37831086/) adds the second filter: "Determination of CTD/dsRNA co-crystal structures and mutant activation studies revealed that the evolutionarily conserved I875 within the CTD sterically inhibits 5'p-dsRNA binding." The mutant phenotype identifies what the filter protects against, since RIG-I(I875A) is activated by long polyA-bearing mitochondrial RNA.

[PMID: 30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/) and [PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/) converge on the ATPase mechanism from transient-state kinetics and from structure respectively, and both connect it to Singleton-Merten disease variants. They agree that hydrolysis discards self-RNA, which is why they are treated here as mutually confirming rather than as two citations of one claim.

[PMID: 31697400](https://pubmed.ncbi.nlm.nih.gov/31697400/) gives the quantitative stoichiometry of the ubiquitin-clamped CARD tetramer and the contrast with MDA5. [PMID: 28469175](https://pubmed.ncbi.nlm.nih.gov/28469175/) reconstitutes the ubiquitin step with purified E2 enzymes and places MAVS aggregation on the mitochondrion. [PMID: 27252702](https://pubmed.ncbi.nlm.nih.gov/27252702/) is the review that states the chain's function as a tetramer clamp and describes the prion-like MAVS aggregate.

### Genetics

[PMID: 21147464](https://pubmed.ncbi.nlm.nih.gov/21147464/) (Riplet knockout mice), [PMID: 31335993](https://pubmed.ncbi.nlm.nih.gov/31335993/) (the three-way Trim25, Rig-i and Riplet comparison) and [PMID: 23950712](https://pubmed.ncbi.nlm.nih.gov/23950712/) (Lys-788 mapping) establish RIPLET as the obligatory ligase. [PMID: 31006531](https://pubmed.ncbi.nlm.nih.gov/31006531/) supplies the avidity mechanism and the RNA-length-measuring function.

[PMID: 16625202](https://pubmed.ncbi.nlm.nih.gov/16625202/) and [PMID: 17942531](https://pubmed.ncbi.nlm.nih.gov/17942531/) are the two knockout studies behind the virus dependency matrix. [PMID: 20080593](https://pubmed.ncbi.nlm.nih.gov/20080593/) places LGP2 upstream of both RIG-I and MDA5 and separates its ATPase requirement for viruses from its dispensability for synthetic ligands.

[PMID: 41132682](https://pubmed.ncbi.nlm.nih.gov/41132682/) is the avian evolutionary and gain-of-function evidence.

### Ligand definition during infection

[PMID: 22912574](https://pubmed.ncbi.nlm.nih.gov/22912574/) defines the HCV composite PAMP by deletion and by transfer onto an inert 5'ppp RNA. [PMID: 26311867](https://pubmed.ncbi.nlm.nih.gov/26311867/) extends it across 14 transmitted/founder variants and finds recognition depends primarily on U-core length. [PMID: 19609254](https://pubmed.ncbi.nlm.nih.gov/19609254/) establishes the Pol III route for AT-rich DNA and the EBERs. [PMID: 32946572](https://pubmed.ncbi.nlm.nih.gov/32946572/) identifies the endogenous cyclic-phosphate ligand and its GTP-binding G-quadruplex.

### Localization

[PMID: 26862753](https://pubmed.ncbi.nlm.nih.gov/26862753/) is the time-course study separating replication complexes from antiviral stress granules, [PMID: 27807226](https://pubmed.ncbi.nlm.nih.gov/27807226/) the super-resolution compartment analysis showing MAVS and TRIM25 competition, [PMID: 30804210](https://pubmed.ncbi.nlm.nih.gov/30804210/) the G3BP1 interaction mapped to the RGG domain.

### <i class="fa-solid fa-scale-balanced"></i> Where the literature conflicts

Two genuine conflicts appeared and both were resolved by weighting study design rather than citation count.

The TRIM25 versus RIPLET question. A large literature assigns the obligatory ligase role to TRIM25 on the basis of overexpression experiments, and influenza NS1 is described as acting through TRIM25 ([PMID: 23209422](https://pubmed.ncbi.nlm.nih.gov/23209422/)). The knockout genetics in [PMID: 31335993](https://pubmed.ncbi.nlm.nih.gov/31335993/) is decisive for the endogenous protein. TRIM25 still has a function, since its loss increased susceptibility to influenza A in vivo in that same study, and [PMID: 27807226](https://pubmed.ncbi.nlm.nih.gov/27807226/) places TRIM25 in the stress-granule compartment where it competes with MAVS for RIG-I. The resolution adopted here is that RIPLET is required and TRIM25 is a modulator.

Whether stress granules are required for signalling. [PMID: 26862753](https://pubmed.ncbi.nlm.nih.gov/26862753/) found that inhibiting antiviral stress granules attenuates secondary interferon production during Newcastle disease virus infection. [PMID: 32878892](https://pubmed.ncbi.nlm.nih.gov/32878892/) found with yellow fever virus in hepatocytes that siRNA-mediated disruption of stress granule assembly did not affect the cytokine response, and that no viral RNA was detectable in the granules by fluorescence in situ hybridisation. The requirement is therefore virus-dependent and cell-type-dependent, and the granule is best described as a concentrating platform whose necessity varies with the infection.

## Hypotheses tested

| Hypothesis | Verdict | Basis |
|---|---|---|
| <i class="fa-solid fa-circle-check"></i> The catalysed reaction is ATP hydrolysis spent on proofreading, not duplex unwinding | Supported | Transient-state kinetics [PMID: 30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/); structure [PMID: 30047865](https://pubmed.ncbi.nlm.nih.gov/30047865/); variants that bind ATP without hydrolysing it signal constitutively |
| <i class="fa-solid fa-circle-check"></i> Specificity is enforced by discrete CTD residues rather than by affinity alone | Supported | H830A restores signalling on Cap-1 RNA; I875A is activated by mitochondrial RNA |
| <i class="fa-solid fa-circle-check"></i> RIPLET and not TRIM25 is the non-redundant E3 ligase for endogenous RIG-I | Supported | Three-way knockout [PMID: 31335993](https://pubmed.ncbi.nlm.nih.gov/31335993/); Riplet knockout mice [PMID: 21147464](https://pubmed.ncbi.nlm.nih.gov/21147464/); avian co-loss [PMID: 41132682](https://pubmed.ncbi.nlm.nih.gov/41132682/) |
| <i class="fa-solid fa-circle-check"></i> Sensing and signalling occur at distinct subcellular addresses | Supported | Time-resolved and super-resolution imaging [PMID: 26862753](https://pubmed.ncbi.nlm.nih.gov/26862753/), [PMID: 27807226](https://pubmed.ncbi.nlm.nih.gov/27807226/) |
| <i class="fa-solid fa-circle-check"></i> In vivo virus specificity is a direct readout of 5' end chemistry | Supported | 6/6 negative-strand RNA viruses require RIG-I, 3/3 picornaviruses require MDA5 |
| <i class="fa-solid fa-circle-xmark"></i> RIG-I binds DNA directly | Refuted | Pol III intermediate required [PMID: 19609254](https://pubmed.ncbi.nlm.nih.gov/19609254/); no experimental DNA-binding GO term among 199 statements |
| <i class="fa-solid fa-circle-xmark"></i> RIG-I is a processive RNA unwindase, as the name DDX58 implies | Refuted | ATP drives short-range directional translocation throttled by the 5'ppp end |
| <i class="fa-solid fa-circle-xmark"></i> The 5'-triphosphate requirement is absolute | Refuted, with one documented exception | rRNA ITS2 fragment with 2',3'-cyclic phosphate and a GTP-binding G-quadruplex [PMID: 32946572](https://pubmed.ncbi.nlm.nih.gov/32946572/) |
| <i class="fa-solid fa-circle-xmark"></i> GO annotation is a reliable summary of RIG-I's molecular function | Refuted | 69 of 99 MF statements are the generic protein binding term; catalysis rests on single references; GTP binding is an outlier |

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> No primary experimental data were analysed. The brief supplied no data files, so every quantitative claim here comes from published measurements or from database records retrieved programmatically (UniProt REST, QuickGO annotation and ontology services). The GO audit in finding 10 is the only analysis performed on a dataset, and it describes the annotation record rather than the protein.

The virus dependency matrix in finding 7 is a hand-curated compilation of 15 viruses drawn from two primary knockout studies plus the Pol III papers. It is not an exhaustive survey, the 0/1/2 scoring is an ordinal summary of heterogeneous experimental readouts, and cell types and knockout systems differ between studies. The clean separation it shows should be read as a pattern across the studies that exist, not as a statistical test, and no p-value is attached to it for that reason.

Several mechanistic details rest on single studies. The Ub4:2CARD 3:4 stoichiometry comes from one analytical ultracentrifugation paper. The Lys-788 Riplet acceptor site comes from one mutational study. The endogenous cyclic-phosphate ligand comes from one paper, with a partial follow-up showing the fragment is generated in influenza A-infected HEK293 cells but not detected in VSV-infected cells ([PMID: 34452429](https://pubmed.ncbi.nlm.nih.gov/34452429/)).

<i class="fa-solid fa-circle-question"></i> Four questions the available literature does not settle:

The quantitative ligand threshold in a living cell is unknown. How many 5'ppp duplex ends, of what minimum length, are needed to pass the RIPLET avidity gate in an untransfected primary cell has not been measured.

Whether the 2CARD tetramer is the obligate nucleating species or one point on a distribution of oligomer sizes is unresolved. [PMID: 31697400](https://pubmed.ncbi.nlm.nih.gov/31697400/) found MDA5 forms oligomers larger than tetramer, which leaves open whether RIG-I does the same at cellular ubiquitin concentrations.

The relative in vivo contribution of the stress-granule route against direct cytosolic sensing has not been separated genetically. The conflicting results in [PMID: 26862753](https://pubmed.ncbi.nlm.nih.gov/26862753/) and [PMID: 32878892](https://pubmed.ncbi.nlm.nih.gov/32878892/) are compatible with virus-specific use of the compartment, but no experiment has tested that directly.

The physiological frequency of the endogenous cyclic-phosphate ligand route in human infection and in interferonopathy is unmeasured, and the single-IDA zinc-binding annotation on RIG-I has never been followed up with a structural site assignment.

## Proposed follow-up experiments

<i class="fa-solid fa-flask"></i> **Test the Ile875 filter in a whole animal.** Build a knock-in mouse carrying Rigi I875A and measure baseline interferon-stimulated gene expression, tissue-specific interferon signature and survival without infection. The prediction from [PMID: 37831086](https://pubmed.ncbi.nlm.nih.gov/37831086/) is that mitochondrial RNA becomes an agonist, which should produce a spontaneous interferonopathy. A clean positive result would make phosphate counting a genuine tolerance mechanism rather than an in vitro property of the purified CTD.

<i class="fa-solid fa-microscope"></i> **Separate the two addresses genetically.** Use the G3BP1 RGG-domain deletion that abolishes the RIG-I interaction ([PMID: 30804210](https://pubmed.ncbi.nlm.nih.gov/30804210/)) as a stress-granule-recruitment-null allele, and compare primary and secondary interferon kinetics across a panel spanning the virus classes in finding 7. The prediction from [PMID: 26862753](https://pubmed.ncbi.nlm.nih.gov/26862753/) is that only the secondary amplification phase is lost, and only for viruses that produce uncapped read-through transcripts. This resolves the conflict with [PMID: 32878892](https://pubmed.ncbi.nlm.nih.gov/32878892/).

<i class="fa-solid fa-vial"></i> **Measure the avidity gate quantitatively.** Titrate defined-length 5'ppp duplexes (10, 20, 40, 100 and 300 bp) into a reconstituted system containing RIG-I, RIPLET, Ube2D3, Ube2N and ubiquitin, reading out both ubiquitin conjugation and 2CARD tetramer formation by analytical ultracentrifugation. This converts the qualitative length-measuring claim in [PMID: 31006531](https://pubmed.ncbi.nlm.nih.gov/31006531/) into a dose-response curve and defines the minimum signalling-competent ligand.

<i class="fa-solid fa-dna"></i> **Complete the avian experiment.** The chicken reinstatement study ([PMID: 41132682](https://pubmed.ncbi.nlm.nih.gov/41132682/)) used wild-type RIG-I. Repeat it with the ATPase-dead Walker A mutant and with a K788R RIPLET-acceptor mutant. If the model is correct, both should abolish the inflammatory phenotype while leaving viral replication unchanged, which separates the proofreading and licensing steps in a living animal.

<i class="fa-solid fa-magnifying-glass"></i> **Repair the annotation record.** Submit GO annotations for the mitochondrial outer membrane and cytoplasmic stress granule cellular components with IDA evidence from [PMID: 27807226](https://pubmed.ncbi.nlm.nih.gov/27807226/) and [PMID: 26862753](https://pubmed.ncbi.nlm.nih.gov/26862753/), strengthen GO:0016887 with the kinetic evidence from [PMID: 30270105](https://pubmed.ncbi.nlm.nih.gov/30270105/), and flag GO:0005525 GTP binding for review against the trans-GTP aptamer mechanism in [PMID: 32946572](https://pubmed.ncbi.nlm.nih.gov/32946572/), where the GTP belongs to the ligand.

<i class="fa-solid fa-pills"></i> **Exploit the two filters pharmacologically.** His830 and Ile875 define a druggable discrimination surface. A small molecule that occupies the triphosphate pocket without triggering the conformational change would be a RIG-I antagonist for Singleton-Merten syndrome and for the inflammatory arm of severe viral disease, and the avian data in finding 9 give a quantitative reason to expect benefit from damping rather than boosting the receptor. A modified DNA aptamer that mimics the 5'-triphosphate terminus and binds the same CTD amino acids ([PMID: 34487794](https://pubmed.ncbi.nlm.nih.gov/34487794/)) is both a starting scaffold and structural proof that the pocket accepts a non-RNA ligand.


## Artifacts

- [OpenScientist final report](RIGI-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](RIGI-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](RIGI-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](RIGI-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](RIGI-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](RIGI-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](RIGI-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](RIGI-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](RIGI-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](RIGI-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](RIGI-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](RIGI-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](RIGI-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Citations

1. PMID:19211564
2. PMID:15208624
3. PMID:30270105
4. PMID:30047865
5. PMID:26733676
6. PMID:37831086
7. PMID:16625202
8. PMID:19609254
9. PMID:32946572
10. PMID:22912574
11. PMID:31697400
12. PMID:27252702
13. PMID:28469175
14. PMID:21147464
15. PMID:31335993
16. PMID:31006531
17. PMID:23950712
18. PMID:26862753
19. PMID:27807226
20. PMID:30804210
21. PMID:22607805
22. PMID:25228397
23. PMID:20519457
24. PMID:35089988
25. PMID:33664729
26. PMID:17942531
27. PMID:20080593
28. PMID:26311867
29. PMID:31404141
30. PMID:37292201
31. PMID:41132682
32. PMID:23209422
33. PMID:32878892
34. PMID:34452429
35. PMID:34487794
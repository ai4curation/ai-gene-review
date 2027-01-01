# ATP6V1B1 (V-type proton ATPase subunit B, kidney isoform; VATB1_HUMAN, P15313)

## Summary

ATP6V1B1 encodes the B1 (kidney/tissue-restricted) isoform of the non-catalytic B
subunit of the V1 peripheral domain of the vacuolar H+-ATPase (V-ATPase). The V1
domain hydrolyzes ATP, and this chemical energy drives proton translocation through
the membrane-embedded V0 domain, acidifying intracellular compartments and, in
specialized cells, the extracellular space.

## Core identity and function

- Non-catalytic V1 subunit: "Non-catalytic subunit of the V1 complex of vacuolar(H+)-
  ATPase (V-ATPase), a multisubunit enzyme composed of a peripheral complex (V1) that
  hydrolyzes ATP and a membrane integral complex (V0) that translocates protons"
  [source: file:human/ATP6V1B1/ATP6V1B1-uniprot.txt "Non-catalytic subunit of the V1 complex of vacuolar(H+)-ATPase"] (UniProt P15313 FUNCTION).
- The B subunits form three AB catalytic heterodimers that constitute the V1
  heterohexamer: "The V1 complex consists of three catalytic AB heterodimers that form
  a heterohexamer" [UniProt P15313 SUBUNIT]. B subunits hold non-catalytic nucleotide
  (ATP) sites; UniProt annotates an ATP-binding residue at position 394 (by similarity
  to P21281) [source: file:human/ATP6V1B1/ATP6V1B1-uniprot.txt "ligand=ATP"] (UniProt P15313 FT BINDING 394).
- Essential for assembly/activity: "Essential for the proper assembly and activity of
  V-ATPase" [UniProt P15313 FUNCTION].
- Renal proton secretion: "In renal intercalated cells, mediates secretion of protons
  (H+) into the urine thereby ensuring correct urinary acidification" [UniProt P15313
  FUNCTION].

## Structural / complex membership (V1 domain)

- Cryo-EM of complete human V-ATPase places B subunits in the V1 ATP-hydrolytic head:
  "V-ATPases ... comprised of a cytoplasmic V1 complex for ATP hydrolysis and a
  membrane-embedded Vo complex for proton transfer... The V1 ATPase is composed of
  three copies of subunits A, B, E, and G, and one copy of subunit C, D, F, and H"
  [source: PMID:33065002 "The V 1 ATPase is composed of three copies of subunits A, B, E, and G"].
  This is the IDA support for GO:0000221 (V-ATPase V1 domain).

## Disease and physiology

- Loss-of-function mutations cause autosomal recessive distal renal tubular acidosis
  with sensorineural deafness (DRTA2): "mutations in ATP6B1, encoding the B-subunit of
  the apical proton pump mediating distal nephron acid secretion, cause distal renal
  tubular acidosis... Patients with ATP6B1 mutations also have sensorineural hearing
  loss; consistent with this finding, we demonstrate expression of ATP6B1 in cochlea
  and endolymphatic sac" [PMID:9916796].
- Mechanism of disease variants — assembly and apical trafficking defects:
  "GFP-B1WT formed complexes with other H+ -ATPase subunits (c, H, and E), whereas
  GFP-B1M did not. Proteins that were immunoprecipitated... from GFP-B1WT cells had
  ATPase activity, whereas proteins from GFP-B1M cells did not. Proton pump-mediated
  intracellular pH transport was inhibited in GFP-B1M-transfected cells... B1 point
  mutations prevent normal assembly of the H+ -ATPase and also may act as an inhibitor
  of H+ -ATPase function by competing with endogenous intact H+ -ATPase for trafficking"
  [PMID:16769747]. This grounds: V-ATPase complex assembly (GO:0070072), proton
  transmembrane transport (GO:1902600), pH reduction (GO:0045851), apical plasma
  membrane localization (GO:0016324).
- Renal acid secretion / urinary acidification (regulation of pH, renal tubular
  secretion): "Defects in the B1 subunit gene ATP6V1B1... cause rdRTA with deafness...
  apical H(+)-ATPase that cause rdRTA" [PMID:12414817].
- Hearing: clinical genetic studies link ATP6V1B1 mutations to early-onset
  sensorineural hearing loss and enlarged vestibular aqueduct (EVA):
  "Mutations in ATP6V1B1 are associated with early onset SNHL... confirms the
  association of EVA and mutations in the ATP6V1B1 gene" [PMID:19639346]; "a significant
  percentage of the children with DRTA had sensorineural hearing loss and mutation in
  ATP6V1B1 gene" [PMID:20622307].

## Localization / tissue specificity

- Apical membrane in kidney intercalated cells and early distal nephron (TAL, DCT):
  "the B1 subunit is expressed in the apical membrane domains of TAL, macula densa, and
  DCT in human and rodent kidney. Furthermore, by immunoelectron microscopy the subunit
  is localized to the apical plasma membrane in the DCT" [PMID:29993276]. Apical
  localization also documented in [PMID:16769747] ("GFP-B1WT and GFP-B1M are present in
  the apical membrane").
- Tissue-restricted: kidney/testis (mouse) and cochlea/endolymphatic sac; murine
  ortholog 93% identical: "Northern blotting detects a 2.2-kb Atp6v1b1 transcript in the
  kidney and testis, but not other major organs. In mouse kidney, the B1-subunit
  localizes to intercalated cells" [PMID:14585495]. The human ISS localization
  annotations (cytoplasm, microvillus, basolateral/lateral membrane) are transferred
  from this mouse ortholog (Q91YH6).
- HPA: "Group enriched (kidney, salivary gland)" [UniProt P15313 DR HPA].

## PDZ interactions / apical targeting

- C-terminal PDZ-binding motif (residues 510–513) mediates interaction with NHERF1 and
  the bicarbonate transporter SLC4A7/NBC3: "The PDZ-binding motif mediates interactions
  with NHERF1 and SCL4A7" [UniProt P15313 DOMAIN]; "Forms a complex with NHERF1 and
  SCL4A7" [UniProt P15313 SUBUNIT]. Mutagenesis L513G abolishes these interactions
  [UniProt P15313 FT MUTAGEN 513]. (Primary ref PubMed:12444018 not cached locally; the
  interaction is documented in the UniProt record.)

## Notes on weaker / peripheral annotations

- GO:0005515 protein binding (IPI, PMID:32814053): bare "protein binding" from a
  large-scale neurodegeneration interactome screen (IntAct pairwise hits with ATXN1,
  TARDBP, WFS1, HSPB1, etc.). Uninformative for molecular function; the biologically
  meaningful binding (PDZ→NHERF1/SLC4A7, AB hexamer assembly) is captured by complex
  membership and domain annotations.
- GO:0070062 extracellular exosome (HDA; PMID:23533145, PMID:19199708, PMID:19056867):
  proteomic detection in urinary/parotid/prostatic-secretion exosomes; consistent with
  V-ATPase delivery to/recycling from the apical plasma membrane but a bystander
  localization, not a core function.
- GO:0016241 regulation of macroautophagy (NAS, PMID:22982048): the cited paper is
  about lipofuscin formation in senescent fibroblasts being independent of
  macroautophagy/lysosomal activity; weak NAS link, V-ATPase-driven lysosomal
  acidification supports autophagy generally but this is a generic V-ATPase property,
  not specific to the B1 subunit. Non-core at best.
- GO:0001503 ossification (IMP, PMID:16433694): the cited paper is a clinical genetics
  study of dRTA/deafness families (rickets noted as a downstream consequence of
  acidosis); not direct evidence that B1 functions in ossification. Over-annotation /
  indirect.
- GO:0055074 calcium ion homeostasis (IMP, PMID:20622307): the cited paper is a
  hearing-loss clinical correlation report; no direct calcium-homeostasis experiment.
  Likely downstream/indirect (urinary calcium handling in dRTA).
- GO:0016928804 (PMID:16928804): apical plasma membrane IDA — this paper is about RhCG
  ammonia transporter; H+-ATPase used only as a co-localization marker. Localization
  consistent but weak primary evidence for B1 specifically.
- Various IEA Ensembl orthology transfers (synaptic vesicle lumen acidification,
  extrinsic component of synaptic vesicle membrane, adult behavior, olfactory behavior,
  chloride/potassium/sodium homeostasis, prostaglandin metabolism, etc.) derive from
  rodent orthologs and broad V-ATPase biology; the B1 isoform is kidney/inner-ear/
  epididymis restricted, so neuronal synaptic-vesicle roles are properties of other B
  isoforms (B2) rather than B1. Treat as non-core / over-annotation.
- Reactome cytosol (TAS) annotations: generic "cytosol" placement for V1 subunits in
  many Reactome pathways; the V1 domain is cytoplasmic, so cytosol is acceptable but
  low-information and largely redundant.

## Falcon deep research synthesis (2026-06-21)

Falcon deep research has now completed (`file:human/ATP6V1B1/ATP6V1B1-deep-research-falcon.md`,
17 citations). It corroborates the B1 (kidney-isoform, non-catalytic V1 subunit)
biology above and adds one mechanistically specific finding.

- **Core confirmed.** B1 is a non-catalytic V1 subunit forming the AB heterodimers
  of the V1 hexamer; the proton gradient it helps generate (via catalytic A
  subunit) acidifies organelles and, in renal type-A intercalated cells, secretes
  H+ into urine. No change to the non-catalytic-subunit / acidification calls.
- **New: chemiosmotic coupling to cystinosin (Jamalpoor 2020).** In CRISPR
  ATP6V1B1-deficient human proximal tubule cells, loss of B1 disrupts coupling
  between the V-ATPase proton gradient and **cystinosin (CTNS, H+/cystine
  symporter)**, causing ~3-fold lysosomal **cystine accumulation** (normalized by
  cysteamine) and ~3-fold increased nuclear **TFEB** (autophagy/lysosomal
  biogenesis). This extends B1's relevance to proximal-tubule lysosomal physiology
  and mechanistically links V-ATPase activity to lysosomal amino-acid efflux —
  good support for the lysosomal-acidification role and the autophagy/mTORC1-TFEB
  connection (downstream, non-core).
- **Disease.** Biallelic variants → autosomal-recessive **distal renal tubular
  acidosis** with the **strongest sensorineural-hearing-loss association** among
  dRTA genes (9/9 patients; 67% with large vestibular aqueduct syndrome; Ay 2023),
  reflecting V-ATPase maintenance of endolymph composition. Consistent with the
  established kidney/inner-ear core.

Net: no change to calls — B1 is the kidney/inner-ear-restricted non-catalytic V1
subunit supporting organellar and renal-luminal acidification.


## 2026-09-29 bounded re-audit: corrections superseding earlier interpretations

The earlier notes above are preserved as the historical journal, including their quotations and provider-derived claims. The following source-specific assessment supersedes the old B1/B2 attribution, tissue-exclusion arguments, broad-term downgrades and unsupported negative conclusions. The immutable Falcon report is preserved; its selected claims about cystinosin/TFEB have not been independently established here and are not adopted as new assertions.

### One molecular contribution

B1 supplies structural work in the V1 sector of the ATP-driven proton pump. It is not an independently ATP-hydrolyzing enzyme or a membrane proton pore. One contributes_to GO:0046961 core in the general V-type complex GO:0033176 replaces the duplicate ATP-binding, renal and auditory cores. Direct involvement in the already present proton-transport process is retained; no NEW term or redundant process ancestor is added. ATP binding remains an inferred property grounded in InterPro and immutable UniProt residue394, which is transferred from B2/P21281. It is not described as a direct B1 binding assay. Broad membrane and pump assertions are not downgraded simply because a more specific term exists.

### Actual source and species boundaries

[PMID:16769747](https://pubmed.ncbi.nlm.nih.gov/16769747/) reports B1 wild-type/mutant fusion proteins in a rat IMCD host, complex coassembly, ATPase activity in immunoprecipitates, pH transport and apical trafficking. The available complete abstract does not specify the species of the expressed cDNA; full Methods were not recovered in this reading. Complex activity is not relabeled as purified B1 catalysis.

[PMID:33065002](https://pmc.ncbi.nlm.nih.gov/articles/PMC7655608/) has a normal full_text_available flag but its cached body contains Introduction and Discussion, without Results/Methods. The old three-A/B/E/G quotation is in the Introduction and describes the yeast model. Independently indexed original Results identify B2 in the endogenous human HEK293F preparation by mass spectrometry and structural sequence assignment. This is family-level structural context, not verified direct B1 structure. The exact B1 IDA source attribution is deferred, while B1 complex membership remains accepted through independent phylogenetic, domain and B1-functional evidence. No whole-paper or supplement exclusion claim is made.

[PMID:29993276](https://pmc.ncbi.nlm.nih.gov/articles/PMC6172570/) supports human apical-domain localization by light microscopy. Its rat immunoelectron microscopy is not a human ultrastructural result. Root's independently inspected Methods specify unaffected nephrectomy tissue and antibody-specificity controls; complete images and quantitative human TAL/DCT transport were not audited. The normal cache flag is preserved even though the cached extraction lacks Results/Methods.

The complete [PMID:14585495](https://pubmed.ncbi.nlm.nih.gov/14585495/) abstract establishes the mouse B1 ortholog and kidney/testis expression in the studied survey. That survey cannot exclude all neuronal B1 roles. Basolateral transfer is corroborated in immutable UniProt, but microvillus and lateral-only panels remain uninspected and are deferred. Root traced mouse synaptic donor annotations through MGI to a paper whose selected mechanistic sections use V1B2; the exact B1 transfer remains unresolved. This tracing is an explicitly attributed owner observation, not a newly cached reference or direct B1 neuronal experiment. The immutable olfactory statement is By similarity to Q91YH6, not direct evidence from the cached review article mentioned in prior discussion.

### Unresolved does not mean refuted

The exact PMID:32814053 interaction pairs, three extracellular-vesicle peptide tables, PMID:22982048 B1-specific macroautophagy passage, PMID:20622307 calcium endpoints and PMID:16433694 ossification endpoints were not available at the required target-specific scope. They are UNDECIDED. An extracellular-vesicle localization need not demonstrate activity in that compartment. No claim is made that the clinical papers lacked calcium or bone experiments, that all skeletal effects are secondary acidosis, or that a title foregrounding another protein establishes a wrong-gene annotation. Verified generic binding would be retained as non-core under the user's action policy.

The twelve complete Reactome summaries are retained as cytosolic complex/pathway context. They do not establish independent B1 GEF/GAP activity or a separate mTOR-signaling core. Renal proton secretion/pH control is established core physiology; hearing and clinical developmental context remain non-core consequences of the same molecular contribution.

### Read scope and preservation

All63 existing source objects, including qualifiers, are unchanged; no products or NEW annotations are introduced. All15 cited normal PMID abstracts and all12 Reactome summaries were read, along with selected immutable UniProt/provider material and the complete original notes. Partial cached bodies and separately indexed primary passages are distinguished from whole-paper access. The normal availability flags reflect the records, not a claim to have read every section. The local GO-CAM index search had no P15313/ATP6V1B1 hit; this is not a universal absence claim. The complete prospective annotation review and root scientific peer passed before canonical application. Source caches, provider output, UniProt and GOA are preserved. Focused validation, rendering and history are recorded separately after application.


## Validation after the reviewed annotation update

Focused validation passed on 2026-09-29 with three advisories. The V1-domain actions retain their evidence-specific distinction: broad pump participation is supported, while the exact B1 attribution in the structural source remains unresolved. The historical Falcon report remains preserved without being used as annotation evidence. The core uses the general proton-transporting V-type ATPase complex term without creating a redundant NEW annotation merely to silence the complex-term advisory. All 63 source assertions, the absent products state and the single pump-contribution core are preserved. The review remains DRAFT. No new repository-wide validation pass is claimed.


## 2026-09-29 — First-feedback clarification of evidence and core facets

The B1 V1-sector IDA assertion is accepted by curator deference to an established subunit role, corroborated by the B1 coassembly study [PMID:16769747](https://pubmed.ncbi.nlm.nih.gov/16769747/). Its abstract distinguishes the rat IMCD host from an unspecified expressed cDNA species and reports ATPase activity of the coimmunoprecipitated complex. This supports a structural contribution to the ATP-dependent pump, not autonomous B1 ATPase activity. It supersedes the earlier undecided action on that V1-membership row.

The B2 structural observation is independently checkable in the original [PMID:33065002 / PMC7655608](https://pmc.ncbi.nlm.nih.gov/articles/PMC7655608/), Results section “Structure Determination and Overall Architectures” and Methods section “Expression and Purification of Human V-ATPase.” Those selected sections identify the human HEK293F preparation and B2-containing V1 sector. The cached extract lacks these sections. The indexed original was read; direct PMC access encountered a browser challenge. No complete supplemental-table or figure-pixel inspection is claimed. This limits how the structural study is used but does not overturn B1 complex membership.

ATP metabolism and plasma-membrane activity remain mechanistic and spatial facets of the single contributes_to pump core. Generic membrane localization is refined to plasma membrane using independent localization evidence, without claiming the original electronic donor measured only the apical domain. No additional core or NEW assertion is introduced.

The three exosome detections and four microvillus/lateral-membrane transfers remain unresolved at the target or subcompartment level. An exosome located_in annotation does not require an activity inside the vesicle. Uninspected target peptides could resolve it; no B1 contamination or bystander mechanism is established. Similarly, an uninspected mouse localization panel cannot establish that a specific compartment transfer is wrong. The generic interaction-screen row remains undecided because its exact partner-level evidence is unresolved; the proposal makes no unsupported removal or future action commitment.

Each of the twelve Reactome cytosol reasons now describes its own event: four acidification/association contexts and eight Rag/RHEB/mTORC1 contexts. The R-HSA-917841 title/summary compartment mismatch is stated explicitly, without editing that cache. The cytosolic placements remain contextual, not twelve independent B1 signaling mechanisms. Summaries are now concise and distinct from the detailed reasons.

All 63 original source assertions, absent product field, one core, questions, experiments and four literal evidence snippets are preserved. The original journal is retained verbatim, including its historical wording; the intended spellings are “residue 394,” “all 63,” “all 15,” and “all 12.” No new provider result, full-paper claim, source-cache mutation, or global validation result is asserted.

The independently reviewed follow-up passed focused validation (`just validate human ATP6V1B1`, d18854), rendering (8d8cc2), and generated EDIT history validation (`2026-09-29T202244Z-codex-73e7cc.yaml`, cd1909). Two advisories remain: the preserved Falcon report is not cited, and the general core-complex term is not duplicated as a NEW annotation. Neither warrants inventing evidence or adding a redundant assertion. No repository-wide validation success is claimed.


## 2026-12-28 Batch 70 (`PANTHER:PTHR43389`) Family-Guided Completion

### Family & Subfamily Architecture (`PANTHER:PTHR43389:SF1`)
- `ATP6V1B1` (`UniProtKB:P15313`, 513 aa, sequence version 3) sits in vertebrate epithelial subfamily `PANTHER:PTHR43389:SF1` (`PTN009169438`), sister to the ubiquitous vertebrate paralog `ATP6V1B2` (`UniProtKB:P21281`, `PANTHER:PTHR43389:SF5`, `PTN002880542`) below the vertebrate B1/B2 duplication node `PTN000389708` [file:human/ATP6V1B1/ATP6V1B1-phylo.yaml; file:interpro/panther/PTHR43389/PTHR43389-review.yaml].
- Across `PTHR43389`, subunit B lacks a canonical `GXXXXGKT/S` Walker-A P-loop (`0/205` tree leaves; replaced by the non-catalytic `GLPHN` loop at `His193`–`Asn194` in `P15313`, corresponding to `His180`–`Asn181` in *S. cerevisiae* `Vma2p` `P16140` [PMID:8567653]). Instead, subunit B projects the strictly invariant inter-subunit arginine finger `Arg394` (`Arg381` in `Vma2p`) and a clade-specific `Phe365` (`16/16` `SF1` members, conservative substitution for `Tyr352` in `Vma2p` and `Tyr371` in `ATP6V1B2` [PMID:8567653]) across the catalytic A–B interface to stabilize the ATP hydrolysis transition state on `ATP6V1A`.
- Placental mammalian `SF1` orthologs (`P15313`, mouse `Q91YH6`) uniquely carry the C-terminal class-I PDZ-binding tetrapeptide `Asp510-Thr511-Ala512-Leu513` (`-DTAL`), which binds `NHERF1` (`SLC9A3R1`) and `NBC3` (`SLC4A7`) to anchor B1-containing pumps at polarized epithelial membranes (`0/189` non-`SF1` leaves carry `-DTAL`; `ATP6V1B2` ends in `-SAKH`) [source: PMID:12444018 "The 18 amino acid COOH terminus of the 56-kDa subunit of the proton pump bound NHERF-1 and NBC3, but the truncated and modified peptide did not."].

### Expanded Physiological & Provider Deep-Research Audit
- **Type A and non-type A intercalated cells**: In addition to driving apical H+ secretion in acid-secreting type A intercalated cells [PMID:9916796; PMID:12414817] and localizing apically in human thick ascending limb and distal convoluted tubule [PMID:29993276], murine `Atp6v1b1-/-` physiology demonstrates that basolateral/apical B1-containing V-ATPases in pendrin-positive non-type A intercalated cells are required for V1–Vo holoenzyme assembly, pendrin Cl-/HCO3- exchange activity, and renal defense against metabolic alkalosis [PMID:37990364].
- **Affinage deep-research audit (`ATP6V1B1-deep-research-affinage.md`)**: Narrative and primary citations (`PMID:12414817`, `PMID:12579397`, `PMID:14585495`, `PMID:28934385`, `PMID:29843146`, `PMID:33000417`, `PMID:34157794`, `PMID:37990364`) are faithful, but its structured `goslim_generic` profile mis-grounds `molecular_activity` to `GO:0140313` (`molecular sequestering activity`), restricts `localization` to broad `GO:0005886`/`GO:0005768` without `GO:0000221` or `GO:0016324`, and lists paralog `ATP6V1B2` as a binding partner (`- **partners:** ATP6V1B2, ATP6V0A4`). Recorded as `AFFINAGE` `source_defects`.
- **Falcon deep-research audit (`ATP6V1B1-deep-research-falcon.md`)**: Core V1 `A3B3` rotary mechanics, intercalated-cell acid/alkali handling, and dRTA/EVA hearing loss summaries are accurate, whereas proximal-tubule cystinosin/TFEB claims rest on an unrefereed 2020 `bioRxiv` preprint (`10.1101/2020.07.24.219808`) and are not imported as GO annotations.
- **Resolution of GOA refresh, non-catalytic qualifier, cytoplasm/membrane specificity, & unread full texts**: Four stale pre-refresh GOA rows (superseded by refreshed PAINT/IEA rows) were pruned to match the 73 current rows in `ATP6V1B1-goa.tsv`. InterPro2GO `enables GO:0046961` (`IPR005723`) carries a `WRONG_QUALIFIER` source defect (`enables` -> `contributes_to` for the non-catalytic B1 subunit). Both `GO:0005737` (`cytoplasm`) rows and generic `GO:0016020` (`membrane`, `IEA`) are marked `TOO_GENERAL` because they are entailed by retained `GO:0000221`/`GO:0016471`/`GO:0005829` and `GO:0005886`/`GO:0016324`/`GO:0016323`. `GO:0016241` (`regulation of macroautophagy`, `NAS`, `PMID:22982048`) is `UNDECIDED` with `full_text_request` (`FIND_SUPPORT`) and `SUSPECTED` `PARKINSONSUK_UCL` `source_defects` because only the abstract is cached locally (`full_text_available: false`). Bare `GO:0005515` IPI rows (`PMID:32814053`) are `REMOVE` under `protein_binding_policy`; `GO:0046034` (`ATP metabolic process`) is `MARK_AS_OVER_ANNOTATED` consistent with `ATP6V1B2` and `PTHR43389-review.yaml`; and `GO:0097401`/`GO:0098850` synaptic-vesicle IEA orthology transfers are `REMOVE` based on Northern-blot absence of `Atp6v1b1` in adult brain (`PMID:14585495`) and the distinct human brain `ATP6V1B2` paralog (`PMID:2145275`), while upstream mouse experimental `SynGO` rows (`PMID:28793259`, cached at abstract level only) are `UNDECIDED` pending full-text inspection.

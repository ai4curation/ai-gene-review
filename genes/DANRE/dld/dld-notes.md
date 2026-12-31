# dld (DeltaD; after eight, aei) - Danio rerio - Q8UWJ4 (DLLD_DANRE)

Review notes for the module "zebrafish segmentation clock and somite boundary formation".

## Source files

- `dld-uniprot.txt`: Swiss-Prot entry DLLD_DANRE (entry version 137, 04-NOV-2026), fetched from
  the EBI Proteins API (rest.uniprot.org is blocked in this environment).
- `dld-goa.tsv`: 63 GOA rows, fetched by the repo's `fetch_goa_data` against QuickGO.
  A QuickGO annotation search for Q8UWJ4 on 2026-12-12 also returned 63 hits.
- All GOA/UniProt PMIDs were cached under `publications/`. Of the UniProt references, PMID:11100729,
  9203139 and 9425132 were not in the cache and were added with `fetch-pmid`, along with the
  papers the brief named: PMID:10887161 (Holley et al. 2000, full text), PMID:11874913 (Holley et
  al. 2002), PMID:17417625 (Mara et al. 2007), PMID:21653612 (Wright et al. 2011), and the
  newer PMID:40069165 (Alpay et al. 2025, full text). PMID:12361969 (Hans and Campos-Ortega 2002,
  regulatory region) was not fetched; it is an expression/promoter paper and backs no annotation.
- The brief's "Holley et al. 2000 (her1 and the notch pathway function within the oscillator)"
  conflates two papers: the title belongs to Holley et al. 2002 (PMID:11874913); the paper that
  identified after eight as deltaD is Holley, Geisler and Nusslein-Volhard 2000 (PMID:10887161).
  Both are cited.

## Gene product

- 717-aa single-pass type I membrane DSL ligand: [source: PMID:9203139 "a protein of 717 amino acids with all characteristic features of proteins of this family, a signal peptide, a transmembrane domain, and an extracellular region comprising the DSL domain and eight EGF-like repeats"]. UniProt FT
  places the TM helix at 548-568 and marks several EGF repeats as calcium-binding (ProRule).
- The UniProt record's `DR PANTHER` line shows a family label that does not read like a Delta
  family name. I did not write any PANTHER label from memory, and `just phylo` cannot run here, so
  no tree reading backs the IBA reviews.

## after eight = deltaD

- [source: PMID:10887161 "Here, we report that the zebrafish gene after eight ( aei ) that is required for both somitogenesis and neurogenesis encodes the Notch ligand DeltaD."]
- Allele aei AG49 is a likely null: [source: PMID:10887161 "revealed a stop codon 63 amino acids from the amino terminus, well before the Delta:Serrate:Lag-2 (DSL) domain"]; aei AR33 (tr233) carries a stop
  in EGF repeat 5.
- aei mutants form the first 7-9 somites, then posterior boundaries are irregular: [source: PMID:9007237 "mutations in deadly seven (des), after eight (aei) and white tail (wit) only affect the more posterior somites"].

## Segmentation clock role

- Required for her1 oscillation; dld mRNA itself does not oscillate: [source: PMID:10887161 "aei/DeltaD activity is required for the oscillation of her1 expression, whereas aei/DeltaD expression itself does not oscillate"]. (The brief says dld mRNA "cycles only weakly"; the primary paper says
  it does not oscillate. I follow the paper.)
- Synchronisation interpretation: [source: PMID:11100729 "the essential function of Notch signalling in somite segmentation is to keep the oscillations of neighbouring presomitic mesoderm cells synchronized"] (abstract-only; UniProt FUNCTION cites this paper with ECO:0000269).
- Oscillator circuit: [source: PMID:11874913 "these oscillations in gene expression are created by a genetic circuit comprised of the notch pathway and the notch target gene her1"].
- Priming/initiation: [source: PMID:17417625 "deltaD is required for cells to initiate oscillations on exiting this zone"]; DeltaD and DeltaC are [source: PMID:17417625 "functionally distinct signals within the segmentation clock"].
- Coupling sets the collective period: [source: PMID:20637620 "disruption of Delta-Notch intercellular coupling increases the period of zebrafish somitogenesis"].
- Ligand-ligand association: [source: PMID:21653612 "these Delta proteins can bind to one another homo- and heterophilically"]; posterior PSM [source: PMID:21653612 "where DeltaC is at a lower level, DeltaD is seen mainly on the cell surface"]; model [source: PMID:21653612 "the proposition that they associate heterophilically to activate Notch"]. The brief says Wright 2011 showed DeltaD protein
  oscillation; the cached abstract reports a DeltaC-dependent change in DeltaD localisation along the
  PSM, not an oscillation. Full text not available here.
- Newer quantitative work: [source: PMID:40069165 "Surprisingly, we found that DeltaD homodimers are also functional."] and [source: PMID:40069165 "Notch signaling promotes transcription of both deltaC and deltaD genes"], i.e. dld is itself positively regulated by Notch.
- Receptor: Notch1a (des). [source: PMID:15766754 "are consistent with both Dld and Dlc as endogenous ligands for the Notch1a receptor in this process"]; dld and notch1a are partly redundant with dlc in the
  anterior trunk [source: PMID:15766754 "indicating that aei/dld and des/n1a have some redundant functions in the trunk between segments 5 and 9 that are normally compensated for by dlc"].
- Boundary morphogenesis: [source: PMID:16225858 "epithelial somite boundary formation and slow-twitch muscle morphogenesis are initially disrupted in after eight (aei) mutant embryos (which lack function of the Notch ligand, DeltaD)"]; complementary to integrin alpha5 [source: PMID:15809039 "Double mutants between the notch pathway and integrinalpha5 display somite defects along the entire body axis"].
- Vertebral centra still segment in aei [source: PMID:29624170 "Centra segmentation is normal in aei/deltaD, beamter/deltaC, her1, her7, and hes6 mutants."], although myotome boundaries are disordered
  posteriorly.
- Within-somite polarity: [source: PMID:9007237 "Skeletal stainings and the expression pattern of myoD and snail1 suggest that anteroposterior patterning within individual somites is abnormal."]. This is
  why the IMP anterior/posterior pattern specification row is refined to somite rostral/caudal axis
  specification (GO:0032525, a descendant of GO:0009952 and of somitogenesis; checked in QuickGO).

## Mind bomb, endocytosis and localisation

- [source: PMID:15013799 "it is associated with Delta and enhances its ubiquitination and internalization in transfected cells"]; [source: PMID:12530964 "Mib interacts with the intracellular domain of Delta to promote its ubiquitylation and internalization."]; mapping of the Mib1-interaction domain [source: PMID:26020642 "region B in the intracellular domain of DeltaD is required for interaction with Mib1 and for ubiquitylation by it"]. Bare protein-binding IPI rows -> MODIFY to GO:0031625 ubiquitin protein
  ligase binding (as done in the dla review).
- Endogenous localisation [source: PMID:19056830 "Although most DeltaD is localized in cytoplasmic puncta in zebrafish neural tissue, it is on the plasma membrane in mib1 mutants because Mib1-mediated endocytosis determines the normal subcellular localization of DeltaD."]. No endosomal marker was used
  (full text grep for endosome/Rab/vesicle found nothing), so cytoplasm rows stay at cytoplasm.
- cis vs trans Notch: [source: PMID:19056830 "Whereas DeltaD endocytosis following interaction in trans activates Notch in a neighboring cell"] and [source: PMID:19056830 "endocytosis of DeltaD and Notch following an interaction in cis is likely to inhibit Notch signaling by making both unavailable at the cell surface"] (supports keeping the IBA negative regulation row as non-core).
- MAGI PDZ binding: [source: PMID:15509766 "through a direct interaction between the C termini of the Deltas and a specific PDZ domain (PDZ4) of the MAGIs"]; [source: PMID:15509766 "DeltaD and MAGI1 are co-localized at the plasma membrane"].
- PMID:17196985 (Mib/Mib2): abstract-only; it says only [source: PMID:17196985 "However, Mib2 behaves differently from Mib in DeltaD internalization."]. The perinuclear-region IGI row cannot be checked.

## Roles outside somitogenesis

- Primary neurogenesis lateral inhibition: [source: PMID:9425132 "deltaA, deltaB and deltaD all have products that can deliver lateral inhibition"]; aei neuronal hyperplasia [source: PMID:10887161 "In addition to the previously described somite phenotype, we found that aei/DeltaD embryos exhibit a neuronal hyperplasia."].
- Gut secretory fate: [source: PMID:15689380 "In an aei mutant, where DeltaD is defective, secretory cells are overproduced."]. The GOA term on this paper is digestive tract morphogenesis; the abstract describes a
  cell-fate (lateral inhibition) phenotype, so I propose intestinal epithelial cell differentiation
  (GO:0060575, checked in QuickGO).
- V2 interneurons: [source: PMID:24768892 "Two ligands, DeltaA and DeltaD, and three receptors, Notch1a, Notch1b, and Notch3 redundantly contribute to p2 progenitor maintenance."].
- Left-right: [source: PMID:20876649 "In deltaD zebrafish mutants, cilia length is reduced in Kupffer's vesicle and can be rescued by the ciliogenic factor foxj1a."]. PMID:24930722 and PMID:16701985 are
  abstract-only and their abstracts do not name deltaD; rows kept on the strength of PMID:20876649 and
  curator deference.
- HSC specification via somitic Notch: [source: PMID:21654806 "Thus, dlc and dld are combinatorially required for specification of HSCs in zebrafish"]; sclerotome [source: PMID:25230933 "it was required for the formation of the sclerotome compartment of the somite and subsequent HSC specification"]; FGF-independent dld
  [source: PMID:25428693 "Whereas injection of individual dld-MO into wt embryos led to a loss of runx1 and cmyb expression at levels comparable to heat-induced hsp70:dn-fgfr1 alone"].

## Ontology checks (QuickGO, 2026-12-12)

All authored ids resolved and none is obsolete: GO:0005112 Notch binding, GO:0048018 receptor ligand
activity, GO:0031625 ubiquitin protein ligase binding, GO:0007219 Notch signaling pathway,
GO:0001756 somitogenesis, GO:0046331 lateral inhibition, GO:0005886 plasma membrane, GO:0032525
somite rostral/caudal axis specification, GO:0060575 intestinal epithelial cell differentiation.
QuickGO ancestor queries showed that somitogenesis is_a anterior/posterior pattern specification,
segmentation, chordate embryonic development, epithelium development and anatomical structure
formation involved in morphogenesis; that Notch signaling pathway is under cell communication; that
HSC differentiation is under cell development and stem cell differentiation; that sclerotome
development is under mesenchyme development; and that determination of left/right asymmetry in
lateral mesoderm is under mesoderm development. These ARBA rows are therefore TOO_GENERAL.

Comparator for the NEW receptor ligand activity row: QuickGO returns GO:0048018 by IDA for human
DLL1 (PMID:23839946) and Drosophila Delta (several PMIDs), and the dla review adds the same NEW row.

## Could not check

- PANTHER tree (`just phylo` blocked): IBA rows judged on biology only.
- ZFIN genotype ids in WITH/FROM (zfin.org blocked); I deferred to ZFIN on which allele each row uses.
- Full text of PMID:9007237 (somatic motor neuron differentiation row), PMID:17196985 (perinuclear
  row), PMID:24930722, PMID:16701985, PMID:21653612, PMID:11100729.

## 2026-12-12 review YAML written

The YAML was completed from the plan above by the coordinating session. Changes from the plan:
the IDA cytoplasm rows stay KEEP_AS_NON_CORE so all cytoplasm rows share one action, and the
punctate location is a NEW cytoplasmic vesicle row (IDA, PMID:19056830, as in the dlc review);
both anterior/posterior pattern specification rows are TOO_GENERAL, and the within-somite
phenotype is a NEW somite rostral/caudal axis specification row (IMP, PMID:9007237). The
validator reports no errors.

## 2026-12-12 independent review fixes

A separate reviewer found that the cytoplasm rows broke the cytoplasm policy and that the A/P row should be MODIFY. Fixed: PMID:19056830 cytoplasm row MODIFY to GO:0031410, other cytoplasm rows TOO_GENERAL, IMP GO:0009952 row MODIFY to GO:0032525, duplicate NEW rows dropped, ligand-activity evidence led by the PMID:19056830 trans-activation quote, TOO_GENERAL reasons name their entailing terms.

## Deep research

No deep-research provider file (`dld-deep-research-*.md`) was generated for this review: the deep-research providers were not run in this environment. These notes and the cached publications under `publications/` are the literature record. Generate a provider file with `just deep-research DANRE dld` where the providers are available.

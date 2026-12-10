---
provider: cyberian
model: deep-research
cached: false
start_time: '2026-12-09T21:17:52.640385'
end_time: '2026-12-09T21:42:00.138707'
duration_seconds: 1447.5
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: yeast
  gene_id: PUS4
  gene_symbol: PUS4
  uniprot_accession: P48567
  protein_description: 'RecName: Full=tRNA pseudouridine synthase 4; EC=5.4.99.25
    {ECO:0000269|PubMed:9358157}; AltName: Full=tRNA pseudouridine(55) synthase; Short=Psi55
    synthase; AltName: Full=tRNA pseudouridylate synthase 4; AltName: Full=tRNA-uridine
    isomerase 4;'
  gene_info: Name=PUS4; OrderedLocusNames=YNL292W; ORFNames=N0480;
  organism_full: Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
  protein_family: Belongs to the pseudouridine synthase TruB family.
  protein_domains: PsdUridine_synth_cat_dom_sf. (IPR020103); PsdUridine_synth_N. (IPR002501);
    tRNA_psdUridine_synth_TruB. (IPR014780); TruB_N (PF01509)
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    agent_type: claude
    port: 3321
    skip_permissions: true
    manage_server: true
    workdir_base: /Users/cjm/.cache/drc-cyberian-work
citation_count: 118
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P48567
- **Protein Description:** RecName: Full=tRNA pseudouridine synthase 4; EC=5.4.99.25 {ECO:0000269|PubMed:9358157}; AltName: Full=tRNA pseudouridine(55) synthase; Short=Psi55 synthase; AltName: Full=tRNA pseudouridylate synthase 4; AltName: Full=tRNA-uridine isomerase 4;
- **Gene Information:** Name=PUS4; OrderedLocusNames=YNL292W; ORFNames=N0480;
- **Organism (full):** Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
- **Protein Family:** Belongs to the pseudouridine synthase TruB family.
- **Key Domains:** PsdUridine_synth_cat_dom_sf. (IPR020103); PsdUridine_synth_N. (IPR002501); tRNA_psdUridine_synth_TruB. (IPR014780); TruB_N (PF01509)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "PUS4" matches the protein description above**
2. **Verify the organism is correct:** Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'PUS4' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **PUS4** (gene ID: PUS4, UniProt: P48567) in yeast.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# Pus4 (YNL292W; UniProt P48567): the TruB-family tRNA Ψ55 synthase of *Saccharomyces cerevisiae*

## 1. Introduction and summary

Pus4 is the budding yeast enzyme that isomerizes uridine to pseudouridine at position 55 in the TΨC loop (T-loop) of transfer RNAs. Ψ55 is one of the most conserved modified nucleotides in biology. Before starting the research, the identity of the target was checked against the UniProt record. The gene symbol *PUS4*, the systematic name YNL292W, the S288c strain background, and the TruB-family domain annotation (PF01509 TruB_N; IPR014780) all agree with the primary literature, which identified YNL292W as the gene encoding a "pseudouridine synthase (Pus4) catalyzing the formation of Ψ55 in both mitochondrial and cytoplasmic tRNAs" [becker-1997-pus4-psi55-abstract]. The symbol is not ambiguous for yeast. "PUS4" is sometimes used loosely for the human orthologs TRUB1 and TRUB2 [martinez-campos-2021-psi-antibody-abstract], and these are discussed here only as comparative evidence.

The primary function of Pus4 is well established. It is a stand-alone, RNA guide-independent pseudouridine synthase (EC 5.4.99.25) and the only enzyme in yeast responsible for Ψ55. Recombinant Pus4 modifies U55 and no other uridine in tRNA transcripts, and deleting the gene removes Ψ55-forming activity from cell extracts [becker-1997-pus4-psi55-abstract]. Recent transcriptome-scale nanopore sequencing showed that Pus4 makes Ψ55 on 41 of the 42 cytosolic tRNA isoacceptors; the exception is initiator tRNA^Met, which naturally lacks Ψ55 [shaw-2024-t-loop-nanopore-fulltext]. It also makes Ψ55 on 23 of the 24 mitochondrially encoded tRNAs; the exception carries a G at position 55 [reinsch-2025-mito-trna-nanopore-abstract; reinsch-2026-mito-trna-nar-fulltext]. Pus4 therefore acts in two compartments, the nucleus/nucleolus and the mitochondrion [becker-1997-pus4-psi55-abstract; garcia-2021-pus4-prion-fulltext].

Pus4 also has a second class of substrates. Three independent transcriptome-wide Ψ-mapping studies found that it modifies a small set of mRNAs, including Ψ239 of the translation elongation factor mRNA *TEF1/TEF2*. It does so at sites that reproduce the T-loop sequence (GUΨCNANNC) and stem-loop context of its tRNA substrates [carlile-2014-pseudouridine-profiling-fulltext; schwartz-2014-psi-seq-fulltext; lovejoy-2014-psimap-fulltext]. Within tRNA maturation, Ψ55 is a "hub" modification: it promotes later introduction of T54 (m5U54) and m1A58 in a defined modification circuit in cytosolic tRNAs [barraud-2019-nmr-trna-maturation-abstract; yared-2023-m1a58-pathways-abstract; shaw-2024-t-loop-nanopore-abstract], and it promotes m5U54 in mitochondrial tRNAs [reinsch-2026-mito-trna-nar-abstract].

Several lines of evidence indicate that Pus4, like bacterial TruB, also contributes to tRNA biogenesis through non-catalytic RNA binding and remodeling. These include genetic requirements for Pus4 in strains with destabilized tRNAs, a catalysis-independent dominant phenotype on overexpression, single-molecule studies of tRNA remodeling, and the ability of Pus4 to form a growth-promoting prion, [BIG+] [copela-2006-la-protein-abstract; qiu-2000-gcn4-trna-abstract; dennis-2026-trna-dynamics-pus-abstract; garcia-2021-pus4-prion-abstract].

## 2. Gene identity, protein family and evolutionary context

*PUS4* encodes a 403-residue protein (UniProt P48567). It belongs to the TruB family, one of the six families of pseudouridine synthases (TruA, TruB, TruD, RsuA, RluA and Pus10), all of which share a common catalytic fold [rintala-dempsey-2017-standalone-pus-review-fulltext; hoang-2001-trub-cocrystal-abstract]. Crystal structures show that all pseudouridine synthases share a common core fold and active-site structure, which is decorated by peripheral domains, accessory proteins or guide RNAs to give each enzyme its substrate range [hamma-2006-pus-review-abstract]. The protein was first noticed because it shows "remarkable sequence homology" with *E. coli* TruB. The other yeast protein with this homology, Cbf5, is the catalytic subunit of box H/ACA snoRNPs [becker-1997-pus4-psi55-abstract]. Structural comparison of TruB with other Ψ synthases led to the conclusion that "all Ψ synthases are descended from a common molecular ancestor" [hoang-2001-trub-cocrystal-abstract].

UniProt annotates Asp75 as the catalytic nucleophile by similarity to *E. coli* TruB (P60340), where the equivalent residue is Asp48 (UniProt record, notes/uniprot_P48567.txt). Experiments support this assignment: a Pus4 D75A protein is used as a catalytically inactive, binding-competent variant in vitro [cochran-2026-pus4-vs-trub-fulltext]. In TruB, Asp48 works within an electrostatic network with Arg181 and a second-shell Asp90; the R181K substitution reduces the catalytic rate 2500-fold without affecting tRNA binding [friedt-2014-trub-active-site-abstract]. A Pus4 R286K allele was designed by homology to this TruB arginine and introduced at the chromosomal locus. It abolished Ψ55 in vivo and gave nanopore signatures nearly identical to the *pus4Δ* strain [shaw-2024-t-loop-nanopore-fulltext].

Pus4 differs from TruB in domain organization. It lacks the C-terminal PUA domain found in *E. coli* TruB and in yeast Cbf5 [rintala-dempsey-2017-standalone-pus-review-fulltext]. Comparison of the TruB crystal structure with an AlphaFold 3 model of Pus4 shows that the catalytic core is conserved. Pus4 also has two eukaryote-specific helical clusters (Insertions I and II). Insertion I is positively charged and sits above the active site, and the Pus4 active-site surface is generally more electropositive than that of TruB [cochran-2026-pus4-vs-trub-fulltext].

The TruB family is conserved in eukaryotes, but the way Ψ55 synthesis is divided among enzymes varies. Yeast uses the single Pus4 for both cytosolic and mitochondrial tRNAs [becker-1997-pus4-psi55-abstract]. Mammals divide the work: TRUB1 is mainly nuclear and modifies most elongator tRNAs, TRUB2 is mitochondrial, and cytoplasmic PUS10 makes Ψ54/Ψ55 in a subset of tRNAs [mukhopadhyay-2021-trub1-trub2-pus10-abstract]. Human TRUB1 also contributes Ψ55 to four mitochondrial tRNAs and supports mitochondrial translation [jia-2022-human-trub1-abstract].

## 3. Catalytic activity and tRNA substrate specificity

The reaction catalysed by Pus4 is the intramolecular isomerization of uridine-55 to pseudouridine-55 in tRNA (Rhea:42532), which requires no cofactor. The defining biochemical experiment used His6-tagged Pus4 expressed in *E. coli* and purified by Ni-NTA and MonoQ chromatography. This enzyme formed Ψ55 in T7 transcripts of several yeast tRNAs, and "in contrast to the known yeast pseudouridine synthase (Pus1) of broad specificity, no other uridines in tRNA molecules are modified" [becker-1997-pus4-psi55-abstract]. The recombinant enzyme had the same substrate specificity as the native activity in yeast extracts. Disrupting YNL292W abolished Ψ55 formation in cell-free extracts, so Pus4 is "the only enzyme responsible for the formation of Ψ55" [becker-1997-pus4-psi55-abstract]. Chemical mapping of tRNAs from the disruptant showed that Ψ55 was missing from both cytoplasmic and mitochondrial tRNAs [becker-1997-pus4-psi55-abstract].

Two independent nanopore direct-RNA-sequencing studies, each validated genetically, have since confirmed and extended this picture. For cytosolic tRNA, miscalls at position 55 were seen in 41 of 42 isoacceptors and were lost in *pus4Δ*. The single exception, tRNAi^Met, is "the only yeast tRNA known to lack a pseudouridine at that position" [shaw-2024-t-loop-nanopore-fulltext]. LC-MS/MS of total tRNA confirmed a large global reduction of Ψ in *pus4Δ*, attributed to loss of Ψ55 "across nearly if not all tRNAs" [shaw-2024-t-loop-nanopore-fulltext]. For mitochondrial tRNA, *pus4Δ* sequencing showed that "23 of 24 mt-tRNAs are pseudouridylated by Pus4 to form Ψ55 in the T-loop" [reinsch-2025-mito-trna-nanopore-abstract]. The peer-reviewed version of that study explains the exception: mt-tRNA^Asp(GUC) "has a guanosine at position 55 and therefore cannot be pseudouridylated" [reinsch-2026-mito-trna-nar-fulltext]. Every uridine-55 in the yeast mitochondrial tRNA set is therefore a Pus4 substrate. A complete map of 126 Ψ sites across the 42 cytosolic tRNAs has also been compiled with enzyme assignments [barry-2026-trna-psi-landscape-abstract].

Pus4 can recognize T-arm-like structures outside canonical tRNA. In the tRNA-like 3′ domain of turnip yellow mosaic virus RNA, purified Pus4 quantitatively formed Ψ at position 37 of a G37U mutant, a position equivalent to tRNA U55 [becker-1998-tymv-psi-abstract]. This shows that a TΨC-like stem-loop is enough for modification even when presented in a non-tRNA scaffold.

The required sequence and structure have been worked out mainly through the mRNA studies (Section 5). The core element is the T-loop consensus GUΨCNANNC (or GGUUCRA around the modified U), presented in a stem-loop [carlile-2014-pseudouridine-profiling-fulltext; schwartz-2014-psi-seq-fulltext]. In vitro, neither Pus4 nor TruB modifies RNAs lacking the GUUCNANNC consensus. Both modify tRNAs whose elbow tertiary interaction has been disrupted (G18C/G19C) or whose D-loop, acceptor stem or anticodon stem-loop has been removed, as well as T-loop hairpins with stems of 3 to 12 bp [cochran-2026-pus4-vs-trub-fulltext]. Pus4 therefore depends on local sequence and secondary structure rather than on the complete L-shaped tRNA fold.

## 4. Mechanism of substrate recognition: insights from TruB and recent Pus4 biophysics

There is no experimental structure of Pus4, so its mechanism is inferred mainly from bacterial TruB. The 1.85 Å co-crystal structure of *E. coli* TruB with a T-arm RNA shows that the enzyme "recognizes the preformed three-dimensional structure of the T loop, primarily through shape complementarity". It reaches U55 "by flipping out the nucleotide", which disrupts tRNA tertiary structure [hoang-2001-trub-cocrystal-abstract]. Comparison of apo and RNA-bound TruB shows recognition by rigid docking followed by induced fit, including ordering of a "thumb loop" into the RNA hairpin and a 10° hinge movement of the C-terminal domain [pan-2003-trub-structure-abstract]. Pre-steady-state kinetics show two-step tRNA binding followed by slow catalysis (k_Ψ ≈ 0.5 s⁻¹), which is rate-limiting [wright-2011-pus-kinetics-abstract]. All Ψ synthases share an essential aspartate (TruB Asp48, Pus4 Asp75). In TruB, oxidizing an inactive D48C mutant to the sulfinic acid partly restores activity, consistent with Asp48 acting as nucleophile and general base, and a nearly invariant His43 contributes without being essential [hamilton-2005-trub-asp48-abstract]. The chemical mechanism is still debated. Isotope-labelling and 5-fluorouridine product studies with TruB argue against the long-assumed Michael addition of the aspartate to the uracil ring. They favour a mechanism involving an acylal or glycal intermediate at the ribose [spedaliere-2004-pus-mechanism-abstract; miracco-2011-trub-5fu-abstract]. Comparing substrate- and product-bound TruB structures suggests that the RNA-binding "thumb" domain senses the state of the active site, which could couple catalysis to RNA release [hoang-2005-trub-precursor-abstract]. *E. coli* TruB also prefers to bind and modify unmodified tRNA, which suggests it acts early in maturation [schultz-2020-trna-elbow-modifications-abstract].

Direct biochemical comparison shows that Pus4 is much less discriminating than TruB. Catalytically inactive Pus4 (D75A, in a construct with a 52-residue C-terminal truncation for solubility) bound tRNA^Thr and a wide range of mutant, truncated, stem-length-variant and mRNA-derived RNAs with K_D values mostly between 200 and 700 nM. The EMSAs showed multiple shifts, indicating multisite binding, whereas TruB D48N formed a single complex and was much more selective [cochran-2026-pus4-vs-trub-fulltext]. Pus4 also modified mRNA-derived substrates (TEF1, GTF3C2, KAR2) to 18–60% Ψ/U in 30 minutes, compared with 5–10% for TruB. Contrary to the authors' hypothesis, deleting the PUA domain of TruB narrowed rather than widened its substrate range, so the absence of a PUA domain does not by itself explain Pus4's broader activity [cochran-2026-pus4-vs-trub-fulltext]. The authors conclude that "Pus4 substrate selection might rely on additional factors beyond protein-RNA recognition in cells" [cochran-2026-pus4-vs-trub-abstract].

Single-molecule FRET and biolayer interferometry with yeast tRNA^eMet and tRNA^Thr support this view [dennis-2026-trna-dynamics-pus-abstract]. Pus4 binds unmodified tRNA, tRNA already carrying Ψ55, and even an unrelated riboswitch, with fast association and slow dissociation. Binding creates new tRNA conformational states. After catalysis, Pus4 continues to remodel tRNA over minutes, gradually bringing unmodified tRNA towards the conformations that premodified tRNA reaches quickly [dennis-2026-trna-dynamics-pus-abstract]. A catalytically incompetent Pus4 binds more slowly and remodels tRNA into different conformational ensembles [widom-2025-pus-trna-remodeling-rs-abstract; dennis-2025-pus-trna-remodeling-biorxiv-abstract]. The authors propose a cycle of binding, "testing" for Ψ55, catalysis if U55 is present, and then remodeling, "perhaps to promote subsequent steps of tRNA maturation" [dennis-2026-trna-dynamics-pus-fulltext].

## 5. Beyond tRNA: pseudouridylation of mRNA and other RNAs

Transcriptome-wide Ψ mapping in 2014 showed that Pus4 modifies mRNA. Pseudo-seq assigned mRNA Ψ sites to individual Pus enzymes through deletion strains. Pus4-dependent mRNA sites had "clear consensus sites in agreement with the known sequence requirements" for its tRNA targets, namely GUΨCNANNC [carlile-2014-pseudouridine-profiling-fulltext]. Ψ-seq assigned three yeast mRNA sites to Pus4, in *TEF2*, *MPM1* and *ICL2*, each lying in an RRUUCNA motif that "perfectly conform[s] to the known Pus4 'GGUUCRA' target sequence at position 55 of tRNA" [schwartz-2014-psi-seq-fulltext]. UniProt bases its mRNA pseudouridylation annotation for Pus4 on this study.

PSI-seq provided the most rigorous genetic and biochemical proof for a single site [lovejoy-2014-psimap-fulltext]. Ψ239 in the coding sequence of *TEF1/TEF2* was lost in *pus4Δ*. Among purified Pus enzymes, only Pus4 modified TEF1 RNA in vitro, and Pus4 also modified a GUUCGA site at position 1916 of *KAR2* mRNA. Minimal-substrate experiments showed that the 6-nt GUUCGA motif was modified efficiently when placed in the loop of a 5-bp stem-loop but not as linear sequence. A second GUUCGA motif in *TEF1* that lacks a stem-loop was not modified in vivo. So "the 6 nt motif is sufficient for modification in the context of the correct secondary structure, but ... the secondary structure is also required" [lovejoy-2014-psimap-fulltext]. TEF1 Ψ239 is conserved in *S. mikatae* and *S. pombe*, which suggests an ancient, selected modification [lovejoy-2014-psimap-abstract]. *TEF1* encodes eEF1A, the factor that binds aminoacyl-tRNAs, including their Pus4-modified T-arm [garcia-2021-pus4-prion-fulltext].

The functional consequences of Pus4-dependent mRNA modification are still unclear. Lovejoy et al. found no change in TEF1 mRNA or protein abundance in *pus4Δ* cells, and mass spectrometry found no amino-acid change at the modified codon [lovejoy-2014-psimap-fulltext]. Reconstitution experiments show that a single Ψ in a codon can slow amino-acid addition and modestly alter decoding, so coding-sequence Ψ sites such as TEF1 Ψ239 could plausibly affect elongation [eyler-2019-mrna-psi-translation-abstract]. This has not been tested for any Pus4-dependent site. Human TRUB1 is the predominant mammalian mRNA Ψ synthase, with targets predicted almost perfectly (AUC 0.974) by a GUUCNANNC-in-stem-loop code that prefers a 5-bp stem [safra-2017-trub1-mrna-abstract; cochran-2026-pus4-vs-trub-fulltext]. This argues that the mRNA-targeting rules of the family are conserved, although TRUB1 knockout does not measurably lower bulk human mRNA Ψ [martinez-campos-2021-psi-antibody-abstract]. More generally, the molecular and cellular functions of specific mRNA pseudouridines are only beginning to be studied [gilbert-2024-mrna-psi-review-abstract].

Beyond mRNA, nanopore sequencing found a Pus4-dependent Ψ in yeast mitochondrial (15S) rRNA [begik-2021-nanopore-psi-abstract; reinsch-2026-mito-trna-nar-fulltext]. Together with the mt-tRNA data, this makes Pus4 a significant modifier of the mitochondrial translation machinery. Pus4 also binds viral RNA: a proteome-array screen identified it as a protein that binds the clamped adenine motif hairpin of Brome mosaic virus RNA [zhu-2007-rna-virus-inhibitors-abstract] (see Section 7).

## 6. Subcellular localization

Pus4 acts in at least two compartments. Genetic and chemical-mapping evidence shows that one Pus4 gene product modifies both cytoplasmic (nuclear-encoded) and mitochondrial tRNAs [becker-1997-pus4-psi55-abstract; reinsch-2025-mito-trna-nanopore-abstract]. Accordingly, UniProt and SGD annotate Pus4 to the nucleus and mitochondrion. Pus4 has no characteristic N-terminal mitochondrial targeting sequence, which is also true of Pus2, Pus5 and Pus6 [rintala-dempsey-2017-standalone-pus-review-fulltext]. How it is imported into mitochondria is therefore unknown.

In the nucleus, GFP tagged at the endogenous locus (expression not raised) places Pus4 in the nucleolus. Garcia et al. observed that "in naïve cells, Pus4 consistently localized to the nucleolus, as has been previously reported" in the genome-wide GFP survey [garcia-2021-pus4-prion-fulltext; huh-2003-gfp-localization-abstract]. Nuclear action fits the genetic data. Overproduced Pus4 causes certain pre-tRNAs to accumulate, and this phenotype is suppressed by overexpressing the RNA subunit of RNase P (*RPR1*) or the tRNA exportin *LOS1*. This suggests that excess Pus4 interferes with 5′-end processing or nuclear export of pre-tRNAs, which places Pus4 on early nuclear tRNA precursors [qiu-2000-gcn4-trna-abstract]. That fits the in vitro preference of TruB for unmodified tRNA [schultz-2020-trna-elbow-modifications-abstract]. In the [BIG+] prion state, Pus4 stays in the nucleolus but also appears in "a fragmented network throughout the cytoplasm" [garcia-2021-pus4-prion-fulltext]. Pus4 is moderately abundant, at about 3,990 molecules per cell in log phase (UniProt, citing [ghaemmaghami-2003-protein-expression-abstract]).

## 7. Pathway context: tRNA maturation, modification circuits, non-catalytic roles and physiology

**Ψ55 as the first step of a T-arm modification circuit.** Time-resolved NMR followed yeast tRNA^Phe maturing in cell extracts and showed that T-arm modifications are introduced in a strict hierarchy. In *pus4Δ* extract, "not only the Ψ55 modification is absent ... but the m1A58 modification is absent as well", and T54 incorporation is "substantially hindered" [barraud-2019-nmr-trna-maturation-fulltext]. Mass spectrometry of total tRNA confirmed the circuit in vivo, giving a Ψ55 → T54 → m1A58 hierarchy [barraud-2019-nmr-trna-maturation-abstract]. Experiments with specifically modified tRNAs defined this circuit further in elongator tRNAs. They also showed that m1A58 on initiator tRNAi^Met, which lacks Ψ55, is independent of earlier modifications [yared-2023-m1a58-pathways-abstract]. Across all 42 cytosolic isoacceptors, nanopore and LC-MS/MS data show that Ψ55 strongly promotes m1A58 on a subset of tRNAs ("Class III"). Loss of Pus4 lowers global m1A levels, and the *pus4Δ trm2Δ* double mutant resembles *pus4Δ* at position 58 [shaw-2024-t-loop-nanopore-fulltext]. Because m1A58 is needed to stabilize some tRNAs against nuclear surveillance and rapid tRNA decay [yared-2023-m1a58-pathways-abstract], Pus4 lies upstream of tRNA quality control. In mitochondria the circuit is different. The Trm6/Trm61 m1A58 methyltransferase is not known to be mitochondrial [reinsch-2025-mito-trna-nanopore-fulltext], and m1A58 is not detected in yeast mt-tRNAs. The Ψ55 → m5U54 branch does operate there: in tRNA from sucrose-gradient-purified *pus4Δ* mitochondria, m5U fell from 4.1% to 3.2% of uridines, a 22% reduction [reinsch-2026-mito-trna-nar-fulltext]. In both compartments, Pus4 therefore acts upstream of the Trm2-catalysed m5U54 modification.

**Non-catalytic (chaperone-like) roles in tRNA stability.** The best evidence for a catalysis-independent role of the TruB family comes from bacteria. *E. coli truB* deletion causes a competitive fitness defect that a catalytically dead D48C TruB fully rescues [gutgsell-2000-truB-deletion-abstract]. TruB folds tRNA independently of catalysis by binding and unfolding misfolded tRNA, and a binding-defective variant cannot compete with wild type [keffer-wilkes-2016-trub-chaperone-abstract]. *truB* deletion also lowers aminoacylation globally and impairs translation of specific codons [schultz-2024-t-arm-modifications-abstract]. Catalysis is not irrelevant, however. Survival of an abrupt shift from 37 °C to 50 °C requires catalytically active TruB, and this defect is worsened by loss of the m5U54 methyltransferase TrmA. So Ψ55 chemistry itself contributes to thermal stress tolerance, probably by stabilizing tRNA [kinghorn-2002-truB-temperature-abstract]. By contrast, loss of Ψ55 does not affect −1 frameshifting in bacteria [urbonavicius-2003-frameshifting-abstract].

In yeast, genetic data point the same way. *PUS4* is important for growth of strains carrying a destabilized tRNA^Arg(CCG) and becomes essential when the La protein is also absent. Pus4 depletion lowers the stability of the mutant tRNA [copela-2006-la-protein-abstract]. Pus4 is likewise essential or important for growth of tRNA^Ser(CGA) mutants that depend on Trm2, a context in which Trm2 itself acts without its catalytic activity [johansson-2002-trm2-dual-abstract]. High-copy *PUS4* derepresses *GCN4* translation independently of eIF2α phosphorylation, and this "did not require PUS4 enzymatic activity" [qiu-2000-gcn4-trna-abstract]. The single-molecule finding that Pus4 remodels tRNA after catalysis offers a mechanistic basis for these observations [dennis-2026-trna-dynamics-pus-abstract].

One caution applies. In unperturbed wild-type cells, the absence of Ψ55 in a catalytic-dead R286K strain produced tRNA nanopore signatures nearly identical to *pus4Δ* [shaw-2024-t-loop-nanopore-fulltext]. This argues that the downstream modification circuit depends on Ψ55 chemistry itself rather than on Pus4 binding.

**Translation, growth control and the [BIG+] prion.** *pus4Δ* cells grow without obvious defects [becker-1997-pus4-psi55-abstract]. Ribosome profiling suggests that loss of Pus4 has subtle, codon-specific effects on ribosome occupancy [schultz-2024-t-arm-modifications-fulltext; chou-2017-trna-mod-ribosome-profiling-abstract]. A striking physiological role appears when Pus4 is transiently overexpressed: it induces [BIG+], a heritable, reversible, protein-based epigenetic state. [BIG+] shows non-Mendelian meiotic inheritance, cytoplasmic transmission, dependence on Hsp70 (but not Hsp104 or Hsp90), and a requirement for continued Pus4 expression [garcia-2021-pus4-prion-fulltext]. [BIG+] cells are larger and proliferate faster in rich medium, with more polysomes, higher protein synthesis and differential synthesis of about 130 proteins, but their replicative lifespan is shorter [garcia-2021-pus4-prion-abstract; garcia-2021-pus4-prion-fulltext]. Unlike most prions, [BIG+] is not a loss of function. Ψ55 in tRNA^Ala is maintained, TEF1/2 Ψ239 is maintained or even increased, and *pus4Δ* does not reproduce the [BIG+] phenotype [garcia-2021-pus4-prion-fulltext].

**Antiviral activity.** Pus4 binds the clamped adenine motif of Brome mosaic virus RNA. When expressed in *Nicotiana benthamiana*, it modestly reduced viral plus-strand RNA accumulation, strongly inhibited systemic spread, prevented encapsidation of a BMV RNA, and blocked virion reassembly in vitro [zhu-2007-rna-virus-inhibitors-abstract]. This is a heterologous, non-native function, but it again shows that Pus4 binds structured RNAs that are not tRNAs.

## 8. Synthesis

The evidence gives a coherent picture of Pus4. Its core, experimentally established molecular function is tRNA pseudouridine(55) synthase activity: an Asp75-dependent isomerization of U55 in the GUUCNANNC T-loop. It acts on almost all cytosolic and mitochondrial tRNAs, with tRNAi^Met as the natural exception. Its main biological process is tRNA modification and maturation. Ψ55 serves as an early, nuclear (nucleolar) modification that licenses T54 and m1A58 formation in the cytosol and m5U54 formation in mitochondria and supports tRNA stability, and a probable non-catalytic tRNA-remodeling function adds to this. A secondary but well-documented activity is mRNA pseudouridylation at T-loop-mimicking stem-loops, best exemplified by TEF1/TEF2 Ψ239. The protein's location (nucleus/nucleolus and mitochondrion) matches its two substrate pools. Its broader physiological effects, such as the [BIG+] prion, codon-specific translation effects and antiviral RNA binding, are best read as consequences of its tRNA-centred and RNA-binding activities rather than as separate primary functions.

## 9. Open Questions

Several important issues remain unresolved and would reward follow-up.

The structural basis of Pus4's broad RNA binding is unknown. There is no experimental structure of Pus4 alone or bound to RNA. The proposed role of the eukaryote-specific, positively charged Insertion I and the multisite binding seen by EMSA [cochran-2026-pus4-vs-trub-fulltext] should be tested with cryo-EM or crystallography and by targeted mutagenesis.

How Pus4 chooses its mRNA targets in cells is a central puzzle. In vitro it modifies many consensus-containing structured RNAs [cochran-2026-pus4-vs-trub-abstract], yet only a fraction of candidate sites are modified in vivo [lovejoy-2014-psimap-fulltext]. Possible explanations include compartmentalization (nucleolar versus cytoplasmic), co-transcriptional timing, competition with RNA-binding proteins, and local RNA structure in cells. Localization is known to govern substrate choice for Pus7 [cochran-2026-pus4-vs-trub-fulltext], and for Pus1 an RNA structural motif is both necessary and sufficient for mRNA pseudouridylation [carlile-2019-pus1-mrna-structure-abstract]. Structure probing in vivo combined with relocalized Pus4 alleles would be informative.

The function of TEF1/TEF2 Ψ239 and other Pus4-dependent mRNA sites is still unknown. No effects on mRNA or protein abundance were found [lovejoy-2014-psimap-fulltext]. Whether these sites affect translation elongation, decoding or eEF1A folding, and whether the apparent increase in TEF1 Ψ239 in [BIG+] cells [garcia-2021-pus4-prion-fulltext] contributes to the prion phenotype, deserves direct testing, for example with synonymous site mutations.

The relative importance of catalytic and non-catalytic Pus4 functions in yeast has not been systematically measured. Catalytic-dead alleles (D75A, R286K) now exist [cochran-2026-pus4-vs-trub-fulltext; shaw-2024-t-loop-nanopore-fulltext]. They could be tested in the La-deficient tRNA^Arg and tRNA^Ser mutant backgrounds [copela-2006-la-protein-abstract; johansson-2002-trm2-dual-abstract], in competitive fitness assays similar to those used for TruB [keffer-wilkes-2016-trub-chaperone-abstract], and for whether they can propagate [BIG+].

Mitochondrial import and function of Pus4 remain poorly understood. It lacks a canonical presequence [rintala-dempsey-2017-standalone-pus-review-fulltext], and how it is targeted, whether it acts on mitochondrial rRNA as well as mt-tRNA [begik-2021-nanopore-psi-abstract], and what Ψ55 contributes to yeast mitochondrial translation (by analogy with human TRUB1/TRUB2 [jia-2022-human-trub1-abstract]) have not been defined.

The structural nature of the [BIG+] prion conformer is unknown: whether it is an amyloid, an oligomer or a condensate. How it maintains or enhances catalytic activity while changing localization and translation is also unknown [garcia-2021-pus4-prion-fulltext]. Whether the phosphorylation reported for Pus4 [rintala-dempsey-2017-standalone-pus-review-fulltext] regulates its activity, localization or prion propagation is likewise untested.

The bacterial evidence that Ψ55 chemistry is needed for survival of abrupt heat shock [kinghorn-2002-truB-temperature-abstract] has not been tested in yeast. Neither has the possibility that the m5U54 reduction in *pus4Δ* mitochondria [reinsch-2026-mito-trna-nar-fulltext] affects respiratory growth. Temperature-shift and respiratory-growth assays of *pus4Δ*, *trm2Δ* and catalytic-dead strains would address both.

Finally, it is not known whether Pus4-dependent Ψ55 levels or the downstream m1A58 circuit change in response to stress or nutrients [shaw-2024-t-loop-nanopore-abstract]. If they do, Pus4 would be a regulatory node in translational control as well as a constitutive modification enzyme.

## 10. References

- **[barraud-2019-nmr-trna-maturation]** Barraud P, Gato A, Heiss M et al. Time-resolved NMR monitoring of tRNA maturation. *Nature communications 2019;10:3373*. PMID: 31358763 (https://pubmed.ncbi.nlm.nih.gov/31358763/); DOI: 10.1038/s41467-019-11356-w (https://doi.org/10.1038/s41467-019-11356-w); PMCID: PMC6662845
- **[barry-2026-trna-psi-landscape]** Barry ML, Abu-Shumays RL, Barnes LE et al. Pseudouridylation landscape across 42 nuclear-encoded S. cerevisiae tRNAs. *RNA (New York, N.Y.) 2026*. PMID: 42907176 (https://pubmed.ncbi.nlm.nih.gov/42907176/); DOI: 10.1261/rna.081100.126 (https://doi.org/10.1261/rna.081100.126)
- **[becker-1997-pus4-psi55]** Becker HF, Motorin Y, Planta RJ et al. The yeast gene YNL292w encodes a pseudouridine synthase (Pus4) catalyzing the formation of psi55 in both mitochondrial and cytoplasmic tRNAs. *Nucleic acids research 1997;25:4493-9*. PMID: 9358157 (https://pubmed.ncbi.nlm.nih.gov/9358157/); DOI: 10.1093/nar/25.22.4493 (https://doi.org/10.1093/nar/25.22.4493); PMCID: PMC147073
- **[becker-1998-tymv-psi]** Becker HF, Motorin Y, Florentz C et al. Pseudouridine and ribothymidine formation in the tRNA-like domain of turnip yellow mosaic virus RNA. *Nucleic acids research 1998;26:3991-7*. PMID: 9705510 (https://pubmed.ncbi.nlm.nih.gov/9705510/); DOI: 10.1093/nar/26.17.3991 (https://doi.org/10.1093/nar/26.17.3991); PMCID: PMC147804
- **[begik-2021-nanopore-psi]** Begik O, Lucas MC, Pryszcz LP et al. Quantitative profiling of pseudouridylation dynamics in native RNAs with nanopore sequencing. *Nature biotechnology 2021;39:1278-1291*. PMID: 33986546 (https://pubmed.ncbi.nlm.nih.gov/33986546/); DOI: 10.1038/s41587-021-00915-6 (https://doi.org/10.1038/s41587-021-00915-6)
- **[carlile-2014-pseudouridine-profiling]** Carlile TM, Rojas-Duran MF, Zinshteyn B et al. Pseudouridine profiling reveals regulated mRNA pseudouridylation in yeast and human cells. *Nature 2014;515:143-6*. PMID: 25192136 (https://pubmed.ncbi.nlm.nih.gov/25192136/); DOI: 10.1038/nature13802 (https://doi.org/10.1038/nature13802); PMCID: PMC4224642
- **[carlile-2019-pus1-mrna-structure]** Carlile TM, Martinez NM, Schaening C et al. mRNA structure determines modification by pseudouridine synthase 1. *Nature chemical biology 2019;15:966-974*. PMID: 31477916 (https://pubmed.ncbi.nlm.nih.gov/31477916/); DOI: 10.1038/s41589-019-0353-z (https://doi.org/10.1038/s41589-019-0353-z); PMCID: PMC6764900
- **[chou-2017-trna-mod-ribosome-profiling]** Chou HJ, Donnard E, Gustafsson HT et al. Transcriptome-wide Analysis of Roles for tRNA Modifications in Translational Regulation. *Molecular cell 2017;68:978-992.e4*. PMID: 29198561 (https://pubmed.ncbi.nlm.nih.gov/29198561/); DOI: 10.1016/j.molcel.2017.11.002 (https://doi.org/10.1016/j.molcel.2017.11.002); PMCID: PMC5728682
- **[cochran-2026-pus4-vs-trub]** Cochran A, Muzyka D, Anthenien J et al. Reduced sensitivity to RNA structural differences distinguishes eukaryotic Pus4 from bacterial TruB. *RNA (New York, N.Y.) 2026;32:1373-1387*. PMID: 42342388 (https://pubmed.ncbi.nlm.nih.gov/42342388/); DOI: 10.1261/rna.080960.126 (https://doi.org/10.1261/rna.080960.126); PMCID: PMC13492117
- **[copela-2006-la-protein]** Copela LA, Chakshusmathi G, Sherrer RL et al. The La protein functions redundantly with tRNA modification enzymes to ensure tRNA structural stability. *RNA (New York, N.Y.) 2006;12:644-54*. PMID: 16581807 (https://pubmed.ncbi.nlm.nih.gov/16581807/); DOI: 10.1261/rna.2307206 (https://doi.org/10.1261/rna.2307206); PMCID: PMC1421099
- **[dennis-2025-pus-trna-remodeling-biorxiv]** Dennis EM, Conoan Nieves NE, Vaaler AL et al. A pseudouridine synthase shapes tRNA structural dynamics through both catalysis and remodeling. *bioRxiv : the preprint server for biology 2025*. PMID: 40654928 (https://pubmed.ncbi.nlm.nih.gov/40654928/); DOI: 10.1101/2025.05.06.652307 (https://doi.org/10.1101/2025.05.06.652307); PMCID: PMC12247761
- **[dennis-2026-trna-dynamics-pus]** Dennis EM, Conoan Nieves NE, Kadrmas M et al. Chronology of tRNA structural dynamics prior to and during interaction with a pseudouridine synthase. *RNA (New York, N.Y.) 2026;32:1041-1060*. PMID: 41916762 (https://pubmed.ncbi.nlm.nih.gov/41916762/); DOI: 10.1261/rna.080869.125 (https://doi.org/10.1261/rna.080869.125); PMCID: PMC13270999
- **[eyler-2019-mrna-psi-translation]** Eyler DE, Franco MK, Batool Z et al. Pseudouridinylation of mRNA coding sequences alters translation. *Proceedings of the National Academy of Sciences of the United States of America 2019;116:23068-23074*. PMID: 31672910 (https://pubmed.ncbi.nlm.nih.gov/31672910/); DOI: 10.1073/pnas.1821754116 (https://doi.org/10.1073/pnas.1821754116); PMCID: PMC6859337
- **[friedt-2014-trub-active-site]** Friedt J, Leavens FM, Mercier E et al. An arginine-aspartate network in the active site of bacterial TruB is critical for catalyzing pseudouridine formation. *Nucleic acids research 2014;42:3857-70*. PMID: 24371284 (https://pubmed.ncbi.nlm.nih.gov/24371284/); DOI: 10.1093/nar/gkt1331 (https://doi.org/10.1093/nar/gkt1331); PMCID: PMC3973310
- **[garcia-2021-pus4-prion]** Garcia DM, Campbell EA, Jakobson CM et al. A prion accelerates proliferation at the expense of lifespan. *eLife 2021;10:*. PMID: 34545808 (https://pubmed.ncbi.nlm.nih.gov/34545808/); DOI: 10.7554/eLife.60917 (https://doi.org/10.7554/eLife.60917); PMCID: PMC8455135
- **[ghaemmaghami-2003-protein-expression]** Ghaemmaghami S, Huh WK, Bower K et al. Global analysis of protein expression in yeast. *Nature 2003;425:737-41*. PMID: 14562106 (https://pubmed.ncbi.nlm.nih.gov/14562106/); DOI: 10.1038/nature02046 (https://doi.org/10.1038/nature02046)
- **[gilbert-2024-mrna-psi-review]** Gilbert WV. Recent developments, opportunities, and challenges in the study of mRNA pseudouridylation. *RNA (New York, N.Y.) 2024;30:530-536*. PMID: 38531650 (https://pubmed.ncbi.nlm.nih.gov/38531650/); DOI: 10.1261/rna.079975.124 (https://doi.org/10.1261/rna.079975.124); PMCID: PMC11019745
- **[gutgsell-2000-truB-deletion]** Gutgsell N, Englund N, Niu L et al. Deletion of the Escherichia coli pseudouridine synthase gene truB blocks formation of pseudouridine 55 in tRNA in vivo, does not affect exponential growth, but confers a strong selective disadvantage in competition with wild-type cells. *RNA (New York, N.Y.) 2000;6:1870-81*. PMID: 11142385 (https://pubmed.ncbi.nlm.nih.gov/11142385/); DOI: 10.1017/s1355838200001588 (https://doi.org/10.1017/s1355838200001588); PMCID: PMC1370055
- **[hamilton-2005-trub-asp48]** Hamilton CS, Spedaliere CJ, Ginter JM et al. The roles of the essential Asp-48 and highly conserved His-43 elucidated by the pH dependence of the pseudouridine synthase TruB. *Archives of biochemistry and biophysics 2005;433:322-34*. PMID: 15581587 (https://pubmed.ncbi.nlm.nih.gov/15581587/); DOI: 10.1016/j.abb.2004.09.009 (https://doi.org/10.1016/j.abb.2004.09.009)
- **[hamma-2006-pus-review]** Hamma T, Ferré-D'Amaré AR. Pseudouridine synthases. *Chemistry & biology 2006;13:1125-35*. PMID: 17113994 (https://pubmed.ncbi.nlm.nih.gov/17113994/); DOI: 10.1016/j.chembiol.2006.09.009 (https://doi.org/10.1016/j.chembiol.2006.09.009)
- **[hoang-2001-trub-cocrystal]** Hoang C, Ferré-D'Amaré AR. Cocrystal structure of a tRNA Psi55 pseudouridine synthase: nucleotide flipping by an RNA-modifying enzyme. *Cell 2001;107:929-39*. PMID: 11779468 (https://pubmed.ncbi.nlm.nih.gov/11779468/); DOI: 10.1016/s0092-8674(01)00618-3 (https://doi.org/10.1016/s0092-8674(01)00618-3)
- **[hoang-2005-trub-precursor]** Hoang C, Hamilton CS, Mueller EG et al. Precursor complex structure of pseudouridine synthase TruB suggests coupling of active site perturbations to an RNA-sequestering peripheral protein domain. *Protein science : a publication of the Protein Society 2005;14:2201-6*. PMID: 15987897 (https://pubmed.ncbi.nlm.nih.gov/15987897/); DOI: 10.1110/ps.051493605 (https://doi.org/10.1110/ps.051493605); PMCID: PMC2279332
- **[huh-2003-gfp-localization]** Huh WK, Falvo JV, Gerke LC et al. Global analysis of protein localization in budding yeast. *Nature 2003;425:686-91*. PMID: 14562095 (https://pubmed.ncbi.nlm.nih.gov/14562095/); DOI: 10.1038/nature02026 (https://doi.org/10.1038/nature02026)
- **[jia-2022-human-trub1]** Jia Z, Meng F, Chen H et al. Human TRUB1 is a highly conserved pseudouridine synthase responsible for the formation of Ψ55 in mitochondrial tRNAAsn, tRNAGln, tRNAGlu and tRNAPro. *Nucleic acids research 2022;50:9368-9381*. PMID: 36018806 (https://pubmed.ncbi.nlm.nih.gov/36018806/); DOI: 10.1093/nar/gkac698 (https://doi.org/10.1093/nar/gkac698); PMCID: PMC9458420
- **[johansson-2002-trm2-dual]** Johansson MJ, Byström AS. Dual function of the tRNA(m(5)U54)methyltransferase in tRNA maturation. *RNA (New York, N.Y.) 2002;8:324-35*. PMID: 12003492 (https://pubmed.ncbi.nlm.nih.gov/12003492/); DOI: 10.1017/s1355838202027851 (https://doi.org/10.1017/s1355838202027851); PMCID: PMC1370254
- **[keffer-wilkes-2016-trub-chaperone]** Keffer-Wilkes LC, Veerareddygari GR, Kothe U. RNA modification enzyme TruB is a tRNA chaperone. *Proceedings of the National Academy of Sciences of the United States of America 2016;113:14306-14311*. PMID: 27849601 (https://pubmed.ncbi.nlm.nih.gov/27849601/); DOI: 10.1073/pnas.1607512113 (https://doi.org/10.1073/pnas.1607512113); PMCID: PMC5167154
- **[kinghorn-2002-truB-temperature]** Kinghorn SM, O'Byrne CP, Booth IR et al. Physiological analysis of the role of truB in Escherichia coli: a role for tRNA modification in extreme temperature resistance. *Microbiology (Reading, England) 2002;148:3511-3520*. PMID: 12427942 (https://pubmed.ncbi.nlm.nih.gov/12427942/); DOI: 10.1099/00221287-148-11-3511 (https://doi.org/10.1099/00221287-148-11-3511)
- **[lovejoy-2014-psimap]** Lovejoy AF, Riordan DP, Brown PO. Transcriptome-wide mapping of pseudouridines: pseudouridine synthases modify specific mRNAs in S. cerevisiae. *PloS one 2014;9:e110799*. PMID: 25353621 (https://pubmed.ncbi.nlm.nih.gov/25353621/); DOI: 10.1371/journal.pone.0110799 (https://doi.org/10.1371/journal.pone.0110799); PMCID: PMC4212993
- **[martinez-campos-2021-psi-antibody]** Martinez Campos C, Tsai K, Courtney DG et al. Mapping of pseudouridine residues on cellular and viral transcripts using a novel antibody-based technique. *RNA (New York, N.Y.) 2021;27:1400-1411*. PMID: 34376564 (https://pubmed.ncbi.nlm.nih.gov/34376564/); DOI: 10.1261/rna.078940.121 (https://doi.org/10.1261/rna.078940.121); PMCID: PMC8522693
- **[miracco-2011-trub-5fu]** Miracco EJ, Mueller EG. The products of 5-fluorouridine by the action of the pseudouridine synthase TruB disfavor one mechanism and suggest another. *Journal of the American Chemical Society 2011;133:11826-9*. PMID: 21744792 (https://pubmed.ncbi.nlm.nih.gov/21744792/); DOI: 10.1021/ja201179f (https://doi.org/10.1021/ja201179f); PMCID: PMC3150545
- **[mukhopadhyay-2021-trub1-trub2-pus10]** Mukhopadhyay S, Deogharia M, Gupta R. Mammalian nuclear TRUB1, mitochondrial TRUB2, and cytoplasmic PUS10 produce conserved pseudouridine 55 in different sets of tRNA. *RNA (New York, N.Y.) 2021;27:66-79*. PMID: 33023933 (https://pubmed.ncbi.nlm.nih.gov/33023933/); DOI: 10.1261/rna.076810.120 (https://doi.org/10.1261/rna.076810.120); PMCID: PMC7749629
- **[pan-2003-trub-structure]** Pan H, Agarwalla S, Moustakas DT et al. Structure of tRNA pseudouridine synthase TruB and its RNA complex: RNA recognition through a combination of rigid docking and induced fit. *Proceedings of the National Academy of Sciences of the United States of America 2003;100:12648-53*. PMID: 14566049 (https://pubmed.ncbi.nlm.nih.gov/14566049/); DOI: 10.1073/pnas.2135585100 (https://doi.org/10.1073/pnas.2135585100); PMCID: PMC240672
- **[qiu-2000-gcn4-trna]** Qiu H, Hu C, Anderson J et al. Defects in tRNA processing and nuclear export induce GCN4 translation independently of phosphorylation of the alpha subunit of eukaryotic translation initiation factor 2. *Molecular and cellular biology 2000;20:2505-16*. PMID: 10713174 (https://pubmed.ncbi.nlm.nih.gov/10713174/); DOI: 10.1128/mcb.20.7.2505-2516.2000 (https://doi.org/10.1128/mcb.20.7.2505-2516.2000); PMCID: PMC85456
- **[reinsch-2025-mito-trna-nanopore]** Reinsch JL, Garcia DM. Concurrent detection of chemically modified bases in yeast mitochondrial tRNAs by Nanopore direct RNA sequencing. *bioRxiv : the preprint server for biology 2025*. PMID: 40654949 (https://pubmed.ncbi.nlm.nih.gov/40654949/); DOI: 10.1101/2025.05.09.653160 (https://doi.org/10.1101/2025.05.09.653160); PMCID: PMC12247881
- **[reinsch-2026-mito-trna-nar]** Reinsch JL, Garcia DM. Toward a comprehensive modification landscape of yeast mitochondrial tRNAs using Nanopore direct RNA sequencing and dihydrouridine sequencing. *Nucleic acids research 2026;54:*. PMID: 42500817 (https://pubmed.ncbi.nlm.nih.gov/42500817/); DOI: 10.1093/nar/gkag736 (https://doi.org/10.1093/nar/gkag736); PMCID: PMC13401042
- **[rintala-dempsey-2017-standalone-pus-review]** Rintala-Dempsey AC, Kothe U. Eukaryotic stand-alone pseudouridine synthases - RNA modifying enzymes and emerging regulators of gene expression? *RNA biology 2017;14:1185-1196*. PMID: 28045575 (https://pubmed.ncbi.nlm.nih.gov/28045575/); DOI: 10.1080/15476286.2016.1276150 (https://doi.org/10.1080/15476286.2016.1276150); PMCID: PMC5699540
- **[safra-2017-trub1-mrna]** Safra M, Nir R, Farouq D et al. TRUB1 is the predominant pseudouridine synthase acting on mammalian mRNA via a predictable and conserved code. *Genome research 2017;27:393-406*. PMID: 28073919 (https://pubmed.ncbi.nlm.nih.gov/28073919/); DOI: 10.1101/gr.207613.116 (https://doi.org/10.1101/gr.207613.116); PMCID: PMC5340967
- **[schultz-2020-trna-elbow-modifications]** Schultz SK, Kothe U. tRNA elbow modifications affect the tRNA pseudouridine synthase TruB and the methyltransferase TrmA. *RNA (New York, N.Y.) 2020;26:1131-1142*. PMID: 32385137 (https://pubmed.ncbi.nlm.nih.gov/32385137/); DOI: 10.1261/rna.075473.120 (https://doi.org/10.1261/rna.075473.120); PMCID: PMC7430675
- **[schultz-2024-t-arm-modifications]** Schultz SK, Katanski CD, Halucha M et al. Modifications in the T arm of tRNA globally determine tRNA maturation, function, and cellular fitness. *Proceedings of the National Academy of Sciences of the United States of America 2024;121:e2401154121*. PMID: 38889150 (https://pubmed.ncbi.nlm.nih.gov/38889150/); DOI: 10.1073/pnas.2401154121 (https://doi.org/10.1073/pnas.2401154121); PMCID: PMC11214086
- **[schwartz-2014-psi-seq]** Schwartz S, Bernstein DA, Mumbach MR et al. Transcriptome-wide mapping reveals widespread dynamic-regulated pseudouridylation of ncRNA and mRNA. *Cell 2014;159:148-162*. PMID: 25219674 (https://pubmed.ncbi.nlm.nih.gov/25219674/); DOI: 10.1016/j.cell.2014.08.028 (https://doi.org/10.1016/j.cell.2014.08.028); PMCID: PMC4180118
- **[shaw-2024-t-loop-nanopore]** Shaw EA, Thomas NK, Jones JD et al. Combining Nanopore direct RNA sequencing with genetics and mass spectrometry for analysis of T-loop base modifications across 42 yeast tRNA isoacceptors. *Nucleic acids research 2024;52:12074-12092*. PMID: 39340295 (https://pubmed.ncbi.nlm.nih.gov/39340295/); DOI: 10.1093/nar/gkae796 (https://doi.org/10.1093/nar/gkae796); PMCID: PMC11514469
- **[spedaliere-2004-pus-mechanism]** Spedaliere CJ, Ginter JM, Johnston MV et al. The pseudouridine synthases: revisiting a mechanism that seemed settled. *Journal of the American Chemical Society 2004;126:12758-9*. PMID: 15469254 (https://pubmed.ncbi.nlm.nih.gov/15469254/); DOI: 10.1021/ja046375s (https://doi.org/10.1021/ja046375s)
- **[urbonavicius-2003-frameshifting]** Urbonavicius J, Stahl G, Durand JM et al. Transfer RNA modifications that alter +1 frameshifting in general fail to affect -1 frameshifting. *RNA (New York, N.Y.) 2003;9:760-8*. PMID: 12756333 (https://pubmed.ncbi.nlm.nih.gov/12756333/); DOI: 10.1261/rna.5210803 (https://doi.org/10.1261/rna.5210803); PMCID: PMC1370442
- **[widom-2025-pus-trna-remodeling-rs]** Widom J, Dennis E, Nieves NC et al. A pseudouridine synthase shapes tRNA structural dynamics through both catalysis and remodeling. *Research square 2025*. PMID: 40470188 (https://pubmed.ncbi.nlm.nih.gov/40470188/); DOI: 10.21203/rs.3.rs-6597546/v1 (https://doi.org/10.21203/rs.3.rs-6597546/v1); PMCID: PMC12136733
- **[wright-2011-pus-kinetics]** Wright JR, Keffer-Wilkes LC, Dobing SR et al. Pre-steady-state kinetic analysis of the three Escherichia coli pseudouridine synthases TruB, TruA, and RluA reveals uniformly slow catalysis. *RNA (New York, N.Y.) 2011;17:2074-84*. PMID: 21998096 (https://pubmed.ncbi.nlm.nih.gov/21998096/); DOI: 10.1261/rna.2905811 (https://doi.org/10.1261/rna.2905811); PMCID: PMC3222121
- **[yared-2023-m1a58-pathways]** Yared MJ, Yoluç Y, Catala M et al. Different modification pathways for m1A58 incorporation in yeast elongator and initiator tRNAs. *Nucleic acids research 2023;51:10653-10667*. PMID: 37650648 (https://pubmed.ncbi.nlm.nih.gov/37650648/); DOI: 10.1093/nar/gkad722 (https://doi.org/10.1093/nar/gkad722); PMCID: PMC10602860
- **[zhu-2007-rna-virus-inhibitors]** Zhu J, Gopinath K, Murali A et al. RNA-binding proteins that inhibit RNA virus infection. *Proceedings of the National Academy of Sciences of the United States of America 2007;104:3129-34*. PMID: 17360619 (https://pubmed.ncbi.nlm.nih.gov/17360619/); DOI: 10.1073/pnas.0611617104 (https://doi.org/10.1073/pnas.0611617104); PMCID: PMC1805585


## Citations

1. barraud-2019-nmr-trna-maturation-abstract.md
2. barraud-2019-nmr-trna-maturation-fulltext.txt
3. barraud-2019-nmr-trna-maturation-summary.md
4. barry-2026-trna-psi-landscape-abstract.md
5. barry-2026-trna-psi-landscape-summary.md
6. becker-1997-pus4-psi55-abstract.md
7. becker-1997-pus4-psi55-summary.md
8. becker-1998-tymv-psi-abstract.md
9. becker-1998-tymv-psi-summary.md
10. begik-2021-nanopore-psi-abstract.md
11. begik-2021-nanopore-psi-summary.md
12. carlile-2014-pseudouridine-profiling-abstract.md
13. carlile-2014-pseudouridine-profiling-fulltext.txt
14. carlile-2014-pseudouridine-profiling-summary.md
15. carlile-2019-pus1-mrna-structure-abstract.md
16. carlile-2019-pus1-mrna-structure-fulltext.txt
17. carlile-2019-pus1-mrna-structure-summary.md
18. chou-2017-trna-mod-ribosome-profiling-abstract.md
19. chou-2017-trna-mod-ribosome-profiling-fulltext.txt
20. chou-2017-trna-mod-ribosome-profiling-summary.md
21. cochran-2026-pus4-vs-trub-abstract.md
22. cochran-2026-pus4-vs-trub-fulltext.txt
23. cochran-2026-pus4-vs-trub-summary.md
24. copela-2006-la-protein-abstract.md
25. copela-2006-la-protein-summary.md
26. dennis-2025-pus-trna-remodeling-biorxiv-abstract.md
27. dennis-2025-pus-trna-remodeling-biorxiv-fulltext.txt
28. dennis-2025-pus-trna-remodeling-biorxiv-summary.md
29. dennis-2026-trna-dynamics-pus-abstract.md
30. dennis-2026-trna-dynamics-pus-fulltext.txt
31. dennis-2026-trna-dynamics-pus-summary.md
32. eyler-2019-mrna-psi-translation-abstract.md
33. eyler-2019-mrna-psi-translation-summary.md
34. friedt-2014-trub-active-site-abstract.md
35. friedt-2014-trub-active-site-fulltext.txt
36. friedt-2014-trub-active-site-summary.md
37. garcia-2021-pus4-prion-abstract.md
38. garcia-2021-pus4-prion-fulltext.txt
39. garcia-2021-pus4-prion-summary.md
40. ghaemmaghami-2003-protein-expression-abstract.md
41. ghaemmaghami-2003-protein-expression-summary.md
42. gilbert-2024-mrna-psi-review-abstract.md
43. gilbert-2024-mrna-psi-review-fulltext.txt
44. gilbert-2024-mrna-psi-review-summary.md
45. gutgsell-2000-truB-deletion-abstract.md
46. gutgsell-2000-truB-deletion-summary.md
47. hamilton-2005-trub-asp48-abstract.md
48. hamilton-2005-trub-asp48-summary.md
49. hamma-2006-pus-review-abstract.md
50. hamma-2006-pus-review-summary.md
51. hoang-2001-trub-cocrystal-abstract.md
52. hoang-2001-trub-cocrystal-summary.md
53. hoang-2005-trub-precursor-abstract.md
54. hoang-2005-trub-precursor-summary.md
55. huh-2003-gfp-localization-abstract.md
56. huh-2003-gfp-localization-summary.md
57. jia-2022-human-trub1-abstract.md
58. jia-2022-human-trub1-fulltext.txt
59. jia-2022-human-trub1-summary.md
60. johansson-2002-trm2-dual-abstract.md
61. johansson-2002-trm2-dual-summary.md
62. keffer-wilkes-2016-trub-chaperone-abstract.md
63. keffer-wilkes-2016-trub-chaperone-summary.md
64. kinghorn-2002-truB-temperature-abstract.md
65. kinghorn-2002-truB-temperature-summary.md
66. lovejoy-2014-psimap-abstract.md
67. lovejoy-2014-psimap-fulltext.txt
68. lovejoy-2014-psimap-summary.md
69. martinez-campos-2021-psi-antibody-abstract.md
70. martinez-campos-2021-psi-antibody-fulltext.txt
71. martinez-campos-2021-psi-antibody-summary.md
72. miracco-2011-trub-5fu-abstract.md
73. miracco-2011-trub-5fu-fulltext.txt
74. miracco-2011-trub-5fu-summary.md
75. mukhopadhyay-2021-trub1-trub2-pus10-abstract.md
76. mukhopadhyay-2021-trub1-trub2-pus10-fulltext.txt
77. mukhopadhyay-2021-trub1-trub2-pus10-summary.md
78. pan-2003-trub-structure-abstract.md
79. pan-2003-trub-structure-summary.md
80. qiu-2000-gcn4-trna-abstract.md
81. qiu-2000-gcn4-trna-summary.md
82. reinsch-2025-mito-trna-nanopore-abstract.md
83. reinsch-2025-mito-trna-nanopore-fulltext.txt
84. reinsch-2025-mito-trna-nanopore-summary.md
85. reinsch-2026-mito-trna-nar-abstract.md
86. reinsch-2026-mito-trna-nar-fulltext.txt
87. reinsch-2026-mito-trna-nar-summary.md
88. rintala-dempsey-2017-standalone-pus-review-abstract.md
89. rintala-dempsey-2017-standalone-pus-review-fulltext.txt
90. rintala-dempsey-2017-standalone-pus-review-summary.md
91. safra-2017-trub1-mrna-abstract.md
92. safra-2017-trub1-mrna-fulltext.txt
93. safra-2017-trub1-mrna-summary.md
94. schultz-2020-trna-elbow-modifications-abstract.md
95. schultz-2020-trna-elbow-modifications-fulltext.txt
96. schultz-2020-trna-elbow-modifications-summary.md
97. schultz-2024-t-arm-modifications-abstract.md
98. schultz-2024-t-arm-modifications-fulltext.txt
99. schultz-2024-t-arm-modifications-summary.md
100. schwartz-2014-psi-seq-abstract.md
101. schwartz-2014-psi-seq-fulltext.txt
102. schwartz-2014-psi-seq-summary.md
103. shaw-2024-t-loop-nanopore-abstract.md
104. shaw-2024-t-loop-nanopore-fulltext.txt
105. shaw-2024-t-loop-nanopore-summary.md
106. spedaliere-2004-pus-mechanism-abstract.md
107. spedaliere-2004-pus-mechanism-summary.md
108. urbonavicius-2003-frameshifting-abstract.md
109. urbonavicius-2003-frameshifting-summary.md
110. widom-2025-pus-trna-remodeling-rs-abstract.md
111. widom-2025-pus-trna-remodeling-rs-summary.md
112. wright-2011-pus-kinetics-abstract.md
113. wright-2011-pus-kinetics-summary.md
114. yared-2023-m1a58-pathways-abstract.md
115. yared-2023-m1a58-pathways-fulltext.txt
116. yared-2023-m1a58-pathways-summary.md
117. zhu-2007-rna-virus-inhibitors-abstract.md
118. zhu-2007-rna-virus-inhibitors-summary.md
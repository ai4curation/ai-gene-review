---
provider: cyberian
model: deep-research
cached: false
start_time: '2026-12-09T20:29:33.747021'
end_time: '2026-12-09T20:43:28.562197'
duration_seconds: 834.82
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: yeast
  gene_id: PUS2
  gene_symbol: PUS2
  uniprot_accession: P53167
  protein_description: 'RecName: Full=tRNA pseudouridine(27/28) synthase; EC=5.4.99.44;
    AltName: Full=tRNA pseudouridine synthase 2; AltName: Full=tRNA pseudouridylate
    synthase 2; AltName: Full=tRNA-uridine isomerase 2;'
  gene_info: Name=PUS2; OrderedLocusNames=YGL063W;
  organism_full: Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
  protein_family: Belongs to the tRNA pseudouridine synthase TruA family.
  protein_domains: PsdUridine_synth_cat_dom_sf. (IPR020103); PsdUridine_synth_TruA.
    (IPR001406); PsdUridine_synth_TruA_a/b_dom. (IPR020097); PsdUridine_synth_TruA_C.
    (IPR020095); PUS1/PUS2-like. (IPR041708)
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    agent_type: claude
    port: 3311
    skip_permissions: true
    manage_server: true
    workdir_base: /Users/cjm/.cache/drc-cyberian-work
citation_count: 35
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** P53167
- **Protein Description:** RecName: Full=tRNA pseudouridine(27/28) synthase; EC=5.4.99.44; AltName: Full=tRNA pseudouridine synthase 2; AltName: Full=tRNA pseudouridylate synthase 2; AltName: Full=tRNA-uridine isomerase 2;
- **Gene Information:** Name=PUS2; OrderedLocusNames=YGL063W;
- **Organism (full):** Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
- **Protein Family:** Belongs to the tRNA pseudouridine synthase TruA family.
- **Key Domains:** PsdUridine_synth_cat_dom_sf. (IPR020103); PsdUridine_synth_TruA. (IPR001406); PsdUridine_synth_TruA_a/b_dom. (IPR020097); PsdUridine_synth_TruA_C. (IPR020095); PUS1/PUS2-like. (IPR041708)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "PUS2" matches the protein description above**
2. **Verify the organism is correct:** Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'PUS2' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **PUS2** (gene ID: PUS2, UniProt: P53167) in yeast.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# Pus2 (YGL063W; UniProt P53167): the mitochondrial tRNA pseudouridine(27/28) synthase of *Saccharomyces cerevisiae*

## 1. Introduction and summary

**Identity check.** The gene symbol PUS2 and the ordered locus name YGL063W match UniProt entry P53167, a 370-residue member of the TruA family of tRNA pseudouridine synthases from *S. cerevisiae* S288c [uniprot-P53167-entry]. SGD uses the same nomenclature for the PseudoUridine Synthase gene PUS2/YGL063W [sgd-pus2-locus]. Every primary study used for this report is about this budding-yeast protein. Literature on unrelated proteins called "PUS2" in other organisms was not used.

Pus2 is a stand-alone RNA:pseudouridine (Ψ) synthase. It isomerizes specific uridines in tRNAs to pseudouridine without any cofactor or energy source [behm-ansmant-2007-pus2-fulltext]. Its one well-established physiological job is to form Ψ27 and Ψ28, in the lower anticodon stem, of tRNAs encoded by the mitochondrial genome. It acts inside the mitochondrion and has no detectable activity on the equivalent positions of cytoplasmic tRNAs. Those positions are instead modified by its paralog Pus1 [behm-ansmant-2007-pus2-abstract]. The defining study used CMCT/primer-extension mapping in *pus1Δ*, *pus2Δ* and double-mutant strains. It showed that deleting PUS2 abolishes Ψ27 in mt-tRNA^Arg(UCU) and Ψ28 in mt-tRNA^Lys(UUU), and that a catalytic-site mutant (D56A) cannot restore activity [behm-ansmant-2007-pus2-fulltext].

A 2025 Nanopore direct-RNA-sequencing survey extended the substrate set. It assigned most annotated mt-tRNA Ψ27/Ψ28 sites to Pus2 and inferred several new ones [reinsch-2025-nanopore-fulltext]. Transcriptome-wide Pseudo-seq also associated a small number of nuclear-encoded mRNA Ψ sites with PUS2 [carlile-2014-pseudouridine-fulltext]. That finding is genetic, and it is not yet reconciled with the protein's mitochondrial localization.

Pus2 is therefore a clear yeast example of a nuclear-encoded modification enzyme that is dedicated to one compartment. It arose by duplication from an ancestor shared with Pus1 [rintala-dempsey-2017-review-fulltext; sgd-pus2-locus]. In other eukaryotes, including humans, a single PUS1 enzyme serves both the cytoplasm and the mitochondria [patton-2005-mlasa-abstract; behm-ansmant-2007-pus2-fulltext].

## 2. Molecular identity, family and catalytic mechanism

Pus2 belongs to the TruA family. This is one of five families of RNA:Ψ synthases, defined by sequence homology and named after their *Escherichia coli* founding members (TruA, TruB, RluA, RsuA and TruD) [behm-ansmant-2007-pus2-fulltext]. In yeast the TruA family has three members, Pus1, Pus2 and Pus3. Together they modify many tRNA positions, plus some sites in snRNAs and mRNAs [rintala-dempsey-2017-review-fulltext]. UniProt classifies P53167 in the TruA family and in the PUS1/PUS2-like subgroup (InterPro IPR041708). It records the reaction as uridine(27/28) in mitochondrial tRNA ⇌ pseudouridine(27/28) in mitochondrial tRNA (RHEA:42560; EC 5.4.99.44) [uniprot-P53167-entry].

Sequence alignment of *E. coli* TruA with yeast Pus1p, Pus2p and Pus3p shows that Pus2p is especially similar to Pus1p in the catalytic motifs II and IIa. This similarity is what first suggested that the two enzymes have related activities [behm-ansmant-2007-pus2-fulltext]. As in all Ψ synthases, catalysis depends on an invariant aspartate in motif II. In Pus2p this is Asp56, which sits in the conserved "ARTD" motif. When Asp56 was changed to Ala, the mutant enzyme expressed from a plasmid could not restore Ψ27 in mt-tRNA^Arg(UCU) in a *pus1Δ pus2Δ* strain, whereas the wild-type enzyme could [behm-ansmant-2007-pus2-fulltext]. UniProt accordingly annotates Asp56 as the nucleophile and records the D56A substitution as abolishing catalytic activity [uniprot-P53167-entry].

No experimental three-dimensional structure of Pus2 has been reported. Its catalytic-domain fold is inferred from the TruA-family assignment and from the InterPro domains listed in UniProt (pseudouridine synthase catalytic domain superfamily, and the TruA α/β and C-terminal domains) [uniprot-P53167-entry]. AlphaFold DB has a full-length model of P53167 (residues 1–370, model v6) with a global mean pLDDT of 94. This means the predicted fold is confident across essentially the whole polypeptide, including the N-terminal region where a targeting presequence would normally sit [alphafold-P53167-entry]. That fits the absence of a cleavable, disordered N-terminal presequence. It does not, however, reveal where the mitochondrial targeting information lies.

## 3. Substrate specificity: Ψ27 and Ψ28 in mitochondrial tRNAs

Before 2007, Pus2 was the only one of the predicted yeast RNA:Ψ synthases without a known substrate [behm-ansmant-2007-pus2-abstract]. Mitochondrial tRNAs in yeast carry many fewer modifications than cytoplasmic tRNAs; only uridines at positions 27, 28, 31, 32, 38, 39, 55 and 72 can be converted to Ψ. Because of the widespread assumption that one enzyme modifies a given position in both compartments, Pus1 had been expected to make the mitochondrial Ψ27 and Ψ28 as well [behm-ansmant-2007-pus2-fulltext].

Behm-Ansmant, Branlant and Motorin tested this. They chose mt-tRNA^Arg(UCU), which is free of the m²G26 and m¹G37 modifications that would block primer extension, and mt-tRNA^Lys(UUU), the only mt-tRNA with Ψ28. Deleting PUS1 had no effect on either Ψ, whereas deleting PUS2 abolished both. The double mutant behaved like *pus2Δ* [behm-ansmant-2007-pus2-fulltext].

The authors also checked mt-tRNA^iMet(CAU) by an in vitro nearest-neighbour assay. Ψ72 formation by cell extracts was unaffected by either deletion, so neither Pus1 nor Pus2 is likely to make Ψ72 [behm-ansmant-2007-pus2-fulltext]. Other Pus1 target positions (1, 34, 36, 65 and 67) are not pseudouridylated in mitochondrial tRNAs. Positions 27 and 28 are therefore the only possible Pus2 targets in mitochondria [behm-ansmant-2007-pus2-fulltext]. SGD's curated description repeats this: Pus2 acts at positions 27 and 28 but not at position 72 [sgd-pus2-locus].

A transcriptome-wide survey later filled out this substrate range. Reinsch and Garcia sequenced mitochondria-enriched tRNA from wild-type and *pus2Δ* cells by Nanopore direct RNA sequencing, which detects modifications as base miscalls. Their data corroborated all seven Ψ27/Ψ28 sites annotated in Modomics and assigned six of them to Pus2 [reinsch-2025-nanopore-fulltext]. The exception was U27 of mt-tRNA^Thr(UAG). Its miscall signal persisted in *pus2Δ*, which leaves open whether another synthase modifies that site, or modifies it ectopically when Pus2 is absent [reinsch-2025-nanopore-fulltext].

The same study inferred previously unannotated Pus2-dependent Ψ27 sites in mt-tRNA^Asn(GUU), mt-tRNA^Thr(UGU) and mt-tRNA^Val(UAC). It also found a Pus2-dependent signal at U28 of mt-tRNA^Thr(UGU). If confirmed, mt-tRNA^Thr(UGU) would be the only mitochondrial tRNA with Ψ at both 27 and 28, a pattern known from Pus1-modified cytoplasmic tRNAs [reinsch-2025-nanopore-fulltext]. The authors caution that the U28 signal could be bleed-through from Ψ27 and needs an orthogonal method to settle [reinsch-2025-nanopore-fulltext]. The preprint has since been published in *Nucleic Acids Research* (2026) [reinsch-2025-nanopore-abstract].

Pus2 and its paralog have the same positional specificity but act on different substrate pools. Pus1 was shown earlier to be a multisite enzyme that forms Ψ27 and/or Ψ28 in several cytoplasmic tRNAs, along with Ψ34 and Ψ36 in intron-containing pre-tRNA^Ile and, in vivo, Ψ26, Ψ65 and Ψ67 [motorin-1998-pus1-abstract]. Pus1 also modifies U2 snRNA at position 44 [massenet-1999-pus1-abstract]. Pus1 is much more promiscuous, whereas Pus2 is restricted, as far as is known, to the anticodon-stem positions 27/28 of mitochondrial tRNAs [behm-ansmant-2007-pus2-fulltext; rintala-dempsey-2017-review-fulltext].

## 4. Subcellular localization and mitochondrial targeting

The mitochondrion is where Pus2 is active. Several lines of evidence support this, although none is direct imaging in the primary study. First, Pus2 activity is detected only on mitochondrial tRNAs in vivo. In *pus1Δ* cells, Ψ27 is absent from cytoplasmic tRNA^Met(CAU) even though Pus2 is present, which shows that Pus2 cannot substitute for Pus1 in the cytosol [behm-ansmant-2007-pus2-fulltext]. Second, in vitro extract assays showed that Pus1 can modify both mitochondrial and cytoplasmic tRNA transcripts. Soluble S10 extracts lacking Pus1, however, could not make Ψ27 on either kind of transcript, which indicates that Pus2 is missing from the soluble fraction [behm-ansmant-2007-pus2-fulltext]. Third, Western blotting showed that HA-tagged Pus2p was absent from the S10 extract and stayed with the insoluble (P10) fraction, which probably contains the mitochondria [behm-ansmant-2007-pus2-fulltext].

The authors concluded that Pus2 is "very rapidly targeted to mitochondria" after synthesis, and that this targeting explains why it does not act on cytoplasmic tRNAs [behm-ansmant-2007-pus2-fulltext]. UniProt and SGD both record the mitochondrion as the subcellular location on this basis [uniprot-P53167-entry; sgd-pus2-locus]. A review of eukaryotic stand-alone Pus enzymes describes Pus2 as the only yeast Pus protein present solely in mitochondria [rintala-dempsey-2017-review-fulltext].

An independent proteomic study supports this. Vögtle and colleagues mapped the submitochondrial proteome of highly purified yeast mitochondria using SILAC, sonication and carbonate extraction, and spectral counting [vogtle-2017-submito-abstract]. In their data Pus2 was detected in the purified mitochondria, though at low abundance (two unique peptides). It was not detected in the matched whole-cell proteome, which gives a Yeast/Mito ratio of 0, the pattern the authors use to indicate enrichment in mitochondria rather than contamination or dual localization [vogtle-2017-submito-fulltext; vogtle-2017-submito-supplementary]. Pus2 was not among the 206 proteins the study flagged as newly mitochondrial, consistent with its prior annotation [vogtle-2017-submito-supplementary].

The study could not place Pus2 in a submitochondrial compartment. Its supernatant/pellet ratios after sonication (≈1.2) and carbonate extraction (≈1.8) put it in the "ambiguous" class rather than in the soluble, peripheral-membrane or integral-membrane classes [vogtle-2017-submito-supplementary]. The authors note that this class is enriched in proteins with two pools, for example soluble plus membrane-associated forms [vogtle-2017-submito-fulltext]. It is therefore plausible, though unproven, that Pus2 is a matrix enzyme partly associated with the inner membrane. That would also fit its retention in the insoluble fraction of broken cells [behm-ansmant-2007-pus2-fulltext].

How Pus2 is targeted is unusual. Pus2p has no recognizable N-terminal mitochondrial targeting sequence, yet whole-protein prediction (NNPSL) places it in mitochondria [behm-ansmant-2007-pus2-fulltext]. Among yeast Ψ synthases that act in mitochondria, only Pus9 has a typical N-terminal presequence. Pus3, Pus4, Pus5 and Pus6 also reach the organelle without one [behm-ansmant-2007-pus2-fulltext; rintala-dempsey-2017-review-fulltext]. The authors ruled out mRNA localization through a 3′-UTR element: a PUS2 open reading frame followed by a heterologous CYC1 terminator still complemented the mitochondrial Ψ27 defect in *pus2Δ* cells [behm-ansmant-2007-pus2-fulltext]. The import pathway and the location of the targeting information within Pus2 remain unknown.

It is worth keeping in mind that some database annotations differ. SGD carries a phylogenetically inferred "nucleus" annotation for Pus2 [sgd-pus2-locus], which presumably comes from the nuclear Pus1 branch of the family. No experimental evidence supporting a nuclear pool of Pus2 was found in this review.

## 5. Evolutionary origin: a compartment-specialized paralog of Pus1

PUS1 and PUS2 are paralogs from the yeast whole-genome duplication [sgd-pus2-locus]. They are reviewed as duplicates that went on to diverge in function and localization [rintala-dempsey-2017-review-fulltext]. Behm-Ansmant and colleagues found genes encoding both proteins only in Saccharomycetaceae and Schizosaccharomycetaceae yeasts. Vertebrates and other eukaryotes have only one Pus1/Pus2 homolog [behm-ansmant-2007-pus2-fulltext]. The authors proposed that the two enzymes arose by gene duplication followed by acquisition of distinct targeting signals [behm-ansmant-2007-pus2-fulltext]. (The presence of both in *Schizosaccharomyces* deserves re-examination with current genomes, since the whole-genome duplication is specific to the *Saccharomyces* lineage.)

The authors also suggested why a separate mitochondrial enzyme might be favoured. Pus1 has several nuclear jobs: it modifies the pre-tRNA^Ile intron-dependent sites, modifies U2 snRNA and takes part in tRNA nuclear export. These may be incompatible with a mitochondrial location [behm-ansmant-2007-pus2-fulltext]. Pus1 was first identified as an intranuclear tRNA Ψ synthase in a genetic screen with the nucleoporin Nsp1p [simos-1996-nuclear-pore-abstract].

At the time, this division of labour broke the general rule that one nuclear gene supplies a modification enzyme to both compartments, either as a dual-localized protein or through alternative translation start sites [behm-ansmant-2007-pus2-fulltext]. The only earlier exception, Pus8/Rib2 and Pus9 for Ψ32, differs because Pus9 can act in both compartments. Pus1 activity is strictly cytoplasmic/nuclear, whereas Pus2 activity is strictly mitochondrial [behm-ansmant-2007-pus2-fulltext; rintala-dempsey-2017-review-fulltext].

Humans illustrate the ancestral single-enzyme arrangement. A missense mutation in human PUS1 causes mitochondrial myopathy and sideroblastic anemia (MLASA). Both mitochondrial and cytoplasmic tRNAs from patients lack Pus1-dependent Ψ, and human Pus1p is found in the nucleus, the cytoplasm and mitochondria [patton-2005-mlasa-abstract]. Reviews of mitochondrial "modopathies" therefore list yeast PUS1 and PUS2 together as the counterparts of human PUS1 for mt-tRNA Ψ27/28 [magistrati-2023-modopathies-fulltext]. This makes *pus2Δ* yeast a relevant, though so far little-used, model for the mitochondrial half of MLASA biochemistry. Indeed, the MLASA link was one stated motivation for identifying the yeast mitochondrial Ψ27/28 synthase [behm-ansmant-2007-pus2-fulltext].

## 6. Pathway context: mitochondrial tRNA maturation and modification circuits

Pus2 works in the mitochondrial tRNA maturation pathway. That pathway also involves Pus4 (Ψ55), Pus6 (Ψ31), Pus9 (Ψ32), Pus3 and Pus5. Pus5 modifies the mitochondrial 21S rRNA rather than tRNA. All of these are nuclear-encoded and act in the organelle [behm-ansmant-2007-pus2-fulltext]. Ψ27 and Ψ28 lie in the anticodon stem, where Ψ is thought to stabilize RNA structure [carlile-2014-pseudouridine-fulltext]. Reinsch and Garcia proposed that losing Ψ27/Ψ28 may destabilize the anticodon stem of particular mt-tRNAs, such as mt-tRNA^Thr(UAG), which has an enlarged 8-nt anticodon loop [reinsch-2025-nanopore-fulltext].

Their data suggest that Pus2-dependent Ψ27/Ψ28 sits within modification "circuits", in which one modification affects whether another is installed [reinsch-2025-nanopore-fulltext]. In mt-tRNA^His(GUG), loss of Pus2 sharply raised the reference-match probability at A21. This suggests that Ψ27 promotes an unidentified modification at or near A21. In mt-tRNA^Lys(UUU), loss of Ψ28 was associated with more miscalls at positions 34/35. APM-PAGE showed, however, that 2-thiolation of the cmnm⁵s²U34 wobble base was unchanged, so the authors' first hypothesis was refuted. They suggested a change in non-thiolated cmnm⁵U34, or an unannotated modification, as alternatives [reinsch-2025-nanopore-fulltext]. Pus2 loss also changed miscall rates at position 31 in mt-tRNA^Thr(UAG) and position 30 in mt-tRNA^Thr(UGU) [reinsch-2025-nanopore-fulltext]. These circuits are inferred from sequencing signals and still need chemical identification.

## 7. Phenotypes and candidate non-canonical roles

Like many yeast RNA modification mutants, *pus2Δ* cells have no obvious growth defect. Single and double *pus1Δ pus2Δ* mutants showed no marked effect on viability or growth, including on glycerol, a non-fermentable carbon source that reveals respiratory defects [behm-ansmant-2007-pus2-fulltext]. The physiological importance of mitochondrial Ψ27/Ψ28 in yeast therefore remains to be shown.

Two high-throughput lines of work suggest roles beyond mitochondrial tRNA, but neither establishes mechanism. First, Pseudo-seq profiling found 14 mRNA Ψ sites that depended on PUS2, with a weak sequence consensus distinct from that of Pus1-dependent sites [carlile-2014-pseudouridine-fulltext]. A later review, combining several datasets, put the number of Pus2-associated mRNA sites at 25 or more. It also noted that Pus2 had been linked to snoRNA modification and asked where in the cell such events could occur, given Pus2's mitochondrial residence [rintala-dempsey-2017-review-fulltext]. SGD records that PUS2 mutation affects pseudouridylation of some nuclear-encoded mRNAs [sgd-pus2-locus]. These assignments rest on deletion-strain comparisons. They could reflect a minor extra-mitochondrial pool of Pus2, modification during co-translational import, or indirect effects. No direct biochemical modification of these mRNAs by Pus2 has been shown.

Second, a chemical-genetic screen found *pus2Δ* among the deletions that make cells sensitive to lithium chloride. Deleting PUS2 lowered Pgm2 protein without changing PGM2 mRNA, and reduced translation of reporters with structured 5′-UTRs [hajikarimlou-2020-licl-fulltext]. Synthetic genetic array analysis found negative genetic interactions between PUS2 and translation-related genes such as DHH1, EAP1, HCR1 and ribosomal-protein genes. PUS2 overexpression suppressed the LiCl sensitivity of *itt1Δ*, *eIF2AΔ*, *eap1Δ* and *psk2Δ* [hajikarimlou-2020-licl-fulltext]. The authors speculated that Pus2 might bind or modify mRNAs to recruit other factors [hajikarimlou-2020-licl-fulltext]. An equally plausible explanation is an indirect effect of altered mitochondrial function, and this remains untested. Transcriptome studies summarized in a review report that PUS2 mRNA is down-regulated by osmotic stress and by rapamycin [rintala-dempsey-2017-review-fulltext].

## 8. Synthesis

The experimental evidence supports a coherent picture. Pus2 (YGL063W) is a TruA-family, Asp56-dependent tRNA:Ψ synthase (EC 5.4.99.44). It is imported into mitochondria without a canonical presequence and forms Ψ27, and in mt-tRNA^Lys(UUU) Ψ28, in the anticodon stem of most mitochondrially encoded tRNAs [behm-ansmant-2007-pus2-fulltext; reinsch-2025-nanopore-fulltext; uniprot-P53167-entry]. It is the mitochondrial counterpart of the nuclear/cytoplasmic Pus1 and arose from the yeast whole-genome duplication. It has the same positional specificity as Pus1 but a narrower substrate range and a separate compartment [behm-ansmant-2007-pus2-fulltext; sgd-pus2-locus]. Suitable GO-style descriptors are "mitochondrial tRNA pseudouridine(27/28) synthase activity", "mitochondrial tRNA pseudouridine synthesis" and "mitochondrion". Reported mRNA targets and translation-related phenotypes should be treated as provisional until a direct mechanism is shown [carlile-2014-pseudouridine-fulltext; hajikarimlou-2020-licl-fulltext].

## Open Questions

Several gaps remain. The most basic concerns localization. Pus2's mitochondrial residence rests on fractionation, activity assays, prediction and organellar proteomics, not on high-resolution imaging or protease-protection experiments [behm-ansmant-2007-pus2-fulltext; vogtle-2017-submito-supplementary]. The proteomic map left its submitochondrial class "ambiguous" [vogtle-2017-submito-supplementary]. Determining its sub-mitochondrial location (matrix versus membrane-associated, which would fit its insolubility), its import route (TOM/TIM23 or another pathway) and its internal targeting signal would explain how a protein without a presequence reaches the matrix so efficiently.

A second question is how Pus2-dependent mRNA Ψ sites can exist at all [carlile-2014-pseudouridine-fulltext; rintala-dempsey-2017-review-fulltext]. Useful experiments would include cytosol-restricted or mitochondria-restricted Pus2 variants, in vitro modification of candidate mRNA fragments by recombinant Pus2, and re-mapping with newer quantitative Ψ methods such as BID-seq or Nanopore. These would distinguish direct modification by a cytosolic pool from indirect effects.

Third, the substrate specificity of Pus2 needs biochemical characterization. Recombinant enzyme kinetics, structural determinants of recognition, and an explanation of why mt-tRNA^Thr(UAG) U27 may be independent of Pus2 [reinsch-2025-nanopore-fulltext] are all missing, and no structure of Pus2 or of a Pus2–tRNA complex exists.

Fourth, the physiological role of mitochondrial Ψ27/Ψ28 in yeast is unknown. No growth phenotype has been reported, even on glycerol [behm-ansmant-2007-pus2-fulltext]. Sensitized backgrounds (for example combinations with other mt-tRNA modification mutants), stress conditions, mitochondrial translation fidelity assays and mt-tRNA stability measurements could reveal one. This would also make *pus2Δ* a more useful yeast model for the mitochondrial component of PUS1-associated MLASA [patton-2005-mlasa-abstract; magistrati-2023-modopathies-fulltext].

Fifth, the putative modification circuits linking Ψ27/Ψ28 to A21, position 34/35 and position 30/31 modifications [reinsch-2025-nanopore-fulltext] need chemical identification, for example by LC-MS/MS of purified mt-tRNAs from *pus2Δ* cells. Finally, the phylogenetic distribution of separate Pus1 and Pus2 genes, including the reported presence of both in *Schizosaccharomyces* [behm-ansmant-2007-pus2-fulltext], should be revisited with current fungal genomes to date when the mitochondrial specialization arose.

## References

- **behm-ansmant-2007-pus2**: Behm-Ansmant I, Branlant C, Motorin Y. The *Saccharomyces cerevisiae* Pus2 protein encoded by YGL063w ORF is a mitochondrial tRNA:Ψ27/28-synthase. *RNA*. 2007 Oct;13(10):1641–1647. PMID: 17684231; PMCID: PMC1986808; DOI: 10.1261/rna.605607. https://pmc.ncbi.nlm.nih.gov/articles/PMC1986808/ (files: `citations/behm-ansmant-2007-pus2-fulltext.txt`, `-abstract.md`, `-summary.md`)
- **reinsch-2025-nanopore**: Reinsch JL, Garcia DM. Concurrent detection of chemically modified bases in yeast mitochondrial tRNAs by Nanopore direct RNA sequencing. *bioRxiv* [Preprint]. 2025 May 10:2025.05.09.653160. PMID: 40654949; PMCID: PMC12247881; DOI: 10.1101/2025.05.09.653160. Updated version published in *Nucleic Acids Res*. 2026 Jul 17;54(14):gkag736, DOI: 10.1093/nar/gkag736.
- **carlile-2014-pseudouridine**: Carlile TM, Rojas-Duran MF, Zinshteyn B, Shin H, Bartoli KM, Gilbert WV. Pseudouridine profiling reveals regulated mRNA pseudouridylation in yeast and human cells. *Nature*. 2014 Nov 6;515(7525):143–146. PMID: 25192136; PMCID: PMC4224642; DOI: 10.1038/nature13802.
- **hajikarimlou-2020-licl**: Hajikarimlou M, et al. Lithium chloride sensitivity in yeast and regulation of translation. *Int J Mol Sci*. 2020 Aug 10;21(16):5730. PMID: 32785068; PMCID: PMC7461102; DOI: 10.3390/ijms21165730.
- **rintala-dempsey-2017-review**: Rintala-Dempsey AC, Kothe U. Eukaryotic stand-alone pseudouridine synthases – RNA modifying enzymes and emerging regulators of gene expression? *RNA Biol*. 2017 Sep 2;14(9):1185–1196. PMID: 28045575; PMCID: PMC5699540; DOI: 10.1080/15476286.2016.1276150.
- **magistrati-2023-modopathies**: Magistrati M, et al. Modopathies caused by mutations in genes encoding for mitochondrial RNA modifying enzymes: molecular mechanisms and yeast disease models. *Int J Mol Sci*. 2023 Jan 22;24(3):2178. PMID: 36768505; PMCID: PMC9917222; DOI: 10.3390/ijms24032178.
- **patton-2005-mlasa**: Patton JR, Bykhovskaya Y, Mengesha E, Bertolotto C, Fischel-Ghodsian N. Mitochondrial myopathy and sideroblastic anemia (MLASA): missense mutation in the pseudouridine synthase 1 (PUS1) gene is associated with the loss of tRNA pseudouridylation. *J Biol Chem*. 2005 May 20;280(20):19823–19828. PMID: 15772074; DOI: 10.1074/jbc.M500216200.
- **motorin-1998-pus1**: Motorin Y, Keith G, Simon C, Foiret D, Simos G, Hurt E, Grosjean H. The yeast tRNA:pseudouridine synthase Pus1p displays a multisite substrate specificity. *RNA*. 1998 Jul;4(7):856–869. PMID: 9671058; PMCID: PMC1369665; DOI: 10.1017/s1355838298980396.
- **massenet-1999-pus1**: Massenet S, et al. Pseudouridine mapping in the *Saccharomyces cerevisiae* spliceosomal U small nuclear RNAs (snRNAs) reveals that pseudouridine synthase Pus1p exhibits a dual substrate specificity for U2 snRNA and tRNA. *Mol Cell Biol*. 1999 Mar;19(3):2142–2154. PMID: 10022901; PMCID: PMC84007; DOI: 10.1128/MCB.19.3.2142.
- **simos-1996-nuclear-pore**: Simos G, Tekotte H, Grosjean H, Segref A, Sharma K, Tollervey D, Hurt EC. Nuclear pore proteins are involved in the biogenesis of functional tRNA. *EMBO J*. 1996 May 1;15(9):2270–2284. PMID: 8641292; PMCID: PMC450152.
- **uniprot-P53167-entry**: UniProtKB entry P53167 (PUS2_YEAST), tRNA pseudouridine(27/28) synthase. https://rest.uniprot.org/uniprotkb/P53167.txt (retrieved 2026-12-09).
- **vogtle-2017-submito**: Vögtle FN, Burkhart JM, Gonczarowska-Jorge H, Kücükköse C, Taskin AA, Kopczynski D, Ahrends R, Mossmann D, Sickmann A, Zahedi RP, Meisinger C. Landscape of submitochondrial protein distribution. *Nat Commun*. 2017 Aug 18;8(1):290. PMID: 28819139; PMCID: PMC5561175; DOI: 10.1038/s41467-017-00359-0. Supplementary Data 2, 3 and 5 saved in `citations/vogtle-2017-submito-supplementary/`.
- **alphafold-P53167-entry**: AlphaFold Protein Structure Database entry AF-P53167-F1 (model v6). https://alphafold.ebi.ac.uk/api/prediction/P53167 (retrieved 2026-12-09).
- **sgd-pus2-locus**: *Saccharomyces* Genome Database, locus PUS2/YGL063W (S000003031). https://www.yeastgenome.org/locus/S000003031 (retrieved 2026-12-09).


## Citations

1. alphafold-P53167-entry.txt
2. alphafold-P53167-summary.md
3. behm-ansmant-2007-pus2-abstract.md
4. behm-ansmant-2007-pus2-fulltext.txt
5. behm-ansmant-2007-pus2-summary.md
6. carlile-2014-pseudouridine-abstract.md
7. carlile-2014-pseudouridine-fulltext.txt
8. carlile-2014-pseudouridine-summary.md
9. hajikarimlou-2020-licl-abstract.md
10. hajikarimlou-2020-licl-fulltext.txt
11. hajikarimlou-2020-licl-summary.md
12. magistrati-2023-modopathies-abstract.md
13. magistrati-2023-modopathies-fulltext.txt
14. magistrati-2023-modopathies-summary.md
15. massenet-1999-pus1-abstract.md
16. massenet-1999-pus1-summary.md
17. motorin-1998-pus1-abstract.md
18. motorin-1998-pus1-summary.md
19. patton-2005-mlasa-abstract.md
20. patton-2005-mlasa-summary.md
21. reinsch-2025-nanopore-abstract.md
22. reinsch-2025-nanopore-fulltext.txt
23. reinsch-2025-nanopore-summary.md
24. rintala-dempsey-2017-review-abstract.md
25. rintala-dempsey-2017-review-fulltext.txt
26. rintala-dempsey-2017-review-summary.md
27. sgd-pus2-locus-summary.md
28. sgd-pus2-locus.md
29. simos-1996-nuclear-pore-abstract.md
30. simos-1996-nuclear-pore-summary.md
31. uniprot-P53167-entry.txt
32. uniprot-P53167-summary.md
33. vogtle-2017-submito-abstract.md
34. vogtle-2017-submito-fulltext.txt
35. vogtle-2017-submito-summary.md
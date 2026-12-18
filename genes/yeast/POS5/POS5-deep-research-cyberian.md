---
provider: cyberian
model: deep-research
cached: false
start_time: '2026-12-09T20:30:14.157617'
end_time: '2026-12-09T20:49:06.890031'
duration_seconds: 1132.73
template_file: templates/gene_research_go_focused.md
template_variables:
  organism: yeast
  gene_id: POS5
  gene_symbol: POS5
  uniprot_accession: Q06892
  protein_description: 'RecName: Full=NADH kinase POS5, mitochondrial; EC=2.7.1.86
    {ECO:0000269|PubMed:12727869}; Flags: Precursor;'
  gene_info: Name=POS5; OrderedLocusNames=YPL188W;
  organism_full: Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
  protein_family: Belongs to the NAD kinase family. .
  protein_domains: ATP-NAD_kinase_N. (IPR017438); ATP-NAD_kinase_PpnK-typ_C. (IPR017437);
    NAD/diacylglycerol_kinase_sf. (IPR016064); NAD_kinase_N. (IPR064509); NADK. (IPR002504)
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    agent_type: claude
    port: 3313
    skip_permissions: true
    manage_server: true
    workdir_base: /Users/cjm/.cache/drc-cyberian-work
citation_count: 95
---

## Question

# Gene Research for Functional Annotation

## ⚠️ CRITICAL: Gene/Protein Identification Context

**BEFORE YOU BEGIN RESEARCH:** You MUST verify you are researching the CORRECT gene/protein. Gene symbols can be ambiguous, especially for less well-characterized genes from non-model organisms.

### Target Gene/Protein Identity (from UniProt):
- **UniProt Accession:** Q06892
- **Protein Description:** RecName: Full=NADH kinase POS5, mitochondrial; EC=2.7.1.86 {ECO:0000269|PubMed:12727869}; Flags: Precursor;
- **Gene Information:** Name=POS5; OrderedLocusNames=YPL188W;
- **Organism (full):** Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
- **Protein Family:** Belongs to the NAD kinase family. .
- **Key Domains:** ATP-NAD_kinase_N. (IPR017438); ATP-NAD_kinase_PpnK-typ_C. (IPR017437); NAD/diacylglycerol_kinase_sf. (IPR016064); NAD_kinase_N. (IPR064509); NADK. (IPR002504)

### MANDATORY VERIFICATION STEPS:

1. **Check if the gene symbol "POS5" matches the protein description above**
2. **Verify the organism is correct:** Saccharomyces cerevisiae (strain ATCC 204508 / S288c) (Baker's yeast).
3. **Check if protein family/domains align with what you find in literature**
4. **If you find literature for a DIFFERENT gene with the same or similar symbol, STOP**

### If Gene Symbol is Ambiguous or You Cannot Find Relevant Literature:

**DO NOT PROCEED WITH RESEARCH ON A DIFFERENT GENE.** Instead:
- State clearly: "The gene symbol 'POS5' is ambiguous or literature is limited for this specific protein"
- Explain what you found (e.g., "Found extensive literature on a different gene with the same symbol in a different organism")
- Describe the protein based ONLY on the UniProt information provided above
- Suggest that the protein function can be inferred from domain/family information

### Research Target:

Please provide a comprehensive research report on the gene **POS5** (gene ID: POS5, UniProt: Q06892) in yeast.

The research report should be a detailed narrative explaining the function, biological processes, and localization of the gene product. Citations should be given for all claims.

You should prioritize authoritative reviews and primary scientific literature when conducting research. You can supplement
this with annotations you find in gene/protein databases, but these can be outdated or inaccurate.

We are specifically interested in the primary function of the gene - for enzymes, what reaction is catalyzed, and what is the substrate specificity? For transporters, what is the substrate? For structural proteins or adapters, what is the broader structural role? For signaling molecules, what is the role in the pathway.

We are interested in where in or outside the cell the gene product carries out its function.

We are also interested in the signaling or biochemical pathways in which the gene functions. We are less interested in broad pleiotropic effects, except where these elucidate the precise role.

Include evidence where possible. We are interested in both experimental evidence as well as inference from structure, evolution, or bioinformatic analysis. Precise studies should be prioritized over high-throughput, where available.

## Output

# POS5 (YPL188W; UniProt Q06892): the mitochondrial NADH kinase of *Saccharomyces cerevisiae*

## 1. Introduction and summary

POS5 (systematic name YPL188W) encodes Pos5, the ATP-dependent NADH kinase of the yeast mitochondrial matrix. We checked the target's identity before starting. UniProt entry Q06892 describes a 414-residue, 46.2 kDa mitochondrial precursor of the NAD kinase family. It catalyses NADH + ATP → NADPH + ADP + H⁺ (EC 2.7.1.86) [uniprot-q06892-entry]. Every primary study found for POS5 in *S. cerevisiae* describes this same protein [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext; strand-2003-pos5-mtdna-stability-fulltext; ando-2011-pos5-structure-nad-discrimination-fulltext]. Its sequence features, crystal structure and family assignment agree with the InterPro NADK domains listed for the target. The symbol is therefore not ambiguous. The name comes from a 1995 genetic screen for recessive **p**er**o**xide-**s**ensitive mutants, which defined sixteen complementation groups, *pos1* to *pos16* [krems-1995-oxidative-osmotic-mutants-abstract].

Pos5's main function is to make the phosphorylated pyridine dinucleotides NADP⁺ and NADPH inside the mitochondrial matrix. The enzyme transfers the γ-phosphate of ATP to NADH, producing NADPH directly. It can also phosphorylate NAD⁺, though with much lower catalytic efficiency [strand-2003-pos5-mtdna-stability-fulltext; miyagi-2009-two-sources-mitochondrial-nadph-fulltext]. Pos5 is a soluble matrix protein [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. It is the only NAD(H) kinase in that compartment and therefore the main source of matrix NADP(H) [pain-2010-pos5-fe-s-biogenesis-fulltext; wheeler-2012-mutator-pos5-nucleotides-fulltext].

The setting explains why Pos5 matters. NAD⁺ is made in the cytosol and imported into mitochondria by the Ndt1 and Ndt2 carriers, which do not carry NADP⁺ or NADPH [todisco-2006-mitochondrial-nad-transporter-abstract]. Mitochondria therefore cannot draw on cytosolic NADP(H), and many matrix processes that need NADPH depend on Pos5. These include antioxidant defence through glutathione and thioredoxin [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext; outten-2005-hyperoxia-toxicity-fulltext], the matrix-localized reductive step of ornithine and arginine synthesis [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext], iron–sulfur (Fe-S) cluster biogenesis [pain-2010-pos5-fe-s-biogenesis-fulltext], maintenance of mitochondrial DNA [strand-2003-pos5-mtdna-stability-fulltext] and coenzyme Q synthesis [nishihara-2026-pos5-coq-fulltext]. A 2.0 Å crystal structure explains the preference for NADH: a Pos5-specific arginine, Arg-293, gives the dinucleotide-binding site a positive charge that disfavours the positively charged NAD⁺ [ando-2011-pos5-structure-nad-discrimination-fulltext].

## 2. Discovery and genetic identification

POS5 was first named as a locus whose recessive mutations make cells hypersensitive to hydrogen peroxide [krems-1995-oxidative-osmotic-mutants-abstract]. Its biochemical identity was established in 2003 by two independent groups working from different phenotypes.

Outten and Culotta screened the haploid deletion collection for mutants that cannot grow in 100% oxygen but grow normally without oxygen, and recovered *pos5Δ* [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. Unlike the other antioxidant mutants they tested, *pos5Δ* was strongly sensitive to all three oxidants: hyperoxia, H₂O₂ and the superoxide generator paraquat. Mutants lacking superoxide dismutases were sensitive to hyperoxia and paraquat but not to H₂O₂. Mutants lacking the stress transcription factors Yap1 and Skn7/Pos9 were sensitive to H₂O₂ and paraquat but not to hyperoxia [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext].

At the same time, Strand and colleagues found POS5 in a search for nuclear genes that limit mutation of mitochondrial DNA (mtDNA) [strand-2003-pos5-mtdna-stability-fulltext]. Disrupting POS5 raised −1 frameshift mutations in mtDNA about 50-fold in the *arg8ᵐ* reversion assay, with no rise in nuclear mutation. It also greatly increased the formation of respiratory-deficient petite colonies and slowed growth on glycerol or limiting glucose [strand-2003-pos5-mtdna-stability-fulltext]. This mtDNA instability has a practical consequence. Outten and Culotta found that episomal POS5 restored glycerol growth to freshly made *pos5Δ* strains but not to older stocks, which had presumably already accumulated mtDNA damage [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. Genetic studies of *pos5* strains therefore need to account for secondary loss of mtDNA.

## 3. Catalytic activity, substrate specificity and structure

### 3.1 The reaction and its substrate preference

Mitochondrial NADH kinase activity was known in yeast long before the gene was cloned. In 1989, Iwahashi and colleagues found that NADH-specific kinase activity is confined to mitochondria, whereas NAD⁺-specific activity is in cytosolic and microsomal fractions [iwahashi-1989-nadh-kinase-characterization-abstract]. They purified the mitochondrial enzyme about 1,000-fold. It had an apparent Kₘ of 105 µM for NADH and 2.1 mM for ATP, and a native molecular mass of about 160 kDa. Its inactivation by sulfhydryl reagents, prevented by NADH, suggested a cysteine near the NADH-binding site [iwahashi-1989-nadh-kinase-characterization-abstract]. Strand and colleagues noted that Pos5 has the same location and substrate preference and proposed that it is this classically described enzyme [strand-2003-pos5-mtdna-stability-fulltext]. The 160 kDa native mass agrees well with the homotetramer of roughly 46 kDa subunits later seen in the crystal [ando-2011-pos5-structure-nad-discrimination-fulltext]; that comparison is an inference made in this report. The cysteine result also fits the crystal structure, which places Cys-291 of a neighbouring subunit in the NADH-binding site [ando-2011-pos5-structure-nad-discrimination-fulltext].

The first recombinant studies disagreed about substrate specificity, and the disagreement reflects how the protein was prepared. Outten and Culotta refolded the full-length precursor from bacterial inclusion bodies. In a coupled cycling assay it phosphorylated NADH about 50 times faster than NAD⁺, whereas chicken-liver NAD⁺ kinase showed the opposite preference. Mitochondria from *pos5Δ*, but not from *utr1Δ* or *yel041wΔ* (*yef1Δ*), had lost most of their NADH kinase activity [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext].

Strand and colleagues instead expressed a soluble mature enzyme lacking the predicted 17-residue presequence. They measured direct transfer of [γ-³²P]phosphate to either dinucleotide, an assay that does not depend on the redox state of the products. With this assay, Pos5 phosphorylated both NAD⁺ and NADH, with only about a twofold preference for NADH, at a specific activity above 300 nmol min⁻¹ mg⁻¹. Excess ATP inhibited the reaction by binding up Mg²⁺, and preliminary kinetics suggested a sequential mechanism [strand-2003-pos5-mtdna-stability-fulltext]. These authors pointed out that the refolded precursor had a specific activity of only about 6 nmol min⁻¹ mg⁻¹ [strand-2003-pos5-mtdna-stability-fulltext].

Later steady-state analyses with purified mature Pos5 settled the question in favour of a strong NADH preference. Miyagi, Kawai and Murata measured, at 5 mM ATP, a Kₘ for NADH of 0.49 mM against 5.3 mM for NAD⁺, and a Vₘₐₓ with NADH of 59.8 µmol min⁻¹ mg⁻¹ against 5.1 µmol min⁻¹ mg⁻¹ with NAD⁺. The resulting Vₘₐₓ/Kₘ ratios, about 121 versus about 1, amount to a more than 100-fold preference for NADH [miyagi-2009-two-sources-mitochondrial-nadph-fulltext]. The NADH activity exceeded the NAD⁺ activity at every pH from 5 to 11, with optima near pH 9.5 for NADH and 8.0 for NAD⁺ [miyagi-2009-two-sources-mitochondrial-nadph-fulltext]. Ando and colleagues independently reported a kcat of about 16 s⁻¹ and a Kₘ of about 0.19 mM for NADH, compared with about 7 s⁻¹ and 4.5 mM for NAD⁺. Under their standard assay conditions, the ratio of NADH to NAD⁺ kinase activity was 8.6 [ando-2011-pos5-structure-nad-discrimination-fulltext].

The yeast cytosolic paralogues behave very differently. Utr1 is a hexameric kinase that phosphorylates NAD⁺ specifically and can use ATP, dATP or CTP as phosphoryl donor [kawai-2001-utr1-nad-kinase-abstract]. Yef1 has low activity with both NAD⁺ and NADH [miyagi-2009-two-sources-mitochondrial-nadph-fulltext; bieganowski-2006-nad-nadh-kinase-synthetic-lethal-abstract]. Pos5 is therefore best described as an ATP-dependent NAD(H) kinase that strongly prefers NADH, with a real but minor NAD⁺ kinase activity. As section 5 shows, this minor activity matters in vivo.

### 3.2 Structural basis of NADH selectivity

The 2.0 Å crystal structure of Pos5 bound to NADH (PDB 3AFO) was the first structure of any NADH kinase [ando-2011-pos5-structure-nad-discrimination-fulltext]. Its fold closely resembles the NAD kinases of humans and bacteria. Pos5 assembles as a homotetramer built from two dimers. As in other NAD kinases, the dinucleotide binds in a deep cleft between the N- and C-terminal domains at a subunit interface, so each active site includes residues from a partner subunit, namely Asp-256, Cys-291 and Arg-293 [ando-2011-pos5-structure-nad-discrimination-fulltext].

Arg-293 is the main determinant of NADH preference. Human NAD kinase has His-351 at this position, and many bacterial NAD kinases have histidine as well. The arginine makes the surface of the binding site positively charged, which disfavours the positively charged nicotinamide ring of NAD⁺, whereas the NAD⁺-preferring kinases have negatively charged sites. Replacing Arg-293 with histidine raised NAD⁺ kinase activity 2.4-fold, lowered NADH kinase activity, and cut the NADH/NAD⁺ activity ratio from 8.6 to 2.1. Ser-272 holds the Arg-293 side chain in the right orientation. Introducing both features into human NAD kinase (A330S/H351R) raised its NADH/NAD⁺ ratio from 0.043 to 1.39. A third residue, His-231, also adds positive charge. It is conserved in all 41 Pos5 homologues examined, whereas most NAD kinases have aspartate at this position, but an H231D substitution essentially inactivated Pos5 [ando-2011-pos5-structure-nad-discrimination-fulltext]. Arg-293 and Ser-272 are conserved in putative NADH kinases but not in NAD kinases, so they can serve as sequence markers for this subfamily [ando-2011-pos5-structure-nad-discrimination-fulltext].

The structure also shows three insertions found only in Pos5. One of them, an N-terminal segment of residues 27–65, is conserved only among Saccharomycetes orthologues and lies just after the predicted targeting sequence; the authors suggest it may help ensure correct import into mitochondria [ando-2011-pos5-structure-nad-discrimination-fulltext]. Inspection of the UniProt sequence for this report places the GGDG motif typical of the NAD kinase family at residues 148–151 of the precursor [uniprot-q06892-entry]. This fits the classification of Pos5 in the NADK (IPR002504) and ATP-NAD kinase N- and C-domain families.

## 4. Subcellular localization and mitochondrial import

Several independent approaches place Pos5 in the mitochondrial matrix. A C-terminal GFP fusion expressed from the native promoter was functional, since it fully restored hyperoxia resistance and glycerol growth to *pos5Δ*. It colocalized with DAPI-stained mitochondrial DNA but not with the nucleus [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. On fractionation, the fusion appeared only in crude mitochondria and not in the post-mitochondrial supernatant. When mitochondria were further separated, it went with the matrix processing protease Mas2 rather than with the intermembrane-space marker cytochrome b₂ [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. Genome-wide GFP localization and proteomic analysis of purified mitochondria agree with this placement, as summarized in UniProt [uniprot-q06892-entry; huh-2003-gfp-localization-abstract; reinders-2006-mitochondrial-proteome-abstract]. Large-scale quantification estimates about 4,650 Pos5 molecules per cell during log-phase growth in synthetic medium [uniprot-q06892-entry; ghaemmaghami-2003-protein-abundance-abstract]. Classical fractionation had already placed NADH kinase activity only in mitochondria [iwahashi-1989-nadh-kinase-characterization-abstract].

Pos5 is made on cytosolic ribosomes as a precursor with an N-terminal targeting sequence. MitoProtII predicts cleavage between residues 17 and 18 [strand-2003-pos5-mtdna-stability-fulltext]. A radiolabelled Pos5 precursor translated in vitro is imported into isolated *pos5Δ* mitochondria and restores Fe-S cluster assembly, showing that the imported enzyme is active [pain-2010-pos5-fe-s-biogenesis-fulltext]. The first 62 residues of Pos5 are enough to carry unrelated NAD kinases into mitochondria. Utr1 and *E. coli* YfjB fused to this segment were recovered with mitochondria and supplied matrix NAD kinase activity, whereas the untagged enzymes stayed in the cytosolic fraction [miyagi-2009-two-sources-mitochondrial-nadph-fulltext].

Bieganowski and colleagues proposed, from genetic data, that the cytoplasm may be exposed to Pos5 activity while the protein is in transit to mitochondria. This could explain why Pos5, but not Pos5-dependent mtDNA maintenance, becomes essential when the cytosolic kinase Utr1 is missing [bieganowski-2006-nad-nadh-kinase-synthetic-lethal-abstract]. Ohashi and colleagues offered a similar view: a human mitochondrial NAD kinase rescued the yeast triple mutant less well than its version without a targeting sequence, which they took to mean that the human enzyme supplies cytosolic NADP⁺ less well than Pos5 does [ohashi-2012-human-mitochondrial-nad-kinase-fulltext]. This dual-exposure model has not been tested directly.

## 5. Pos5 within the compartmentalized NADP(H) network

### 5.1 Separate cytosolic and mitochondrial pools

Yeast has three NAD(H) kinase homologues: mitochondrial Pos5 and the cytosolic Utr1 and Yef1 [shi-2005-atp-nadh-kinase-isozymes-abstract; bieganowski-2006-nad-nadh-kinase-synthetic-lethal-abstract]. Their genetic interactions point to two largely separate NADP(H) pools. Loss of both POS5 and UTR1 is lethal. Plasmid-borne POS5 or UTR1 rescues this lethality, as does YEF1 driven by the strong ADH1 promoter [bieganowski-2006-nad-nadh-kinase-synthetic-lethal-abstract], and so does the single human cytosolic NAD kinase gene [shianna-2006-genomic-characterization-pos5-abstract]. An earlier report that the *utr1 yef1 pos5* triple mutant was viable [shi-2005-atp-nadh-kinase-isozymes-abstract] was withdrawn by the same group, who found the strains had been mis-genotyped and showed that the triple mutant is in fact lethal [miyagi-2009-two-sources-mitochondrial-nadph-fulltext].

The specifically mitochondrial defects of *pos5Δ*, namely arginine auxotrophy and slow growth, are rescued by POS5 but not by UTR1 or ADH1-driven YEF1 [bieganowski-2006-nad-nadh-kinase-synthetic-lethal-abstract]. High-copy UTR1 or YEF1 gives only partial rescue [li-2006-partial-rescue-pos5-abstract]. These results fit a membrane barrier to the phosphorylated dinucleotides. The yeast mitochondrial NAD⁺ carrier Ndt1 transports NAD⁺ (Kₘ about 0.38 mM) and, to a lesser extent, (d)AMP and (d)GMP, but essentially not NADH, NADP⁺ or NADPH. Deleting NDT1 and its paralogue NDT2 lowers matrix NAD⁺ and NADH [todisco-2006-mitochondrial-nad-transporter-abstract]. Ndt1 and Ndt2 therefore supply the matrix NAD(H) that Pos5 uses as substrate, while cytosolic NADP(H) has no equivalent route into the matrix [pain-2010-pos5-fe-s-biogenesis-fulltext].

Amino acid auxotrophies show the separation clearly. *pos5Δ* cells need arginine but not methionine, whereas *zwf1Δ* cells, which lack the first enzyme of the cytosolic pentose phosphate pathway, need methionine but not arginine [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. Direct measurement of isolated mitochondria agrees: NADPH is about 4-fold lower in *pos5Δ* mitochondria than in wild type, and NADP⁺ is also lower, though less so [wheeler-2012-mutator-pos5-nucleotides-fulltext]. Reviews of pyridine nucleotide biology describe this compartmentalized supply of NADPH as a general feature of eukaryotic cells [pollak-2007-pyridine-nucleotides-review-fulltext].

### 5.2 Two routes from Pos5 to matrix NADPH

It might seem that cells need the NADH kinase reaction itself. Miyagi and colleagues showed instead that what is essential is Pos5's role as the only source of phosphorylated dinucleotide in the matrix [miyagi-2009-two-sources-mitochondrial-nadph-fulltext]. They targeted *E. coli* YfjB, an NAD kinase with no detectable NADH kinase activity, or yeast Utr1 to mitochondria using the Pos5 targeting segment. Either enzyme fully rescued the lethality of the triple mutant, the arginine auxotrophy and the H₂O₂ sensitivity. In that setting, matrix NADP⁺ has to be reduced by NADP⁺-dependent dehydrogenases. The acetaldehyde dehydrogenase Ald4, and to a lesser extent Ald5, was critical, whereas the isocitrate dehydrogenase Idp1 and the malic enzyme Mae1 were not. Conversely, without Ald4 the NADH kinase activity of Pos5 became necessary for H₂O₂ resistance [miyagi-2009-two-sources-mitochondrial-nadph-fulltext].

The authors therefore proposed two routes to mitochondrial NADPH in yeast. In the first, Pos5 phosphorylates NADH directly. In the second, Pos5 phosphorylates NAD⁺ and the resulting NADP⁺ is reduced by Ald4 [miyagi-2009-two-sources-mitochondrial-nadph-fulltext]. Pos5 also supplies most of the matrix NADP⁺, so even NADPH made from NADP⁺ by Idp1 ultimately depends on Pos5. In line with this, *idp1Δ pos5Δ* cells have lower respiratory-chain activity than either single mutant [shi-2011-pos5-respiratory-chain-abstract]. In fission yeast, deleting *pos5* lowers coenzyme Q further in an *idp1Δ* background [nishihara-2026-idp1-coq-abstract]. Outten and Culotta also suggested that a mitochondrial NADP⁺ phosphatase could return phosphorylated nucleotides to the NAD pool, completing a cycle with Pos5 [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext].

## 6. Mitochondrial processes that depend on Pos5-generated NADPH

### 6.1 Antioxidant defence and matrix redox balance

The most consistent phenotype of *pos5* mutants is broad sensitivity to oxidants. Among the NADPH-producing enzymes tested (Idp1, Zwf1 and Gnd1), only loss of Pos5 caused strong hyperoxia sensitivity [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. *pos5Δ* mitochondria carry 28-fold more oxidative damage to proteins, and the mutant is hypersensitive to copper [strand-2003-pos5-mtdna-stability-fulltext].

The NADPH-dependent reductases of the matrix link Pos5 to these phenotypes. Glutathione reductase is encoded by a single gene, GLR1. Translation from two in-frame start codons produces a mitochondrial isoform and a cytosolic isoform, and deleting GLR1 raises oxidized glutathione in both compartments [outten-2004-glr1-alternative-start-fulltext]. In a genome-wide hyperoxia screen, mitochondrial glutathione oxidized more readily than cytosolic glutathione. Pos5 and mitochondrial Glr1 were both required for hyperoxia resistance, whereas the cytosolic NADPH sources were not [outten-2005-hyperoxia-toxicity-fulltext]. The matrix also contains thioredoxin reductase Trr2, thioredoxin Trx3, peroxiredoxin Prx1 and the glutaredoxins Grx2 and Grx5, all ultimately supplied with electrons from NADPH. The breadth of these systems explains why loss of Pos5 affects such a wide range of oxidative insults [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext].

Deleting COQ1, which blocks coenzyme Q synthesis, partially suppressed the hyperoxia sensitivity of *pos5Δ*, pointing to ubisemiquinone in the respiratory chain as one source of the damaging oxidants [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. Expression profiling gave an unexpected result. Stress genes were expressed at lower levels in *pos5Δ*, and the mutant showed an anaerobic-like profile resembling that of *hap1Δ*, suggesting that matrix NADPH status affects how cells sense oxygen or heme [stuart-2009-transcriptional-response-pos5-fulltext].

### 6.2 Ornithine and arginine biosynthesis

The arginine auxotrophy of *pos5Δ* [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext; bieganowski-2006-nad-nadh-kinase-synthetic-lethal-abstract] makes biochemical sense. In *S. cerevisiae*, the five enzymes of the acetylated-intermediate cycle that turns glutamate into ornithine are mitochondrial, while the steps from ornithine to arginine are cytosolic [jauniaux-1978-arginine-enzyme-localization-abstract]. One of the mitochondrial enzymes, N-acetyl-γ-glutamyl-phosphate reductase, needs NADPH. It is made together with acetylglutamate kinase as the ARG5,6 precursor, and both products are located in mitochondria [boonchird-1991-arg56-gene-abstract]. In *Neurospora crassa* both enzymes are soluble matrix proteins [wandingerness-1986-arg-enzymes-abstract]. Outten and Culotta attributed the arginine requirement of *pos5Δ* to lack of NADPH for this matrix reductase [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. Arginine prototrophy is restored by NAD kinases targeted to mitochondria but not by cytosolic ones, so it is a useful readout of matrix NADP(H) supply [miyagi-2009-two-sources-mitochondrial-nadph-fulltext].

Mammalian cells show a striking parallel. Loss of the human mitochondrial NAD kinase NADK2 makes cells unable to synthesize proline, because mitochondrial NADPH is needed to reduce glutamate to pyrroline-5-carboxylate [zhu-2021-nadk2-proline-fulltext; tran-2021-nadk2-proline-fulltext]. In both yeast and humans, then, a reductive step of amino acid synthesis from glutamate in the matrix is a major consumer of NADPH made by the mitochondrial NAD(H) kinase.

### 6.3 Iron–sulfur cluster biogenesis

*pos5Δ* cells accumulate about 14-fold more iron in their mitochondria and have almost no aconitase or succinate dehydrogenase activity. This pattern resembles that of Fe-S assembly mutants such as *isa2Δ* [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. Lowering iron uptake did not reduce hyperoxia sensitivity, so the iron phenotype is separate from the antioxidant one [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext]. The *pos5Δ* transcriptome shows induction of the iron regulon and resembles that of the frataxin mutant *yfh1Δ* [shianna-2006-genomic-characterization-pos5-abstract].

Pain and colleagues demonstrated a direct requirement in isolated mitochondria [pain-2010-pos5-fe-s-biogenesis-fulltext]. In wild-type mitochondria, adding NAD⁺ or NADH stimulated new assembly of Fe-S clusters, in a dose-dependent manner, on endogenous aconitase (a [4Fe-4S] protein) and on imported ferredoxin Yah1 (a [2Fe-2S] protein). *pos5Δ* mitochondria could not respond. Importing a small amount of Pos5 precursor into *pos5Δ* mitochondria largely restored cluster assembly. Overexpressing Pos5 in wild-type cells raised aconitase activity about 3-fold and sped up cluster formation in vitro. NADPH and the nucleotides ATP and GTP were each required, and neither could replace the other [pain-2010-pos5-fe-s-biogenesis-fulltext].

The proposed consumer of the NADPH is the electron-transfer pair formed by the adrenodoxin reductase homologue Arh1 and ferredoxin Yah1 [pain-2010-pos5-fe-s-biogenesis-fulltext]. Arh1 is an essential mitochondrial inner-membrane flavoprotein that can transfer electrons from NADPH or NADH to ferredoxin [lacour-1998-arh1-characterization-abstract; manzella-1998-arh1-essential-abstract]. Later in vitro reconstitution showed that [2Fe-2S] cluster synthesis on the scaffold Isu1 requires the cysteine desulfurase complex Nfs1–Isd11, frataxin, Yah1, Arh1 and NADPH [webert-2014-fes-isu1-ferredoxin-abstract]. Together these findings suggest a likely pathway in which Pos5 makes NADPH, Arh1 uses it to reduce Yah1, and reduced Yah1 drives cluster assembly on Isu1. Pain and colleagues also suggested that NADPH may help mobilize stored iron [pain-2010-pos5-fe-s-biogenesis-fulltext]. Whether Pos5-derived NADPH is the main electron source for Arh1 in vivo, given that Arh1 can also use NADH, has not been shown directly.

### 6.4 Mitochondrial genome stability and nucleotide pools

The mtDNA-specific mutator phenotype of *pos5Δ* [strand-2003-pos5-mtdna-stability-fulltext] probably has several causes. In *pos5Δ* mitochondria NADPH is about 4-fold lower and all four dNTP pools are more than doubled. Wheeler and Mathews concluded that unbalanced dNTP pools and weaker antioxidant protection both contribute to the high mtDNA mutation rate [wheeler-2012-mutator-pos5-nucleotides-fulltext]. Defective Fe-S cluster assembly has also been proposed as a factor [shianna-2006-genomic-characterization-pos5-abstract]. Activities of all respiratory-chain complexes fall to less than 26% of wild type in mid-log *pos5Δ* cells [shi-2011-pos5-respiratory-chain-abstract], probably as the combined result of Fe-S deficiency, mtDNA damage and oxidative damage.

### 6.5 Coenzyme Q biosynthesis

Recent work links Pos5 to ubiquinone synthesis. *S. cerevisiae pos5Δ* cells contain about 20% of the wild-type level of CoQ6. Fission yeast *pos5Δ* has a similar deficiency of CoQ10, which *S. cerevisiae* POS5 corrects [nishihara-2026-pos5-coq-fulltext]. In *S. pombe*, adding the ring precursors p-hydroxybenzoate or vanillic acid partially restored CoQ, whereas overexpressing the monooxygenase Coq6 did not. The authors infer that Pos5 is needed at an earlier step of the pathway [nishihara-2026-pos5-coq-fulltext]. The Arh1–Yah1 chain may connect the two again. Yah1 and Arh1 are required for CoQ6 synthesis in *S. cerevisiae*, probably at the first ring hydroxylation [pierrel-2010-ferredoxin-coq-abstract], and NADPH, adrenodoxin reductase and Yah1 together reduce Coq6 in vitro [gonzalez-2024-coq6-arh1-yah1-abstract]. Exactly which CoQ step is limited by Pos5-derived NADPH remains to be determined. These findings also cast the earlier suppression of *pos5Δ* hyperoxia sensitivity by *coq1Δ* in a new light [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext].

## 7. Evolutionary context and comparison with mammalian NADK2

When Pos5 was characterized, larger eukaryotes appeared to have only one NAD(H) kinase gene, whereas *S. cerevisiae* divides cytosolic and mitochondrial functions among three genes [strand-2003-pos5-mtdna-stability-fulltext]. A second, mitochondrial NAD kinase was later identified in humans [ohashi-2012-human-mitochondrial-nad-kinase-fulltext]. Human NAD kinase can replace both Utr1 and Pos5 in yeast [shianna-2006-genomic-characterization-pos5-abstract]. Pos5-type NADH kinases form a recognizable subfamily marked by Arg-293, Ser-272 and His-231, and the Saccharomycetes orthologues share an extra N-terminal segment [ando-2011-pos5-structure-nad-discrimination-fulltext].

Animals make mitochondrial NADP(H) with a structurally distinct enzyme. The human mitochondrial NAD kinase NADK2 (originally C5orf33) uses ATP or inorganic polyphosphate. It strongly prefers NAD⁺, with NADH kinase activity only about 10% of its NAD⁺ kinase activity, and so differs from Pos5 [ohashi-2012-human-mitochondrial-nad-kinase-fulltext]. Ohashi and colleagues found NADK2 homologues in animals and protists but not in plants or fungi. They noted that, at that time, only yeast Pos5 and Arabidopsis peroxisomal NADK3 had been identified as NAD kinases that prefer NADH [ohashi-2012-human-mitochondrial-nad-kinase-fulltext]. Human NADK2 lacking its targeting sequence rescues the yeast *utr1 yef1 pos5* triple mutant [ohashi-2012-human-mitochondrial-nad-kinase-fulltext].

The crystal structure of NADK2 shows an unusual dimer rather than the tetramer typical of NAD kinases and seen for Pos5. Three NADK2-specific extensions are conserved in animals but absent from yeast Pos5, and acetylation of lysines near the active site inhibits NADK2 [mary-2022-nadk2-crystal-structure-fulltext]. Fungi and animals therefore appear to have solved the problem of mitochondrial NADP(H) supply with different members of the NAD kinase family, while the downstream uses converge: in both, matrix NADPH supports reductive amino acid synthesis and redox defence [zhu-2021-nadk2-proline-fulltext; tran-2021-nadk2-proline-fulltext; outten-2003-nadh-kinase-mitochondrial-nadph-fulltext].

Within fungi, Pos5's function is conserved but its phenotypes vary. In fission yeast, *pos5* is needed for respiratory growth, oxidative stress resistance and CoQ synthesis [nishihara-2026-pos5-coq-fulltext]. In the filamentous fungus *Podospora anserina*, disrupting the Pos5 homologue PaNdk1 caused H₂O₂ and paraquat hypersensitivity and developmental defects. Unexpectedly, it also increased mtDNA stability and lifespan, which the authors linked to induction of alternative oxidase [elkhoury-2010-podospora-nadh-kinase-abstract]. The wider NAD kinase family has been reviewed by Kawai and Murata [kawai-2008-nad-kinase-review-abstract].

Because Pos5 turns abundant NADH into NADPH, it is also widely used in metabolic engineering. For example, overexpressing POS5 raised carotenoid yields in *S. cerevisiae* more than overexpressing ZWF1 did [zhao-2015-zwf1-pos5-carotenoid-abstract]. These applications use Pos5 outside its native setting and are not reviewed further here.

## 8. Open Questions

Several aspects of Pos5 biology remain unresolved and would reward further work.

The first concerns kinetic mechanism and the balance between Pos5's two activities in vivo. Reported NADH:NAD⁺ preferences range from about twofold [strand-2003-pos5-mtdna-stability-fulltext] to more than 100-fold in catalytic efficiency [miyagi-2009-two-sources-mitochondrial-nadph-fulltext]. No complete product-inhibition analysis exists at physiological Mg²⁺–ATP and dinucleotide concentrations. How much of Pos5's flux produces NADPH directly rather than NADP⁺ is therefore unknown. Isotope tracing in intact mitochondria, combined with genetic removal of Ald4, could measure this. Whether Pos5 can use inorganic polyphosphate, as human NADK2 can [ohashi-2012-human-mitochondrial-nad-kinase-fulltext], also appears untested.

A second gap is regulation. The literature retrieved here describes no allosteric effectors, post-translational modifications or Pos5-specific transcriptional controls. This contrasts with the inhibitory acetylation reported for NADK2 [mary-2022-nadk2-crystal-structure-fulltext]. Whether matrix NADH/NAD⁺ ratios, ATP levels or respiratory state tune Pos5 activity has not been examined.

A third set of questions concerns the downstream consumers. The Arh1–Yah1 chain is the most likely consumer of Pos5-derived NADPH in Fe-S cluster and CoQ synthesis [pain-2010-pos5-fe-s-biogenesis-fulltext; webert-2014-fes-isu1-ferredoxin-abstract; pierrel-2010-ferredoxin-coq-abstract]. However, Arh1 can also use NADH [lacour-1998-arh1-characterization-abstract], and no in vivo experiment has separated these electron sources. The CoQ step that needs Pos5 is still undefined [nishihara-2026-pos5-coq-fulltext]. Matrix-targeted, NADPH-independent bypass enzymes would help assign each *pos5Δ* phenotype to a specific consumer.

Fourth, the proposed brief cytosolic action of Pos5 during import [bieganowski-2006-nad-nadh-kinase-synthetic-lethal-abstract; ohashi-2012-human-mitochondrial-nad-kinase-fulltext] could be tested with import-defective or cytosol-anchored variants. Fifth, the mitochondrial NADP⁺ phosphatase suggested to recycle phosphorylated nucleotides [outten-2003-nadh-kinase-mitochondrial-nadph-fulltext] has not been identified in yeast. Sixth, the functions of the Pos5-specific structural insertions [ando-2011-pos5-structure-nad-discrimination-fulltext] are unknown. Structures with ATP or with product bound would clarify catalysis in an active site that is shared across subunits.

Finally, a systematic phylogenetic analysis would help define the distribution of Pos5-type NADH kinases relative to NADK2-type enzymes across fungi, protists and animals. The available data suggest these two lineages arose separately to make NADP(H) inside mitochondria [ohashi-2012-human-mitochondrial-nad-kinase-fulltext; ando-2011-pos5-structure-nad-discrimination-fulltext].

## 9. References

- **ando-2011-pos5-structure-nad-discrimination**: Ando T, Ohashi K, Ochiai A, Mikami B, Kawai S, Murata K. Structural determinants of discrimination of NAD+ from NADH in yeast mitochondrial NADH kinase Pos5. *The Journal of biological chemistry 2011;286(34):29984-92*. PMID: 21730068; PMCID: PMC3191039; DOI: 10.1074/jbc.M111.249011. https://pubmed.ncbi.nlm.nih.gov/21730068/
- **bieganowski-2006-nad-nadh-kinase-synthetic-lethal**: Bieganowski P, Seidle HF, Wojcik M, Brenner C. Synthetic lethal and biochemical analyses of NAD and NADH kinases in Saccharomyces cerevisiae establish separation of cellular functions. *The Journal of biological chemistry 2006;281(32):22439-45*. PMID: 16760478; DOI: 10.1074/jbc.M513919200. https://pubmed.ncbi.nlm.nih.gov/16760478/
- **boonchird-1991-arg56-gene**: Boonchird C, Messenguy F, Dubois E. Characterization of the yeast ARG5,6 gene: determination of the nucleotide sequence, analysis of the control region and of ARG5,6 transcript. *Molecular & general genetics : MGG 1991;226(1-2):154-66*. PMID: 1851947; DOI: 10.1007/BF00273599. https://pubmed.ncbi.nlm.nih.gov/1851947/
- **elkhoury-2010-podospora-nadh-kinase**: El-Khoury R, Sainsard-Chanet A. Deletion of the mitochondrial NADH kinase increases mitochondrial DNA stability and life span in the filamentous fungus Podospora anserina. *Experimental gerontology 2010;45(7-8):543-9*. PMID: 20096769; DOI: 10.1016/j.exger.2010.01.012. https://pubmed.ncbi.nlm.nih.gov/20096769/
- **ghaemmaghami-2003-protein-abundance**: Ghaemmaghami S, Huh WK, Bower K, Howson RW, Belle A, Dephoure N, O'Shea EK, Weissman JS. Global analysis of protein expression in yeast. *Nature 2003;425(6959):737-41*. PMID: 14562106; DOI: 10.1038/nature02046. https://pubmed.ncbi.nlm.nih.gov/14562106/
- **gonzalez-2024-coq6-arh1-yah1**: Gonzalez L, Chau-Duy Tam Vo S, Faivre B, Pierrel F, Fontecave M, Hamdane D, Lombard M. Activation of Coq6p, a FAD Monooxygenase Involved in Coenzyme Q Biosynthesis, by Adrenodoxin Reductase/Ferredoxin. *Chembiochem : a European journal of chemical biology 2024;25(5):e202300738*. PMID: 38141230; DOI: 10.1002/cbic.202300738. https://pubmed.ncbi.nlm.nih.gov/38141230/
- **huh-2003-gfp-localization**: Huh WK, Falvo JV, Gerke LC, Carroll AS, Howson RW, Weissman JS, O'Shea EK. Global analysis of protein localization in budding yeast. *Nature 2003;425(6959):686-91*. PMID: 14562095; DOI: 10.1038/nature02026. https://pubmed.ncbi.nlm.nih.gov/14562095/
- **iwahashi-1989-nadh-kinase-characterization**: Iwahashi Y, Hitoshio A, Tajima N, Nakamura T. Characterization of NADH kinase from Saccharomyces cerevisiae. *Journal of biochemistry 1989;105(4):588-93*. PMID: 2547755; DOI: 10.1093/oxfordjournals.jbchem.a122709. https://pubmed.ncbi.nlm.nih.gov/2547755/
- **jauniaux-1978-arginine-enzyme-localization**: Jauniaux JC, Urrestarazu LA, Wiame JM. Arginine metabolism in Saccharomyces cerevisiae: subcellular localization of the enzymes. *Journal of bacteriology 1978;133(3):1096-1107*. PMID: 205532; PMCID: PMC222139; DOI: 10.1128/jb.133.3.1096-1107.1978. https://pubmed.ncbi.nlm.nih.gov/205532/
- **kawai-2001-utr1-nad-kinase**: Kawai S, Suzuki S, Mori S, Murata K. Molecular cloning and identification of UTR1 of a yeast Saccharomyces cerevisiae as a gene encoding an NAD kinase. *FEMS microbiology letters 2001;200(2):181-4*. PMID: 11425472; DOI: 10.1111/j.1574-6968.2001.tb10712.x. https://pubmed.ncbi.nlm.nih.gov/11425472/
- **kawai-2008-nad-kinase-review**: Kawai S, Murata K. Structure and function of NAD kinase and NADP phosphatase: key enzymes that regulate the intracellular balance of NAD(H) and NADP(H). *Bioscience, biotechnology, and biochemistry 2008;72(4):919-30*. PMID: 18391451; DOI: 10.1271/bbb.70738. https://pubmed.ncbi.nlm.nih.gov/18391451/
- **krems-1995-oxidative-osmotic-mutants**: Krems B, Charizanis C, Entian KD. Mutants of Saccharomyces cerevisiae sensitive to oxidative and osmotic stress. *Current genetics 1995;27(5):427-34*. PMID: 7586028; DOI: 10.1007/BF00311211. https://pubmed.ncbi.nlm.nih.gov/7586028/
- **lacour-1998-arh1-characterization**: Lacour T, Achstetter T, Dumas B. Characterization of recombinant adrenodoxin reductase homologue (Arh1p) from yeast. Implication in in vitro cytochrome p45011beta monooxygenase system. *The Journal of biological chemistry 1998;273(37):23984-92*. PMID: 9727014; DOI: 10.1074/jbc.273.37.23984. https://pubmed.ncbi.nlm.nih.gov/9727014/
- **li-2006-partial-rescue-pos5**: Li YF, Shi F. Partial rescue of pos5 mutants by YEF1 and UTR1 genes in Saccharomyces cerevisiae. *Acta biochimica et biophysica Sinica 2006;38(5):293-8*. PMID: 16680368; DOI: 10.1111/j.1745-7270.2006.00162.x. https://pubmed.ncbi.nlm.nih.gov/16680368/
- **manzella-1998-arh1-essential**: Manzella L, Barros MH, Nobrega FG. ARH1 of Saccharomyces cerevisiae: a new essential gene that codes for a protein homologous to the human adrenodoxin reductase. *Yeast (Chichester, England) 1998;14(9):839-46*. PMID: 9818721; DOI: 10.1002/(SICI)1097-0061(19980630)14:9<839::AID-YEA283>3.0.CO;2-A. https://pubmed.ncbi.nlm.nih.gov/9818721/
- **mary-2022-nadk2-crystal-structure**: Mary C, Soflaee MH, Kesavan R, Gelin M, Brown H, Zacharias G, Mathews TP, Lemoff A, Lionne C, Labesse G, Hoxhaj G. Crystal structure of human NADK2 reveals a dimeric organization and active site occlusion by lysine acetylation. *Molecular cell 2022;82(17):3299-3311.e8*. PMID: 35868311; PMCID: PMC10353453; DOI: 10.1016/j.molcel.2022.06.026. https://pubmed.ncbi.nlm.nih.gov/35868311/
- **miyagi-2009-two-sources-mitochondrial-nadph**: Miyagi H, Kawai S, Murata K. Two sources of mitochondrial NADPH in the yeast Saccharomyces cerevisiae. *The Journal of biological chemistry 2009;284(12):7553-60*. PMID: 19158096; PMCID: PMC2658050; DOI: 10.1074/jbc.M804100200. https://pubmed.ncbi.nlm.nih.gov/19158096/
- **nishihara-2026-idp1-coq**: Nishihara S, Matsuo Y, Kawamukai M. Mitochondrial NADP+-isocitrate dehydrogenase Idp1 involves CoQ biosynthesis in parallel with NAD kinase Pos5. *Bioscience, biotechnology, and biochemistry 2026;90(7):971-975*. PMID: 42024429; DOI: 10.1093/bbb/zbag059. https://pubmed.ncbi.nlm.nih.gov/42024429/
- **nishihara-2026-pos5-coq**: Nishihara S, Nishida I, Matsuo Y, Kaino T, Kawamukai M. Mitochondrial NAD kinase Pos5 is required for CoQ biosynthesis in yeasts. *PloS one 2026;21(4):e0346295*. PMID: 41926382; PMCID: PMC13046142; DOI: 10.1371/journal.pone.0346295. https://pubmed.ncbi.nlm.nih.gov/41926382/
- **ohashi-2012-human-mitochondrial-nad-kinase**: Ohashi K, Kawai S, Murata K. Identification and characterization of a human mitochondrial NAD kinase. *Nature communications 2012;3:1248*. PMID: 23212377; PMCID: PMC3535332; DOI: 10.1038/ncomms2262. https://pubmed.ncbi.nlm.nih.gov/23212377/
- **outten-2003-nadh-kinase-mitochondrial-nadph**: Outten CE, Culotta VC. A novel NADH kinase is the mitochondrial source of NADPH in Saccharomyces cerevisiae. *The EMBO journal 2003;22(9):2015-24*. PMID: 12727869; PMCID: PMC156083; DOI: 10.1093/emboj/cdg211. https://pubmed.ncbi.nlm.nih.gov/12727869/
- **outten-2004-glr1-alternative-start**: Outten CE, Culotta VC. Alternative start sites in the Saccharomyces cerevisiae GLR1 gene are responsible for mitochondrial and cytosolic isoforms of glutathione reductase. *The Journal of biological chemistry 2004;279(9):7785-91*. PMID: 14672937; PMCID: PMC3829004; DOI: 10.1074/jbc.M312421200. https://pubmed.ncbi.nlm.nih.gov/14672937/
- **outten-2005-hyperoxia-toxicity**: Outten CE, Falk RL, Culotta VC. Cellular factors required for protection from hyperoxia toxicity in Saccharomyces cerevisiae. *The Biochemical journal 2005;388(Pt 1):93-101*. PMID: 15641941; PMCID: PMC1186697; DOI: 10.1042/BJ20041914. https://pubmed.ncbi.nlm.nih.gov/15641941/
- **pain-2010-pos5-fe-s-biogenesis**: Pain J, Balamurali MM, Dancis A, Pain D. Mitochondrial NADH kinase, Pos5p, is required for efficient iron-sulfur cluster biogenesis in Saccharomyces cerevisiae. *The Journal of biological chemistry 2010;285(50):39409-24*. PMID: 20889970; PMCID: PMC2998133; DOI: 10.1074/jbc.M110.178947. https://pubmed.ncbi.nlm.nih.gov/20889970/
- **pierrel-2010-ferredoxin-coq**: Pierrel F, Hamelin O, Douki T, Kieffer-Jaquinod S, Mühlenhoff U, Ozeir M, Lill R, Fontecave M. Involvement of mitochondrial ferredoxin and para-aminobenzoic acid in yeast coenzyme Q biosynthesis. *Chemistry & biology 2010;17(5):449-59*. PMID: 20534343; DOI: 10.1016/j.chembiol.2010.03.014. https://pubmed.ncbi.nlm.nih.gov/20534343/
- **pollak-2007-pyridine-nucleotides-review**: Pollak N, Dölle C, Ziegler M. The power to reduce: pyridine nucleotides--small molecules with a multitude of functions. *The Biochemical journal 2007;402(2):205-18*. PMID: 17295611; PMCID: PMC1798440; DOI: 10.1042/BJ20061638. https://pubmed.ncbi.nlm.nih.gov/17295611/
- **reinders-2006-mitochondrial-proteome**: Reinders J, Zahedi RP, Pfanner N, Meisinger C, Sickmann A. Toward the complete yeast mitochondrial proteome: multidimensional separation techniques for mitochondrial proteomics. *Journal of proteome research 2006;5(7):1543-54*. PMID: 16823961; DOI: 10.1021/pr050477f. https://pubmed.ncbi.nlm.nih.gov/16823961/
- **shi-2005-atp-nadh-kinase-isozymes**: Shi F, Kawai S, Mori S, Kono E, Murata K. Identification of ATP-NADH kinase isozymes and their contribution to supply of NADP(H) in Saccharomyces cerevisiae. *The FEBS journal 2005;272(13):3337-49*. PMID: 15978040; DOI: 10.1111/j.1742-4658.2005.04749.x. https://pubmed.ncbi.nlm.nih.gov/15978040/
- **shi-2011-pos5-respiratory-chain**: Shi F, Li Z, Sun M, Li Y. Role of mitochondrial NADH kinase and NADPH supply in the respiratory chain activity of Saccharomyces cerevisiae. *Acta biochimica et biophysica Sinica 2011;43(12):989-95*. PMID: 22011405; DOI: 10.1093/abbs/gmr092. https://pubmed.ncbi.nlm.nih.gov/22011405/
- **shianna-2006-genomic-characterization-pos5**: Shianna KV, Marchuk DA, Strand MK. Genomic characterization of POS5, the Saccharomyces cerevisiae mitochondrial NADH kinase. *Mitochondrion 2006;6(2):94-101*. PMID: 16621727; DOI: 10.1016/j.mito.2006.02.003. https://pubmed.ncbi.nlm.nih.gov/16621727/
- **strand-2003-pos5-mtdna-stability**: Strand MK, Stuart GR, Longley MJ, Graziewicz MA, Dominick OC, Copeland WC. POS5 gene of Saccharomyces cerevisiae encodes a mitochondrial NADH kinase required for stability of mitochondrial DNA. *Eukaryotic cell 2003;2(4):809-20*. PMID: 12912900; PMCID: PMC178377; DOI: 10.1128/EC.2.4.809-820.2003. https://pubmed.ncbi.nlm.nih.gov/12912900/
- **stuart-2009-transcriptional-response-pos5**: Stuart GR, Humble MM, Strand MK, Copeland WC. Transcriptional response to mitochondrial NADH kinase deficiency in Saccharomyces cerevisiae. *Mitochondrion 2009;9(3):211-21*. PMID: 19254780; PMCID: PMC2672114; DOI: 10.1016/j.mito.2009.02.004. https://pubmed.ncbi.nlm.nih.gov/19254780/
- **todisco-2006-mitochondrial-nad-transporter**: Todisco S, Agrimi G, Castegna A, Palmieri F. Identification of the mitochondrial NAD+ transporter in Saccharomyces cerevisiae. *The Journal of biological chemistry 2006;281(3):1524-31*. PMID: 16291748; DOI: 10.1074/jbc.M510425200. https://pubmed.ncbi.nlm.nih.gov/16291748/
- **tran-2021-nadk2-proline**: Tran DH, Kesavan R, Rion H, Soflaee MH, Solmonson A, Bezwada D, Vu HS, Cai F, Phillips JA, DeBerardinis RJ, Hoxhaj G. Mitochondrial NADP+ is essential for proline biosynthesis during cell growth. *Nature metabolism 2021;3(4):571-585*. PMID: 33833463; PMCID: PMC9210447; DOI: 10.1038/s42255-021-00374-y. https://pubmed.ncbi.nlm.nih.gov/33833463/
- **uniprot-q06892-entry**: UniProt Consortium. UniProtKB/Swiss-Prot entry Q06892 (POS5_YEAST), NADH kinase POS5, mitochondrial. https://rest.uniprot.org/uniprotkb/Q06892.txt (retrieved 2026-12-09).
- **wandingerness-1986-arg-enzymes**: Wandinger-Ness AU, Ness SA, Weiss RL. Simultaneous purification of three mitochondrial enzymes. Acetylglutamate kinase, acetylglutamyl-phosphate reductase and carbamoyl-phosphate synthetase from Neurospora crassa. *The Journal of biological chemistry 1986;261(11):4820-7*. PMID: 2420793. https://pubmed.ncbi.nlm.nih.gov/2420793/
- **webert-2014-fes-isu1-ferredoxin**: Webert H, Freibert SA, Gallo A, Heidenreich T, Linne U, Amlacher S, Hurt E, Mühlenhoff U, Banci L, Lill R. Functional reconstitution of mitochondrial Fe/S cluster synthesis on Isu1 reveals the involvement of ferredoxin. *Nature communications 2014;5:5013*. PMID: 25358379; DOI: 10.1038/ncomms6013. https://pubmed.ncbi.nlm.nih.gov/25358379/
- **wheeler-2012-mutator-pos5-nucleotides**: Wheeler LJ, Mathews CK. Effects of a mitochondrial mutator mutation in yeast POS5 NADH kinase on mitochondrial nucleotides. *The Journal of biological chemistry 2012;287(37):31218-22*. PMID: 22843688; PMCID: PMC3438953; DOI: 10.1074/jbc.M112.394031. https://pubmed.ncbi.nlm.nih.gov/22843688/
- **zhao-2015-zwf1-pos5-carotenoid**: Zhao X, Shi F, Zhan W. Overexpression of ZWF1 and POS5 improves carotenoid biosynthesis in recombinant Saccharomyces cerevisiae. *Letters in applied microbiology 2015;61(4):354-60*. PMID: 26179622; DOI: 10.1111/lam.12463. https://pubmed.ncbi.nlm.nih.gov/26179622/
- **zhu-2021-nadk2-proline**: Zhu J, Schwörer S, Berisa M, Kyung YJ, Ryu KW, Yi J, Jiang X, Cross JR, Thompson CB. Mitochondrial NADP(H) generation is essential for proline biosynthesis. *Science (New York, N.Y.) 2021;372(6545):968-972*. PMID: 33888598; PMCID: PMC8241437; DOI: 10.1126/science.abd5491. https://pubmed.ncbi.nlm.nih.gov/33888598/


## Citations

1. ando-2011-pos5-structure-nad-discrimination-abstract.md
2. ando-2011-pos5-structure-nad-discrimination-fulltext.txt
3. ando-2011-pos5-structure-nad-discrimination-summary.md
4. bieganowski-2006-nad-nadh-kinase-synthetic-lethal-abstract.md
5. bieganowski-2006-nad-nadh-kinase-synthetic-lethal-summary.md
6. boonchird-1991-arg56-gene-abstract.md
7. boonchird-1991-arg56-gene-summary.md
8. elkhoury-2010-podospora-nadh-kinase-abstract.md
9. elkhoury-2010-podospora-nadh-kinase-summary.md
10. ghaemmaghami-2003-protein-abundance-abstract.md
11. ghaemmaghami-2003-protein-abundance-summary.md
12. gonzalez-2024-coq6-arh1-yah1-abstract.md
13. gonzalez-2024-coq6-arh1-yah1-summary.md
14. huh-2003-gfp-localization-abstract.md
15. huh-2003-gfp-localization-summary.md
16. iwahashi-1989-nadh-kinase-characterization-abstract.md
17. iwahashi-1989-nadh-kinase-characterization-summary.md
18. jauniaux-1978-arginine-enzyme-localization-abstract.md
19. jauniaux-1978-arginine-enzyme-localization-summary.md
20. kawai-2001-utr1-nad-kinase-abstract.md
21. kawai-2001-utr1-nad-kinase-summary.md
22. kawai-2008-nad-kinase-review-abstract.md
23. kawai-2008-nad-kinase-review-summary.md
24. krems-1995-oxidative-osmotic-mutants-abstract.md
25. krems-1995-oxidative-osmotic-mutants-summary.md
26. lacour-1998-arh1-characterization-abstract.md
27. lacour-1998-arh1-characterization-summary.md
28. li-2006-partial-rescue-pos5-abstract.md
29. li-2006-partial-rescue-pos5-summary.md
30. manzella-1998-arh1-essential-abstract.md
31. manzella-1998-arh1-essential-summary.md
32. mary-2022-nadk2-crystal-structure-abstract.md
33. mary-2022-nadk2-crystal-structure-fulltext.txt
34. mary-2022-nadk2-crystal-structure-summary.md
35. miyagi-2009-two-sources-mitochondrial-nadph-abstract.md
36. miyagi-2009-two-sources-mitochondrial-nadph-fulltext.txt
37. miyagi-2009-two-sources-mitochondrial-nadph-summary.md
38. nishihara-2026-idp1-coq-abstract.md
39. nishihara-2026-idp1-coq-summary.md
40. nishihara-2026-pos5-coq-abstract.md
41. nishihara-2026-pos5-coq-fulltext.txt
42. nishihara-2026-pos5-coq-summary.md
43. ohashi-2012-human-mitochondrial-nad-kinase-abstract.md
44. ohashi-2012-human-mitochondrial-nad-kinase-fulltext.txt
45. ohashi-2012-human-mitochondrial-nad-kinase-summary.md
46. outten-2003-nadh-kinase-mitochondrial-nadph-abstract.md
47. outten-2003-nadh-kinase-mitochondrial-nadph-fulltext.txt
48. outten-2003-nadh-kinase-mitochondrial-nadph-summary.md
49. outten-2004-glr1-alternative-start-abstract.md
50. outten-2004-glr1-alternative-start-fulltext.txt
51. outten-2004-glr1-alternative-start-summary.md
52. outten-2005-hyperoxia-toxicity-abstract.md
53. outten-2005-hyperoxia-toxicity-fulltext.txt
54. outten-2005-hyperoxia-toxicity-summary.md
55. pain-2010-pos5-fe-s-biogenesis-abstract.md
56. pain-2010-pos5-fe-s-biogenesis-fulltext.txt
57. pain-2010-pos5-fe-s-biogenesis-summary.md
58. pierrel-2010-ferredoxin-coq-abstract.md
59. pierrel-2010-ferredoxin-coq-summary.md
60. pollak-2007-pyridine-nucleotides-review-abstract.md
61. pollak-2007-pyridine-nucleotides-review-fulltext.txt
62. pollak-2007-pyridine-nucleotides-review-summary.md
63. reinders-2006-mitochondrial-proteome-abstract.md
64. reinders-2006-mitochondrial-proteome-summary.md
65. shi-2005-atp-nadh-kinase-isozymes-abstract.md
66. shi-2005-atp-nadh-kinase-isozymes-summary.md
67. shi-2011-pos5-respiratory-chain-abstract.md
68. shi-2011-pos5-respiratory-chain-summary.md
69. shianna-2006-genomic-characterization-pos5-abstract.md
70. shianna-2006-genomic-characterization-pos5-summary.md
71. strand-2003-pos5-mtdna-stability-abstract.md
72. strand-2003-pos5-mtdna-stability-fulltext.txt
73. strand-2003-pos5-mtdna-stability-summary.md
74. stuart-2009-transcriptional-response-pos5-abstract.md
75. stuart-2009-transcriptional-response-pos5-fulltext.txt
76. stuart-2009-transcriptional-response-pos5-summary.md
77. todisco-2006-mitochondrial-nad-transporter-abstract.md
78. todisco-2006-mitochondrial-nad-transporter-summary.md
79. tran-2021-nadk2-proline-abstract.md
80. tran-2021-nadk2-proline-fulltext.txt
81. tran-2021-nadk2-proline-summary.md
82. uniprot-q06892-entry-summary.md
83. uniprot-q06892-entry.txt
84. wandingerness-1986-arg-enzymes-abstract.md
85. wandingerness-1986-arg-enzymes-summary.md
86. webert-2014-fes-isu1-ferredoxin-abstract.md
87. webert-2014-fes-isu1-ferredoxin-summary.md
88. wheeler-2012-mutator-pos5-nucleotides-abstract.md
89. wheeler-2012-mutator-pos5-nucleotides-fulltext.txt
90. wheeler-2012-mutator-pos5-nucleotides-summary.md
91. zhao-2015-zwf1-pos5-carotenoid-abstract.md
92. zhao-2015-zwf1-pos5-carotenoid-summary.md
93. zhu-2021-nadk2-proline-abstract.md
94. zhu-2021-nadk2-proline-fulltext.txt
95. zhu-2021-nadk2-proline-summary.md
# SLC16A12 (MCT12, CRT2; UniProtKB:Q6ZSM3) review notes

Journal for the de-novo review (2026-12-25), done as the gene half of a co-review with the
dismech entry for juvenile cataract-microcornea-renal glucosuria syndrome (MONDO:0012786).

## Deep research and literature search

- `just deep-research-falcon human SLC16A12 --fallback perplexity-lite` failed: neither provider
  is available in this environment ("Provider 'falcon' not available. Available: asta,
  openscientist, claude_code").
- `just deep-research human SLC16A12 --provider asta` first failed with HTTP 429 and succeeded
  on a retry. The file `SLC16A12-deep-research-asta.md` is kept verbatim but is of no use for this
  gene: the retrieval matched the wording of the prompt template and returned twenty papers on
  annotation databases and unrelated organisms, none of which mentions SLC16A12, MCT12 or
  creatine. Nothing in the review rests on it.
- `just deep-research-openscientist human SLC16A12` ended with "OpenScientist job cancelled" from
  the service. A second attempt ran for about forty minutes and ended without writing a file or
  reporting an error, so there is no OpenScientist output for this gene.
  No provider file was hand-written.
- Own search: PubMed query `SLC16A12 OR MCT12 OR "monocarboxylate transporter 12"` (79 records,
  2026-12-25). The records that bear on the function of the gene product are PMID:18304496,
  PMID:20181839, PMID:21778275, PMID:23578822, PMID:26376857, PMID:29088427, PMID:31784090,
  PMID:32249133, PMID:32781157, PMID:33459166, PMID:34075817, PMID:34921896, PMID:35658878,
  PMID:39792585,
  PMID:42866217 and PMID:41922264. The remainder are expression signatures (clear-cell renal
  carcinoma prognosis sets, DNA-methylation markers in gastric and oesophageal mucosa) or papers
  on other MCTs, and say nothing about what the protein does.
- Full text: the `publications/` cache holds full text only for PMID:39792585 and PMID:42866217.
  For PMID:18304496, PMID:21778275, PMID:23578822, PMID:26376857, PMID:29088427, PMID:32781157,
  PMID:33459166 and PMID:34075817 the full text was read from the PMC or publisher page (not
  cacheable here), so statements below that go beyond the abstract are marked "full text" and are
  not used as `supporting_text` in the review. PMID:32249133 could be read only as abstract and
  introduction.

## What the protein is

MCT12 is a 12-helix major facilitator superfamily carrier of the SLC16 (monocarboxylate
transporter) family. Despite the family name it is not known to carry lactate or pyruvate; no
paper tested a monocarboxylate (full text of PMID:23578822: substrates were found by an untargeted
metabolomics screen of MCT12-expressing oocytes, and the competition panel was arginine, glycine,
ornithine, phosphocreatine and creatinine).

## Molecular function: facilitative creatine transport

- Discovery [source: PMID:23578822 "we identified a second creatine transporter (CRT2) known as monocarboxylate transporter 12 (MCT12), encoded by the cataract and glucosuria associated gene SLC16A12"]. Kinetics in oocytes [source: PMID:23578822 "Michaelis-Menten kinetics yielded a Vmax of 838.8 pmol/h/oocyte and a Km of 567.4 µm"]. Ion independence [source: PMID:23578822 "CRT2 (MCT12)-mediated uptake of creatine was not sensitive to sodium and chloride ions or creatine biosynthesis precursors, breakdown product creatinine or creatine phosphate"]. Full text:
  efflux of injected creatine was also shown, and CD147 was co-injected throughout.
- Mammalian cells [source: PMID:32249133 "coexpression of MCT12 resulted in a decrease in the intracellular [14C]creatine and remarkably enhanced the efflux of [14C]creatine from the cells in a time-dependent manner"], [source: PMID:32249133 "These results suggest that MCT12 mediates facilitative diffusion of creatine, depending on the concentration gradient across the plasma membrane in mammalian cells"]. Net uptake was not detectable in HEK293 [source: PMID:32249133 "the uptake of [14C]creatine was not significantly increased in HEK293 cells transiently expressing MCT12 with or without CD147"], whereas PMID:29088427 measured MCT12-dependent uptake in HEK293T.
  The two results are not reconciled in the literature; a low-affinity equilibrative carrier in a
  cell that also expresses the concentrative SLC6A8 would give both, depending on the gradient.
- Kinetic model [source: PMID:42866217 "applied it to characterize the transport cycle of the electroneutral monocarboxylate transporter MCT12"], [source: PMID:42866217 "while MCT12 operates as a uniporter"]; fitted values are a turnover near 13 per second and a KM near 0.14 mM, the same in
  both directions (full text, Figure 6).
- Constitutive, non-exchange efflux in 293 cells [source: PMID:39792585 "In contrast to the permanent creatine efflux mediated by SLC16A12 and SLC16A9, SLC22A15 was, by default, completely inactive"].
- pH: uptake rises with extracellular pH in oocytes [source: PMID:23578822 "Increasing pH correlated with increased creatine uptake"], while efflux from HEK293 cells [source: PMID:32249133 "was not affected by extracellular pH"]. No proton coupling has been shown.
- Residues [source: PMID:32249133 "The creatine efflux activity involved dissipation by the mutations of conserved charged amino acids such as Arg37, Asp65 and Asp299 in the transmembrane domains"].
  These are Arg67, Asp95 and Asp329 of the canonical sequence (see numbering below).

## Second substrate: guanidinoacetate (contested, now supported by direct flux)

- Against: [source: PMID:26376857 "functional studies in Xenopus oocytes revealed that MCT12 transports creatine but not its precursor, guanidinoacetate"]. Full text: this was a competition assay
  (unlabelled guanidinoacetate did not inhibit creatine uptake); labelled guanidinoacetate flux was
  not measured.
- For: [source: PMID:32781157 "[14C]GAA uptake by the human and rat MCT12-expressing oocytes was significantly higher than that by the water-injected oocytes"], [source: PMID:32781157 "exhibited saturable kinetics with a Michaelis-Menten constant of 3.38 mM"], [source: PMID:32781157 "the efflux transport of [14C]GAA from the human and rat MCT12-expressing oocytes was significantly higher than that from the water-injected oocytes"], and in native cells [source: PMID:32781157 "[14C]GAA efflux transport was significantly reduced by the transfection of MCT12-specific siRNAs"].
- In vivo both creatine and guanidinoacetate handling depend on the gene: human carriers
  [source: PMID:26376857 "Patients with MCT12 mutation exhibited reduced plasma levels and increased fractional excretion of guanidinoacetate, but normal creatine levels"]; rat knockout
  [source: PMID:33459166 "Slc16a12 KO rats had lower plasma levels and increased absolute and fractional urinary excretion of creatine and its precursor guanidinoacetate (GAA)"].
- Judgement: direct labelled flux in both directions for the human protein outweighs a negative
  competition result at low competitor concentration, given the millimolar KM. Guanidinoacetate
  transport is treated as a second activity, lower affinity than creatine, with the caveat that
  PMID:33459166 still describes the carrier as creatine-selective. GO has no term for
  guanidinoacetate transmembrane transporter activity; one is proposed.

## Where it acts

- Plasma membrane of transfected cells [source: PMID:21778275 "the full-length protein was trafficked to the plasma membrane (PM)"].
- Kidney: [source: PMID:26376857 "we examined MCT12 in the kidney and found that it resides on basolateral membranes of proximal tubules"]. Full text: the staining is of mouse kidney.
- Liver (rat): [source: PMID:34075817 "both MCT9 and MCT12 were localized on the sinusoidal membrane of the hepatocytes"], [source: PMID:34075817 "the contribution ratio of MCT12 in Cr efflux was calculated as 76.4%"].
- Lens: [source: PMID:21778275 "MCT12 protein was detected in the lens epithelium and secondary fiber cells at postnatal day 1"]. Full text: mouse lens, basolateral membrane of the epithelium.
- Expression: [source: PMID:23578822 "SLC6A8 was predominantly found in brain, heart and muscle, while SLC16A12 was more abundant in kidney and retina"]; absent from oligodendrocytes
  [source: PMID:39792585 "The known creatine efflux transporters SLC16A12 and SLC16A9 [29, 30] are not expressed in oligodendrocytes (see Results)"].

## Basigin (CD147) dependence

[source: PMID:21778275 "MCT12 was identified as another MCT isoform that requires CD147 for trafficking to the cell surface"]. Full text: co-immunoprecipitation in both directions from HEK-293 lysates and
loss of MCT12-GFP on CD147 knockdown, with lysosomal degradation. No binary interaction assay, and
no basigin isoform is identified in the paper. UniProt's "Interacts with isoform 2 of BSG"
therefore states more than the cited paper shows; recorded as a `CHECK` source defect. Variant
rescue: "Abnormal creatine transport of mutations in monocarboxylate transporter 12 (MCT12) found in patients with age-related cataract can be partially rescued by exogenous chaperone CD147" (PMID:29088427).

The feature map (`SLC16A12-bioinformatics/RESULTS.md`) adds a homology argument: 14 of the 18
MCT1 residues that contact basigin in PDB 6LZ0 are identical in MCT12, on TM6.

## Role in the body: creatine and guanidinoacetate release from producing cells

Kidney proximal tubule makes guanidinoacetate (GATM) and liver methylates it to creatine (GAMT);
consuming tissues take creatine up through SLC6A8. MCT12 is the equilibrative exit step:
guanidinoacetate and reabsorbed creatine leave the proximal tubule cell across the basolateral
membrane, and creatine leaves the hepatocyte across the sinusoidal membrane
[source: PMID:34921896 "Monocarboxylate transporter 12 (MCT12/SLC16A12) functions as an efflux transporter for Cr and GAA, and contributes to the process of Cr biosynthesis"]. Loss of the exit
step shows as urinary wasting [source: PMID:33459166 "Slc16a12 in the basolateral membrane of the proximal tubule is critical for the reabsorption of creatine and GAA"].

No `NEW` process row is proposed for renal absorption or creatine biosynthesis. The transporter
does carry out a step of reabsorption, but the direct evidence is the rat knockout, the human
evidence is plasma and urine chemistry in one family, and GO has no creatine-specific
reabsorption term (comparator check, QuickGO 2026-12-25: `GO:0070293` renal absorption and
descendants return 3 rows for SLC5A2, all `GO:0035623` renal D-glucose absorption, and none for
SLC6A8, so the query can return a positive and the convention is solute-specific terms). The
biosynthesis term names the enzymes; moving the intermediate between organs is not a step of it.

## Disease: what is and is not attributable to SLC16A12

- The family: [source: PMID:18304496 "In a Swiss family with autosomal dominant juvenile cataract, microcornea, and renal glucosuria, we have identified a nonsense mutation in a member of the carboxylic acid transporter family SLC16"].
- Glucosuria is not caused by the SLC16A12 variant: [source: PMID:26376857 "Whereas the MCT12 mutation cosegregated with the eye phenotype, poor correlation with the glucosuria phenotype did not support a pathogenic role of the mutation in the kidney"]; a second variant, SLC5A2 p.A89T,
  segregates with it (abstract of PMID:26376857). Full text of PMID:33459166: neither heterozygous
  nor knockout rats excrete more glucose.
- Mechanism of dominance is unresolved. The truncated protein is retained in the ER and does not
  trap the wild type [PMID:21778275; quoted from the paper, not in our copy: the truncated protein was retained in the endoplasmic reticulum (ER) whereas full-length MCT12 was trafficked to the PM]; complete loss gives no eye
  phenotype in the rat [source: PMID:21778275 "In the Slc16a12(TKO) rat, complete loss of MCT12 did not result in any detectable ocular phenotype"]; the authors conclude [source: PMID:21778275 "These data support a model whereby the SLC16A12 (c.643C>T) mutation causes juvenile cataract by a defect in protein trafficking rather than by haploinsufficiency"]. Full text: no ER-stress or unfolded
  protein response marker was measured, and the paper states that the truncated protein does not
  act as a dominant negative in their co-expression assay. The kidney papers nevertheless infer a
  dominant-negative effect because heterozygous rats are normal [source: PMID:33459166 "Our data suggest a dominant-negative mechanism underlying the phenotype of humans affected by the heterozygous SLC16A12 mutation"]. So: haploinsufficiency is argued against by the rat data in eye and kidney;
  a toxic effect of the retained truncated protein is the lens hypothesis but is unmeasured; a
  dominant-negative effect is inferred in kidney and was tested and not seen in cultured cells.
- Age-related cataract: rare heterozygous missense variants with reduced transport
  [source: PMID:23578822 "A non-synonymous alteration in MCT12 (p.G407S) found in a patient with age-related cataract (ARC) leads to a significant reduction of creatine transport"],
  [source: PMID:29088427 "Four variants (p.Ser158Pro, p.Gly205Val, p.Pro395Gln and p.Ser453Arg) displayed severe reduction in both model systems"]. These are functional effects of rare variants, not a
  demonstrated causal link to cataract. A 5'UTR haplotype is also reported
  [source: PMID:20181839 "Sequences within the 5'UTR modulate translational efficiency with pathogenic consequences"].

## Residue numbering (checked against the sequence; see the bioinformatics folder)

UniProt's canonical sequence has 516 residues from Met-1, with the caution that Met-31 may be the
initiator. PMID:18304496 (p.Q215X), PMID:23578822 (p.G407S) and PMID:32249133 (Arg37, Asp65,
Asp299) number a 486-residue protein from Met-31: canonical positions are 245, 437, 67, 95 and
329. PMID:29088427 uses the 516-residue numbering: all twelve residues it names match the
canonical sequence, eleven of them only in that frame, although its Methods call the reference
clone a 486-residue protein. Nucleotide naming of the family variant differs between papers
(c.643C>T in PMID:18304496 and PMID:21778275, c.643C>A in PMID:26376857 and PMID:33459166).

## Existing annotations: points that needed a decision

- `GO:0005308` IDA from PMID:31784090: the paper is about MCT9, but its abstract names MCT12 as
  assayed [source: PMID:31784090 "A cis-inhibition assay of hMCT9-and hMCT12-mediated creatine transport"],
  and UniProt takes a KM of 0.32 mM for MCT12 from it. Accepted.
- `GO:0046449` creatinine metabolic process (Ensembl Compara transfer from rat): creatinine forms
  non-enzymatically from creatine and phosphocreatine; the knockout phenotype
  [source: PMID:33459166 "Slc16a12 KO rats displayed lower plasma and urinary creatinine levels, but the glomerular filtration rate was normal"] follows from the lower creatine pool, and creatinine is
  not a substrate or competitor (PMID:23578822 abstract). Marked as over-annotated.
- `GO:0150104` transport across blood-brain barrier (NAS, PMID:30280653): see the end of this
  file.
- `GO:0005515` protein binding, four rows from the binary interactome map PMID:32296183 (AQP6,
  CD79A, FXYD3 isoform 3, GJA8): removed under the protein-binding policy. GJA8 is a lens
  connexin and a cataract gene, so the pair is worth a follow-up experiment, but a yeast
  two-hybrid hit identifies no function.
- IBA rows: `just paint-losses human SLC16A12` reports no IRD or IKR on the lineage. The creatine
  transport node PTN008516712 covers the MCT12 orthogroup only and the family review already
  rates it sound.

## GO-CAMs, family, module

- `gocams/index.tsv` has no row for SLC16A12 or Q6ZSM3 and no cached model source contains
  Q6ZSM3, so there is no GO-CAM to review.
- Family PTHR11360 already has a family review; this review adds the gene-review link for the
  MCT12 subfamily and the residue comparison at the MCT1 lactate site.
- Module: the creatine export step was added to `modules/creatine_phosphocreatine_system.yaml`
  next to SLC6A8 uptake.

## Blood-brain barrier row (PMID:30280653) and the choroid plexus

The cached copy of PMID:30280653 has a full-text section, but the extraction is truncated: it
stops after the introduction and does not mention the gene. The complete text was read at PubMed
Central (2026-12-25). MCT12 appears once, in the section on pericyte transporters, as a creatine
transporter that pericytes express, with two rodent mural-cell transcriptome studies as the cited
basis; the figure legend says that the polarity and direction of pericyte transporters are
unknown. The paper does not say that MCT12 moves creatine or anything else across the barrier.
The sentence is recorded on the row as `supporting_text_fulltext` with an open
`full_text_request`, because it cannot be validated against the truncated cache.

The one study of MCT12 at a brain barrier concerns the blood-cerebrospinal fluid barrier, in rat
(found late, on the PR reviewer's prompt to look for brain-barrier work by the same group):
[source: PMID:35658878 "Immunohistochemical staining revealed that MCT12-derived signals merged with those of the marker protein at the apical membrane of CPxEpic, suggesting that MCT12 is localized on the apical membrane of CPxEpic"], [source: PMID:35658878 "Creatine release from TR-CSFB3 cells decreased following MCT12 knockdown"]. Choroid plexus epithelial cells take up guanidinoacetate from the
cerebrospinal fluid, methylate it and release the creatine back through MCT12. This is the same
producing-cell exit role as in liver and kidney, it is not transport across the blood-brain
barrier, and it shows that the carrier is apical in this epithelium, so "basolateral" describes
kidney and liver and not every polarised cell. No `NEW` row for transport across the
blood-cerebrospinal fluid barrier (`GO:0150195`) is proposed: the data are rat only and describe
release of a solute made in the barrier cell. The review of PMID:41922264 lists MCT12 among brain
creatine efflux transporters; only its abstract could be read.

The row stays marked over-annotated and not removed, since an author statement about a
barrier-associated cell does exist. Human brain expression is very low by UniProt's curated
tissue-specificity line.

## Co-review with the dismech entry

The disease entry (dismech, MONDO:0012786) and this review were checked against each other on
2026-12-25. Points of agreement, reached independently and then compared:

- Core function: creatine transmembrane transporter activity by uniport, with net efflux from
  creatine-loaded cells; no monocarboxylate or proton-symport activity is supported.
- Guanidinoacetate: a second, lower-affinity substrate. The disease entry first held it as evenly
  contested and moved to this review's position on the labelled-flux and knockdown evidence; both
  sides keep the negative competition result on record.
- Numbering: both sides computed the same split (canonical = reported + 30 for p.Q215X, p.G407S
  and the 2020 mutagenesis residues; no shift for the 2017 variant screen). The disease side
  supplied the ClinVar name of the family allele, which it reports as NM_213606.4:c.733C>T
  (p.Gln245Ter) in canonical numbering, so the legacy change is c.643C>T and the c.643C>A printed
  in PMID:26376857 and PMID:33459166 is a misprint (C to A at that codon would not give a stop).
- Glucosuria is modelled on a separate SLC5A2 node, not as a consequence of SLC16A12.
- The mechanism of dominance stays three-way unresolved (toxicity of the retained protein,
  haploinsufficiency, dominant-negative), with no unfolded protein response node, and the question
  whether the truncated protein binds or sequesters basigin is kept as an open question only.
- The disease side confirmed that no human lens data exist for the truncating allele.

What this review asked the disease side to change: its ER-retention node listed BSG as a
participating gene and an increased ERAD pathway; the data show proteasome-dependent loss of the
retained mutant protein in transfected cells, with no measurement of basigin or of pathway
activity, and the lens fibre cell context is inferred from an epithelial cell line.

Reported by the disease side and not read here (variants are its concern; the residues were
checked against the canonical sequence and match): p.Asn333Asp in a sporadic congenital cataract
case (PMID:27307692), which is the position aligned with the Arg313 of MCT1; p.Ala135Val
(PMID:27878435); and a frameshift at Gly326 (PMID:40025527). None has been tested functionally, and
the abstracts of these papers do not name the gene. The disease side also reports population data
against simple haploinsufficiency (many loss-of-function alleles in gnomAD, including stop codons
flanking codon 245). These are leads for a future revision of this review, not evidence used in
it.

Later (2026-12-26): the disease entry no longer labels the gene-disease relation as causative,
by decision of its maintainers: one unreplicated family, clear lenses in knockout rats, and
loss-of-function alleles in the general population. The description in this review was reworded
to match ("in a single family, not yet replicated ... segregates with"). No annotation verdict
depends on the disease link. The first core function again lists plasma membrane beside
basolateral plasma membrane, because the carrier is apical in choroid plexus.

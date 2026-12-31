# TSGA10 (testis-specific gene 10 protein; CEP4L) - review notes

UniProt Q9BZW7 (TSG10_HUMAN), 698 aa, coiled-coil protein of the CEP135/TSGA10 family
(file:human/TSGA10/TSGA10-uniprot.txt). Two splice isoforms in UniProt.

Family placement differs between sources: the UniProt record cross-references PANTHER
PTHR20544 (CENTROSOMAL PROTEIN CEP135), subfamily SF2 "TESTIS SPECIFIC 10", while the
PANTHER 19.0 tree used by `just phylo` places Q9BZW7 in PTHR23159 (CENTROSOMAL PROTEIN 2),
subfamily SF14 "TESTIS-SPECIFIC GENE 10 PROTEIN" (`TSGA10-phylo.yaml`).
`just paint-losses human TSGA10` therefore reports that Q9BZW7 is not a leaf of PTHR20544
and checks no losses. No family id is asserted in the review.

## Status of provider deep research

See the last section of this file.

## What the product is

### Processed sperm-tail protein (rodent)

- Mouse: [source: PMID:14585816 "Using several antibodies, we discovered that, in mouse testis, Mtsga10 encodes a 65-kDa spermatid protein that appears to be processed to a 27-kDa protein of the fibrous sheath, a major sperm tail structure, in mature spermatozoa."].
  The protein can form filaments when expressed in fibroblasts
  [source: PMID:14585816 "Transfection of fibroblasts with GFP-Mtsga10 fusion protein results in formation of short, thick filaments and deletion of the myosin/ERM domain abolished filament formation."]. The authors' conclusion is cautious
  [source: PMID:14585816 "Our results suggest the possibility that Tsga10 plays a role in the sperm tail fibrous sheath."] (abstract only).
- The C-terminal part is in the midpiece
  [source: PMID:16777103 "Immunofluorescence analysis indicated that the C-terminal part of TSGA10 accumulates in the midpiece of spermatozoa, where it co-localizes with HIF-1alpha."]
  (abstract only).
- UniProt (by similarity to the mouse and rat proteins) summarises this as processing into
  an N-terminal 27-kDa fragment (fibrous sheath, principal piece) and a C-terminal 55-kDa
  fragment (midpiece).
- A later human paper notes the processing has not been shown in human sperm
  [source: PMID:32410354 "Due to specie differences between human and mice, it is also possible that human spermatozoa do not produce a truncated protein similar to the 27‐kDa N‐ter fragment."] (full text).

### Centriole / centrosome

- Human sperm: UniProt records the centriole as an experimental location from the first
  patient paper (subcellular location line, ECO:0000269 PubMed:28905369: "In mature
  spermatozoa, localizes to the centriole and midpiece"). The cached abstract of that paper
  mentions the midpiece only [source: PMID:28905369 "TSGA10 is a testis-specific protein that localized to the midpiece in the spermatozoa of a normal control; however, immunostaining failed to detect TSGA10 protein in the patient's sperm."].
- Human cell lines: the Human Protein Atlas immunofluorescence annotation (centriole, IDA,
  GO_REF:0000052).
- The statement that the 55-kDa C-terminal fragment is a centrosome/basal-body protein that
  binds ODF2 is repeated in the patient literature
  [source: PMID:38317066 "The 55-kDa C-terminus of TSGA10 can interact with ODF2 [16], implying that the TSGA10 C-terminus is involved in centriole assembly and function, particularly in the head–tail link."]. The primary report for the ODF2 interaction (reference 16 of that
  paper) was not found in PubMed with the searches "TSGA10 centrosome ODF2" and "TSGA10
  basal body centrosomal protein" and is not cached, so the ODF2 interaction is not used as
  evidence here.

### HIF-1 alpha

- [source: PMID:16777103 "A protein-protein interaction between HIF-1alpha and the testis specific gene antigen 10 (TSGA10) was identified by yeast two-hybrid screening."],
  [source: PMID:16777103 "HIF-1alpha nuclear localization and HIF-1 transcriptional activity were significantly affected by overexpressed TSGA10."] (abstract only). Later work is in
  cancer cell lines with stable overexpression
  [source: PMID:26573430 "Increased expression of TSGA10 correlated with decreased HIF-1α transcriptional activity and inhibited angiogenesis and HeLa cells invasion in normoxia as well as hypoxia."] and docking models.
- All of this is overexpression. No loss-of-function experiment shows that endogenous TSGA10
  retains HIF-1 alpha in the cytoplasm of spermatids or any other cell. Human GOA has no
  HIF-related row for TSGA10 and none is proposed; UniProt words it as "When overexpressed,
  prevents nuclear localization of HIF1A (By similarity)".

### Other reported partners and expression

- Vimentin in antigen-presenting cells [source: PMID:20797700 "The interaction between TSGA10 and vimentin was further confirmed by immunoprecipitation and immunolocalisation in transfected RAW267 and HEK293 cell lines."] (abstract only).
- Embryonic and neural expression in mouse [source: PMID:16643851 "Then we showed that the Tsga10 is expressed in adult brain and in the cells with neural crest origin, olfactory epithelium, and human germ cell tumour."] (abstract only). This is the source of the mouse
  neuron-projection annotation that Ensembl transfers to human.
- GRP78 and NSUN2 by co-immunoprecipitation in the mouse study below.

## Where in spermiogenesis the product acts (disease literature)

Defining patient paper (abstract only): one consanguineous man with 99% headless sperm
[source: PMID:28905369 "Here, we report a 27 years old infertile male from a consanguineous family, who presented with 99% headless sperm in his ejaculate."]; the break is at the midpiece
[source: PMID:28905369 "Electron microscopic and immunofluorescence analysis suggested breakage at the midpiece of the patient's sperm cells."]; homozygous frameshift
[source: PMID:28905369 "Subsequent whole-exome sequencing analysis identified a homozygous deletion within TSGA10 (c.211delG; p.A71Hfs*12), which resulted in the production of truncated TSGA10 protein."]; the authors' own conclusion is hedged [source: PMID:28905369 "Therefore, we speculate that the presence of rare sequence variants within TSGA10 may be associated with acephalic spermatozoa in humans."].

Replication:

- Second homozygous frameshift, with tail defects in addition to decapitation
  [source: PMID:32410354 "A novel homozygous frameshift insertion mutation c.545dupT;p.Ala183Serfs*10 in exon 8 of TSGA10 (NM_001349012.1) was identified."], [source: PMID:32410354 "Our results showed misarranged mitochondrial sheath and abnormal flagellum in the patient's spermatozoa."],
  [source: PMID:32410354 "However, the expression of SUN5 and PMFBP1 remained unaffected."]. Both
  parents were heterozygous carriers [source: PMID:32410354 "Furthermore, the heterozygous c.545dupT:p.Ala183Serfs*10 mutation was separately observed in his father (Figure 2a, line 2) and mother (Figure 2a, line 3), revealing that the frameshift mutation was inherited from his parents."] (full text).
- Splice variant in trans with a large deletion [source: PMID:34409526 "Western blot and immunofluorescence demonstrated that the very low expression level of truncated TSGA10 protein led the proband to present the acephalic spermatozoa phenotype."] (abstract only).
- Missense variant in two brothers [source: PMID:38317066 "Ultrastructural analyses of spermatozoa from the patient revealed that 98% of flagellar cross-sections displayed abnormal axonemal ultrastructure, in addition to the head-flagellum detachment."] (full text).

Mouse model: only heterozygous animals are described
[source: PMID:32790169 "Heterozygous Tsga10 male mice created by CRISPR/Cas9 were infertile and presented significantly reduced sperm motility because of disordered mitochondrial sheath formation."], [source: PMID:32790169 "TSGA10 is involved in the correct arrangement of mitochondrial sheath in spermatozoa."] (abstract only). The abstract does not describe homozygous
animals and does not mention headless sperm.

Reading: the product acts late in spermiogenesis, in elongating spermatids, at the neck and
midpiece: the junction between the head and the tail (centriole-derived connecting piece)
and the mitochondrial sheath that forms around the proximal flagellum. Without it the tail
detaches from the head at the midpiece/neck, the mitochondrial sheath is disordered and the
axoneme is frequently abnormal. In patients, SUN5 and PMFBP1, the two other head-tail
coupling proteins, are still present, so TSGA10 loss is not simply loss of the known coupling
apparatus.

Points where the human and mouse data do not agree:

- Mouse heterozygotes are reported infertile, whereas the human disorder is recessive and
  the heterozygous father of a patient was fertile.
- The mouse phenotype reported is poor motility with a disordered mitochondrial sheath, not
  decapitation; in humans the defining feature is decapitation, with mitochondrial sheath
  disorder as an accompanying finding.
- The fibrous-sheath (principal piece) location of the 27-kDa fragment is from rodent sperm;
  patient papers place the human protein in the midpiece and report no specific fibrous
  sheath lesion.

## Annotation review decisions (summary)

- 79 bare `GO:0005515 protein binding` IPI rows from five high-throughput binary interaction
  studies (PMID:21516116, 25416956, 25910212, 26871637, 32296183). None characterises a
  TSGA10 interaction, and none of the partners is among the proteins tied to TSGA10 by
  focused studies (HIF-1 alpha, vimentin, GRP78, NSUN2).
  Protein-binding policy: REMOVE as uninformative; no claim that the interactions are false.
- `GO:0005814 centriole` (IDA from HPA; IEA from the UniProt location): ACCEPT.
- `GO:0007283 spermatogenesis` (TAS, PMID:11179690): ACCEPT. The TAS paper offers only
  testis-restricted expression, but four patient reports now tie the gene to sperm formation.
- `GO:0031514 motile cilium` (IBA from the mouse seed; IEA): ACCEPT. Tree: PAINT node
  PTN002753040 at Euteleostomi, one subfamily, the mouse seed is a one-to-one ortholog at 96%
  identity.
- `GO:0035686 sperm fibrous sheath`, `GO:0097228 sperm principal piece` (IEA from mouse):
  ACCEPT, with the caveat above that this is the rodent 27-kDa fragment.
- `GO:0005737 cytoplasm` (IEA, ISS): KEEP_AS_NON_CORE under the eukaryote cytoplasm policy
  (the specific locations asserted are flagellar and centriolar, which GO does not place
  under cytoplasm in the sense the policy uses, so the rows are not TOO_GENERAL).
- `GO:0043005 neuron projection` (IEA from the mouse IDA of PMID:16643851): KEEP_AS_NON_CORE.
- NEW: `GO:0097225 sperm midpiece`, IDA, PMID:28905369. Human sperm immunofluorescence in
  two patient papers (PMID:28905369, PMID:38317066), and the C-terminal part in the midpiece
  in an earlier study (PMID:16777103). Comparator: PMFBP1 carries sperm midpiece (QuickGO).
- NEW: `GO:0007286 spermatid development`, IMP, PMID:28905369. The only process row in GOA
  is spermatogenesis from the cloning paper. Four families now show that loss of the protein
  gives decapitated sperm, and the protein is a component of the structure that fails.
  Comparator: SUN5 carries spermatid development by IMP in human GOA (QuickGO). The more
  specific assembly step is not resolved, so no assembly term is proposed.

No HIF-related, transcription-related or autophagy-related term is proposed.

## Open questions

- Is human TSGA10 processed like the rodent protein, and which fragment is at the neck?
- What does TSGA10 bind at the sperm neck: is it part of the head-tail coupling apparatus
  with SUN5 and PMFBP1, or part of the centriole/basal body beneath it?
- Does endogenous TSGA10 regulate HIF-1 alpha in spermatids, and does that have anything to
  do with the infertility?
- Why are mouse heterozygotes reported infertile when human carriers are fertile, and what
  is the homozygous mouse phenotype?

## Provider deep research

This review was made without provider deep research. The OpenScientist run for this gene was
queued by the coordinator but had not started when the review was finished, nor after a
further wait of about 15 minutes (checked at 05:02 UTC on 2026-12-05). The review rests on
the cached publications cited above (most are abstract-only), the UniProt record, QuickGO
and the PANTHER tree extract. If a report arrives, it should be read against the points
flagged here: processing of the human protein, the primary source for the ODF2/centrosome
interaction, and the overexpression-only basis of the HIF-1 alpha claim.

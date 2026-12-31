# NFKBIA (IkappaB-alpha, P25963) review notes

## Provenance of this research

No deep-research provider output was generated for this gene (no API keys in this
environment). The literature synthesis below was assembled manually from PubMed /
Europe PMC searches and the cached `publications/PMID_*.md` files. Queries run
(Europe PMC REST, 2026-12-12) included IkappaBalpha knockout mice (Beg 1995,
Klement 1996), nuclear export of NF-kappaB by IkappaBalpha (Arenzana-Seisdedos
1997), the NF-kappaB/IkappaBalpha autoregulatory loop (Sun 1993), IkappaB-NF-kappaB
signaling dynamics (Hoffmann 2002), chromatin-bound IkappaBalpha (Mulero 2013) and
human NFKBIA disease (Courtois 2003). All PMIDs cited below are cached in
`publications/`.

## Identity and domain architecture

- 317-residue protein cloned as MAD-3, an immediate-early gene of adherent monocytes
  [source: PMID:1829648 "One of the induced transcripts (MAD-3) encodes a protein of 317 amino acids with one domain containing five tandem repeats of the cdc10/ankyrin motif"].
- N-terminal signal-response region (Lys21/Lys22 ubiquitination sites, Ser32/Ser36
  IKK sites), central ankyrin-repeat domain, C-terminal PEST region. UniProt lists a
  nuclear export motif at 45-54 and an import region in ankyrin repeat 2
  [source: PMID:9566872 "nuclear localization of IkappaB alpha is mediated by a novel nuclear import sequence within the second ankyrin repeat"].
- Member of the NF-kappa-B inhibitor family (UniProt SIMILARITY); the Drosophila
  ortholog is Cactus.

## Core molecular function: binding and sequestration of NF-kappaB dimers

- The original biochemical definition of IkB: an inhibitory protein that binds NF-kappaB
  [source: PMID:3140380 "The dependence on deoxycholate is shown to result from association of NF-kappa B with a 60- to 70-kilodalton inhibitory protein (I kappa B)"].
- MAD-3/IkappaBalpha inhibits DNA binding of p50/p65
  [source: PMID:1829648 "In vitro translated MAD-3 protein was found to specifically inhibit the DNA-binding activity of the p50/p65 NF-kappa B complex"].
- It binds p50, p65 and c-Rel and masks their nuclear localization signals
  [source: PMID:1340770 "I kappa B/MAD-3 interacts with both the p50 and p65 subunits of NF-kappa B, as well as c-Rel"]
  [source: PMID:1340770 "We propose that I kappa B/MAD-3 masks the NLSs of NF-kappa B and c-Rel and that this constitutes the mechanism for cytoplasmic retention of these proteins"]
  [source: PMID:1493333 "the binding of I kappa B/MAD-3 to NF-kappa B p65 is sufficient to retarget NF-kappa B p65 from the nucleus to the cytoplasm"]
  [source: PMID:7679069 "Nuclear uptake of p65 and, to a lesser extent of p50, was, however, suppressed when MAD-3 was coexpressed"].
- Crystal structures of IkappaBalpha bound to p50/p65 show the ankyrin repeats covering
  the p65 NLS and occluding the DNA-binding cleft
  [source: PMID:9865693 "The first two repeats cover an alpha helically ordered segment containing the p65 nuclear localization signal"]
  [source: PMID:9865693 "The position of the sixth ankyrin repeat shows that full-length IkappaBalpha will occlude the NF-kappaB DNA-binding cleft"]
  [source: PMID:9865694 "This conformational change induces allosteric inhibition of NF-kappaB DNA binding"].

Interpretation: the best GO MF terms are protein sequestering activity (GO:0140311),
NF-kappaB binding (GO:0051059) and transcription regulator inhibitor activity
(GO:0140416). The older process terms "cytoplasmic sequestering of NF-kappaB"
(GO:0007253) and "negative regulation of NF-kappaB transcription factor activity"
(GO:0032088) are obsolete (checked in QuickGO 2026-12-12), so the MF terms carry this
function.

## Signal-induced phosphorylation, ubiquitination and degradation

- IKK-dependent phosphorylation of Ser32/Ser36 is required for degradation and NF-kappaB
  release [source: PMID:7878466 "When either serine-32 or serine-36 of I kappa B-alpha was mutated, the protein did not undergo signal-induced phosphorylation or degradation, and NF-kappa B could not be activated"]
  [source: PMID:7796813 "we have identified serines 32 and 36 in human I kappa B-alpha as essential for the control of I kappa B-alpha stability and the activation of NF-kappa B in HeLa cells"].
- Phosphorylation targets IkappaBalpha to the ubiquitin-proteasome pathway; it stays bound
  to NF-kappaB while degraded [source: PMID:7628694 "Ubiquitinated I kappa B alpha remains associated with NF-kappa B, and the bound I kappa B alpha is degraded by the 26S proteasome"].
- Lys21/Lys22 are the ubiquitination sites [source: PMID:7479976 "lysine residues 21 and 22 serve as the primary sites for signal-induced ubiquitination of I kappa B alpha"].
- The phosphodegron is recognised by beta-TrCP (SCF E3)
  [source: PMID:9859996 "This component, which we denote E3RSIkappaB (pIkappaBalpha-E3 receptor subunit), binds specifically to pIkappaBalpha and promotes its in vitro ubiquitination"].
- Deubiquitination by USP39 stabilises basal IkappaBalpha
  [source: PMID:36651806 "USP39 interacted with and stabilized IκBα by reducing K48-linked polyubiquination of IκBα"].
- N-terminal signal response domain couples IkappaBalpha to many inducers (TCR, cytokines,
  viral Tax) [source: PMID:7739562 "Alanine substitutions introduced at two serine residues positioned within this N-terminal regulatory region of I kappa B alpha also yielded constitutive repressors"].

## Negative feedback and nuclear termination of the NF-kappaB response

- NFKBIA is itself an NF-kappaB target, creating a feedback loop
  [source: PMID:8096091 "Transfection studies indicate that the I kappa B alpha gene is specifically induced by the 65-kilodalton transactivating subunit of NF-kappa B"]
  [source: PMID:8096091 "Association of the newly synthesized I kappa B alpha with p65 restores intracellular inhibition of NF-kappa B DNA binding activity"].
- Newly made IkappaBalpha enters the nucleus, strips NF-kappaB from DNA and exports it
  [source: PMID:9057089 "I kappa B alpha, when expressed in the nuclear compartment, not only abrogates NF-kappa B/DNA interactions and NF-kappa B-dependent transcription, but also transports NF-kappa B back to the cytoplasm"]
  [source: PMID:9865694 "After activation, NF-kappaB is removed from gene promoters through association with nuclear IkappaBalpha, restoring the preinduction state"].
- Latent complexes shuttle; export dominates at steady state
  [source: PMID:10655476 "These results suggest that NF-kappaB/IkappaBalpha complexes shuttle between the cytoplasm and nucleus by a nuclear localization signal-dependent nuclear import and a CRM1-dependent nuclear export"].
- Mouse knockouts: the irreplaceable function is post-induction repression/termination
  [source: PMID:7590249 "However, I kappa B alpha is required for the postinduction repression of NF-kappa B in fibroblasts"]
  [source: PMID:8628301 "nuclear localization of NF-kappaB is prolonged, thus demonstrating that a major irreplaceable function Of IkappaBalpha is termination of the NF-kappaB response"].
  Knockout mice die within ~1 week with dermatitis, granulopoiesis and increased TNF
  [source: PMID:8628301 "Death is accompanied by severe widespread dermatitis and increased levels of TNF-alpha mRNA in the skin"].
- Systems modelling: IkappaBalpha supplies the fast negative feedback
  [source: PMID:12424381 "The model demonstrates that IkappaBalpha is responsible for strong negative feedback that allows for a fast turn-off of the NF-kappaB response"].

## Human genetics

- Heterozygous gain-of-function Ser32 (and other N-terminal) mutations cause
  autosomal-dominant EDA-ID [source: PMID:14523047 "This mutation is gain-of-function, as it enhances the inhibitory capacity of IkappaBalpha by preventing its phosphorylation and degradation, and results in impaired NF-kappaB activation"].
  Patients have impaired responses to TLR ligands, IL-1, TNF-family ligands and TCR
  [source: PMID:14523047 "impaired cellular responses to ligands of TIR (TLR-ligands, IL-1beta, and IL-18), and TNFR (TNF-alpha, LTalpha1/beta2, and CD154) superfamily members and severe bacterial diseases"].
- Together the knockout (hyperinflammation) and hypermorphic (immunodeficiency) data
  show NFKBIA acts as a negative regulator of NF-kappaB-driven inflammatory and immune
  gene expression. An annotation to "positive regulation of inflammatory response" is
  contrary to this biology.

## Nuclear / chromatin roles (non-canonical)

- Sumoylated, phosphorylated IkappaBalpha binds histones at HOX/IRX loci in keratinocytes
  [source: PMID:23850221 "sumoylated and phosphorylated IκBα accumulates in the nucleus of keratinocytes and interacts with histones H2A and H4 at the regulatory region of HOX and IRX genes"]
  [source: PMID:23850221 "Chromatin-bound IκBα modulates Polycomb recruitment and imparts their competence to be activated by TNFα"].
  This is an emerging, cell-type-restricted function; I did not add GO terms for it.
- SUMO1 modification at Lys21 stabilises IkappaBalpha and requires nuclear import
  (Reactome R-HSA-4656914; UniProt PTM).

## Notes on specific GOA rows

- PMID:11931770 (IkappaBNS cloning, mouse thymocytes) is assigned by MGI to the human
  protein for NF-kappaB binding (IDA) and negative regulation of Pol II transcription.
  The abstract is about IkappaBNS (NFKBID); IkappaBalpha was presumably used as a
  comparator in the full text, which I could not read. Both claims are true of NFKBIA,
  so I deferred to the curator.
- PMID:25038658 (beta-casein peptide, NF-kappaB reporter cells) carries IDA rows to
  canonical and non-canonical NF-kappaB signaling, negative regulation of canonical
  signaling (UniProt), TNF signaling and positive regulation of inflammatory response
  (CAFA). The non-canonical (NIK/IKKalpha/p100 processing) pathway does not use
  IkappaBalpha by definition of GO:0038061, and the same holds for the 1992 paper
  PMID:1493333; both GO:0038061 rows look like a same-day (2022-07-11) batch.
- PMID:7479976 IDA to negative regulation of non-canonical NF-kappaB (GO:1901223): the
  paper studies Lys21/22 ubiquitination and release of p65-containing NF-kappaB by
  cytokines/TCR/viral inducers, i.e. the canonical pathway; corrected laterally to
  GO:0043124.
- PMID:16938301 uses a non-degradable S32A/S36A super-repressor transgene in
  macrophages; the lipid/foam-cell process rows are downstream phenotypes. Note that the
  abstract reports increased ABCA1 and proposes increased cholesterol efflux, so
  "negative regulation of cholesterol transport" does not follow from the abstract.
- PMID:23729669 (IL-32/IFN-lambda1; ARUK-UCL, has_input IL32) supports
  "positive regulation of transcription by RNA polymerase II": the full text is not open
  (PMC XML not available via eutils) and the abstract does not mention IkappaBalpha.
  Left UNDECIDED.
- PMID:16951195 (TG2) IPI to identical protein binding: TG2 is known to cross-link
  IkappaBalpha; the self-interaction may reflect TG2-dependent polymers rather than a
  physiological homo-oligomer. Left UNDECIDED.
- PANTHER tree extract (`just phylo`) could not be generated here (PANTHER release
  download blocked). All four IBA rows (cytosol, NF-kappaB binding, protein sequestering,
  negative regulation of canonical NF-kappaB signaling) are concordant with the
  experimental literature and were accepted.
- Comparator check (QuickGO 2026-12-12): GO:0006611 protein export from nucleus is
  carried by XPO1 (positive control, 7 annotations) but by none of NFKBIA, NFKBIB,
  NFKBIE, mouse Nfkbia or NFKB1, so I did not propose it as NEW despite the NES-mediated
  export of NF-kappaB.

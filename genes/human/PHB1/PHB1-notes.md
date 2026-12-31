# PHB1 review notes

`just deep-research-falcon human PHB1 --fallback perplexity-lite` could not run in
this environment: the only configured research provider was `claude_code`, and that
path failed because `agentapi` was missing. These notes are therefore a manual trail
through the cached publications, the PHB1 UniProt record, and the already-merged PHB2
review, rather than provider-generated deep research.

## Conserved PHB1-PHB2 inner-membrane ring

- PHB1 is the PHB2 paralog in the mitochondrial prohibitin complex. The mammalian
  proteins are inner-mitochondrial-membrane residents and obligate partners:
  [source: PMID:11302691 "We show that the mammalian prohibitins are present in the inner mitochondrial membrane and are always bound to each other, with no free protein detectable."].
- The complex is conserved and oligomeric. The PHB2 heptad-repeat study gives the
  structural basis for the ordered PHB interactome:
  [source: PMID:31522117 "Prohibitins (PHBs) are ubiquitously expressed IMM proteins that form ring-like PHB complexes comprising multiple PHB1 and PHB2 subunits"] and
  [source: PMID:31522117 "Disruption of the HR coiled-coil abolishes well-ordered PHB complexes and the mitochondrial tubular networks accompanying PHB-dependent signaling."].
- SLP-2/STOML2 helps place prohibitins in cardiolipin-rich membrane microdomains:
  [source: PMID:21746876 "We propose that the function of SLP-2 is to recruit prohibitins to cardiolipin to form cardiolipin-enriched microdomains in which electron transport complexes are optimally assembled."]. The direction of the direct result in
  PMID:18339324 is SLP-2 stabilizing prohibitins and respiratory-chain subunits, so
  ComplexPortal's PHB1 `GO:0050821` row is read as evidence for the complex context
  rather than as SLP-2 being a PHB1 client.

## PHB complex in RIG-I/MAVS signaling

- The PHB complex also supplies an inducible antiviral scaffold in mitochondria. In the
  PHB2 structural paper, CLPB links the inner-membrane PHB complex to MAVS on the outer
  membrane:
  [source: PMID:31522117 "Taken together, these results demonstrated that CLPB bridges PHB complexes (IMM) and MAVS (OMM) with the assistance of AKAP1 and ATAD3A at the IMS and invokes an immune response from the mitochondrial signalosome (Figure S5I)."].
- PHB depletion removes that link:
  [source: PMID:31522117 "Importantly, the virus-induced MAVS-CLPB interactions were abolished when the PHB proteins were depleted by siRNA (Figure 5J), suggesting that the scaffold function of the PHB complexes is required for the phenomenon."]. This supports the
  RIG-I and antiviral innate immune response rows, but the pathway role is an inducible
  use of the ring rather than the core housekeeping role of PHB1.

## Peripheral PHB1-specific pools

- Nuclear PHB1 represses E2F and nuclear-receptor transcription. It co-represses
  androgen-receptor signaling with BRG1
  [source: PMID:18487222 "Androgen antagonists induce recruitment of prohibitin and BRG1 to endogenous AR-responsive promoters and induce a physical association between AR and prohibitin and BRG1."] and can recruit HDAC/N-CoR machinery in the RB/E2F arm
  [source: PMID:12466959 "Prohibitin mediated transcriptional repression required histone-deacetylase activity, but unlike Rb, additional co-repressors like N-CoR are also involved."].
- Extracellular PHB1, but not PHB2, binds and activates complement C3:
  [source: PMID:17070910 "PHB1, but not the closely related PHB2, was able to enhance complement activation and induce lysis of sensitized sheep erythrocytes when added with normal serum but not with C3-deficient serum."].
- A peripheral membrane pool is reported in platelets and virus-entry studies. The PAR1
  paper explicitly uses a pre-existing platelet-membrane PHB1 result as the basis for
  studying receptor trafficking:
  [source: PMID:24732013 "In a previous study, we found that PHB localized on the platelet membrane and participated in PAR1-mediated human platelet aggregation, suggesting that PHB likely regulates the signaling of PAR1."].
- Mouse Phb1/Phb2 connect CD86 to B-cell signaling:
  [source: PMID:23241883 "Using a proteomics-based identification approach, we show that the tyrosine-containing transmembrane adaptor proteins prohibitin (Phb)1 and Phb2 bind to CD86."] and CD86-induced Oct-2/IgG1 expression falls after Phb1/2 knockdown or mutation
  of the CD86 cytoplasmic domain. As in the merged PHB2 review, the NF-kappaB branch is
  canonical and `GO:1901224` non-canonical NF-kappaB is modified to the canonical term.

The reciprocal PHB2 review refines the PMID:20959514 and PMID:30021884 bare protein-binding rows to heterodimerization. For PHB1, reciprocal immunoprecipitation in the first study demonstrates association in a complex. The second reports a nuclear crosslinking survey. Neither row supplies the dimer-specific result used for the independent PHB1/PHB2 annotation from PMID:28017329.

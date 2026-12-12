# TAB2 (Q9NYJ8) curation notes

Research done manually (no deep-research provider keys available) with PubMed / Europe PMC
and the cached `publications/` files. `just phylo` was unavailable, so IBA rows were judged
from literature only.

## Identity and domains

- 693 aa adaptor; N-terminal CUE domain (8-51), central coiled-coil/TAK1-binding region,
  C-terminal RanBP2-type (Npl4) zinc finger (NZF, 663-693). Paralog TAB3; one TAB2/3 gene in
  *Drosophila* (Tab2/dTAB2, CG7417).

## Core function: K63-ubiquitin receptor subunit of the TAK1 complex

- Discovery as the TAK1-TRAF6 adaptor in IL-1 signaling: [PMID:10882101 "These results define
  TAB2 as an adaptor linking TAK1 and TRAF6 and as a mediator of TAK1 activation in the IL-1
  signaling pathway."] IL-1 moves TAB2 from a membrane fraction to the cytosol [PMID:10882101
  "IL-1 stimulates translocation of TAB2 from the membrane to the cytosol where it mediates the
  IL-1-dependent association of TAK1 with TRAF6."]
- TRIKA2 = TAK1-TAB1-TAB2 [PMID:11460167 "Here we report the purification and identification
  of TRIKA2, which is composed of TAK1, TAB1 and TAB2"]. Complex forms in cytosol after IRAK-
  dependent translocation [PMID:11518704 "The translocation of TAB2 and TRAF6 is needed to form a
  TRAF6-TAK1-TAB1-TAB2 complex in the cytosol and thus activate TAK1."]
- NZF binds K63 chains [PMID:15327770 "TAB2 and TAB3 are receptors that bind preferentially to
  lysine 63-linked polyubiquitin chains through a highly conserved zinc finger (ZnF) domain."];
  ZnF mutation abolishes TAK1/IKK activation and a heterologous UBD restores it [PMID:15327770
  "replacement of the ZnF domain with a heterologous ubiquitin binding domain restored the ability
  of TAB2 and TAB3 to activate TAK1 and IKK"]; TAB2 binds ubiquitinated RIP after TNF
  [PMID:15327770 "We also show that TAB2 binds to polyubiquitinated RIP following TNFalpha
  stimulation."]
- Unanchored K63 chains activate TAK1 via TAB2 [PMID:19675569 "free Lys 63 polyubiquitin chains,
  which are not conjugated to any target protein, directly activate TAK1 by binding to the
  ubiquitin receptor TAB2"].
- Structures: two-sided recognition of K63 diubiquitin [PMID:19935683 "TAB2 binds adjacent
  ubiquitin moieties via two distinct binding sites"]; [PMID:19927120 "We therefore propose a
  mechanism for the recognition of Lys 63-linked polyubiquitin chains by TAB2 and TAB3 NZF domains
  in which diubiquitin units are specifically recognized by a single NZF domain."]
- K48-K63 branched chains are read by TAB2 [PMID:27746020 "The K48-K63 branched linkage permits
  recognition by TAB2 but protects K63 linkages from CYLD-mediated deubiquitylation, thereby
  amplifying NF-κB signals."]
- Zinc in the NZF is required; EPEC NleE methylates the zinc-coordinating Cys [PMID:22158122
  "Cysteine-methylated TAB2-NZF and TAB3-NZF (truncated proteins only comprising the NZF domain)
  lost the zinc ion as well as the ubiquitin-chain binding activity."]

## Redundancy with TAB3; genetics

- Tab2-/- mice: embryonic lethal (liver apoptosis) but IL-1 signaling intact in MEFs
  [PMID:12556483 "the IL-1-induced activation of NF-kappa B and MAP kinases was not impaired in
  TAB2-deficient embryonic fibroblasts"]; redundancy with TAB3 [PMID:14633987 "These results
  suggest that TAB2 and TAB3 function redundantly as mediators of TAK1 activation in IL-1 and TNF
  signal transduction."]; normal NF-kB in Tab2-/- MEFs also in [PMID:16260493 "TNFR1, IL-1R, TLR3,
  and TLR4-mediated NF-kappaB and AP-1 activation are severely impaired in Tak1(m/m) cells, but
  they are normal in Tab1(-/-) and Tab2(-/-) cells"]. TAK1 is not needed for the alternative
  (non-canonical) NF-kB pathway [PMID:16260493 "TAK1 is not required for NF-kappaB activation
  through the alternative pathway following LT-beta signaling"] -- relevant to the GOA
  non-canonical NF-kB rows, which I treat as mis-termed.
- TRIM60 paper (GOA non-canonical row) measures canonical NF-kB reporter / MAPK readouts
  [PMID:33184450 "resulting in impaired formation of the TRAF6/TAB2/TAK1 complex and downstream
  MAPK and NF-κB pathways"]; no p52/NIK readout found in the cached full text.

## Heart: CHD and cardiomyopathy (haploinsufficiency)

- [PMID:20493459 "a critical, dosage-sensitive role during development was demonstrated by the
  cardiac defects observed upon titrated knockdown of tab2 expression in zebrafish embryos"]
- 6q25.1 deletions / truncating variants: cardiomyopathy, valve disease, short stature,
  hypermobility [PMID:28464518 "individuals with TAB2 deletions are predisposed to developing a
  primary cardiomyopathy with reduced systolic function, even in the absence of CHD"];
  [PMID:34456334 "Our study shows that the phenotype in 6q25.1 deletions is caused by
  haploinsufficiency of TAB2"].
- Mechanism in mouse cardiomyocytes: TAB2 restrains RIPK1-dependent death via TAK1
  [PMID:34990405 "TAB2 critically mediates RIPK1 phosphorylation at Ser321 via a TAK1-dependent
  mechanism, which prevents RIPK1 kinase activation"]. This is mouse; not used for a human NEW
  annotation (anti-necroptotic role is downstream of the TAK1 relay).

## Autophagy (TAK1-independent/Beclin 1)

- [PMID:22081109 "overexpression of TAB2 and TAB3 suppresses, while their depletion triggers,
  autophagy"]; [PMID:21976705 "These results suggest that TAB2 and TAB3 negatively regulate
  autophagy independently of TAK1 activity."] Kept as non-core.

## Negative regulators of TAB2 (TAB2 as substrate)

- RBCK1 [PMID:17449468 "RBCK1 physically interacts with TAB2/3 and facilitates degradation of
  TAB2/3 through a proteasome-dependent process"]; TRIM38 lysosomal degradation [PMID:24434549
  "TRIM38 constitutively interacted with critical components TGF-β-activated kinase 1
  (TAK1)-binding protein 2/3 (TAB2/3) and promoted lysosome-dependent degradation of TAB2/3"];
  RNF99 K48 ubiquitination at K611 [PMID:36681779]; miR-155 [PMID:19193853 "We further
  demonstrate that miR-155 directly controls the level of TAB2, an important signal transduction
  molecule."]. The endosome/lysosome membrane locations derive from this degradation route.

## Annotation decisions (summary)

- Bare protein-binding IPI rows: REMOVE except TRAF6 (MODIFY to ubiquitin protein ligase binding).
- membrane rows: TOO_GENERAL; cytoplasm IDA 10882101: MODIFY to cytosol (fractionation into the
  cytosol); cytoplasm IDA 36681779 KEEP_AS_NON_CORE.
- non-canonical NF-kB: IDA MODIFY laterally to positive regulation of canonical NF-kB; ARBA IEA
  REMOVE (TAK1 complex not required for the alternative pathway).
- molecular adaptor activity: MODIFY to signaling adaptor activity.
- NEW: part_of GO:0097076 TGF-beta activated kinase 1 complex (TRIKA2 purification).

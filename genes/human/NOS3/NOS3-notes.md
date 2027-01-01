# NOS3 review notes

Seed: NOS3, a reviewed human Swiss-Prot nitric-oxide synthase in PANTHER
PTHR43410.

`just deep-research-claude-code human NOS1` failed before a NOS1 provider file
could be written because the only configured deep-research provider in this
runtime was not logged in. The same provider/session limitation applied to the
NOS family, so no provider-style deep-research file was created for NOS3. The
review used the fetched UniProt record, GOA-seeded publication caches, Reactome
records, the cached PTHR43410 family review, and
`interpro/panther/PTHR43410/PTHR43410-paint.tsv`.

`just paint-losses human NOS3` reported that P29474 is not a leaf of the cached
PTHR43410 tree and therefore losses could not be checked at the leaf level; no
IRD or IKR loss was reported for the NOS3 lineage.

Main curation decisions:

- Keep nitric-oxide synthase activity, the L-arginine-to-NO process and all
  catalytic cofactor-binding rows as the NOS3 core.
- Keep Golgi, Golgi-membrane, caveola and plasma-membrane rows because eNOS
  lipidation and trafficking place its main endothelial activity at these
  compartments.
- Keep vasodilation, blood-pressure, angiogenesis and aortic-valve rows as
  eNOS-specific vascular signaling, but keep developmental and endothelial-cell
  migration rows non-core where they reflect one tissue context or downstream NO
  signaling.
- Mark uncoupled superoxide production as over-annotated rather than a normal
  evolved NOS3 activity, and remove every bare `GO:0005515` row under the
  project protein-binding policy while preserving each high-throughput
  interaction row separately.
- Remove `GO:0019430 removal of superoxide radicals` because the cited BH4
  recycling paper reports eNOS uncoupling with increased eNOS-dependent
  superoxide and reduced NO production, the reverse of superoxide radical
  removal [PMID:19666465].
- Remove the legacy cadmium-binding row because the cited NOS-III mutagenesis
  paper establishes Cys-99 involvement in tetrahydrobiopterin binding and heme
  retention, not cadmium as a NOS3 cofactor [PMID:7488039].
- A second review pass kept the pulmonary-valve and endocardial-cushion rows as
  non-core mouse-orthology developmental phenotypes instead of rejecting them
  with the human aortic-valve Notch1/NOS3 paper. It also changed the parent
  `GO:0008217 regulation of blood pressure` row to TOO_GENERAL because the
  accepted `GO:0045776 negative regulation of blood pressure` child captures the
  vascular-tone direction more precisely.
- The legacy cadmium-binding row was changed to MODIFY toward `GO:0008270 zinc
  ion binding`, the obsolete tetrahydrobiopterin-metabolism row was removed, and
  the scaffold protein binding row was kept because UniProt records NOS3
  interactions with NOSIP, NOSTRIN and HSP90AB1.

## Endothelial response to fluid shear stress

The original study links Akt-dependent activation of eNOS to NO output in endothelial cells. Its cached abstract resolves the cellular scale and leaves the flow pattern and any change in NOS3 abundance unspecified. The IEP code belongs to the imported row. [source: PMID:10376603 "Here we demonstrate that the serine/threonine protein kinase Akt/PKB mediates the activation of eNOS, leading to increased NO production."] [source: PMID:10376603 "Inhibition of the phosphatidylinositol-3-OH kinase/Akt pathway or mutation of the Akt site on eNOS protein (at serine 1177) attenuates the serine phosphorylation and prevents the activation of eNOS."]

Jin et al. place NOS3 downstream of the endothelial force sensor PIEZO1. [source: PMID:34499618 "In human endothelial cells, we demonstrated that protein kinase N2 (PKN2), which is activated by flow through the mechanosensitive cation channel Piezo1 and Gq/G11-mediated signaling, as well as by Ca2+ and phosphoinositide-dependent protein kinase 1 (PDK1), plays a pivotal role in this process."] The enzyme supplies NO through two distinguishable phosphorylation routes in human cells. [source: PMID:34499618 "PKN2-mediated eNOS phosphorylation at serine 1177 involved the phosphorylation of AKT synergistically with mTORC2-mediated AKT phosphorylation, whereas active PKN2 directly phosphorylated human eNOS at serine 1179."] [source: PMID:34499618 "Active PKN2 promoted the phosphorylation of human eNOS at serine 1177 and at a newly identified site, serine 1179. These phosphorylation events additively led to increased eNOS activity."] The curated positions refer to human P29474 (sequence version 4). Both residues match the displayed sequence. The cellular response is represented on the existing shear-stress row.

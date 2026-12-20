# FLOT2 manual review notes

Deep research generation was not available for this checkout; the FLOT2 calls below were made from cached UniProt, GOA, PAINT and publication records.

FLOT2 is the human flotillin-2/reggie-1 paralog. It is a lipid-modified peripheral membrane scaffold that works with FLOT1 in heterooligomeric flotillin complexes at membrane rafts, caveola-like membranes, endosomes, cell-cell junctions and T-cell uropod caps.

PMID:24612608 supports a FLOT1/FLOT2 role in BACE1 endosomal sorting and BACE1 stabilization. It does not support direct FLOT2 protease binding, because it shows that flotillin-1 directly binds the BACE1 dileucine motif whereas FLOT2 binding is mainly mediated by FLOT1.

PMID:21696602 supports chemokine-triggered flotillin caps at T-lymphocyte uropods, FLOT1/FLOT2 co-assembly in those caps and a requirement for membrane-bound FLOT2 in T-cell polarization and recruitment of endogenous FLOT1 and PSGL-1. PMID:21119006 directly supports a specialized human macrophage role for FLOT2 in podosomal matrix degradation: the paper defines reggie-1 as flotillin-2/FLOT2, and single reggie-1 knockdown significantly increased the low-matrix-degradation cell fraction. PMID:24046456 supports FLOT1/FLOT2 localization at cadherin-dependent cell-cell junctions and a role for flotillin knockdown in cadherin recruitment and adherens-junction organization; that paper perturbs plural flotillins, and FLOT2 loss destabilizes FLOT1, so I left a FLOT2-specific GO:0034332 row as a suggested question rather than proposing it as NEW.

PMID:23983584 directly supports the negated apical plasma membrane rows: the paper localizes flotillins to the basolateral membrane and subapical vesicles of human enterocytes, but not to the apical membrane.

The PMID:25105415 cache localizes FLOT2 in neonatal human muscle-cell vesicles but reports the expression decrease during differentiation in chick primary myogenic cultures, leaving the human GO:0045661 regulation of myoblast differentiation rows over-annotated.

Manual review found no direct human FLOT2 evidence for acrosomal membrane, dendrite cytoplasm, anterograde dendritic transport, glutamatergic synapse or postsynaptic membrane neurotransmitter-receptor regulation.

The old ESA PMID:8051082 cell-adhesion and epidermis-development rows were left UNDECIDED because the cached abstract suggests an epidermal adhesion role from expression but does not directly assay FLOT2 cell adhesion or epidermis development. The PMID:24046456 lamellipodium row was left UNDECIDED because the cached abstract supports cell-cell junctions and cortical F-actin but not lamellipodia. The PMID:23319823 NF-kappaB row was left UNDECIDED because the cached abstract links both flotillins to NF-kappaB hyperactivation in ESCC without exposing row-specific FLOT2 loss-of-function evidence.

The PMID:19056867 and PMID:20458337 high-throughput extracellular-exosome caches do not expose row-specific FLOT2 peptide tables, but full-text PMID:23533145 verifies FLOT1/FLOT2 in enriched exosome samples, so all three GO:0070062 rows were kept as non-core. The PMID:21423176 focal-adhesion row exposes FLOT1/FLOT2-specific evidence and was kept as non-core. The FLOT2 GO:0030139 endocytic-vesicle row was left UNDECIDED because UniProt places FLOT2 at endosomes and caveolae from PMID:20682791, but the cached Ecm29 proteasome paper does not expose row-specific FLOT2 evidence for the narrower endocytic-vesicle compartment.

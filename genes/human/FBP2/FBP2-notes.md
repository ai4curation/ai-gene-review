# FBP2 review notes

## Scope

FBP2 is the only unreviewed human member of PANTHER:PTHR11556 on current
`origin/main`; FBP1 already has a completed human review. The PANTHER family is
small for human but broader across kingdoms, because plant chloroplastic
sedoheptulose-1,7-bisphosphatases and bacterial FBPases sit beside animal class
I FBPases.

`just fetch-gene human FBP2` produced 33 GOA rows, so the GOA file is not a
header-only failed fetch.

## Evidence notes

- UniProt's reviewed record lists FBP2 as EC 3.1.3.11 and summarizes the core
  reaction as hydrolysis of fructose 1,6-bisphosphate to fructose 6-phosphate in
  the presence of divalent cations.
- Tillmann and Eschrich cloned the human muscle FBPase cDNA and reported active
  recombinant enzyme from `E. coli` extracts [PMID:9678974].
- The muscle isozyme is distinguished from FBP1 by very high AMP sensitivity and
  Ca2+ inhibition; mutational and structural work maps those properties to the
  N terminus, the 52-72 loop, Glu69, and the AMP-binding pocket
  [PMID:16213487; PMID:17350621; PMID:18214967; PMID:22120740; PMID:24086250].
- Human skeletal muscle immunohistochemistry placed FBPase on both sides of the
  Z line and a co-sedimentation assay supported alpha-actinin binding
  [PMID:12507293]. This directly supports the Z-disc row but not the broader
  UniProt similarity-projected `Cell junction` row.
- The nuclear IEA row has direct support from a muscle-FBPase nuclear targeting
  study, which showed that the KKKGK motif is required for nuclear accumulation
  [PMID:19626708]. The leukodystrophy paper also found cytoplasmic and nuclear
  wild-type FBP2 staining in fibroblasts [PMID:33977262].
- Reactome annotates both human FBPase isoforms to the cytosolic FBPase
  tetramer event in gluconeogenesis. This is chemically correct for FBP2, but
  FBP2 is the muscle isozyme and is described in the literature as contributing
  to glyconeogenesis/glycogen synthesis rather than the liver/kidney
  glucose-export pathway that is core for FBP1.

## Annotation decisions

- The three GO:0042132 rows and the cytosol rows were accepted.
- GO:0016791 and GO:0042578 were refined to GO:0042132 because their own
  InterPro signatures are FBPase-specific.
- GO:0005737 cytoplasm and GO:0005975 carbohydrate metabolic process were marked
  `TOO_GENERAL`; each has a more precise assertion elsewhere in the same review.
- GO:0006000 fructose metabolic process and GO:0006094 gluconeogenesis were kept
  as non-core because they capture the FBPase substrate/pathway context but are
  not the core muscle FBP2 function.
- GO:0030018 Z disc, GO:0005634 nucleus, and GO:0070062 extracellular exosome
  were kept as non-core locations.
- The UniProt anchoring-junction mapping was marked over-annotated because it
  rests on a similarity-based cell-junction statement, while direct human
  evidence supports the Z line.
- The ten bare GO:0005515 IPI rows were removed under the protein-binding
  policy. The three GO:0042802 self-interaction rows were kept as non-core
  because FBPase enzymes are homotetramers.
- Curated UniProt SUBUNIT evidence supports two informative binding activities
  behind the uninformative protein-binding rows: ALDOA/enzyme binding that
  desensitizes muscle FBPase to AMP and Ca2+ inhibition, and alpha-actinin
  binding that anchors the Z-disc pool.
- PMID:33977262 reports defective mitochondrial colocalization and mitochondrial
  dysfunction for the leukodystrophy-linked V115M-FBP2 variant in patient
  fibroblasts. The paper justifies an open question about endogenous wild-type
  FBP2 mitochondrial association but not a new mitochondrion row.

No production GO-CAM or multi-part module was added: the only human family
members are the FBPase isozymes FBP1 and FBP2.

# hmgB (HVO_2419, D4GWR6) - Haloferax volcanii HMG-CoA synthase

## Identity check

- Stub `id: D4GWR6` (HMGCS_HALVD), gene `hmgB`, ordered locus HVO_2419, NCBITaxon:309800.
  445 aa, PE 1, Swiss-Prot. PANTHER PTHR43323:SF2, Pfam PF01154 + PF08540 (HMG-CoA synthase
  N- and C-terminal domains), NCBIfam NF041302 (IPR053544 "HMG-CoA Synthase-like", built on
  this very protein: the InterPro entry's only literature reference is PMID:23794621).
- No IBA rows, so `just phylo` wrote nothing. H. volcanii is not a PANTHER 19 reference genome;
  the GO_REF:0000120 rows name PTN000933848, which in the PANTHER 19 tree is the leaf of
  H. salinarum VNG_1615G inside the Euryarchaeota node PTN000933846 (METAC, METJA, HALSA, THEKO)
  under the Archaea node PTN000222503. The family's only IBD node for GO:0004421 and GO:0006084
  is PTN000222418 at Archaea-Eukaryota, reached from the archaeal clade through a
  HORIZONTAL_TRANSFER node (PTN005157355), so the archaeal members are inside the clade the
  family-level activity was placed on.
- No deep-research provider file (no provider keys in this campaign); this file records the
  manual literature search.

## Literature search (2026-12-19)

Europe PMC queries:
- `(HVO_2583 OR "HMG-CoA reductase" OR "hydroxymethylglutaryl") AND (Haloferax OR "Halobacterium
  volcanii")` -> the only primary paper on this protein is PMID:23794621 (expression,
  purification, kinetics, hymeglusin inhibition).
- `("HMG-CoA reductase" OR ...) AND (archaeon OR archaea ...)`, `jannaschii AND ("HMG-CoA" OR
  mevalonate)` -> PMID:29531083 (archaeal thiolase/DUF35/HMG-CoA synthase complex),
  PMID:38674651 (archaeal pathway variants), PMID:24327557, PMID:24375100, PMID:30224495.
- No structure, no mutagenesis and no in vivo genetics for HVO_2419 itself.

## What the papers show

- First characterised archaeal HMG-CoA synthase, as an isolated, catalytically competent
  recombinant protein in high salt [source: PMID:23794621 "Kinetic characterization indicates that, under optimal assay conditions, which include 4 M KCl, the enzyme exhibits catalytic efficiency and substrate saturation at metabolite levels comparable to those reported for the enzyme from nonhalophilic organisms."]. UniProt records Km 50 uM for acetyl-CoA, 1.4 uM for
  acetoacetyl-CoA, kcat 4.6 per second, pH optimum 8.5, temperature optimum 45 C
  (all ECO:0000269 to this paper).
- Unlike the bacterial and eukaryotic enzymes it is not feedback-inhibited by acetoacetyl-CoA
  [source: PMID:23794621 "This enzyme is unique in that it is the first hydroxymethylglutaryl CoA synthase that is insensitive to feedback substrate inhibition by acetoacetyl-CoA."].
- The pathway is essential in vivo, shown pharmacologically
  [source: PMID:23794621 "In in vivo experiments, hymeglusin blocks the propagation of H. volcanii cells, indicating the critical role that the mevalonate pathway plays in isoprenoid biosynthesis by these archaea."].
- Alone or in a complex? In the methanogen Methanothermococcus thermolithotrophicus the HMG-CoA
  synthase is natively isolated in a 380 kDa complex with acetoacetyl-CoA thiolase and a DUF35
  protein that holds the two together and fuses their CoA-binding sites
  [source: PMID:29531083 "The 380-kDa crystal structure revealed that both enzymes are held together by a third protein (DUF35) with so-far-unknown function."], and the authors state the arrangement is
  general [source: PMID:29531083 "The tripartite complex is found in almost all archaeal genomes and in some bacterial ones."]. For H. volcanii there is no such evidence: the recombinant enzyme works
  on its own, and the gene-neighbourhood check in `hmgB-bioinformatics/` finds no thiolase or
  DUF35 gene near HVO_2419, while in S. solfataricus (SSO0531-SSO0535) and M. jannaschii
  (MJ1546/MJ1549/MJ1552) they are clustered. The two H. volcanii PF01796/DUF35 proteins pair with
  thiolases elsewhere (HVO_0834/HVO_0835, HVO_1024/HVO_1025), the haloarchaeal beta-ketothiolase
  arrangement linked to polyhydroxyalkanoate metabolism. This is suggestive, not decisive, so the
  review annotates `enables` (not `contributes_to`) on the measured activity of the isolated
  enzyme and records the complex question as a knowledge gap.
- Pathway context: haloarchaea use mevalonate as the sole route to isoprenoids
  [source: PMID:16969709 "HMGR is a key enzyme in the mevalonate pathway of isoprenoid biosynthesis, the sole route in haloarchaea for lipid and carotenoid production."], and H. volcanii reaches
  isopentenyl diphosphate through phosphomevalonate decarboxylase HVO_1412 and isopentenyl
  phosphate kinase HVO_2762 (PMID:24375100, reviewed here as genes/HALVD/mvaD).

## Decisions

- GO:0004421 IEA: ACCEPT, core (measured reaction of the purified enzyme, EC 2.3.3.10,
  RHEA:10188; catalytic Cys120 present).
- GO:0006084 acetyl-CoA metabolic process IEA: KEEP_AS_NON_CORE, as in all five sibling HMGCS
  reviews (human HMGCS1, yeast ERG13, S. pombe hcs1, C. albicans ERG13, A. fumigatus erg13A):
  acetyl-CoA is a substrate, which is a true but substrate-level view of the same reaction.
- GO:0016746 acyltransferase activity IEA (IPR016039 thiolase-like structural superfamily):
  TOO_GENERAL. The superfamily spans thiolases, chalcone synthases and ketoacyl-ACP synthases,
  so the row's own evidence cannot select the HMG-CoA synthase reaction; the accepted GO:0004421
  entails it.
- GO:0019287 NEW (IDA, PMID:23794621). Not in GOA for this protein. Participation test: the
  enzyme itself catalyses step 2 of 3 from acetyl-CoA to mevalonate (UniProt PATHWAY), so it does
  part of the work. Comparator check by QuickGO on the term id: the archaeal HMG-CoA synthases
  MJ1546 (Q58941) and SSO0535 (Q9UWU0) carry GO:0019287 (IEA, GO_REF:0000104), as do human
  HMGCS1, A. thaliana HMG1 (IDA) and S. pombe hmg1 (IMP), so the query returns positives and the
  absence on this protein is a gap rather than a convention.

## Gaps

- Whether the H. volcanii enzyme works in a thiolase/DUF35 complex, as in methanogens, is open
  (recorded as a knowledge gap).
- Which thiolase supplies its acetoacetyl-CoA in vivo is unknown: the organism has four
  thiolase-fold acetyl-CoA C-acetyltransferases (acaB1-acaB4), none characterised for this role.

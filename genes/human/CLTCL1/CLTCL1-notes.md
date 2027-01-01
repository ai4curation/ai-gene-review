# CLTCL1 notes

## 2026-12-05 review

The human reviewed PTHR10292 members are CLHC1 (`Q8NHS4`, SF11), CLTCL1
(`P53675`, SF6), and CLTC (`Q00610`, SF7). CLHC1 and CLTC already have complete
gene reviews on `origin/main`; CLTCL1 was the unreviewed Swiss-Prot member in
the family.

`just deep-research-falcon human CLTCL1 --fallback perplexity-lite` did not
produce a provider deep-research file in this checkout: the Falcon path failed
because `agentapi` is not installed and the command reported that the only
available deep-research provider was `claude_code`. No manual text has been
written under a provider-labelled `-deep-research-*.md` filename.

The GOA seed is real, not header-only: `just fetch-gene human CLTCL1` produced
58 annotation rows. All rows were kept as separate `existing_annotations`
entries, including the Reactome cytosol rows and the protein-binding rows that
share GO ids but differ by reference or WITH/FROM partner.

## CHC22 function

CLTCL1 encodes CHC22, the vertebrate clathrin heavy-chain isoform that is most
abundant in skeletal muscle and specializes in GLUT4 storage-compartment
traffic. Vassilopoulos et al. tied endogenous CHC22 to the formation of
insulin-responsive GLUT4 compartments in human muscle and adipocytes
[source: PMID:19478182 "We found a role for CHC22 in the formation of insulin-responsive GLUT4 compartments in human muscle and adipocytes."]. Esk et
al. showed that endogenous CHC22 acts independently of CHC17, contributes to
retrograde transport of select cargo from endosomes to the TGN, and is required
for GLUT4 targeting in muscle cells [source: PMID:20065094 "CHC22 was required for retrograde trafficking of certain cargo molecules from endosomes to the trans-Golgi network (TGN), defining a novel endosomal-sorting step distinguishable from that mediated by CHC17 and retromer."]. Greig et al. then
defined a second, Golgi-bypass route in which CHC22 is recruited to ERGIC
membranes by p115 and SNX5/SNX6 to route GLUT4 to the GSC [source: PMID:39160272 "CHC22, expressed most highly in skeletal muscle, shuttles the glucose transporter GLUT4 from the ERGIC (endoplasmic-reticulum-to-Golgi intermediate compartment) directly to an intracellular GLUT4 storage compartment (GSC)"].

The canonical CHC17 terms need to be separated from CHC22's endogenous role.
Hood and Royle expressed GFP-tagged full-length CHC22 in HEK293 cells depleted
of CHC17 and found that the transfected CHC22 construct can rescue transferrin
uptake, AP2-dependent endocytosis, mitotic spindle binding, and clathrin light
chain binding [source: PMID:19509056 "We found that CHC17-FL and CHC22-FL were able to fully rescue normal mitosis in CHC17-depleted cells"] [source: PMID:19509056 "we detected specific co-IP of GFP-CHC22-FL with clathrin light chains"]. Esk et
al. resolved this apparent conflict by studying endogenous CHC22 and showing
that normal CHC22 abundance does not measurably drive plasma-membrane
endocytosis, AP2 localization, CLC association, or spindle localization
[source: PMID:20065094 "CHC22 was not observed at the plasma membrane, even in the absence of CHC17, and depletion of CHC22 had no effect on endocytosis of transferrin by HeLa cells"] [source: PMID:20065094 "we did not detect CHC22 by antibody staining on spindles in either control cells or cells depleted of CHC17"]. The 19509056 rows are therefore real observations under
overexpression/CHC17-depletion conditions, but they overstate the endogenous
core role of CLTCL1.

The 17 Reactome cytosol rows all come from canonical plasma-membrane
clathrin-mediated endocytosis events that include CLTCL1. Greig et al. state
the isoform distinction directly [source: PMID:39160272 "CHC22 does not bind AP2, nor functions at the plasma membrane in receptor-mediated endocytosis"], so the
Reactome participant mapping is treated as canonical-CHC17 over-propagation
rather than a supported CHC22 cytosol localization.

## PTHR10292 tree receipt

The cached PANTHER 19.0 tree at `.cache/panther_trees/19.0/PTHR10292.json.gz`
was parsed on 2026-12-05. In the `under` descendant map:

- `PTN000816052` contains 22 leaves, all in SF11, and is the CLHC1 clade that
  already carries IRD rows in `PTHR10292-paint.tsv`.
- `PTN002568807` contains 15 leaves, all in SF6, including the human CLTCL1
  leaf `PTN002469807`.
- `PTN002568816` contains 21 leaves, all in SF7, including the human CLTC leaf
  `PTN002469808`.
- `PTN000816063` contains 56 leaves spanning SF1, SF6, and SF7; this is the
  clathrin-heavy-chain node whose GO:0045334 IBD descends to both canonical
  CLTC and specialized CLTCL1.

Those node ids were read from the cached tree only; no shared PANTHER cache file
was regenerated for this review.

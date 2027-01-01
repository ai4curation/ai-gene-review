# nrp1a (zebrafish neuropilin-1a, Q8QFX6) — review notes

## Scope and search

Reviewed the Swiss-Prot entry Q8QFX6 (gene `nrp1a`, *Danio rerio*, taxon 7955) against its
GOA file (28 rows) on 2026-12. No provider deep-research file exists for this gene and none
could be generated (no provider access in this environment), so the literature below is my
own reading, recorded with inline provenance. Searches: the two cited primary papers in the
GOA (PMID:12142468, PMID:26051942), the UniProt record, the PANTHER phylogeny
(`nrp1a-phylo.yaml`), and the merged human reviews `genes/human/NRP1` and `genes/human/NRP2`
as the precedent for the GO:0005021 rows. Mammalian neuropilin-1 functional papers
(PMID:10520994, PMID:23104057, PMID:16540575, PMID:24863063) were used only to ground
family-level (IBA/IEA) claims, with the reason stating the function is inherited.

**PMID:12142468 (Lee et al. 2002) is abstract-only in our cache.** The bgpt free tier was
exhausted and Europe PMC / PNAS / BioC did not return the full text. All quotes from it are
from the abstract; the IDA GO:0005021 and GO:0048010 rows and the IMP GO:0045765 row rest on
what the abstract states, and the source-defect confidence is set accordingly (PROBABLE, not
CONFIRMED).

## The protein

Q8QFX6 is a 923-aa single-pass type I membrane glycoprotein: signal peptide, an ectodomain
of two CUB (a1/a2), two F5/8 type C (b1/b2) and one MAM domain, a single transmembrane helix
and a short cytoplasmic tail ending in the class-conserved C-terminal motif. It has **no
kinase or other catalytic domain** — the central fact for the GO:0005021 rows below.

## ZFIN TrEMBL duplication (not covered here)

The IDA GO:0005021 annotation from PMID:12142468 on this Swiss-Prot entry is assigned by UniProt.
ZFIN makes the same annotation from the same paper on eight TrEMBL `nrp1a` isoform accessions:
A0AC58IPN6, A0AC58IPN7, A0AC58IPN8, A0AC58IPN9, A0AC58IPP0, A0AC58IPP1, A0AC58IPP2 and
Q1RLY9 (confirmed in QuickGO). **This review covers only the Swiss-Prot entry Q8QFX6.** The
GO:0005021 correction requested below (to GO:0015026 / GO:0038085) applies equally to those
eight accessions; whoever actions the UniProt/ZFIN request should apply it to all nine.

## GO:0005021 (VEGF receptor activity) — the three rows

`GO:0005021` is_a `GO:0004714` transmembrane receptor protein tyrosine kinase activity
(checked in the local GO ontology). Annotating nrp1a to it therefore asserts receptor
tyrosine kinase activity, which a kinase-less co-receptor cannot have — the same GO
maintainer position (go-ontology 33056) and the same resolution used in the merged human
NRP1/NRP2 reviews: MODIFY to `GO:0015026` coreceptor activity and/or `GO:0038085` VEGF
binding, each supported by the row's own evidence.

- **IDA, PMID:12142468 (row 5).** Lee et al. show overexpressed zNrp1 is "a functional
  receptor for human VEGF(165)" [PMID:12142468 abstract] and that a "VEGF receptor-2 kinase
  inhibitor had a similar intersegmental vessel defect" to nrp1 knockdown — i.e. the VEGF
  response runs through the VEGFR-2 (kdrl) kinase, with Nrp1a as the non-catalytic
  co-receptor, not the kinase. MODIFY to GO:0015026 + GO:0038085; source defect WRONG_TERM
  on UNIPROT, REPOINT, PROBABLE (rests on the abstract only).
- **IBA, GO_REF:0000033 (row 4).** From PAINT node PTN002929610 (Euteleostomi neuropilin-1
  clade). nrp1a is itself a seed of this node and inside the seed clade, so the co-receptor
  biology transfers cleanly — the defect is in the term's granularity, not the propagation.
  MODIFY to GO:0015026 + GO:0038085; propagation_review TERM_SCOPING_PROBLEM /
  GRANULARITY_MISMATCH.
- **IEA, GO_REF:0000002 InterPro2GO (row 6).** Mapped from the Neuropilin family signature
  IPR014648, which correctly places nrp1a in the family but maps to the kinase-entailing
  term. MODIFY to GO:0015026 + GO:0038085; InterPro source defect, CHECK, PROBABLE (same as
  on human NRP1).

GO:0038085 VEGF binding is already asserted independently on nrp1a (IBA, row 19), so it is a
second replacement term as well as an accepted core function.

## Other decisions (summary)

- Core MF accepted: GO:0038085 VEGF binding (IBA), GO:0017154 semaphorin receptor activity
  (IBA + IEA). Core BP accepted: GO:0048010 VEGF receptor signaling (IDA + IBA), GO:0045765
  regulation of angiogenesis (IMP), GO:0001525 angiogenesis (IEA), GO:0002040 sprouting
  angiogenesis (IBA), GO:0010595 positive regulation of endothelial cell migration (IBA),
  GO:0051491 positive regulation of filopodium assembly (IBA + IGI), GO:0090050 (IGI),
  GO:0030947 regulation of VEGFR signaling (IBA), GO:0007411 axon guidance (IBA + IEA),
  GO:0071526 semaphorin-plexin signaling (IEA). Core CC accepted: GO:0005886 plasma membrane
  (IBA).
- GO:0051491 IGI and GO:0090050 IGI (PMID:26051942, Fantin et al.): the IGI partner is the
  paralog nrp1b (Q6T870). Fantin et al. show nrp1a/nrp1b are redundantly required for
  intersegmental vessel sprouting and tip-cell filopodia in zebrafish. ACCEPT (filopodium
  assembly) and ACCEPT (sprouting migration) as core endothelial outputs.
- KEEP_AS_NON_CORE: GO:0001570 vasculogenesis, GO:0001755 neural crest cell migration,
  GO:0030424 axon, GO:0005925 focal adhesion, GO:0038084 VEGF
  signaling pathway (not TOO_GENERAL: GO:0048010 is a sibling under GO:0007167, so it does not
  entail GO:0038084) — all real
  neuropilin-1 contexts (several propagated from mammalian experiments in the clade) that are
  peripheral to the gene's core VEGF/semaphorin co-receptor function. No zebrafish paper in
  the GOA tests the wounding, neural-crest or focal-adhesion rows directly.
- TOO_GENERAL: GO:0016020 membrane (plasma membrane is asserted), GO:0120035 regulation of plasma-membrane-bounded cell projection organization (GO:0051491
  filopodium assembly is a descendant and is accepted).

## Open questions

- Full text of Lee et al. 2002 was not available; the IDA/IMP rows and the GO:0005021
  correction would be CONFIRMED rather than PROBABLE if the full text confirms the abstract.
- nrp1a vs nrp1b sub-functionalisation: Fantin et al. show redundancy in trunk ISV
  angiogenesis; the distinct developmental roles of the two co-orthologs (and whether either
  carries a non-redundant semaphorin/axon-guidance role) are not settled by the cited papers.

## Follow-up revisions (2026-12-11)

Carried from the optional suggestions on the approving review of ai4curation/ai-gene-review#8132.

- The ZFIN half of the GO:0005021 request now has its own `source_defects` entry with
  `resource: ZFIN` (record ZFIN:ZDB-GENE-030519-2), so `just export-source-defects` routes it to
  ZFIN. QuickGO, queried 2026-12-11 with geneProductId=A0AC58IPN6,...,Q1RLY9 and
  goId=GO:0005021, returned one ZFIN IDA row from PMID:12142468 (dated 2010-04-27) on each of
  the eight TrEMBL accessions listed above, next to the InterPro2GO / ARBA IEA rows.
- The GO:0001755 and GO:0009611 IBA rows are rows where nrp1a is itself a seed. The ZFIN
  grounding, from the same QuickGO query on A0AC58IPN6: GO:0001755 neural crest cell migration,
  IMP, PMID:16860789 (Sato et al. 2006, nrp1a morpholino); GO:0060055 angiogenesis involved in
  wound healing (a GO:0009611 descendant), IMP, PMID:31167777 (Lowe et al. 2019, nrp1a knockout
  in heart regeneration). Both abstracts are now cached and quoted on those rows. In the Sato
  abstract nrp1a is expressed in lateral plate mesoderm, not in the crest, and the crest
  migrating towards it is proposed rather than shown [source: PMID:16860789 "We propose that a population of sema3D-dependent neural crest cells follow a novel migratory pathway, perhaps toward nrp1A-expressing LPM"]. Both roles are non-core. GO:0001755 stays KEEP_AS_NON_CORE. Following
  review on PR 8185, GO:0009611 is MODIFY to GO:0060055 angiogenesis involved in wound healing:
  that descendant is what ZFIN asserts on nrp1a, and the knockout result quoted on the row supports
  it [source: PMID:31167777 "The regenerating hearts of nrp1a mutants were less vascularized"]. The two
  papers are now also declared in `references` with a `reference_review`.
- The GO:0017154 IBA row now quotes the `/note="CUB 1"` and `/note="CUB 2"` lines with their
  DOMAIN coordinates.

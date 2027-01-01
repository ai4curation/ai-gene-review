# six1a notes (DANRE, UniProtKB:Q6DHF9, ZFIN:ZDB-GENE-040718-155)

## 2026-12-13 session log

- Source files were prepared before this session: `six1a-uniprot.txt` from the EBI Proteins API
  (rest.uniprot.org is blocked here), `six1a-goa.tsv` from QuickGO via the repo's fetch_goa_data,
  and a stub review seeded with all 20 GOA rows. fetch-gene was not re-run.
- No deep-research file exists; literature work was done by hand from the cached GOA/UniProt
  papers plus Europe PMC REST searches: `six1a AND zebrafish` (38 hits);
  `"six1a" AND (danio OR zebrafish) AND (mutant OR crispr OR morphant)` (27 hits);
  `(six1a OR six1b) AND zebrafish AND (ear OR "lateral line" OR neuromast)` (25 hits).
  Most hits mention six1a only as a marker or are about mammalian SIX1.
- Newly cached: PMID:31023879 (Talbot 2019, abstract only; Europe PMC fullTextXML returned
  HTTP 500), PMID:37267426 (Wurmser 2023, mouse; not used in the review).
- Full text in cache: PMID:21745464 (Bricaud and Collazo 2011), PMID:24634509 (O'Brien 2014).
  Abstract only: PMID:18789916 (Bessarab 2008), PMID:23444384 (Nord 2013), PMID:17035528
  (Bricaud and Collazo 2006, cited here only for naming).
- Not run here: `just phylo` (PANTHER data host blocked) and the `--terms` ontology check. GO ids
  authored in core_functions were checked live in QuickGO (all current, none obsolete).

## Paralog nomenclature (the central issue for this gene)

Zebrafish has two SIX1 co-orthologues and their names were swapped between papers.

| ZFIN symbol | UniProt | Earlier names | Start of protein |
|---|---|---|---|
| six1a | Q6DHF9 (this gene), Chr 13 | "six1b" in Bessarab 2008 | MSILPSFGFT |
| six1b | Q6NZ04 | "six1" (Bricaud 2006), "six1a" (Bessarab 2008, Bricaud 2011, Lin 2009) | MSMLPSFGFT |

- Bessarab named the old six1 as six1a and the newly identified paralogue six1b
  [source: PMID:18789916 "six1a (known earlier as six1) and six1b identified in this study"].
- UniProt records the swap on this entry
  [source: file:DANRE/six1a/six1a-uniprot.txt "This gene is called six1a by ZFIN, but has also been described as six1b"].
- O'Brien 2014 uses ZFIN names and says so
  [source: PMID:24634509 "there are two SIX1 orthologs in zebrafish, six1a and six1b (that latter of which was formerly known as six1a"].
  Their six1a CDS primer starts ATGTCAATCTTGCCCTCG (M-S-I-L-P-S), which matches Q6DHF9, not
  Q6NZ04 (M-S-M-L-P-S) [PMID:24634509; not found word for word in our copy: ATGTCAATCTTGCCCTCGTT]; their six1a MO is
  [source: PMID:24634509 "six1a MO (5′-CAAGATTGACATGGCTCCCCTATGC-3′)"], whose reverse complement covers the
  same start codon.
- Nord 2013 uses ZFIN names (UniProt six1b caution: "called six1b by ZFIN and in PubMed:23444384").

### Bricaud and Collazo 2011 (PMID:21745464) is about six1b (Q6NZ04), not this gene

Three independent lines, all read in the full text:

1. The paper's methods give the second eh1 motif as residues 73-83
   [source: PMID:21745464 "The two Gro-binding sites (6-SFGFTQEQVACV-17 and 73-HQFSPHNHPKL-83)"].
   Q6DHF9 residues 73-83 are YQFSTHNHPKM; Q6NZ04 residues 73-83 are HQFSPHNHPKL (exact match).
   The first motif (6-17) and residues R110, Y129, E133 are shared by both paralogues, so the
   second motif is the discriminating one, and it matches six1b at all three differing positions.
2. The authors equate their Six1a with the earlier "Six1"
   [source: PMID:21745464 "We recently demonstrated that the transcription factor Six1a (formerly named Six1 (Bessarab et al., 2008)) plays a pivotal role"];
   the earlier six1 (PMID:17035528, "We cloned zebrafish six1") is ZFIN six1b, and ZFIN files the
   2006 paper on six1b.
3. O'Brien 2014 attributes the 2011 ear result to six1b
   [source: PMID:24634509 "In the inner ear, six1b has divergent roles, as it promotes hair cell fate but inhibits neuronal fate"]
   and states that no such role is known for six1a
   [source: PMID:24634509 "with analogous functions for six1a currently not reported"].

Consequence: the two ZFIN rows on Q6DHF9 from PMID:21745464 (GO:0000981 IMP and GO:2000980 IMP)
belong on six1b (ZFIN:ZDB-GENE-040426-2308 / Q6NZ04). Recorded as WRONG_GENE_PRODUCT source
defects (cause LEGACY_ALIAS). The six1b GOA file currently has no PMID:21745464 rows, so this
is a repoint, not a duplicate. The UniProt six1b entry already cites PMID:21745464 for function.
Message for the six1b reviewer: these are candidate NEW rows for six1b.

UniProt's six1a FUNCTION line on the inner ear ("Plays an important role in the development of
the inner ear, where it promotes hair cell proliferation and inhibits proliferation of neural
progenitor cells (By similarity)") is a similarity statement; no paper shows an ear function for
Q6DHF9 itself. It is not quoted as support anywhere in the review.

## Function of six1a (Q6DHF9) itself

- Family and domains: SIX/Sine oculis homeobox family; Six domain (SIX1_SD, IPR031701) and
  Six-type homeodomain (DNA_BIND 124-183)
  [source: file:DANRE/six1a/six1a-uniprot.txt "Belongs to the SIX/Sine oculis homeobox family."].
  No direct DNA-binding, reporter or interaction assay has been published on Q6DHF9 protein; its
  transcription-factor activity rests on homology (IBA, InterPro). The Bricaud 2011 reporter and
  GST-pulldown data are on six1b.
- Expression: per UniProt from Bessarab 2008 (where this gene is "six1b"): ubiquitous during
  segmentation, later otic vesicle and statoacoustic ganglion, and fast muscle at 24 hpf
  [source: file:DANRE/six1a/six1a-uniprot.txt "Detected in otic vesicle and statoacoustic ganglion at later stages of development."].
  The Bessarab abstract itself does not describe six1b expression; this rests on UniProt's curation.
- Muscle progenitor proliferation (Nord 2013, abstract only): both paralogues are needed
  [source: PMID:23444384 "In both six1a and six1b morphant embryos, Pax7(+) cells are initially formed but fail to proliferate"];
  overexpression of either raises Pax7+ cell number
  [source: PMID:23444384 "overexpression of six1a or six1b leads to increased Pax7(+) cell number"].
- Fast muscle fibre organisation (O'Brien 2014, full text): six1a MO alone disrupts fibres
  [source: PMID:24634509 "indicated perturbed muscle fiber alignment in the six1a morphants at 24 hpf"]
  [source: PMID:24634509 "demonstrated that six1a knockdown led to irregular muscle fiber arrangement"];
  each knockdown raises apoptosis, double knockdown most
  [source: PMID:24634509 "knockdown of each paralog alone resulted in increased apoptosis"];
  the paralogues are not interchangeable
  [source: PMID:24634509 "neither six1a nor six1b can completely compensate for the other in the single knockdown experiments"].
  miR-30a targets the six1a 3'UTR (three sites) and its overexpression phenocopies six1a/b loss.
- Hypaxial/fin muscle precursor migration (Talbot 2019, abstract only): six1a is listed among
  genes needed for precursor motility, but the abstract does not separate single-gene from
  combined phenotypes [source: PMID:31023879 "We identified conserved genes necessary for normal precursor motility (six1a, six1b, six4a, six4b and met)."].
  Not used for a NEW row; full text could not be retrieved.
- All functional data are morpholino knockdowns; no six1a mutant phenotype was found in the
  abstracts searched (Talbot 2019 may contain mutants; unchecked).

## Verdict summary

- Core: Pol II-specific DNA-binding transcription factor (homology), nuclear; required with six1b
  for proliferation of Pax7+ dermomyotome progenitors and for fast muscle fibre development.
- The inner-ear functional annotations on this gene are mis-attributed paralogue data; within the
  ear/lateral-line module, six1a's ear role is unshown (expression only).

## Could not verify

- PANTHER tree placement for the five IBA rows (phylo data host blocked).
- Nord 2013 and Bessarab 2008 full texts (abstract only); Talbot 2019 full text (Europe PMC 500).
- ZFIN pages (zfin.org blocked) for the morpholino records ZDB-MRPHLNO-130710-1 and
  ZDB-MRPHLNO-140806-3; their target gene is inferred from the GOA rows and O'Brien's MO sequence.

## 2026-12-13 changes after the second (independent) review

- Added a suggested question on whether the PAINT seed for GO:0000981 at PTN000044272 should move from
  six1a to six1b once ZFIN moves the PMID:21745464 row (the IBA reason already carried the caveat).

## 2026-12-13 change after CI (family cross-check)

- GO:0000981 IMP (PMID:21745464): REMOVE -> MARK_AS_OVER_ANNOTATED. The PTHR10390 family review scopes
  GO:0000981 to six1a's subfamily, and `just validate-families` treats a REMOVE as saying the term is wrong
  for the gene. Here only the row's evidence is wrong (it is about six1b); the term stays accepted on the IBA
  and IEA rows. The WRONG_GENE_PRODUCT source defect and its REPOINT request are unchanged. GO:2000980 IMP
  stays REMOVE, because nothing shows that six1a regulates inner ear receptor cell differentiation.

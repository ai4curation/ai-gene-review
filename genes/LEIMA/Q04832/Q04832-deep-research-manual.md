# HEXBP / Q04832 - Leishmania major - curation notes

**Manual literature review:** `just deep-research-falcon LEIMA Q04832 --fallback
perplexity-lite` failed in this workspace because the Falcon provider was not
available and the perplexity-lite fallback exited nonzero. I reviewed the seeded
UniProt/GOA files, cached PubMed abstracts for PMID:8314766 and PMID:8008021,
the Q04832 UniProt family cross-references, and the local PAINT-loss result.

## Identity and direct evidence

- UniProt Q04832, HEXP_LEIMA, is the reviewed *L. major* HEXBP entry for a
  271 aa DNA-binding protein with nine CCHC-type zinc-finger motifs.
- Webb and McMaster cloned HEXBP by screening an *L. major* expression library
  with a radiolabeled oligonucleotide carrying multiple GP63 5' CTCGCC repeats:
  [source: PMID:8314766 "Using this approach a gene was isolated which encodes a sequence-specific DNA-binding protein referred to as HEXBP (hexamer-binding protein)."].
- The same abstract reports the tandem CCHC motif architecture and the direct
  single-stranded nucleic-acid binding result:
  [source: PMID:8314766 "Sequence analysis of the HEXBP gene showed that HEXBP contains nine cysteine-rich motifs which are identical to a consensus sequence known as the ... CCHC type ... zinc finger."]
  [source: PMID:8314766 "In accordance with the activity exhibited by other proteins containing the ... CCHC ... motif, HEXBP binds to single-stranded nucleic acids as demonstrated by gel mobility shift assays and Southwestern blot assays."].
- The 1994 deletion-mutant paper recapitulates the biochemical specificity as
  binding to antisense-strand GP63 5' flanking oligos:
  [source: PMID:8008021 "The Leishmania major single-stranded DNA binding protein HEXBP contains nine 'CCHC' zinc finger motifs and binds to oligodeoxynucleotides derived from the antisense strand of the GP63 gene 5' flanking region in gel mobility shift assays and UV-crosslinking assays."].

## Deletion phenotype and knowledge gaps

- A double targeted replacement of the two HEXBP alleles succeeded, so HEXBP is
  not essential for in vitro promastigote growth:
  [source: PMID:8008021 "Successful deletion of both copies of the HEXBP gene implies that HEXBP is a not essential for growth of Leishmania promastigotes."].
- The HEXBP-deficient promastigotes did not have a detectable GP63 abundance
  defect and could still form BALB/c lesions:
  [source: PMID:8008021 "Characterization HEXBP-deficient promastigotes revealed that HEXBP deficiency had no effect on the abundance of GP63 mRNA and protein in in vitro cultivated promastigotes and that HEXBP-deficient promastigotes were capable of lesion formation in BALB/c mice."].
- The existing literature supports an in vitro sequence-specific
  single-stranded DNA-binding molecular function. It does not establish the in
  vivo nucleic-acid substrate, a specific biological process, or a direct native
  subcellular localization.

## Family context

- The UniProt record groups Q04832 with universal minicircle sequence binding
  and RNA-recognition-like FunFam hits:
  [source: file:LEIMA/Q04832/Q04832-uniprot.txt "FunFam; 4.10.60.10:FF:000044; Putative universal minicircle sequence binding protein; 1."]
  [source: file:LEIMA/Q04832/Q04832-uniprot.txt "FunFam; 4.10.60.10:FF:000053; RNA recognition motif domain containing protein; 2."].
- The assayed GP63-repeat ssDNA activity should therefore be retained but not
  over-interpreted as the in vivo role; the endogenous target may be kinetoplast
  ssDNA, RNA, or another CCHC-zinc-finger ligand.
- The local `genes/LEIMA/gp63` review covers the leishmanolysin whose 5'-UTR
  repeats define the HEXBP in vitro binding substrate.

## PANTHER and PAINT

- `just paint-losses LEIMA Q04832` reported `PTHR23002: Q04832 is not a leaf
  of this tree; losses not checked` and no IRD/IKR loss on the lineage.
- `just phylo LEIMA Q04832` could not run because this child checkout lacks the
  PANTHER 19.0 SQLite tree database.
- UniProt places Q04832 in PTHR23002, but this PR does not cite a local
  PTHR23002 PAINT snapshot because that family is not committed in this checkout.

## Annotation decisions

- `GO:0003676`, InterPro IEA: **TOO_GENERAL**. The InterPro signatures capture
  CCHC-family nucleic acid binding, but direct *L. major* evidence supports the
  child `GO:0098847 sequence-specific single stranded DNA binding`, which is
  added as a NEW row.
- `GO:0098847`, new IDA: **NEW**. Webb and McMaster directly demonstrated
  HEXBP binding to sequence-specific, single-stranded GP63-derived DNA probes.
- `GO:0005634`, UniProtKB-SubCell IEA: **MARK_AS_OVER_ANNOTATED**. The
  UniProt nucleus line lacks an evidence tag, the GP63-locus inference was
  weakened by the HEXBP deletion result, and native HEXBP has not been
  localized directly.
- `GO:0008270`, InterPro IEA: **KEEP_AS_NON_CORE**. The nine CCHC zinc fingers
  support zinc binding as a structural nucleic-acid-binding feature rather than
  a separate core function.

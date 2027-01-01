# hes4-b (Xenopus laevis, Q90VV1) — review notes

This entry is Xenbase hes4.L (XB-GENE-865740); its homeolog is hes4-a (Q90Z12, Xenbase
hes4.S, XB-GENE-6256031). Cross-checks: `genes/XENLA/hes4-a/`, `genes/XENLA/id3-a/`,
X. tropicalis hes4 = Q6PBD4.

## 2026-12-22 — initial review (pair review with hes4-a, XENBASE project)

Reviewed as the second half of a homeolog pair. hes4-a was reviewed on 2026-10-05 under
the NEURAL_CREST_ORIGINS project; this review follows its verdicts wherever the two genes
share a row, and departs only where the evidence is homeolog-resolved.

### Identity and homeologs

- Q90VV1, HES4B_XENLA, 277 aa; Hairy2b / Xhairy2b. UniProt's `-b` suffix does not encode
  the subgenome; the `DR Xenbase` line does
  [source: file:XENLA/hes4-b/hes4-b-uniprot.txt "Xenbase; XB-GENE-865740; hes4.L."]. So this
  is the **L** homeolog and hes4-a is the S homeolog. (The sox9-a review had this backwards
  for its own gene until 2026-12-13, so the Xenbase line was checked here first.)
- Domains: bHLH with a helix-interrupting proline in the basic region (N-box CACNAG
  binding), Orange domain, C-terminal WRPW Groucho/TLE motif. The WRPW motif carries two
  distinct activities: transcriptional repression, and a repression-independent inductive
  function [source: PMID:16586347 "the inductive function is independent of direct transcriptional regulation and is exhibited by the C-terminal WRPW tetrapeptide motif alone"].
- **This is the crest-acting copy.** Murato 2007 knocked down each alloallele separately
  [source: PMID:17724611 "Xhairy2a seems not to function in the neural crest, although both of them are required in the floor plate and the prechordal plate"], and the expression supports it
  [source: PMID:17724611 "Xhairy2b expression in the neural crest is much higher than Xhairy2a expression, consistent with the results of individual knockdown experiments"]. hairy2b is
  not maternally loaded but has high zygotic expression.
- Vega-López 2015 [PMID:25997789] disputes the negative hairy2a result (functional
  equivalence of the hairy genes). That dispute is recorded on the hes4-a review, where it
  makes the NOT row UNDECIDED. It does not weaken the positive rows here, so nothing on
  hes4-b turns on it.
- UniProt CAUTION: the probe of PMID:12774230 cross-hybridises with hairy2a, so the maternal
  expression reported there belongs to hairy2a, not to this gene. The reviewed entry's
  DEVELOPMENTAL STAGE comment reflects the correction.

### What the GOA rows rest on

31 GOA rows, all from UniProt plus PAINT/InterPro/ARBA electronic rows. No Xenbase-assigned
row. Every cited paper is abstract-only in `publications/` (`full_text_available: false`),
which set the overall posture: defer to curators on readouts that only the full text can
show, and raise disagreements as questions rather than removals.

- **Repression rows (GO:0000122 ×5, GO:0045892 ×3).** The gene-level claim is solid. The
  three GO:0045892 rows are MODIFY → GO:0000122, matching hes4-a; the targets are
  protein-coding. The strongest evidence is homeolog-specific
  [source: PMID:16586347 "The transcriptional repression by Xhairy2b is responsible for only the repressive function"].
- **GO:0014029 neural crest formation ×3** → MODIFY to the proposed term *neural crest
  progenitor maintenance* (NTR), which is the remapping already recorded for Q90VV1 in
  `projects/NEURAL_CREST_FORMATION_OBSOLETION/remap/A_border_signalling.tsv`. Hairy2 holds
  border progenitors in a mitotic undifferentiated state rather than specifying crest fate;
  early overexpression *represses* crest [source: PMID:18721802 "Hairy2 overexpression represses neural crest and upregulates neural border genes at early stages while it expands a subset of them in later embryos"].
- **GO:0005515 protein binding (Id3, Q91399)** → MODIFY. GO:0043425 bHLH transcription
  factor binding, which id3-a uses for the reciprocal row, does not fit this direction:
  it sits under GO:0140297 DNA-binding transcription factor binding, and Id3 is an HLH
  protein without a basic region that does not bind DNA. GO:0008134 transcription factor
  binding does fit, since its definition covers a protein required to regulate transcription.
- **GO:0043565 sequence-specific DNA binding, IPI with Hey1/XHRT1.** The claim is right
  (N-box binding, and UniProt records that Hairy2b binds DNA as a heterodimer with
  hey1/hrt1), but IPI is an odd code for a DNA-binding term. Raised as a curation question,
  not recorded as a source defect: the code reflects how the heterodimer evidence was
  captured, not a wrong claim.
- **GO:0046982 from PMID:14648848.** The cached abstract is about BOIP and never mentions
  hairy2b. Per the wrong-reference rule, this is the kind of claim the unread full text
  could easily overturn — a two-hybrid study of the XHRT1 Orange domain would test Hairy
  partners — and UniProt cites the paper as its reference 4 for interaction with Hey1. So
  no defect is recorded; ACCEPT, with the limitation stated in `reference_review`.
- **GO:0048642 negative regulation of skeletal muscle tissue development** and
  **GO:0050767 regulation of neurogenesis** → KEEP_AS_NON_CORE. Both trace to Cui 2005,
  where Hairy levels set whether Notch inhibits or enhances differentiation; UniProt
  summarises it as "Inhibits myogenesis."
- **GO:0002088 lens development** → KEEP_AS_NON_CORE, as on hes4-a; unsuffixed Xhairy2
  reagents and the same row on both copies.

### NEW rows

- **GO:0001227 DNA-binding transcription repressor activity, RNA polymerase II-specific.**
  The same NEW row hes4-a proposes, and better supported here, because Murato 2006 separates
  the repressive from the inductive function on hairy2b specifically. The family comparator
  check is recorded in the hes4-a notes (human HES1, HEY1, HEY2 carry it; HES4 does not).
- **GO:0030514 negative regulation of BMP signaling pathway.** hes4-a reaches this term by
  MODIFY of a GO:0030509 row; hes4-b carries no BMP row at all, so for this copy the same
  claim has to be proposed [source: PMID:18721802 "Hairy2 downregulates Id3, another essential HLH neural crest regulator, through attenuation of BMP signaling"]. This asymmetry between the
  two copies is a curation artefact of which paper was annotated to which homeolog, not a
  biological difference.

### Where the two homeologs' reviews differ

| | hes4-a (hes4.S) | hes4-b (hes4.L) |
|---|---|---|
| GO:0014029 crest rows | 3 positive (MODIFY→NTR) **and** 1 NOT (UNDECIDED) | 3 positive (MODIFY→NTR), no NOT |
| Homeolog-resolved crest evidence | negative (Murato 2007), disputed by PMID:25997789 | positive (Murato 2007) |
| Organiser/prechordal identity | prechordal plate row only | prechordal plate row **plus** PMID:16586347 on anterior prechordal mesoderm identity |
| Id3 interaction | GO:0043425 bHLH TF binding (IPI, Hes6) | GO:0005515 → GO:0008134 (IPI, Id3) |
| GO:0030514 | MODIFY of GO:0030509 | NEW |
| Maternal contribution | maternal, lower zygotic | not maternal, high zygotic |

Shared, and identical in both reviews: the repressor core function, nucleus, the
A/P-patterning and neurogenesis IBAs as non-core, and the lens row.

### Not done

- No deep research file. `just deep-research` was not run for this gene; the hes4-a falcon
  report covers the shared literature and is cited there, not here (a review should not cite
  another gene's research file as if it were its own source).
- No full text for any of the eight papers, so every readout-level judgement defers to the
  curator. The two Nichane 2008 papers and Murato 2009 would be the ones worth obtaining.

# HAP2 / GCS1 (PBANKA_1212600, UniProt Q4YCF6) notes

## Scope

This review covers P. berghei ANKA HAP2/GCS1, UniProt `Q4YCF6`
(`HAP2_PLABA`). `just fetch-gene PLABA HAP2` seeded seven GOA rows:
three plasma membrane rows and two pairs of fertilization or gamete-fusion
rows from the 2010 P. berghei domain-deletion paper and the 2017 anti-cd-loop
paper.

No automated `-deep-research-*.md` file was generated for this small review.
I read the UniProt flat file, the cached full text of PMID:18367645,
PMID:21209845, PMID:29212032, and the P. falciparum HAP2/HAP2p comparator
paper PMID:36241929 directly. The cached PMID:18403203 record is abstract-only,
so its quote in the YAML comes only from the abstract.

## Functional evidence

- Liu et al. 2008 disrupted P. berghei HAP2 and complemented the mutant with
  HAP2-GFP. The mutants underwent normal gametocyte and gamete development but
  failed to form ookinetes and mosquito oocysts; the gametes still attached to
  partners, localizing the defect to the post-adhesion membrane-merger step
  [source: PMID:18367645 "hap2 gametes in both Chlamydomonas and Plasmodium recognized and adhered to gametes of the opposite sex indicated that HAP2 is not essential for species-limited membrane recognition or the tight, prefusion attachment of the fusogenic membranes that precedes membrane fusion."].
- Hirai et al. 2008 independently knocked out PbGCS1/HAP2 and reported male
  sterility and failed fertilization; only the abstract is cached
  [source: PMID:18403203 "PbGCS1 knockout parasites show male sterility, resulting in unsuccessful fertilization."].
- Mori et al. 2010 replaced the native PbGCS1 locus with constructs deleting the
  HAP2/GCS1 domain, the transmembrane plus C-terminal region or only the
  C-terminal tail. The intact and tail-deleted proteins retained fertility, but
  the HAP2/GCS1-domain and TM/C deletions produced no ookinetes
  [source: PMID:21209845 "no ookinates were detected in –HG- and –TM/C-KI parasites, suggesting that the highly conserved N-terminal domain and TM of PbGCS1 are similarly critical to parasite gamete fusion"].
- Angrisano et al. 2017 stained native male gametes with antibodies raised to
  the P. berghei cd fusion loop and an upstream HAP2 peptide, used HAP2-KO
  gametocytes/gametes as the specificity control, and showed that the cd-loop
  antibodies inhibit ookinete conversion
  [source: PMID:29212032 "Staining was absent in assays with HAP2-KO parasite lines, indicating the ability of these antibodies to recognize natively folded HAP2 on the gamete surface (Figures 2A and 2B)."].
- Kumar et al. 2022 showed that P. falciparum has distinct PfHAP2 and PfHAP2p
  paralogs and that either protein can independently fuse heterologous BHK cells
  [source: PMID:36241929 "This revealed two distinct HAP2/GCS1-encoding genes in all Plasmodium species, PfHAP2 (PlasmoDB ID PF3D7_1014200) and PfHAP2p (paralog of HAP2, PlasmoDB ID PF3D7_0816300)"];
  [source: PMID:36241929 "both PfHAP2 and PfHAP2p possess independent fusogenic activity as their expression mediated cell fusion, cell content mixing, and syncytia formation."]. This is comparator support for PbHAP2 and not direct
  evidence on P. berghei HAP2.

## GO decisions

- `GO:0005886` plasma membrane: accept all three rows. The 2017 paper directly
  shows native HAP2 on the male gamete surface with knockout-controlled IFA. The
  2010 paper is weaker for location because it tested the TM region's domain
  requirement rather than directly imaging HAP2, but the claim is true and
  independently supported.
- `GO:0009566` fertilization: accept both rows. P. berghei HAP2 performs the
  membrane-merger step of gamete fusion, so the knockout and antibody-blocking
  phenotypes are direct consequences of losing that function.
- `GO:0007342` fusion of sperm to egg plasma membrane involved in single
  fertilization: decompose both rows to `GO:0140253` cell-cell fusion. The term
  label describes the right event fairly well, but OLS lists it directly under
  `GO:0022412` cellular process involved in reproduction in multicellular
  organism, which is the wrong taxonomic context for Plasmodium. The
  fertilization context is already captured in the accepted `GO:0009566` rows
  and in `core_functions`.
- Missing molecular function: add IC `GO:0140522` fusogenic activity. P. berghei
  has no HAP2-only BHK or liposome fusion assay, so IC is more honest than IDA.
  The genetic post-attachment block, HAP2-specific cd-loop antibody inhibition,
  and direct P. falciparum HAP2/HAP2p BHK-fusion comparator together support
  HAP2 itself as the inferred Plasmodium gamete fusogen.

## PANTHER and PAINT

UniProt maps Q4YCF6 to PANTHER `PTHR31764` and subfamily `PTHR31764:SF0`,
but `just paint-losses PLABA HAP2` reported:

```text
# PAINT losses on the HAP2 (Q4YCF6) lineage

- PTHR31764: Q4YCF6 is not a leaf of this tree; losses not checked.
No IRD or IKR loss on this gene's lineage.
```

The candidate PAINT follow-up is to add Q4YCF6 to the HAP2/GCS1 PAINT tree.
The PfHAP2 review showed that `PTN000788722` propagates `GO:0005783`
endoplasmic reticulum to the HAP2/GCS1 ancestral node. If PLABA were present in
the same tree and GO exported P. berghei ANKA IBA rows, HAP2 would likely
receive that non-core ER annotation; the absence of a terminal leaf means there
is no current row to classify as an IRD or export loss.

## Open curation issues

GO needs a taxon-neutral child of `GO:0009566` for Plasmodium and
Chlamydomonas HAP2-dependent gamete plasma-membrane fusion. `GO:0007342`
is the current more-specific term used by GOA on P. berghei HAP2, but its
multicellular-organism parent is wrong for an anisogamous unicellular parasite.

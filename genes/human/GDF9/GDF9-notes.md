# GDF9 (human, O60383) — curation notes

Growth/differentiation factor 9. Oocyte-secreted member of the TGF-beta superfamily
(PANTHER PTHR11848, subfamily SF19), essential for ovarian folliculogenesis. Part of
the LIGANDS_IN_SIGNALING project (batch 10, "BMP/GDF ligands II"). Reviewed against the
canonical ligand worked example genes/human/TGFB1.

## PubMed / tool queries run
- Cached pubs reviewed: PMID 7760846, 8849725, 12050262, 19366876, 20660033 (from stub).
- PubMed MCP `search_articles`: "GDF9 BMPR2 ALK5 SMAD2/3 granulosa signaling" -> PMID 19505950, 23782946.
- PubMed MCP `search_articles`: "cumulin GDF9 BMP15 heterodimer" -> PMID 28733348, 35986324, 30753406, ...
- `get_article_metadata` on 23782946, 28733348, 19505950.
- Newly cached: PMID 19505950, 28733348 (`just fetch-pmid`).
- OLS: confirmed GO:0001541 ovarian follicle development (BP), GO:0007179 TGF-beta receptor
  signaling pathway (BP).

## Gene model / protein
- 454-aa precursor (`DE Flags: Precursor`). Signal 1-24, propeptide 25-319 (PRO_0000033980),
  mature chain 320-454 (PRO_0000033981). Cystine-knot TGF-beta domain; secreted.
  [file:GDF9-uniprot.txt FT SIGNAL/PROPEP/CHAIN].
- `SUBCELLULAR LOCATION: Secreted` [file:GDF9-uniprot.txt CC].
- Unusual for the family: "in contrast to other members of this family, cannot be
  disulfide-linked" — i.e. the mature dimer is non-covalent [file:GDF9-uniprot.txt CC SUBUNIT].
- Phosphorylation critical for function; Ser-325 phosphorylated by casein kinase in vitro
  [PMID:20067794; PMID:18006624; file:GDF9-uniprot.txt CC PTM]. McMahon 2008 (PMID:18006624):
  phosphorylation of BMP15 and GDF9 determines agonistic vs antagonistic function.

## Function and receptor usage (core biology)
- Oocyte-specific expression: GDF-9 mRNA localized "exclusively to oocytes ... at all stages
  of follicular development, except in primordial follicles" [source: PMID:7760846 "we have localized the expression of GDF-9 messenger RNA (mRNA) exclusively to oocytes"].
- Required for folliculogenesis: GDF9-null female mice show "a block in follicular development
  beyond the primary one-layer follicle stage which leads to complete infertility ... the first
  oocyte-derived growth factor required for somatic cell function in vivo" [PMID:8849725]. This
  is the defining in-vivo role and the basis of its female gamete generation / ovarian follicle
  development annotations.
- Receptors / pathway: GDF9 signals through the type II receptor BMPRII (BMPR2) and the type I
  receptor ALK5/TGFBR1, activating R-SMAD2/3 (the TGF-beta, not BMP, branch). Wang 2009:
  target cells "express the requisite GDF9 binding signalling components, particularly activin
  receptor-like kinase (ALK) 5 and the bone morphogenetic protein (BMP)/GDF type II receptor,
  BMPRII (BMPR2)"; "GDF9 regulates the expression of R-SMAD2/3-responsive reporter genes
  through ALK4, 5 or 7 ... with similar potency and signalling pathway to its actions on
  granulosa cells" [PMID:19505950]. Confirms GO:0007179 (TGF-beta receptor signaling pathway)
  and GO:0007178 (cell-surface receptor serine/threonine kinase pathway). SMAD/pathway use is
  independently confirmed in human granulosa cells via the ALK5 inhibitor SB-431542 and SMAD3
  [source: PMID:19366876 "a specific inhibitor to activin receptor-like kinase 5 (ALK5; SB-431542)"] [source: PMID:19366876 "via both Smad-dependent and Smad-independent pathways"].

## Cooperativity with BMP15 (note for coordinator / cumulin)
- GDF9 and BMP15 are the two oocyte-secreted TGF-beta ligands; they are co-regulated and can
  act as a GDF9:BMP15 heterodimer ("cumulin"). Heath 2017 engineered a "human (h) BMP15:GDF9
  heterodimer (cumulin)" and reviewed receptor interactions [source: PMID:28733348 "oocyte-secreted factors with demonstrable effects on ovarian follicular development and ovulation rate"].
- Fenwick 2013: individually GDF9 and BMP15 promote preantral follicle growth; GDF9 signals via
  ALK5/SMAD2/3 (ALK5 inhibitor blocks it) and in combination with BMP15 growth is increased
  "significantly more than with either ligand alone" [PMID:23782946]. GDF9 (SMAD2/3) and BMP15
  (SMAD1/5/8 via ALK6) use the two main TGF-beta branches.
- mRNA ratio of GDF9:BMP15 is tightly co-regulated and differs between species, influencing
  species-specific ovulation rate [PMID:21970812; file:GDF9-uniprot.txt CC MISCELLANEOUS].

## Downstream effects (non-core; context-dependent outputs of signaling)
- Granulosa cell proliferation: "GDF-9 stimulated [3H]thymidine incorporation, enhanced cell
  transition from G0/G1 to S and G2/M phases ... increased ... cyclin D1 and E ... decreased ...
  p15INK4B and p16INK4A" [PMID:19366876]. -> GO:0008284 positive regulation of cell population
  proliferation (IDA). Real but cell-type-specific downstream response; non-core.
- Steroidogenesis / progesterone: "GDF-9 inhibited 8-Br-cAMP-stimulated granulosa progesterone
  synthesis by approximately 40% ... reduced ... StAR protein expression" [PMID:12050262]; and
  "GDF9 attenuates the suppressive effects of activin A on StAR expression and progesterone
  production by increasing the expression of inhibin B" [PMID:20660033]. -> GO:2000870 regulation
  of progesterone secretion (IDA + IMP). Downstream regulatory effect; non-core.

## Disease
- Premature ovarian failure 14 (POF14, MIM:618014); heterozygous variants; possible association
  with dizygotic twinning [file:GDF9-uniprot.txt CC DISEASE; PMID:29044499; PMID:16954162].

## Annotation decisions (summary)
- Core MF: GO:0005125 cytokine activity (family convention per LIGANDS_IN_SIGNALING / TGFB1).
- GO:0008083 growth factor activity (IEA InterPro TGF-beta domain mapping; legacy ProtInc TAS):
  MODIFY -> GO:0005125. Rests on a generic TGF-beta-domain signature / legacy TAS, not a
  GDF9-specific mitogen assay; GDF9's proliferative action is captured separately as GO:0008284.
- GO:0005737 cytoplasm (IEA Ensembl ortholog transfer): MARK_AS_OVER_ANNOTATED — GDF9 is a
  secreted protein; a secreted cytokine is not cytoplasmic and the electronic ortholog transfer
  does not establish cytoplasmic residence (cytoplasm policy: never ACCEPT in a eukaryote).
- Extracellular region (IBA is_active_in; IEA located_in): ACCEPT, core location.
- Pathways GO:0007178 (IBA) and GO:0007179 (TAS): ACCEPT, core BP (ligand initiates the
  TGF-beta-branch receptor Ser/Thr-kinase pathway).
- Female gamete generation GO:0007292 (IEA + 2x TAS): ACCEPT — defining in-vivo role
  (GDF9-null folliculogenesis block). Represents GDF9's biology; ovarian follicle development
  (GO:0001541) is the more precise sister process, carried in core_functions.directly_involved_in.
- No IBA receptor-binding row exists for GDF9, so no decision-4 MODIFY to GO:0048018 and no
  co-receptor carve-out applies here.
</content>

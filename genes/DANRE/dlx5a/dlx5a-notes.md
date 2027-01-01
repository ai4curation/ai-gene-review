# dlx5a (Danio rerio) review notes

UniProtKB P50576 (DLX5A_DANRE, Swiss-Prot, 283 aa, PE 2 transcript level); ZFIN:ZDB-GENE-990415-49;
old name dlx4 (the "dlx4" of Akimenko et al. 1994 is today's dlx5a; UniProt GN line: "Name=dlx5a;
Synonyms=dlx4"). Distal-less homeobox family; homeodomain 137..196 (PROSITE ProRule PRU00108).
Module: zebrafish pharyngeal jaw joint formation.

## Source files

- `dlx5a-uniprot.txt`: EBI Proteins API (rest.uniprot.org is blocked here), entry version 135
  (04-NOV-2026).
- `dlx5a-goa.tsv`: repo `fetch_goa_data` against QuickGO; 25 rows. A QuickGO annotation search
  for P50576 (`/QuickGO/services/annotation/search?geneProductId=P50576`) also returned 25 hits,
  matching the file.
- Stub seeded with one `existing_annotations` entry per GOA row (25).
- Pre-cached PMIDs: 16678149, 20573696, 23632157, 24278401, 24427155, 24858471, 30889190, 37759750.
  Added with `fetch-pmid`: 7911517 (UniProt cloning reference, abstract only), 17574232 (Miller 2007,
  mef2ca; abstract only), 23747543 (MacDonald 2013, GABAergic; full text), 34293450 (Yu 2021, dlx
  cross-regulation; abstract only). 25937343 (Garaffo 2015) was also fetched but is about miRNAs
  downstream of mouse Dlx5 and was not cited.
- ZFIN (zfin.org) is blocked here, so the ZFIN genotype/morpholino ids in WITH/FROM could not be
  resolved. From the papers: ZDB-MRPHLNO-060822-7 is used alone as the dlx5a MO in PMID:24278401 and
  with ZDB-MRPHLNO-140417-1 for the two-MO dlx5a knockdown in PMID:24427155. ZDB-GENO-250425-4
  (PMID:37759750) is probably the dlx5i6 whole-locus deletion (dlx5a and dlx6a both removed) or the
  dlx5a single mutant; the paper reports both, so I could not tell which genotype ZFIN used.
- Europe PMC: query `dlx5a AND zebrafish` (218 hits) and a morpholino/mutant/knockdown filtered query
  (565 hits, 1994-2022) were scanned by title.

## Gene identity and expression

- Cloned as dlx4 [source: PMID:7911517 "We isolated three zebrafish genes, dlx2, dlx3, and dlx4, by screening embryonic cDNA libraries."]; expressed in ventral forebrain, olfactory placode precursors, otic
  vesicle, median fin fold and visceral arches [source: PMID:7911517 "Presumptive precursor cells of the olfactory placodes express dlx3 and dlx4 but not dlx2."].
- Bigene cluster with dlx6a [source: PMID:20573696 "Zebrafish also have three Dlx bi-gene clusters, containing dlx1a and dlx2a, dlx3b and dlx4b, dlx5a and dlx6a, as well as two additional Dlx genes, dlx2b and dlx4a"].
- In the arches dlx5a/6a are nested inside dlx1a/2a and outside dlx3b/4a/4b [source: PMID:20573696 "Collectively, these results reveal a complex pattern of expression by 36 hpf, with the expression of hand2 ventral to dlx3b/4a/4b , which is nested within dlx5a/6a , which themselves are nested within dlx1a/2a boundaries"].

## Pharyngeal arch patterning and the jaw joint (core for this module)

- Edn1 target: [source: PMID:20573696 "Edn1 activates expression of many genes, including hand2 and Dlx genes."]; strong Edn1-pathway loss removes dlx5a [source: PMID:20573696 "By contrast, edn1 mutants and plcb3 mutants, in which Edn1 signaling is strongly reduced, have strong loss of hand2, dlx3b and dlx5a expression"].
- mef2ca is required for dlx5a expression [source: PMID:17574232 "dlx5a and dlx6a, known Edn1 targets, are downregulated in mef2ca mutant pharyngeal arch CNC."].
- hand2 represses dlx5a ventrally [source: PMID:20573696 "The ventrally expressed gene hand2 patterns ventral identity, in part by repressing dlx3b/4b/5a"].
- Redundant intermediate-domain function with dlx3b/dlx4b [source: PMID:20573696 "Hence, with both a morpholino and a mutant, we confirm that dlx5a acts largely redundantly with dlx3b and dlx4b to pattern the intermediate domain."]; earlier dlx3b+dlx5a double knockdown [source: PMID:20573696 "In zebrafish, dlx3b and dlx5a are redundantly required for patterning specifically within intermediate domain-derived skeleton ( Walker et al., 2006 )."]. Walker et al. 2006 is PMID:16678149 (checked in the Europe PMC
  reference list of PMID:20573696; the only other Walker 2006/2007 entry is the plcb3 paper,
  PMID:17239364). The cached PMID:16678149 is abstract only and its abstract does not name dlx5a.
- Jaw joint: [source: PMID:20573696 "In dlx3b;4b;5a -MO-injected fish, the jaw joint region is fused, but Meckel's cartilage is still immediately recognizable"]; [source: PMID:20573696 "The jaw joint expression of trps1 and nkx3.2 requires dlx3b/4b/5a function, and expands in hand2 mutants."]; [source: PMID:20573696 "Hence, we infer that joint cell identity is established by Edn1 signaling, is repressed by hand2 , and requires dlx3b/4b/5a function."]. dlx5a alone is weak: [source: PMID:20573696 "By contrast, the most frequent defect in uninjected dlx5a J1271aEt homozygotes is a low penetrant shortened symplectic phenotype, similar to dlx5a -MO treatment"].
- CRISPR mutants (no morpholino caveat): [source: PMID:37759750 "Mutants for dlx5a-/- and dlx5i6-/-, where the entire dlx5a/dlx6a locus was deleted, have the shortest lengths for all three structures at 5 days post fertilization (dpf)."]; non-canonical Wnt [source: PMID:37759750 "These data suggest loss of Dlx5a/Dlx6a function may impair expression and function of non-canonical Wnt signaling, resulting in morphological defects to the MC."]. The Wnt data (wnt5b, ror2, frzd7a expression; chondrocyte shape) are from the
  dlx5i6 locus deletion, which removes both dlx5a and dlx6a.

## Other roles (non-core)

- Fins: [source: PMID:24858471 "Using morpholino-mediated knock down, we demonstrate that disrupted dlx5a/6a function results in pectoral fin agenesis associated with misexpression of bmp4, fgf8a, and1 and msx genes."]; median fin fold [source: PMID:24858471 "In contrast, the median fin fold presents defects in mesenchymal cell migration and actinotrichia formation, whereas the initial specification seems to occur normally."]; cleithrum [source: PMID:24858471 "The dlx5a/6a knock down also causes a failure of cleithrum formation associated with a drastic loss of runx2b and col10a1 expression."].
- Fin-ray joints in regeneration, downstream of evx1 [source: PMID:24278401 "dlx5a and mmp9 are necessary for correct joint placement."] [source: PMID:24278401 "These findings support the hypothesis that dlx5a and mmp9 are expressed downstream of evx1 and further suggests the following linear pathway: evx1 followed by dlx5a followed by mmp9."].
- Posterior neurulation [source: PMID:30889190 "The dlx5a/6a zebrafish morphants present posterior NTDs associated with abnormal delamination of neural crest cells showing altered expression of cell adhesion molecules and defects of motoneuronal development."]; MO rescue controls were performed
  [source: PMID:30889190 "To ensure MOs specificity, rescue of morphant phenotypes was performed"].
- Olfactory placode and axons [source: PMID:24427155 "In 45% of cases (of 80 examined) we observed OPL defects, while in 54% of cases we observed OE-type and VNO-type axons targeting abnormal regions of the head near the OBs, often overshooting past the OB (arrows in Figure 4)."].
- GABAergic forebrain neurons, a minor role [source: PMID:23747543 "Loss of Dlx1a and Dlx2a function, and, to a lesser extent, of Dlx5a and Dlx6a, impairs gad1b expression in the prethalamus and hypothalamus."].
  Not annotated in GOA; not added (weak, "possibly" in the results text).
- Scale acceleration paper (PMID:23632157): abstract only, does not mention dlx5; Europe PMC keywords
  list "Dlx5", so dlx5 mRNA was presumably measured as an osteoblast marker. The IDA row could not be
  checked.

## Molecular function

- No zebrafish Dlx5a DNA-binding, reporter or ChIP data were found. MF rests on the homeodomain and on
  the PAINT node; [source: PMID:24278401 "Both evx1 and dlx5a encode for homeobox domain-containing transcription factors, although their direct targets are largely unknown."]. Whether it activates or
  represses is not shown in zebrafish, so no signed MF term was proposed.

## Decisions

- No NEW rows. A NEW GO:0060272 embryonic skeletal joint morphogenesis row was proposed in the first
  pass and dropped in the second review (see below).
- PANTHER tree could not be read (`just phylo` unavailable); IBA rows were judged against the
  biology. dlx5a itself (ZDB-GENE-990415-49) is a seed of the GO:0048706 IBA.
- Not verified: ZFIN genotype/MO identities; full text of PMID:16678149, 17574232, 23632157.

## Second review fixes (2026-12-13)

- Dropped the NEW GO:0060272 (embryonic skeletal joint morphogenesis, IGI, PMID:20573696) row and removed
  it from core_functions. The jaw-joint fusion is shown only for the triple dlx3b;4b;5a knockdown
  [source: PMID:20573696 "In dlx3b;4b;5a -MO-injected fish, the jaw joint region is fused, but Meckel's cartilage is still immediately recognizable"]; uninjected dlx5a J1271aEt homozygotes mostly show a low-penetrance
  shortened symplectic, and the hypomorph co-injected with dlx3b and dlx4b MOs is reported only as having
  intermediate-domain defects "(data not shown)", not a joint fusion. The first-pass reason that said dlx5a
  hypomorphs reproduce the fusion was wrong and is gone with the row. The CRISPR dlx5a and dlx5i6 mutant
  paper (PMID:37759750) does not mention the joint at all, and ZFIN annotated PMID:20573696 only to
  GO:0048703 (QuickGO reference search, 2026-12-13: 19 rows, all GO:0048703, for hand2, dlx1a, dlx2a,
  dlx3b, dlx4b and dlx5a). The joint role stays in the description and the core-function text,
  worded as redundant with dlx3b/dlx4b and shown by triple knockdown.
- GO:0003677 DNA binding (IEA) and GO:0006355 regulation of DNA-templated transcription (IEA): ACCEPT
  changed to TOO_GENERAL, following the module convention (the row's evidence stops at the general term and
  GO:0000978 / GO:0006357 are carried on IBA rows).

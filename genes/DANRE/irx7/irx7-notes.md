# irx7 (Danio rerio) review notes

UniProt Q90YX8 (TrEMBL, unreviewed, PE 2 transcript level), 314 aa; ZFIN:ZDB-GENE-020103-1.
Synonyms in the literature: iro7, ziro7, Iroquois7.

## Source files

- `irx7-uniprot.txt`: UniProt text from the EBI Proteins API (rest.uniprot.org is blocked
  in this environment); fetched before this review started.
- `irx7-goa.tsv`: 23 GOA rows from QuickGO via the repo's fetch_goa_data. Re-checked on
  2026-12-13 with a live QuickGO annotation search for UniProtKB:Q90YX8: 23 hits, matching
  the file.
- PMID:18753621 was not in the publications cache at the start; fetched with
  `ai-gene-review fetch-pmid` (abstract only; PMC2529063 is not open access, and the Europe
  PMC fullTextXML endpoint returned an error).
- Added to the cache for this review: PMID:34338288 (full text), PMID:23557786,
  PMID:11731254, PMID:11973265 (abstracts only).
- Literature search: Europe PMC `(irx7 OR iro7 OR ziro7) AND zebrafish` (48 hits, 2026-12-13).
  Papers with primary irx7 data: 11731254, 11973265, 15175248, 18753621, 19152797, 22540019,
  23557786, 26555055, 34338288. The rest mention irx7 only as a marker or in passing.

## Protein

- Iroquois-class TALE homeodomain (FT DOMAIN 102..165, PROSITE PS50071; InterPro
  IPR003893 Iroquois_homeo, IPR008422 KN_HD); PANTHER PTHR11211:SF41 "IROQUOIS HOMEOBOX 7".
- A fish-specific Irx gene, not in any tetrapod genome
  [source: PMID:26555055 "Remarkably, the existence of a hyoid joint only in fishes precisely correlates with presence of the irx7 gene in all sequenced fish genomes (including coelacanths) but not in any known tetrapod genome."]
  It is likely a remnant of a third Irx cluster
  [source: PMID:34338288 "the single fish-specific irx7 gene, likely an evolutionary remnant of a third Irx cluster"].
- No direct biochemistry on Irx7 protein: no DNA-binding assay (the col2a1a EMSA used Irx5a),
  no localisation study. Nuclear location and DNA binding rest on the homeodomain.

## Hindbrain and neural plate

- Expressed from early epiboly in the dorsal embryo, then in neural plate stripes
  [source: PMID:11731254 "ziro7 is expressed at early epiboly stages in the dorsal half"].
- iro7 knockdown: trigeminal placode neurons lost; with iro1, neural crest and isthmic organizer
  defects; repressor-form fusions suggest repressor activity
  [source: PMID:11973265 "iro1 and iro7 are likely to function as repressors in establishment of the isthmic organizer and neural crest"]
  (abstract only; not annotated in GOA).
- r4/r5 boundary set by mutual repression with vhnf1; Mauthner neuron formation requires iro7
  [source: PMID:15175248 "it is essential for the formation of the Mauthner neurons in r4"] (abstract only).
- With Irx1b, required for r1-r4 formation and krox20 activation in r3, acting with Meis via
  krox20 element C [PMID:19152797] (abstract only).
- All hindbrain/neural evidence is morpholino-based. The 2015 TALEN mutants did not show the
  morpholino body-axis defects [source: PMID:26555055 "We did not, however, observe the body axis defects reported using irx7 morpholinos, although we cannot exclude residual Irx7 protein in our mutants"].
  Nobody has re-examined the hindbrain in irx7 mutants, as far as the search found.

## Retina

- PMID:18753621 (Leung et al. 2008, factorial microarray of brg1/smarca4 yng retinas): irx
  genes, irx7 among them, were Brg1-regulated, and the abstract says the Irx family was
  followed up. ZFIN annotated three IMP rows from it. Full text not accessible here. The 2012
  paper confirms an earlier irx7 knockdown with retinal defects in this reference [8]
  [source: PMID:22540019 "Together with the issues in retinal development in an initial Irx7 knockdown [8]"];
  [8] is identified as the Smarca4 microarray study by the intro text
  ("A recent microarray study of chromatin remodeling on zebrafish retinal differentiation have identified 731 genes regulated by Smarca4").
- PMID:22540019 (full text): irx7 expressed in the prospective INL; two morpholinos (splice and
  translation), Western blot shows protein knockdown, partial mRNA rescue. Lamination,
  INL and photoreceptor differentiation, and neurite projection into the IPL are compromised.
- PMID:23557786: Irx7 knockdown changes expression of 12 Smarca4-regulated genes (abstract).

## Pharyngeal skeleton (hyoid joint)

- PMID:26555055 (full text read): irx7 and irx5a are expressed at the hyoid (second arch) joint;
  expression requires Edn1 and Moz, is ventrally expanded in hand2 mutants and repressed by
  Bmp. irx7 TALEN mutants (el538, el540) lose the hyoid joint (63% single, 100% with irx5a),
  with raised col2a1a, acana, Col2a1 and Alcian staining at the joint, reduced trps1:GFP, and a
  shorter symplectic. Defects are confined to the hyoid joint
  [source: PMID:26555055 "Some irx7el538; irx5ael574 double mutants were adult viable despite the persistence of the fused hyoid joint (Figure 2G), with no apparent defects in other joints (including the jaw joint)."]
  Misexpressed Irx7 blocks cartilage matrix cell-autonomously in vivo and in ATDC5 cells.
  An R2 col2a1a enhancer is derepressed in irx7 mutants; partial deletion of its first Irx
  site causes ectopic expression in the hyoid joint; EMSA shows Irx5a (not Irx7) and Sox9a
  bind that site.
- Note for the module: irx7 is a hyoid-joint gene, not a first-arch jaw-joint gene; the jaw
  joint is the territory of nkx3.2.
- PMID:34338288 (full text): in combination with IrxAb cluster loss, irx7 is required for
  anterior cranial neural crest formation and the anterior facial skeleton; irx7 loss also
  causes fusions across the hyoid joint and several other cartilage fusions in compound
  mutants, some via ectopic perichondral chondrogenesis. Not annotated in GOA (curation gap:
  e.g. neural crest formation by IGI; left as a gap, not a NEW row, because the evidence is
  combinatorial).

## Annotation decisions (summary)

- Kept the homeodomain TF MF rows and the nucleus rows (IBA and IEA).
- Transcription: GO:0006357 IBA accepted; NEW GO:0000122 (IMP, PMID:26555055) for the
  repression of the col2a1a R2 enhancer and cartilage-matrix genes. Comparator check: human
  IRX1 (P78414) and IRX2 (Q9BZI1) carry GO:0000122 and GO:0001227 by IDA (QuickGO, 2026-12-13).
- GO:0032330 rows MODIFY to GO:0061182 negative regulation of chondrocyte development
  (live in QuickGO; ancestors include GO:0032331 and GO:0032330): the joint cells are committed
  (sox10+, trps1+) chondrocytes whose maturation is held back.
- Hyoid joint (GO:0072498) and hindbrain development (GO:0030902) treated as core; retina,
  neuron differentiation and hindbrain morphogenesis as non-core; cell development TOO_GENERAL.

## Not verified

- PANTHER trees for the IBA nodes (PTN002257217, PTN000129978) could not be read here (`just
  phylo` data host blocked).
- Full texts of PMID:15175248, 19152797, 18753621, 11973265 not available; GOA rows from them
  were judged from abstracts, deferring to ZFIN for assay details.
- `--terms` ontology validation not run (blocked); authored GO ids checked one by one in QuickGO.

## Second review fixes (2026-12-13)

- GO:0003677 DNA binding (IEA) and GO:0006355 regulation of DNA-templated transcription (IEA):
  ACCEPT changed to TOO_GENERAL. Their own evidence stops at the general term and the specific
  terms (GO:0000978; GO:0006357 and NEW GO:0000122) are asserted on other rows, so per the
  sibling-gene convention these are TOO_GENERAL, not ACCEPT or MODIFY.
- GO:0000978 IBA: the EMSA quote (Irx5a and Sox9a binding the R2 site) removed from supported_by
  and kept in the reason as paralog context only; it says nothing directly about Irx7.
- Hindbrain core function (GO:0030902): kept in core_functions and the row kept ACCEPT in
  deference to the curator's IGI, but the description now states the caveat (morpholino-only,
  two abstract-only papers; TALEN mutants did not reproduce the morpholino body-axis defects and
  no mutant hindbrain phenotype is reported). The row's reason says the same.
- Description: expression now follows PMID:11731254 (stripes in the diencephalon, midbrain and
  hindbrain), not "midbrain and anterior hindbrain"; a finding quote for that sentence added.

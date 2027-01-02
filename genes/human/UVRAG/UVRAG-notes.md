# UVRAG review notes

## Scope

UVRAG is reviewed here in the proteostasis-network neighborhood around class III PI3K complexes and late autophagy/endolysosomal trafficking. PN entries without PMIDs were used only as search/context cues, not as evidence.

## Evidence synthesis

UVRAG is a Beclin 1/class III PI3K complex regulator. The original autophagy paper identifies UVRAG as a "positive regulator of the Beclin1-PI(3)KC3 complex" and states that "UVRAG-mediated activation of the Beclin1-PI(3)KC3 complex promotes autophagy" [source: PMID:16799551 "positive regulator of the Beclin1-PI(3)KC3 complex"] [source: PMID:16799551 "UVRAG-mediated activation of the Beclin1-PI(3)KC3 complex promotes autophagy"]. The C1/C2 split is important: mammalian Atg14 and UVRAG both bind Beclin 1/Vps34 but "Atg14, and UVRAG are not present in the same complex", supporting UVRAG as the type II/PI3KC3-C2 subunit rather than the ATG14 C1 subunit [source: PMID:18843052 "Atg14, and UVRAG are not present in the same complex"].

The best-supported PN-relevant process is autophagosome maturation and late endolysosomal fusion. UVRAG "interacts with the class C Vps complex" and that interaction "stimulates Rab7 GTPase activity and autophagosome fusion with late endosomes/lysosomes" [source: PMID:18552835 "interacts with the class C Vps complex"] [source: PMID:18552835 "stimulates Rab7 GTPase activity and autophagosome fusion with late endosomes/lysosomes"]. Pacer/RUBCNL further links UVRAG to autophagosome-specific PI3KC3/HOPS recruitment: "Pacer recruits PI3KC3 and HOPS complexes to the autophagosome" and the paper explicitly frames this in "autophagosome maturation" [source: PMID:28306502 "Pacer recruits PI3KC3 and HOPS complexes to the autophagosome"] [source: PMID:28306502 "autophagosome maturation"]. UniProt also summarizes UVRAG as a PI3KC3-C2 subunit that "mediates formation of phosphatidylinositol 3-phosphate" and is "involved in maturation of autophagosomes and endocytosis" [source: file:human/UVRAG/UVRAG-uniprot.txt "PI3KC3-C2) that mediates formation of phosphatidylinositol 3-phosphate"] [source: file:human/UVRAG/UVRAG-uniprot.txt "involved in maturation of autophagosomes and endocytosis"].

UVRAG also has a real endosomal/Golgi-ER trafficking role that should be retained but not mistaken for the PN class III PI3K component term. A PtdIns(3)P/ER tethering study identifies UVRAG as "a phosphatidylinositol-3-phosphate (PtdIns(3)P)-binding protein" and says it "acts as an integral component of the RINT-1-containing ER tethering complex" [source: PMID:24056303 "phosphatidylinositol-3-phosphate (PtdIns(3)P)-binding protein"] [source: PMID:24056303 "acts as an integral component of the RINT-1-containing ER tethering complex"]. It also connects autophagy to ATG9 transport by reporting that UVRAG works with the "Bif-1-beclin-1-PI(3)KC3 complex to mobilize Atg9 translocation" [source: PMID:24056303 "Bif-1-beclin-1-PI(3)KC3 complex to mobilize Atg9 translocation"].

SNARE/HOPS binding is specific enough to preserve where GOA has SNARE binding or SNARE complex assembly. UVRAG "mediates viral endocytic transport and membrane penetration through interactions with the class C vacuolar protein sorting (C-Vps) tethering complex and endosomal glutamine-containing SNAREs" and the authors conclude that UVRAG regulates viral entry "by assembling a specific fusogenic SNARE complex" [source: PMID:24550300 "interactions with the class C vacuolar protein sorting (C-Vps) tethering complex and endosomal glutamine-containing SNAREs"] [source: PMID:24550300 "by assembling a specific fusogenic SNARE complex"]. This virus-entry case is host-pathogen context, but it supports the biochemical SNARE/HOPS interaction axis summarized by UniProt.

The DNA repair and centrosome/chromosome annotations are experimentally supported but non-core for the proteostasis review. UVRAG "promotes DNA double-strand-break repair by directly binding and activating DNA-PK in nonhomologous end joining", and the same study reports that disrupting its centrosome association causes "centrosome instability and aneuploidy" [source: PMID:22542840 "promotes DNA double-strand-break repair by directly binding and activating DNA-PK in nonhomologous end joining"] [source: PMID:22542840 "centrosome instability and aneuploidy"]. These should be retained as non-core rather than removed.

## Curation calls

- Treat UVRAG as the UVRAG-containing class III PI3K complex II regulatory/adaptor subunit. Replace generic `GO:0035032 phosphatidylinositol 3-kinase complex, class III` and `GO:0032991 protein-containing complex` rows with `GO:0034272 phosphatidylinositol 3-kinase complex, class III, type II`.
- Accept or keep core-relevant rows for `GO:0097352 autophagosome maturation`, `GO:1901098 positive regulation of autophagosome maturation`, `GO:0036092 phosphatidylinositol-3-phosphate biosynthetic process`, `GO:0000149 SNARE binding`, and `GO:0035493 SNARE complex assembly`.
- Keep endosome/lysosome/autophagosome locations, but mark very broad cellular component rows as non-core or over-annotated where more specific locations exist.
- Mark generic `GO:0005515 protein binding` rows as over-annotated. The underlying interactions are often real, but the term is not informative for gene function; the useful annotations are complex membership, SNARE binding, HOPS/class C VPS interaction context, and DNA-PK/centrosome non-core biology.
- Keep DNA repair, NHEJ, DNA-PK colocalization, centrosome cycle, chromosome segregation, and related localization rows as non-core.

## Falcon

Falcon deep research was started for UVRAG on 2026-06-02. The run timed out after the configured 600 seconds and did not produce `UVRAG-deep-research-falcon.md`; the review therefore relies on local UniProt, GOA, Reactome, and cached publication evidence.

## 2026-11-06 ORGANELLES ER batch 4 (endoplasmic reticulum rows)

- Rows: GO:0005783 IEA (GO_REF:0000044, SL-0095, located_in) and IDA (PMID:24056303, part_of). Both stay KEEP_AS_NON_CORE; reasons extended and quotes added.
- The IEA maps UniProt "Endoplasmic reticulum {ECO:0000269|PubMed:24056303}", so both rows rest on one paper. PMID:24056303 is abstract-only in the cache, but the abstract says it directly: [source: PMID:24056303 "UVRAG, a beclin-1-binding autophagic factor, as a phosphatidylinositol-3-phosphate (PtdIns(3)P)-binding protein that depends on PtdIns(3)P for its ER localization"], and UVRAG "acts as an integral component of the RINT-1-containing ER tethering complex"; "autophagy caused the dissociation of UVRAG from the ER tether".
- UVRAG has no TM or signal peptide (C2 domain, coiled coil), so this is a recruited peripheral pool. It stays at the root, with no ER membrane row.
- The part_of qualifier on the IDA reads as membership of the ER-bound RINT-1 tether and is left unchanged.
- The GO:0005783 that appears as a proposed replacement on the Reactome ERGIC-membrane row was not touched.

## 2026-11-22 ORGANELLES lysosome batch 2

- GOA has two GO:0005764 rows (IEA GO_REF:0000044; IDA PMID:19270696). The review mentions GO:0005764 five times: the two rows, one proposed replacement on the out-of-scope GO:0000323 lytic vacuole IBA row (MODIFY to lysosome, late endosome, autophagosome), and two core_functions locations. No NEW rows and no drift.
- PMID:18843052 (Itakura et al. 2008; PMC2592660): PMC and Europe PMC returned no full text. Abstract: [source: PMID:18843052 "UVRAG primarily associates with Rab9-positive endosomes"]. PMID:19270696 (Matsunaga et al. 2009): abstract-only, no PMC copy; its abstract places GFP-Rubicon, not UVRAG, at the endosome/lysosome.
- Call: both rows ACCEPT -> KEEP_AS_NON_CORE on curator deference (rule 9); lysosome removed from both core_functions.locations. UNDECIDED is the close alternative if the unread figures rest only on LysoTracker or LAMP2. Recruited cytosolic subunit, mTORC1-regulated, so no tethering route.
- The lytic vacuole row's proposed replacement still lists lysosome; left for the vacuole series.

### Review follow-up (2026-11-22)

- The GO:0000323 lytic vacuole MODIFY row now carries a re-reading note: the lysosome replacement is retained as a non-core location only; action left for the vacuole series.

## 2026-11-24 ORGANELLES endosome batch 2

Stage rows and the GO:0000323 row checked under rule 11 (no GO:0005768 root row exists).

- GO:0005770 late endosome (IEA, IDA PMID:19270696): stay ACCEPT (core). The curated line behind
  the UniProt item names a late stage marker in its abstract:
  [source: PMID:18843052 "UVRAG primarily associates with Rab9-positive endosomes"]. PMC2592660 returned no
  full text from the PMC API, so endogenous versus tagged protein is unchecked. The activity is
  placed at this stage by PMID:18552835 (class C Vps complex, Rab7 activity and autophagosome
  fusion with late endosomes/lysosomes) and PMID:24550300 (fusogenic SNARE assembly).
- GO:0005769 early endosome (IEA, EXP PMID:18552835, IDA PMID:19270696): ACCEPT to
  KEEP_AS_NON_CORE. All three papers are abstract-only (PMC2878716 also returned no text); none
  names an early endosome marker, PMID:19270696's abstract is about GFP-Rubicon, and UniProt
  notes colocalisation with early endosomes is only partial (PMID:24056303). Kept on deference as
  a minor pool; removed from the first core function's locations.
- GO:0000323 lytic vacuole IBA: MODIFY to KEEP_AS_NON_CORE, replacements removed. The PAINT IBD at
  PTN000389174 (PTHR15157) is seeded only by Q9P2Y5; lysosome is_a lytic vacuole (OAK), so the row
  stands on UVRAG's lysosome lines, which are KEEP_AS_NON_CORE. Late endosome and autophagosome are
  not lytic vacuoles, so they could not be MODIFY replacements. WRONG_QUALIFIER CHECK (GO_CENTRAL).
  The MODIFY-without-propagation_review warning is gone.
- GO:0031410 cytoplasmic vesicle MODIFY row: action unchanged; the coordinator dropped early endosome
  from its replacements in this batch, since the early endosome rows are now non-core.

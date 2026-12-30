---
title: "Archaeal GO annotation error patterns"
species: [METTH, METJA, METS5, SACS2, ACIAM, SULAC, 9EURY, KORCO]
autolink_exclude: [Delta]
---

# Archaeal GO annotation error patterns

[Back to the ARCHAEA project](../ARCHAEA.md)

This catalogue records recurring ways that GO annotation goes wrong for
archaeal gene products. Each entry names the pipeline involved, gives an
example from a completed review, and says what a fix might look like. It
was started from the five-gene pilot (October 2026): Msed_0709, sor, lacS,
mcrA (*Methanothermobacter*) and cdvB.

The five pilot genes had 20 GOA rows between them: 17 electronic (IEA or
IBA), one ISS, and two EXP (both on *Methanothermobacter* mcrA).

## 1. A neofunctionalized paralog inherits its ancestor's annotation

- **Pipelines:** PANTHER TreeGrafter (GO_REF:0000118), InterPro2GO
  (GO_REF:0000002), UniProt ARBA naming.
- **Example:** METS5/Msed_0709 (A4YEN2), the malonyl-CoA/succinyl-CoA
  reductase of the 3HP/4HB CO2-fixation cycle. It evolved from
  aspartate-semialdehyde dehydrogenase (ASD) by gene duplication. It
  carried ASD activity (GO:0004073), threonine biosynthesis (GO:0009088)
  and amino acid biosynthetic process (GO:0008652); all three were
  removed. The genuine *M. sedula* ASD, Msed_1700 (A4YHF3), shares the
  PANTHER subfamily (PTHR46718:SF1) and the InterPro signatures, so both
  genes receive the same GO set.
- **The error also runs the other way:** ARBA rules ARBA00067001 (name)
  and ARBA00052213 (EC 1.2.1.75 catalytic activity) name the true ASD,
  Msed_1700, as a malonyl-CoA reductase. Both rules have only two
  conditions: FunFam 3.40.50.720:FF:000411 (itself named
  "Aspartate-semialdehyde dehydrogenase", covering both paralogs) and the
  taxon Archaea. Of the 40 archaeal UniProt entries matching the FunFam, 38
  carry the rule's EC 1.2.1.75 naming; of those 38, 17 match MCR-type CDD
  models, 17 match only ASD-type models (probably misnamed true ASDs,
  including Msed_1700 and *Sulfurisphaera tokodaii* ST1242) and 4 match
  neither. No GO row derives from this naming yet.
  The Msed_1700 review (genes/METS5/Msed_1700/) accepts its ASD terms.
- **Possible fix:** split the malonyl-CoA reductase clade into its own
  PANTHER subfamily, and add the CDD models as conditions in the ARBA
  rules: cd23940/cd24150 for MCR, cd18130/cd02315 for ASD. NCBIfam
  TIGR00978 (asd_EA) cannot be used, because both paralogs carry it.
- **Structured record:** rule reviews
  `rules/arba/ARBA00067001/ARBA00067001-review.yaml` (name) and
  `rules/arba/ARBA00052213/ARBA00052213-review.yaml` (catalytic activity),
  both action MODIFY, with the per-protein classification in
  `rules/arba/ARBA00067001/RESULTS.md`: of 38 rule-annotated entries, 17
  are MCR-type, 17 ASD-type and 4 unclassified. No GO row derives from the
  rules yet, but a new malonyl-CoA reductase GO term would carry the error
  into GO through Rhea-to-GO mapping, so the rules should be fixed first.
- **Where else to look:** other enzymes of the 3HP/4HB cycle and other
  archaeal pathways that recruited enzymes from amino acid metabolism.
- **Example (leads round):** METJA/hmd (Q58194), the [Fe]-hydrogenase. 43 of
  the 50 Hmd entries sit in the pyrroline-5-carboxylate reductase subfamily
  PTHR11645:SF0, and Q58194 inherits P5C reductase activity and proline
  biosynthesis by IBA from node PTN000182176, whose seeds are all genuine P5C
  reductases. Hmd reduces methenyl-H4MPT with H2 at its iron-guanylylpyridinol
  cofactor and uses no NAD(P)H; its pairwise similarity to P5C reductases is at
  background level (`genes/METJA/hmd/hmd-bioinformatics/RESULTS.md`). The review
  removes both rows; the PTHR11645 family review already lists Q58194 as an
  exception.

## 2. A plant-seeded PAINT node is propagated to an archaeal enzyme

- **Pipeline:** PANTHER/PAINT IBA.
- **Example:** SACS2/lacS (P22498), the GH1 beta-glycosidase. It carried
  galactosyltransferase activity (GO:0008378) by IBA from node
  PTN008498319, whose only experimental seed is Arabidopsis SFR2, a
  galactolipid transferase that has lost hydrolase activity. Of the 58
  GO:0008378 IBA rows citing that node, lacS is the only non-plant one. The
  row was removed.
- **Latent risk:** the same node has a negated IRD for beta-glucosidase
  activity (GO:0008422), an activity that has been measured directly in
  lacS.
- **Possible fix:** restrict the SFR2 IBD to the plant clade, or move the
  archaeal GH1 enzymes out of the SFR2-named subfamily (SF209).

## 3. Eukaryotic compartment terms on archaeal ESCRT-III homologs

- **Pipelines:** InterPro2GO (GO_REF:0000002), TreeGrafter
  (GO_REF:0000118).
- **Example:** cdvB itself is not affected, because its InterPro family is
  IPR053654 (CdvB). But InterPro2GO maps IPR005024 (Snf7) to vacuolar
  transport (GO:0007034) on about 41 archaeal ESCRT-III/CdvB homologs,
  including Sulfolobales proteins such as Q972B4 (ST1214) and A4YHE8
  (Msed_1695). TreeGrafter puts multivesicular-body and
  endosome-to-vacuole transport terms (GO:0032511, GO:0043328) on Asgard
  archaeal ESCRT proteins.
- **Why it is wrong:** archaea have no vacuole or endosome. The archaeal
  process is Cdv-dependent cytokinesis (GO:0061639).
- **Possible fix:** add a Eukaryota taxon restriction to the IPR005024 to
  GO:0007034 mapping.

## 4. A subcellular-location description is mapped to the wrong compartment

- **Pipeline:** UniProt SubCell mapping (GO_REF:0000044).
- **Example:** SULAC/cdvB (Q4J924) carried nucleoid (GO:0009295). The
  UniProt note says the protein forms bands *between* segregating
  nucleoids at mid-cell. The controlled value "Cytoplasm, nucleoid" and
  the mapping turned this into a nucleoid location. Modified to cell
  division site (GO:0032153).
- **Where else to look:** CdvA, CdvC and other archaeal division-site
  proteins described relative to nucleoids.

## 5. Under-annotation: experimental evidence never reaches GO

- **Example:** ACIAM/sor (P29082), sulfur oxygenase/reductase. Only five
  proteins in GOA carry GO:0033755, all by IEA. No SOR has an experimental
  GO annotation or any process term, despite biochemistry since 1989 and
  more than ten crystal structures. UniProt records experimentally
  supported iron-binding residues (86, 90, 114), but GOA has no metal- or
  iron-binding row.
- **Example:** cdvB had no process term at all. GO:0061639 Cdv-dependent
  cytokinesis, the term created for this machinery, has no annotations
  for any organism in GOA.
- **Action:** the pilot reviews propose NEW annotations for these with
  IDA evidence.

## 6. Generic or misleading terms where the archaeal biology is known

- **Generic methanogenesis.** InterPro2GO assigns methanogenesis
  (GO:0015948) to MCR family members even where the organism's only route
  is known. *Methanothermobacter* strain Delta H grows only on H2 and CO2,
  so its mcrA was modified to methanogenesis, from carbon dioxide
  (GO:0019386).
- **Missing GO terms for archaeal pathways.** GO has no activity terms for
  malonyl-CoA reductase (NADP+, EC 1.2.1.75) or succinyl-CoA reductase
  (NADP+, EC 1.2.1.76), and no term for the 3HP/4HB cycle. Carbon fixation
  by 3-hydroxypropionate cycle (GO:0043427) describes the *Chloroflexus*
  bicycle, a different pathway. The Msed_0709 review proposes three new
  terms.
- **Look-alike term.** Aerobic sulfur oxidation (GO:0070220) is defined
  through the sulfur dioxygenase reaction (EC 1.13.11.18), not the
  sulfur oxygenase/reductase reaction, so the sor review avoided it.
- **Default NAD binding.** InterPro2GO maps the Rossmann-fold domain
  IPR000534 to NAD binding even for NADPH-specific enzymes such as
  Msed_0709. The row was removed.

## 7. Evidence attributed to one isoenzyme from a mixed assay

- **Example:** one of the two EXP rows for coenzyme-B
  sulfoethylthiotransferase activity on *Methanothermobacter* mcrA cites a
  cell-extract assay (PMID:3122735). Extracts contain both MCR isoenzymes
  (MCR I and MCR II), so the activity cannot be attributed to MCR I alone.
  The row was accepted, because the activity itself is not in doubt, and
  the caveat is recorded in the review.

## 8. InterPro2GO puts catalytic activity on non-catalytic proteasome alpha subunits

- **Pipeline:** InterPro2GO (GO_REF:0000002), IPR019982 (archaeal
  proteasome alpha subunit) to threonine-type endopeptidase activity
  (GO:0004298) with `enables`.
- **Example:** HALVD/psmA1 (Q9V2V6). The alpha subunits form the gated
  outer ring of the 20S core particle; the catalytic nucleophile is the
  N-terminal threonine of the beta subunit. The InterPro row and three
  endopeptidase rows (2 IDA, 1 ARBA IEA) were modified to structural
  constituent of proteasome (GO:0140756), the same choice as the repo's
  human PSMA1 review, with `contributes_to` GO:0004298 in core_functions.
- **Scale:** about 786 archaeal GO:0004298 rows in QuickGO come from this
  mapping.
- **Possible fix:** drop the mapping or change it to `contributes_to`.

## 9. Ubiquitin-dependent terms on organisms without ubiquitin

- **Pipeline:** InterPro2GO, IPR000426 (proteasome alpha subunit N-terminal
  domain) to ubiquitin-dependent protein catabolic process (GO:0006511).
- **Example:** HALVD/psmA1. Archaea have no ubiquitin; *Haloferax* uses
  SAMP conjugation, and its link to proteasomal degradation is indirect.
  The row was removed.
- **Scale:** about 888 of the 910 archaeal GO:0006511 rows in QuickGO come
  from this mapping.
- **Possible fix:** add a Eukaryota taxon restriction to the mapping.
- **Implemented as CR-0003 (2026-10-31, with a module-context condition; changed to a
  Eukaryota condition on 2026-11-12, which removes all archaeal rows).** The module
  version was evaluated on all 610 archaeal proteomes with an IPR000426 member: the ubiquitin relay is absent from 501
  complete proteomes, so the rule removes 733 of the 888 archaeal rows (83%).
  It keeps the term in two Asgard archaea and *Candidatus* Methanoplasma
  termitum, which encode a UBC E2, a ubiquitin-like protein and a RING
  protein, and in 106 proteomes too incomplete to call the relay absent
  (`rules/curated/context/RESULTS.md`).

## 10. Microbial rhodopsin pumps annotated as channels

- **Pipeline:** InterPro2GO, IPR018229 (rhodopsin retinal-binding site) to
  monoatomic ion channel activity (GO:0005216); proteorhodopsin also gets
  light-activated channel activity (GO:0010461) through IPR017402.
- **Example:** HALSA/bop (P02945), bacteriorhodopsin, a light-driven proton
  pump. The channel row was removed. The same row is on every microbial
  rhodopsin pump checked: halorhodopsins P0DMH7, P15647 and P33742,
  sensory rhodopsin II P42196 and proteorhodopsin Q9F7P4.
- **Why it is wrong:** among microbial rhodopsins only the algal
  channelrhodopsins are channels.
- **Possible fix:** remove the channel mapping from IPR018229 (it is a
  retinal-binding-site signature shared by pumps, sensors and channels).

## 11. The Chloroflexus 3-hydroxypropionate cycle term on the archaeal 3HP/4HB cycle

- **Pipelines:** UniProt ARBA (GO_REF:0000117), plus one IDA row.
- **Problem:** GO:0043427 carbon fixation by 3-hydroxypropionate cycle is
  defined as the pathway "by which two molecules of carbon dioxide are fixed
  to form glyoxylate", with malyl-CoA cleaved to acetyl-CoA and glyoxylate.
  That is the Chloroflexus bicycle. The crenarchaeal 3HP/4HB cycle regenerates
  acetyl-CoA through 4-hydroxybutyrate and has no malyl-CoA lyase.
- **Scale:** 729 of the 766 GO:0043427 annotations in QuickGO (2026-10-31) are
  on archaeal proteins, 727 of them from ARBA.
- **Examples:** METS5/Msed_1456 (IDA and ARBA rows modified); Msed_0709,
  Msed_2001, Msed_1424 and Msed_0406 use GO:0015977 carbon fixation instead.
- **Possible fix:** create the proposed term "carbon fixation by
  3-hydroxypropionate/4-hydroxybutyrate cycle" and repoint the ARBA rules to it.

## 12. A Swiss-Prot name and EC number for the wrong step of a pathway

- **Example:** METS5/Msed_1424 (A4YGN0) is named succinate-semialdehyde
  dehydrogenase (acetylating), EC 1.2.1.76, with RHEA:26450. The purified
  native enzyme is the NADPH succinic semialdehyde reductase, the next step
  (PMID:19684143), and EC 1.2.1.76 belongs to Msed_0709 from the same paper.
  The protein is a zinc alcohol dehydrogenase (IPR002328), not an aldehyde
  dehydrogenase.
- **Risk:** no GO row derives from it yet, but a succinyl-CoA reductase GO
  term mapped from RHEA:26450 would carry the error into GO.

## 13. EC-to-GO chain-length mismatch

- **Example:** METS5/Msed_0406. EC 6.2.1.2 (butanoate--CoA ligase) maps to
  GO:0031956 medium-chain fatty acid-CoA ligase activity, which GO defines for
  C6 to C12; the enzyme acts on C2 to C5 acids. Modified to GO:0031955
  short-chain fatty acid-CoA ligase activity, including the IDA row.

## 14. TreeGrafter and SubCell terms from the wrong reaction or a weak prediction

- **Synthase for synthetase:** PANTHER node PTN008683229 (PTHR43605) gives
  Msed_0406, an AMP-forming acyl-CoA ligase, GO:0004321 fatty-acyl-CoA
  synthase activity (the fatty acid synthase reaction) and fatty acid
  biosynthesis, in an archaeon whose membrane lipids are isoprenoid ethers.
- **Membrane from one predicted helix:** Msed_0406 has a UniProt
  transmembrane prediction (ECO:0000255) inside its N-terminal domain, but was
  purified from the soluble fraction and has crystal structures. This is a
  sub-pattern of pattern 4.
- **Family-founder process terms:** Msed_2001 inherits fatty acid
  beta-oxidation from the ECHS1-named crotonase subfamily, and Msed_1456
  acetyl-CoA biosynthesis from the acetyl-CoA synthetase family (pattern 1).

- **Example (round 6):** METTH/frhB (P19499). TreeGrafter node
  PTN001263539 gives GO:0052592 oxidoreductase activity, acting on CH or CH2
  groups, with an iron-sulfur protein as acceptor. The family PTHR31332 is
  named after plant 7-hydroxymethyl chlorophyll a reductase, a
  ferredoxin-dependent enzyme; Frh oxidises H2 and reduces F420. The review
  removes the row and flags the node for PANTHER.
- **Example (round 7):** METTH/MTH_1559 (FwdB, O27601), the tungsten-pterin
  subunit of formylmethanofuran dehydrogenase. One TreeGrafter node,
  PTN002875529 (PTHR43105, respiratory nitrate reductase), gives it NADH
  dehydrogenase activity, membrane and respiratory electron transport chain.
  Fwd is a soluble cytoplasmic enzyme that uses ferredoxin, not NAD(H); the
  review removes all three rows.

## 15. An experimental row with the wrong cofactor variant of the activity

- **Example:** METS5/Msed_1426 (A4YGN2), acryloyl-CoA reductase. A UniProt IDA
  row assigns GO:0043958 acryloyl-CoA reductase (NADH) activity, but the cited
  paper (PMID:19429610) reports that the enzyme [source: PMID:19429610 "did not act on either NADH or crotonyl-CoA"]. Corrected to GO:0043957, the NADPH term, which an EXP row
  already carried. Worth reporting to UniProt.

## 16. Whole-complex activity on a single subunit

- **Example:** METS5/Msed_1375, the carboxyltransferase subunit of the
  acetyl-CoA/propionyl-CoA carboxylase, received propionyl-CoA carboxylase
  activity from TreeGrafter and ligase activity from InterPro2GO; the ATP-using
  ligation belongs to the biotin carboxylase subunit. The PANTHER node also
  misses the enzyme's equal activity on acetyl-CoA. A wider form of pattern 8.
- **Example:** METS5/Msed_2055, the separately encoded B12-binding subunit of
  methylmalonyl-CoA mutase. InterPro2GO maps the MCM B12-binding domain
  (IPR006159) to isomerase activity with `enables`; in split-subunit mutases the
  protein matching it binds the cofactor but does not catalyse alone (active
  enzyme needs both subunits, PMID:22752162).

- **Examples from round 5 (methanogenesis):** METTH/frhA, the [NiFe] large
  subunit of F420-reducing hydrogenase FrhABG, carries coenzyme F420
  hydrogenase activity with `enables` (GO_REF:0000120); FrhA splits H2 but F420
  is reduced at FrhB. METJA/mtrA, the cobamide-carrying subunit of the
  eight-subunit Na+-pumping methyltransferase MtrA-H, carries the complex's
  tetrahydromethanopterin S-methyltransferase activity (InterPro2GO IPR005778);
  MtrH demethylates methyl-H4MPT (PMID:10338124). METJA/hdrA, the
  flavin-bifurcating subunit of HdrABC, carries CoB--CoM heterodisulfide
  reductase activity, but the disulfide is cleaved at HdrB (PMID:28818947). All
  three reviews record the activity as `contributes_to` in core functions.
- **Downstream effect (round 7):** METTH/mtrH (O27224), a soluble subunit with
  no membrane anchor, carries sodium ion transmembrane transport from GO's
  logical inference (GO_REF:0000108), only because the whole-complex
  methyltransferase activity was first put on it. FwdB (MTH_1559) carries the
  whole formylmethanofuran dehydrogenase activity with `enables`, though it
  catalyses only the CO2-to-formate half (PMID:27846502).

## 17. A cofactor's metal annotated as free metal-ion binding

- **Example:** METJA/mtrA (Q58261). InterPro2GO maps IPR005778 (MtrA) to
  GO:0050897 cobalt ion binding. The cobalt is held in the corrin ring of a
  cobamide prosthetic group, coordinated by a conserved histidine
  (PMID:27324530); there is no free cobalt site. The review moves the row to
  GO:0031419 cobalamin binding.
- **Same error with nickel:** the F430 nickel of methyl-coenzyme M reductase
  reaches McrA as metal ion binding (UniProt keyword mapping); METAC/mcrA
  moves it to GO:0046906 tetrapyrrole binding and proposes a coenzyme F430
  binding term.
- **Fix:** map cofactor-binding families to the cofactor (cobalamin,
  tetrapyrrole, heme) rather than to its metal. GO:0031419 is defined for
  cobalamin, so a cobamide or corrinoid binding term would fit methanogen
  cofactors better (a suggested question in the mtrA review).

## 18. A complex's cofactor set copied onto every subunit's family entry

- **Example:** METTH/frhA (P19496). InterPro2GO gives IPR017682 (FrhA only)
  GO:0050660 FAD binding and GO:0051536 iron-sulfur cluster binding. FrhA
  holds only the [NiFe] centre; the FAD and the F420 site are on FrhB and the
  four [4Fe-4S] clusters are on FrhG and FrhB (cryo-EM of the
  *M. marburgensis* complex, PMID:23483797, PMID:24569482). The review removes
  both rows.
- **Confirmed across the complex (round 6):** the three Frh subunit entries
  (IPR017682, IPR017679, IPR017681) each carry the same four terms. Checked
  against the structure in the METTH frhB and frhG reviews:

  | Term copied onto every subunit | FrhA (IPR017682) | FrhB (IPR017679) | FrhG (IPR017681) |
  |---|---|---|---|
  | nickel cation binding | right | wrong | wrong |
  | FAD binding | wrong | right | wrong |
  | iron-sulfur cluster binding | wrong | right (one [4Fe-4S]) | right (three [4Fe-4S]) |
  | coenzyme F420 hydrogenase activity | contributes_to | contributes_to | contributes_to |

  Five of the twelve subunit mappings are wrong, and coenzyme F420 binding,
  which only FrhB has, is mapped to none.
- Related to pattern 16, but for cofactor binding rather than activity.

## 19. An acceptor-specific activity from an acceptor-neutral motif

- **Example:** METTH/frhA. InterPro2GO maps IPR018194, the Ni-binding motif
  of every [NiFe]-hydrogenase large subunit, to GO:0008901 ferredoxin
  hydrogenase activity. The motif says nothing about the electron acceptor,
  and Frh reduces F420, not ferredoxin. The review removes the row.
- **A worse case, same term (round 6):** METTH/mtd (Q50501). IPR002844 and
  IPR036080, whose 169 members are all F420-dependent
  methylenetetrahydromethanopterin dehydrogenases (Mtd), map to GO:0008901
  ferredoxin hydrogenase activity. Mtd is not a hydrogenase: it strictly
  requires F420 (PMID:1991149) and uses neither H2 nor ferredoxin. The
  H2-using enzyme for the same step, Hmd, is a different protein with no
  sequence similarity (PMID:7852356). The review removes the row; the
  mapping is wrong for every member.
- **A half-true case (round 7):** METTH/mvhA (Q50783) gets the same term from
  IPR018194. Ferredoxin is one of the two end acceptors of Mvh electrons, but
  it is reduced only by bifurcation coupled to heterodisulfide reduction
  (PMID:21262829), not by the uncoupled H2:ferredoxin reaction the term
  describes. The review modifies the row to the proposed bifurcating
  reaction.

## 20. A term defined for one lineage's enzyme variant used across the family

- **Example:** METJA/hdrA (P60200). GO:0051912 CoB--CoM heterodisulfide
  reductase activity is defined with methanophenazine as the electron acceptor,
  the membrane HdrDE enzyme of Methanosarcinales (EC 1.8.98.1). Hydrogenotrophs
  such as *M. jannaschii* have no methanophenazine; their cytoplasmic HdrABC
  couples heterodisulfide and ferredoxin reduction to H2 oxidation by flavin
  electron bifurcation (EC 1.8.98.5, PMID:21262829), which has no GO term. The
  review proposes one.
- **Scale:** the review counted 952 GO:0051912 annotations in QuickGO, nearly
  all IEA, including bacterial HdrB/C-like proteins.
- **Also through InterPro2GO (round 7):** METTH/hdrB (O27907), the catalytic
  subunit that cleaves the disulfide, gets GO:0051912 from IPR017678
  (heterodisulfide reductase subunit B). The mapping is right in spirit and
  wrong as the term is defined, so the fix belongs in GO, not in InterPro2GO.
  The HdrB entry also has no cluster-binding row, although its CCG domains bind
  the two noncubane [4Fe-4S] clusters (PMID:28818947).
- **Fix:** generalise GO:0051912 to the heterodisulfide reduction itself and
  add one child per electron donor. Compare pattern 11, where a pathway term
  defined for *Chloroflexus* is used for the archaeal cycle.
- **Related lead:** the only IDA row for this term on P60200 cites a
  selenoprotein-labelling paper (PMID:9102456) whose abstract reports no enzyme
  assay, and P60200 is the only donor of PAINT node PTN000078336, which
  propagates the term to two *Korarchaeum cryptofilum* proteins. Recorded as a
  suspected wrong reference in the review; full text not seen.
- **Korarchaeum, resolved (leads round):** KORCO/Kcr_0764 (B1L4Y3). The
  *K. cryptofilum* genome has no methyl-coenzyme M reductase and no coenzyme M
  synthesis genes (UniProt and InterPro survey of taxon 374847,
  `genes/KORCO/Kcr_0764/Kcr_0764-bioinformatics/RESULTS.md`), and its genome
  paper describes a peptide fermenter that never mentions coenzyme M or B
  (PMID:18535141, now cached in full). The Hdr-like genes sit beside a carbon
  monoxide dehydrogenase rather than in a methanogen Hdr arrangement. The IBA
  from PTN000078336 therefore puts a substrate-specific activity on an
  organism without the substrate; the review removes it (a CHECK request for
  the PAINT node) and keeps the protein's FAD and iron-sulfur electron-transfer
  role, with an unknown partner. The second Korarchaeum target, Kcr_1115
  (B1L5Y2), gets the same row from the same node. The MCR-bearing korarchaeote
  is a different organism (PMID:30833730).

## 21. A positive and a NOT row for the same term from the same paper

- **Example:** METJA/cofC (Q58297). UniProt made both `enables` and
  `NOT|enables` GO:0043814 phospholactate guanylyltransferase activity rows,
  IDA, from PMID:18260642, on the same date (2010-09-29), with no annotation
  extension. The paper's abstract reports that activity with kinetic
  constants. Later work that seemed to argue against it (PMID:30952857) used a
  non-cognate partner enzyme, and PMID:35038903 explains the result as an
  artefact of that choice. The review removes the NOT row and records a
  suspected wrong qualifier for UniProt.
- **Scan (round 6):** of the 21 NOT annotations on archaeal proteins in
  QuickGO (2026-11-07), cofC is the only one with a positive row for the same
  term, so this is a single error, not a recurring archaeal pattern. A
  GOA-wide scan would show whether it recurs elsewhere.

## 22. An oxygen-using activity on the F420-dependent members of a shared fold

- **Example:** METTH/mer (O27784), F420-dependent methylene-H4MPT reductase.
  InterPro2GO maps the luciferase-like domain (IPR011251) and superfamily
  (IPR036661) to GO:0016705 oxidoreductase activity acting on paired donors
  with incorporation or reduction of molecular oxygen. That is right for the
  flavin monooxygenases of the fold (bacterial luciferase, alkanesulfonate
  monooxygenase), but Mer binds no flavin, uses no O2 and transfers a hydride
  from reduced F420 (PMID:2298726). The review removes the row.
- **Scale:** within the luciferase-like domain entry IPR011251 (147,506
  UniProtKB entries), the 18 InterPro families of F420-dependent enzymes hold
  51,170, of which 51,118 carry the term (1,491 archaeal); the other 96,336
  are not in an F420 family (UniProt, 2026-11-07). Counting the domain and the
  superfamily entry IPR036661 together, as the CR-0011 validation run does,
  the mappings cover 150,375 entries, the rule keeps 98,872 and drops 51,503.
- **Fix:** curated rule [CR-0011](../../rules/curated/CR-0011.yaml) keeps the
  term for the fold except members of the F420 families. Related to patterns 1
  and 14 (an activity named after the family's best-known member).

## 23. A UniProt keyword for a residue the sequence lacks

- **Example:** METTH/MTH_1559 (FwdB, O27601). PIRNR rule PIRNR005646 adds the
  keyword Selenocysteine. The sequence has no selenocysteine: the tungsten
  ligand is a cysteine (Cys123, aligned to the cysteine ligand in the
  *Methanothermobacter wolfeii* Fwd structure). Some formate dehydrogenase
  family members use selenocysteine there, so the rule's keyword holds for
  only part of its family. Recorded as a UniProt source defect in the review.

## 24. Methanogenesis and a methyl-specific activity on non-methanogenic MCR homologs

- **Pipeline:** InterPro2GO. All seven MCR alpha entries (the family IPR016212 and
  the domain entries IPR003183, IPR008924, IPR009024, IPR009047, IPR015811,
  IPR015823) map to GO:0015948 methanogenesis and GO:0050524
  coenzyme-B sulfoethylthiotransferase activity. ARBA adds the EC 2.8.4.1 name,
  reaction, pathway and methane-forming direction to unreviewed entries.
- **Example (methanotroph):** 9EURY/mcrA__A0A284VQI9, the ANME-2d McrA of
  *Ca.* Methanoperedens. The activity is right (the reaction is reversible); the
  process is wrong, because the organism oxidizes methane (corrected to GO:0046188).
  ANME-2 MCRs sit inside IPR016212, so only a taxon condition can separate them.
- **Example (alkane oxidizer):** 9EURY/mcrA__A0A7R9R780, the ethyl-coenzyme M
  reductase of *Ca.* Ethanoperedens. It lacks IPR016212 and receives both terms from
  the domain entries alone. Process corrected to GO:0043448; activity to a proposed
  ethyl-coenzyme M reductase activity (parent GO:0050497).
- **Fix:** restrict the domain-level mappings to proteins that also match IPR016212
  (or map them to GO:0050497 only), and add a taxon exclusion for ANME lineages to
  the methanogenesis mapping. See [mcrA across clades](mcrA-across-clades.md).

## 25. A UniProt rule applied in full to a paralog that lacks what the rule assumes

- **Pipeline:** HAMAP (UniRule), and the GO terms it carries.
- **Example (leads round):** METTH/mtrA2 (O27134), a 183-residue soluble
  paralog of the Mtr subunit MtrA, outside the mtr operon. HAMAP rule
  MF_01093, written for the membrane-anchored operon subunit, is applied to it
  in full: cell membrane, a single-pass transmembrane segment (residues
  102-118, inside the soluble cobamide domain), EC 7.2.1.4, the Na+-coupled
  reaction and Mtr complex membership. The rule's size range (183-262) and its
  duplicate clause take in the paralogs on purpose, and its transmembrane
  prediction runs on every sequence. mtrA2 aligns only to the first 180
  residues of mtrA1 and has nothing matching its C-terminal anchor
  (`genes/METTH/mtrA2/mtrA2-bioinformatics/RESULTS.md`). The review removes the
  membrane, sodium transport and methyltransferase rows and keeps cobamide
  binding.
- **Scale:** of the 219 entries the rule annotates, 22 are soluble homologues
  (167-204 residues, no C-terminal hydrophobic segment), all in Methanobacteria
  (`rules/unirule/UR000100608/UR000100608-review.yaml`).
- **Fix:** wrap the membrane, complex, EC and reaction statements in a length
  case (`<Length>215>`), which separates the two classes with no overlap. The HAMAP
  rule-review project (PR #7089) scans the other rules with the same shape.

## Leads still open

- **GO:0018537** is named coenzyme F420-dependent N5,N10-*methenyl*tetrahydromethanopterin
  reductase activity, but its definition is the *methylene*-to-methyl reaction
  of Mer; the mer review proposes a rename.

## Related findings from round 2

- **Under-annotation reaches the best-studied archaeal proteins too.**
  bop is the only gene product in GOA annotated to light-driven active
  monoatomic ion transmembrane transporter activity (GO:0015454), with no
  ion named; no archaeal protein in GOA has any retinal-binding term. Two
  of its three experimental rows come from one 1973 abstract. psmA1's six
  IDA rows come from two papers by one lab. See pattern 5.
- **ESCRT-III vacuolar transport (pattern 3) hits paralogs arbitrarily.**
  In *M. sedula*, only Msed_1695 (CdvB2) carries the row, because only it
  also matches Pfam PF03357 / IPR005024; its close paralog Msed_2179
  (CdvB1) escapes. The 41 InterPro2GO rows span about 36 archaeal taxa.
- **Unsupported process terms on ammonia monooxygenase.** The merged NITRP
  amoA review dropped an anammox term (anaerobic respiration, using
  ammonium as electron donor, GO:0019331) from an aerobic ammonia
  oxidizer, and found that GO:0019409 (aerobic respiration, using ammonia
  as electron donor) is defined through hydrazine intermediates, which
  does not fit aerobic nitrification.

## Structured records

The upstream-fixable patterns are recorded in machine-readable form, ready to
send to the resource that owns them:

| Pattern | Record | Verdict | Replacement rule |
|---|---|---|---|
| 1 (ARBA naming) | `rules/arba/ARBA00067001/ARBA00067001-review.yaml`, `rules/arba/ARBA00052213/ARBA00052213-review.yaml` | MODIFY: require MCR-type CDD models | CR-0004 |
| 3 (ESCRT-III vacuolar transport) | `projects/INTERPRO/interpro2go.sssom.yaml`, IPR005024 to GO:0007034 | broadMatch | CR-0001 (Eukaryota), CR-0002 (archaeal Cdv cytokinesis) |
| 6 (default NAD binding) | same file, IPR000534 to GO:0051287 | broadMatch, narrow | none yet |
| 8 (catalytic activity on proteasome alpha) | same file, IPR019982 to GO:0004298 | REMOVE | not needed |
| 9 (ubiquitin terms in archaea) | same file, IPR000426 to GO:0006511 | broadMatch | CR-0003 (Eukaryota; a module-context version was evaluated per proteome) |
| 10 (rhodopsin pumps as channels) | same file, IPR018229 to GO:0005216 and IPR017402 to GO:0010461 | REMOVE | not needed |
| 17 (cofactor metal as free metal-ion binding) | same file, IPR005778 to GO:0050897 | REMOVE, replace with GO:0031419 | not needed |
| 18 (copied cofactor set) | same file, IPR017682 to GO:0050660 and GO:0051536, IPR017679 to GO:0016151, IPR017681 to GO:0016151 and GO:0050660 | REMOVE | not needed |
| 19 (acceptor-specific or wrong-enzyme hydrogenase term) | same file, IPR018194, IPR002844 and IPR036080 to GO:0008901 | REMOVE (the Mtd entries replace with GO:0030268) | not needed |
| 21 (paired positive and NOT rows) | `genes/METJA/cofC/cofC-ai-review.yaml` `source_defects` | WRONG_QUALIFIER, for UniProt | not applicable |
| 22 (oxygen-using activity on F420-dependent fold members) | `projects/INTERPRO/interpro2go.sssom.yaml`, IPR011251 and IPR036661 to GO:0016705 | broadMatch | CR-0011 (excludes 18 F420-dependent families) |
| 25 (HAMAP rule on a soluble paralog) | `rules/unirule/UR000100608/UR000100608-review.yaml` | MODIFY: a length case for the membrane, complex, EC and reaction statements | not needed (the fix is in the HAMAP rule) |

The replacement rules live in [rules/curated](../../rules/curated/README.md).
A taxon or module condition is used only where the lineage or the missing
component is what separates right from wrong members; where the term is wrong
for every member, the record is a removal and no rule is needed.

Patterns 2 (plant-seeded PAINT node on lacS) and 4 (SubCell nucleoid
mapping) are not yet in a structured record: the first belongs with PANTHER
IBA reviews (see [IBA_REVIEW](../IBA_REVIEW.md)), the second with UniProt's
SubCell-to-GO mapping, which has no review file in this repository yet.


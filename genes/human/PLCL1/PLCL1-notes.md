# PLCL1 (inactive phospholipase C-like protein 1 / PRIP-1 / p130; UniProt Q15111) — review notes

## Sources used

- `PLCL1-goa.tsv`: **16 rows, no positive experimental evidence code**. Broken down:
  **6 IBA** from GO_Central (`GO_REF:0000033`; 1 MF, 5 BP), **7 IEA** (5 InterPro2GO
  `GO_REF:0000002` — 2 MF, 3 BP; 1 UniProt SubCell `GO_REF:0000044` — the only CC row;
  1 Ensembl Compara `GO_REF:0000107` — BP), **1 ISS** from YuBioLab (BP), and **2 TAS**
  from PINC (`PMID:7633416`; 1 MF, 1 BP). By aspect that is 4 MF rows, 11 BP rows and
  1 CC row. Thirteen distinct terms: `GO:0004435`, `GO:0035556` and `GO:0120163` each
  appear on two rows, the other ten once (`grep -c GO_REF:0000002` = 5,
  `grep -c GO_REF:0000033` = 6, `grep -c PMID:7633416` = 2). There are no ND rows, no
  NOT rows, no Reactome rows and no byte-identical duplicates.
- `PLCL1-uniprot.txt` (entry version 192, 2026-11-04). **1095 aa, 122728 MW** read off
  the SQ line. Domains: PH 113–223, PI-PLC X-box 398–542, PI-PLC Y-box 585–701, C2
  701–830; coiled coils 894–914 and 1034–1059; no signal peptide and no transmembrane
  segment anywhere in the feature table. Named interaction regions: 83–222 "Interaction
  with PPP1C" and 543–567 "Interaction with GABA A beta subunit" (`ECO:0000250`).
  Two isoforms; isoform 2 (`VSP_031475`) is "Missing" residues 1–98, which truncates the
  front of the PPP1C-interaction region (83–222) but leaves the PH domain (113–223) and
  every other domain intact. `PE 1: Evidence at protein level`.
- `PLCL1-deep-research-affinage.md` (9 citations; audited in detail below). **This record
  is substantially mis-attributed** — see "Affinage audit".
- `interpro/panther/PTHR10336/PTHR10336-paint.tsv` — the cached PAINT IBD/IRD slice for
  the family. It carries all four PAINT nodes behind this gene's six IBA rows.
- `interpro/panther/PTHR10336/PTHR10336-entries.csv` — representative member/subfamily
  inventory (73 lines, a representative subset, so a lead and not proof).
- `interpro/panther/PTHR10336/PTHR10336-review.yaml` — the repo's own family review,
  which assesses **three of the four** nodes used here (`PTN007434641`/`GO:0004435`,
  `PTN002569825`/`GO:0046488`, and `PTN000036885` twice, for `GO:0048015` and
  `GO:0051209`), reaching `SOUND` at every one; only `PTN000818466` is unassessed there.
  Quoted and answered below.
- QuickGO REST: every GO id in this review checked for obsoletion and, where a verdict
  rests on parentage, for ancestry; the mouse (Q3USB7) and rat (Q62688) orthologue
  annotation sets pulled in full; EBI proteins API for seed and donor identities.
- Europe PMC search; `just fetch-pmid` for every PMID cited.
- Blocked here: rest.uniprot.org, current.geneontology.org, data.pantherdb.org,
  reactome.org, alliancegenome.org, informatics.jax.org, rest.genenames.org,
  rest.ensembl.org. **No `just phylo` extract exists and none could be generated**, so
  the PAINT export above stands in for the tree throughout; no node *placement* is
  disputed on tree grounds, only the absence of a loss on the path to this gene.

## Summary of core function

PLCL1 is a **catalytically inactive homologue of the phosphoinositide-specific
phospholipase C (PI-PLC) family**. It keeps the whole PLC-δ1-like domain architecture —
PH, EF-hand pair, split X/Y TIM-barrel catalytic halves, C2 — but UniProt records that
the X-box carries **Asn-458 where the conserved active-site His sits in active PI-PLCs**,
and the entry's FUNCTION block states outright that the protein "Shows no PLC activity
to phosphatidylinositol 4,5-bisphosphate and phosphatidylinositol". Residue 458 of the
Q15111 sequence is indeed N. The protein's official name is "Inactive phospholipase
C-like protein 1" and PANTHER puts it in its own subfamily, `PTHR10336:SF102`, named
"INACTIVE PHOSPHOLIPASE C-LIKE PROTEIN 1". What it does instead is bind and use the
*products* of PLC signalling, and serve as a scaffold for protein phosphatases:

1. **Ins(1,4,5)P3 binding through the PH domain.** The protein was discovered as a
   130 kDa IP3-binding protein from rat brain ("p130"), later renamed PRIP (PLC-related
   but catalytically inactive protein), with a paralogue PRIP-2 (PLCL2).
2. **PP1 binding and inhibition.** Yeast two-hybrid against a human brain cDNA library
   identified the catalytic subunit of protein phosphatase 1α as a p130 partner;
   the interaction inhibits PP1c activity in a concentration-dependent way.
   PRIP also binds PP2A. Thr-93 (Thr-94 in rodent numbering) phosphorylation by PKA
   releases PP1c.
3. **GABA-A receptor trafficking adaptor.** PRIP binds GABARAP and the GABA-A receptor
   β subunits, competes with the γ2 subunit for GABARAP, recruits PP1/PP2A to the
   receptor, and is required for constitutive clathrin/AP2-dependent receptor
   internalization. Prip-1 null mice have impaired Zn2+/diazepam modulation of GABA
   currents, impaired motor coordination, blunted diazepam sedation and
   hypersensitivity to pentylenetetrazol-induced convulsion.
4. **Modulation of IP3-mediated Ca2+ signalling.** In Prip-1 null mouse cortical neurons
   the purinergic Ca2+ rise and the [3H]IP3 pool are both *lower* while PLC activity is
   unchanged; the PH domain binds and inhibits type-1 inositol polyphosphate
   5-phosphatase, so PRIP-1 protects IP3 from hydrolysis.
5. **Peripheral rodent roles**: negative regulation of UCP1-dependent thermogenesis in
   brown adipocytes (Prip1/Prip2 double KO).

Essentially all of the mechanistic work is **rodent** (rat p130, mouse Prip-1/Prip-2
knockouts). The human protein's share is: the cloning and tissue-expression paper, the
human PRIP-1 promoter study, the human brain cDNA library that yielded PP1cα, a hip bone
size GWAS, and HEK293 reconstitution of the internalization assay. GOA has no positive
experimental row of any kind.

## Key papers

- **PMID:7633416** (Kohno et al. 1995, Hum Mol Genet; abstract only). The cloning paper
  and the source of both PINC TAS rows. It identifies the gene in a homozygously deleted
  2q33 region in the SCLC line NCI-H82 and names it PLC-L on sequence grounds alone:
  [source: PMID:7633416 "Since the gene encodes a protein with striking similarity to several members of a family of phospholipase C, we designated this gene as PLC-L (phospholipase C-deleted in lung carcinoma)"], and the functional claim is explicitly
  a suggestion: [source: PMID:7633416 "Since its homology to phospholipase C genes suggests the involvement of the PLC-L gene in inositol phospholipid-based intracellular signaling cascade, it is possible that aberrant expression of the PLC-L gene contributes to the genesis or progression of human lung carcinoma"]. **No enzyme assay anywhere.** This is why the two TAS rows get different
  verdicts: the paper does make an author statement about inositol-phospholipid
  signalling (so `GO:0035556` survives, as a too-general restatement of it), but it never
  states that the protein has phospholipase activity, and the protein is now known not
  to, so `GO:0004629` goes.
- **PMID:11278544** (Yoshimura et al. 2001, JBC; abstract only). PP1cα identified as a
  p130 partner by Y2H of a **human** brain cDNA library, confirmed by overlay, pull-down
  and SPR, with inhibition of PP1c activity and a cellular readout (glycogen
  phosphorylase activity higher in p130-expressing COS-1 cells). The bait is rat p130.
- **PMID:11867528** (Kanematsu et al. 2002, EMBO J; abstract only). GABARAP identified by
  Y2H; p130 competitively inhibits γ2-subunit binding to GABARAP in vitro; p130 knockout
  mice show impaired Zn2+/diazepam modulation of GABA-evoked Cl- current in hippocampal
  neurons and impaired motor coordination.
- **PMID:16754670** (Kanematsu et al. 2006, JBC; abstract only). PRIP-1/PRIP-2 **double**
  knockout neurons: BDNF-dependent inhibition of GABA currents is lost; PRIP associates
  with phosphatases and with β subunits; PRIP colocalizes with GABA-A receptor clusters
  in cultured neurons and with recombinant receptors in HEK293 cells; a β-subunit-binding
  peptide disrupts the colocalization. This is the paper behind the rat **IDA** for
  `GO:0050811` GABA receptor binding (see the QuickGO section).
- **PMID:17254016** (Kanematsu et al. 2007, J Neurochem; abstract only). Constitutive,
  clathrin/AP2-dependent GABA-A receptor internalization in HEK293 cells; PRIP is
  internalized together with the receptor and a PRIP-binding peptide blocks it;
  clathrin heavy chain, AP2 μ2 and β2 and PRIP-1 co-immunoprecipitate with GABA-A
  receptor from brain extract. The construct's species is not stated in the abstract,
  and UniProt tags the corresponding FUNCTION sentence "(By similarity)".
- **PMID:16854455** (Yanagihori et al. 2006, Adv Enzyme Regul; abstract only). PRIP-1/2
  DKO hippocampal and cortical neurons; β3-subunit dephosphorylation kinetics; PP1
  activity near the receptor tracks PRIP phosphorylation; "PRIP binds to and inactivates
  PP1, which is regulated by the phosphorylation of PRIP at threonine 94" (rodent
  numbering; Thr-93 in Q15111, which is a T).
- **PMID:15464766** (Yamaguchi et al. 2004, Brain Res; abstract only). PRIP-1 knockout
  mice are hypersensitive to pentylenetetrazol-induced convulsion. **This is the paper
  behind the mouse IMP for `GO:0032228`** and is not cited by the Affinage record.
- **PMID:15468068** (Harada et al. 2005, J Cell Physiol; abstract only). The Ca2+ paper:
  in PRIP-1-/- mouse cortical neurons the purinergic Ca2+ rise and the [3H]IP3 pool are
  both lower while cortical PLC activity is unchanged, and PRIP-1's PH domain binds and
  inhibits type-1 inositol polyphosphate 5-phosphatase. Note the **direction**: knockout
  *reduces* IP3-mediated Ca2+ signalling, whereas the earlier COS-1 overexpression work
  it cites (Takeuchi et al. 2000) reported inhibition. The sign is system-dependent,
  which is why the unsigned regulation term, not a positive or negative child, is the
  one proposed here.
- **PMID:26706316** (Oue et al. 2016, JBC; abstract only, PMC4759193 listed but no cached
  full text). The source of the ISS row. Prip-KO mice resist HFD-induced obesity, have
  higher night-time energy expenditure and body temperature, and up-regulate UCP1 in
  brown adipocytes; "PRIP negatively regulates UCP1-mediated thermogenesis in brown
  adipocytes". The abstract says "Prip knock-out (KO) mice" without naming the
  paralogue; QuickGO settles it — MGI/YuBioLab coded the mouse row as an **IGI with
  UniProtKB:Q8K394 (mouse Plcl2)**, i.e. the phenotype is from a Prip1/Prip2 double
  knockout.
- **PMID:16952428** (Murakami et al. 2006, Gene; abstract only). Human PRIP-1 gene
  structure, 8 exons, MAZ-dependent promoter; human tissue distribution resembles rodent.
- **PMID:18776929** (Liu et al. 2008, PLoS One). The hip-bone-size GWAS. **This is the
  one cached paper with `full_text_available: true`**; no quote from it is used in a row
  (it supports no annotation), so it is carried as a background reference only.

## PAINT / IBA analysis

All six IBA rows come from four PAINT nodes, and the cached extract matches the GOA
`WITH/FROM` column **item for item** — checked by set difference, not by eye. For each
row the only id in `WITH/FROM` that the extract does not list is the PTN node id itself,
which GOA adds by convention, and **the extract's date equals the GOA DATE column in
every case** (so, unusually, the extract does not post-date these rows):

| term | node | taxon | PAINT date | GOA date | seeds (PAINT / GOA) |
|---|---|---|---|---|---|
| GO:0004435 | PTN007434641 | (blank) | 20260528 | 20260528 | 35 / 36 |
| GO:0046488 | PTN002569825 | (blank) | 20260528 | 20260528 | 10 / 11 |
| GO:0048015 | PTN000036885 | taxon:2759 | 20231108 | 20231108 | 1 / 2 |
| GO:0051209 | PTN000036885 | taxon:2759 | 20181122 | 20181122 | 2 / 3 |
| GO:0007214 | PTN000818466 | taxon:6072 | 20230926 | 20230926 | 2 / 3 |
| GO:0032228 | PTN000818466 | taxon:6072 | 20230926 | 20230926 | 2 / 3 |

**The decisive observation.** The 35 seeds of `PTN007434641` (`GO:0004435`) are active
PI-PLC isozymes across eukaryotes. Every resolvable UniProt seed is one: O75038 PLCH2,
P10894 PLCB1 (bovine), P16885 PLCG2, P19174 PLCG1, P51178 PLCD1, Q00722 PLCB2, Q01970
PLCB3, Q4KWH8 PLCH1, Q86YW0 PLCZ1, Q8N3E9 PLCD3, Q9BRC7 PLCD4, Q9NQ66 PLCB1, Q9P212
PLCE1 (EBI proteins API). **Not one inactive PLC-like protein is among them**: Q15111,
Q9UPR0 (human PLCL2), Q3USB7 and MGI:3036262 (mouse Plcl1), Q8K394 and MGI:1352756
(mouse Plcl2) and RGD 708420 (rat Plcl1) are all absent from the seed string. The same
holds for the 10 seeds of `PTN002569825` (`GO:0046488`) and the two of `PTN000036885`
(`GO:0051209`: MGI:97616 plus P16885 PLCG2). `MGI:97616` **resolves**, despite
informatics.jax.org and alliancegenome.org being blocked: NCBI eutils gives Gene 18804,
symbol **Plcg2**, *Mus musculus*. So that node's two seeds are the mouse and human
orthologues of one active PLC-gamma isozyme, both of which generate the Ins(1,4,5)P3 that
triggers store release — which strengthens the row's argument rather than weakening it,
and the seed is recorded as `SUPPORTS_SOURCE_BUT_NOT_TARGET`, not `UNRESOLVED`. So the
catalysis-derived assertions are
seeded entirely outside the PRIP clade and reach PLCL1 only by descent from a node above
the duplication that produced the inactive branch. PAINT does prune in this family — it
carries an IRD negating `GO:0051209` at `PTN000818609` (taxon:4751, Fungi) and one
negating `GO:0005886` at `PTN002569865` (taxon:117571) — but **there is no IRD or IKR
anywhere on the path to the PRIP/PLCL branch**, which is the curation gap recorded as
three `GO_CENTRAL` source defects.

**The mirror observation, which is why three IBA rows are kept.** `PTN000818466`
(`GO:0007214` and `GO:0032228`, taxon:6072 Eumetazoa) is seeded by **MGI:1352756 and
MGI:3036262, which are mouse Plcl2 and mouse Plcl1** (resolved through the EBI proteins
API: Q8K394 → MGI:1352756, Q3USB7 → MGI:3036262). That IBD rests on the inactive PRIP
clade itself, not on active PLCs, and the two GABAergic terms it delivers are exactly
what the rodent genetics shows. A short donor list is not weak support, and here it is
the most apposite support on the entry.

**Evidence against the removals, quoted and answered.** The family review marks `SOUND`
every node this review removes a row from, so each verdict is quoted verbatim in that
row's `supported_by` and answered in its `reason`. The answer is the same in all three
cases, and it is not a contradiction of the verdict: every recipient the family review
names is a catalytically competent PI-PLC, no inactive member of the family has been
reviewed in this repo, and the node can be sound for the active members and still
over-reach the one subfamily PANTHER itself labels inactive.

- `PTN007434641`/`GO:0004435` — [source: file:interpro/panther/PTHR10336/PTHR10336-review.yaml "Every reviewed recipient retains this IBA: PLC1 (yeast), PLCG1 (human), PLCG2 (human), plc1 (SCHPO)."], and the term is also called `FAMILY_WIDE` there.
- `PTN002569825`/`GO:0046488` — [source: file:interpro/panther/PTHR10336/PTHR10336-review.yaml "Phosphatidylinositol metabolic process. Accepted by PLCG1; PLCG2 refines it to a more specific term (MODIFY)."] Both named recipients hydrolyse PI(4,5)P2, so the process term
  is a real step for them and none at all for a protein that catalyses nothing.
- `PTN000036885`/`GO:0051209` — [source: file:interpro/panther/PTHR10336/PTHR10336-review.yaml "Every reviewed recipient retains this IBA: PLCG1 (human), PLCG2 (human)."] Both make
  the Ins(1,4,5)P3 that triggers store release; PRIP only binds it.

`PTN000036885`/`GO:0048015` is marked `SOUND` there too, and that row is **accepted**
here, for an independent reason — which is also why the `GO:0051209` defect asks for a
loss on the PRIP branch rather than anything that would disturb the node itself.

## QuickGO orthologue checks

Full annotation sets were pulled for both orthologues (21 rows on Q3USB7, 17 on Q62688;
these are direct rows, not descendant-inclusive counts, and the API returned every one,
so the absences below are absences from the complete set, exact term and any descendant
alike). Assigners read off the `assignedBy` field, not assumed:

- **Mouse Plcl1 (Q3USB7, MGI:3036262)** carries three experimental rows:
  `GO:0032228` **IMP** PMID:15464766 (MGI, allele MGI:3526123); `GO:0032228` **IGI**
  PMID:16754670 (MGI, with MGI:1352756 = Plcl2); `GO:0007214` **IGI** PMID:16754670
  (MGI, same partner). Plus `GO:0050811` **TAS** PMID:15464766 (MGI) and `GO:0050811`
  **ISO** PMID:16754670 with UniProtKB:Q62688 (MGI), and `GO:0120163` **IGI**
  PMID:26706316 with UniProtKB:Q8K394 (**YuBioLab**, not MGI). The rest are IBA/IEA.
- **Rat Plcl1 (Q62688)** carries one experimental row: `GO:0050811` **IDA** PMID:16754670,
  assigned by **MGI**.
- Neither orthologue carries `GO:0070679`, `GO:0008157`, `GO:0004864`, `GO:0099590` or
  `GO:0051279`, nor any descendant of them. That is a **curation gap**, not evidence
  against the claims: the IP3-binding that names the protein, the PP1 binding and
  inhibition that UniProt states in FUNCTION, and the receptor-internalization role are
  all unannotated on the rodent entries. Five of the six NEW rows below therefore record
  ISS from a donor that does not itself carry the term, which the repo's settled
  convention keeps as ISS (`ECO:0000250`, a curator's inference from a similar protein's
  experimental data) rather than recoding to ISO or IC. The sixth, `GO:0050811`, is the
  exception: Q62688 **does** carry it, by IDA from PMID:16754670 (assigner MGI), so ISO
  would fit that row equally well; ISS is kept there for consistency with the other five
  and because the inference is drawn from the underlying assay rather than from the
  annotation record.

## Affinage audit

The Affinage record is **the weakest source in this folder** and its central narrative is
about the wrong protein.

1. **The 1999 finding row and most of the "Current model" are PLCL2, not PLCL1.** The row
   attributes PMID:10581172 to "PLC-L (PLCL1)". That paper is
   "Identification and characterization of a new phospholipase C-like protein, PLC-L(2)" (PMID:10581172), and it says of its subject
   [source: PMID:10581172 "PLC-L(2) has a wide distribution with strong expression in skeletal muscle and mapped to chromosome 3p24-25"] — PLCL1 is at 2q33 — and introduces it as
   [source: PMID:10581172 "a novel protein, PLC-L(2), with homology to the phospholipase C-like protein PLC-L"], i.e. PLC-L (=PLCL1) is the *other*, previously known protein.
   PLCL2 is human Q9UPR0 (HGNC:9064, "Inactive phospholipase C-like protein 2", PANTHER
   subfamily `PTHR10336:SF84`). Everything the Affinage narrative hangs on that citation
   — the His356/Tyr552 substitutions, the strong PH-domain binding to PI(4,5)P2 and
   Ins(1,4,5)P3, the perinuclear/ER localization — is PLCL2 data.
2. **The residue numbers are also wrong for PLCL1 on their face.** The record says
   catalysis is lost "because two residues essential for catalysis (His356 and Tyr552)
   are substituted". In Q15111, position 356 is Ile and position 552 is Glu (computed
   from the SQ block of `PLCL1-uniprot.txt`), and UniProt's own CAUTION names a different
   residue entirely: [source: file:human/PLCL1/PLCL1-uniprot.txt "In the PI-PLC X-box Asn-458 is present instead of the conserved His which is one of the active site residues."]
   Position 458 of Q15111 is indeed N. The *conclusion* (no catalytic activity) is right;
   the stated mechanism is imported from another protein.
3. **The GABA-A axis is missing entirely.** Nine dated findings, none mentioning GABA-A
   receptors, GABARAP, PP1 or PP2A — which is the whole of UniProt's curated FUNCTION and
   SUBUNIT content and the basis of four of the six IBA rows. PMIDs 11278544, 11867528,
   16754670, 17254016, 16854455, 15464766 and 15468068 are all absent.
4. **A malformed citation.** `PMID:bio_10.1101_2025.09.15.674672` is not a PubMed id. It
   is bioRxiv DOI 10.1101/2025.09.15.674672, Europe PMC `PPR1085948`, "Plcl1 Regulates
   Hematopoietic Stem Cell Function During Aging and Stress by Modulating Calcium
   Dynamics" (2025), with no PubMed record — still a preprint.
5. **The Reactome grounding is at superpathway level.** R-HSA-162582 Signal Transduction
   and R-HSA-9612973 Autophagy are cached locally and **neither names PLCL1 or Q15111**;
   R-HSA-5357801 is not cached, so nothing is quoted for it. None of the three is an
   annotation on this gene (GOA carries no Reactome row), so they are not reviewed as
   annotations, only recorded as unsupported grounding.
6. **What it gets right**, and is credited for: the headline "catalytically inactive
   phospholipase C-like protein" framing; the mouse PI3K-AKT-YAP/fibrosis work
   (PMID:41680862 verified as a real 2026 record in Europe PMC, "PRIP/PLCL deficiency
   activates PI3K-AKT-YAP signaling and promotes organ fibrosis"); and the ccRCC,
   synoviocyte and cervical-cancer expression studies, which are genuine PLCL1 papers but
   bear on disease association rather than on molecular function and support no row here.

Thirteen source defects are filed in all, six of them against `AFFINAGE`: two for items
1 and 2, which sit in different fields of the record (`dated_findings`, repointed to
Q9UPR0, and `current_model`, whose residue clause should be withdrawn), one for the
`localization` grounding, one for the omitted GABA-A axis (`current_model`,
MISSING_STATEMENT), one for the malformed `citations` token, and one for the Reactome
superpathway grounding. The other seven are three against `GO_CENTRAL` (a missing PAINT
loss at each of PTN007434641, PTN002569825 and PTN000036885, each filed as
`MISSING_NEGATION` / `requested_change: CHECK` with the node CURIE in `record` and the GO
id in `asserted_value`, since what is asked for is a loss on a branch and not a different
term at the node), three against `INTERPRO`
(the IPR001711 and IPR017946 mappings that deliver `GO:0004435`, `GO:0008081` and
`GO:0006629`) and one against `PINC` (the `GO:0004629` row).

## Verdicts, in brief

- **REMOVE (7 rows, 5 terms)** — everything that asserts catalysis or the chemistry
  downstream of it: `GO:0004435` ×2 (IBA + InterPro IEA), `GO:0008081` (IEA),
  `GO:0006629` (IEA), `GO:0046488` (IBA), `GO:0051209` (IBA), `GO:0004629` (TAS).
  `GO:0046488` is a descendant of `GO:0006629`, and both are removed, so parent and child
  stay coherent.
- **ACCEPT (3)** — `GO:0048015`, `GO:0007214`, `GO:0032228`.
- **KEEP_AS_NON_CORE (3)** — `GO:0005737` (cytoplasm: eukaryote, propagated row, so never
  ACCEPT and never MODIFY, and not TOO_GENERAL because this review asserts no location
  under cytoplasm on the human protein); `GO:0120163` ×2 (rodent thermogenesis).
- **TOO_GENERAL (3)** — `GO:0007165` (IEA) and `GO:0035556` ×2 (IEA + TAS), all of which
  are ancestors of the accepted `GO:0048015` (QuickGO ancestry checked, not assumed).
- **NEW (6)** — `GO:0070679`, `GO:0008157`, `GO:0004864`, `GO:0050811` (MF) and
  `GO:0099590`, `GO:0051279` (BP), all ISS, all absent from GOA under any code.

## Open questions

- Is any part of the X/Y barrel of PRIP catalytically competent on another substrate?
  The X-box His is substituted, but the Y-box and the TIM-barrel fold are retained, and
  no one has screened PRIP against non-phosphoinositide phosphodiesters.
- Does human PLCL1, as opposed to rat p130, bind Ins(1,4,5)P3 with the reported affinity?
  Every IP3-binding measurement in the literature is on the rat or mouse protein.
- Which way does PRIP-1 move IP3-mediated Ca2+ signalling in a physiological human cell?
  Overexpression in COS-1 and knockout in mouse neurons point opposite ways.
- Should InterPro gain a curated condition (or this repo a `rules/curated/CR-nnnn.yaml`)
  separating the inactive PLCL/PRIP subfamily from active PI-PLCs, so that IPR001711 and
  IPR017946 stop delivering catalytic terms to PLCL1, PLCL2 and their orthologues? That
  is the systematic fix behind three of the defects filed here. Out of scope for this
  single-gene PR.
- The rodent orthologues lack rows for IP3 binding, PP1 binding, PP1 inhibition and
  GABA-A receptor internalization despite being the species where all of it was shown.
  A curation request to MGI and RGD would be worth more than these ISS rows.

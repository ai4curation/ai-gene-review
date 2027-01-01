# AGTR1 (human, UniProt P30556) — review notes

Reviewed 2026-12-22. Status DRAFT. All 79 GOA rows reviewed; rows sharing a term share a verdict.

## What the gene is

The type-1 angiotensin II receptor, a 359-residue class A GPCR with seven transmembrane helices
(UniProt FT TRANSMEM 26-55 ... 279-304) in the plasma membrane. Angiotensin II binding triggers Gq/11
coupling, phospholipase C activation and a rise in cytosolic Ca2+
[source: file:human/AGTR1/AGTR1-uniprot.txt "The activated receptor in turn couples to G-alpha proteins G(q) (GNAQ, GNA11, GNA14 or GNA15) and thus activates phospholipase C and increases the cytosolic Ca(2+) concentrations"],
which culminates in vasoconstriction
[source: PMID:30639100 "Binding of the AT1R's endogenous agonist, the eight-residue peptide angiotensin II (AngII), triggers AT1R activation of the heterotrimeric G protein Gq, which in turn activates calcium signaling that culminates in vasoconstriction."].
Direct human-vessel evidence: irbesartan abolishes Ang II constriction of coronary microarteries
[source: PMID:15117835 "The Ang II type 1 receptor antagonist irbesartan prevented this vasoconstriction"].

## Sources and limits

- `AGTR1-uniprot.txt` and the cached publications for all 25 GOA PMIDs. Full text is cached for 8
  (25913193, 26420482, 26460884, 28298427, 30639100, 32079768, 33713620, 39083597) and was read; the
  other 17 are abstract-only, which each `reference_review` states. Where a curator read a full text
  we could not (e.g. the plasma membrane IDA from PMID:19023134), the row is deferred to.
- Reactome entries R-HSA-374173, 379048, 749448 and 749452 are tracked at HEAD but `reactome/` is
  outside this sparse checkout, so their titles were filled from the cached display names and the
  rows are supported from UniProt instead of quoted. R-HSA-9615249 is not in the cached set at all;
  its title was left as fetched and its `reference_review` says so.
- QuickGO: annotation search for P30556 restricted to the binding/NAS terms, to read `assigned_by`
  and WITH/FROM for every protein-binding row; term lookups (definitions, ancestors/descendants) for
  GO:0001596, GO:0004945, GO:0001595, GO:0004930, GO:0007186, GO:0007200, GO:0086097, GO:0038166,
  GO:0019229, GO:0002034, GO:0097746, GO:0003081, GO:0050727/9. Every TOO_GENERAL call names a term
  confirmed to be a strict is_a/part_of ancestor of a term accepted here.
- UniProt REST for the name behind every WITH/FROM accession (ARRB1, ARRB2, FLNA, APLNR, BDKRB2,
  DNAJC8, ATP1B1, OAZ1, CERS6, RAMP2, RAMP3, AGT, and the IBA seeds).
- No PANTHER/phylo extract (PANTHER data unreachable), so no IBA row was overruled.
- No provider deep research.

## Decisions and source defects

- Core: angiotensin type I receptor activity; PLC-activating angiotensin-activated signaling,
  cytosolic calcium, vasoconstriction and renin-angiotensin blood-pressure control; plasma membrane.
- All 14 bare `GO:0005515` rows REMOVE under the protein-binding policy, each naming its partner.
- `GO:0004945` angiotensin **type II** receptor activity (IDA PMID:1567413 by BHF-UCL, and the
  InterPro2GO mapping from IPR000190) is the wrong one of the two angiotensin receptor activities:
  GO's definition is the Gi/cGMP AT2 activity of AGTR2, while IPR000190 is the AT1 signature and
  PMID:1567413 states the cloned receptor is "pharmacologically a type 1 angiotensin II receptor
  subtype". Both rows MODIFY to GO:0001596, with WRONG_TERM source defects (PROBABLE, REPOINT).
- WITH/FROM `UniProtKB:P41495` on the PMID:19023134 binding row is *Sarcophaga bullata*
  trypsin-modulating oostatic factor; recorded as WRONG_WITH_FROM (PROBABLE, CHECK) with
  UniProtKB:P41595 (HTR2B) named as the inferred candidate, not as a read fact.
- PMID:17159080, the reference for eight rows (six NAS, two TAS), is a one-page editorial whose
  cached record has only its title and its comment-on line; recorded as a WRONG_REFERENCE CHECK
  (SUSPECTED) naming the commented-on research article as the candidate. Those rows are judged on
  the biology, with the editorial's title quoted where it is the only available text.
- PMID:23597562 (IntAct row for the angiotensin II peptide) never mentions angiotensin in its cached
  abstract; recorded as a WRONG_REFERENCE CHECK (SUSPECTED) with no candidate named. The row is
  removed under the protein-binding policy regardless.
- `GO:0034374` LDL particle remodeling: MARK_AS_OVER_ANNOTATED — sPLA2-IIA does the remodeling, the
  receptor only raises its expression.
- `GO:0016020` membrane rows MODIFY to plasma membrane; `GO:0007186`, `GO:0007200`, `GO:0050727` and
  `GO:0097746` are TOO_GENERAL against accepted descendants. `GO:0004930` and `GO:0038166` are kept
  as they stand (respectably specific, per the project's ruling on generic-signature rows).

## Receptor species and stress fiber assembly

The Barnes RhoA assay used a rat receptor in a human host cell [source: PMID:15611106 "To make HEK293 cells stably expressing the AT1AR, cells were transfected with rat AT1AR cDNA that contained a zeocin-selectable marker using FuGENE 6 (Roche Diagnostics, Basel, Switzerland) according to the manufacturer’s instructions."] (Cell Culture). The reported mechanism was joint recruitment of beta-arrestin 1 and activation of Gq/11 [source: PMID:15611106 "Whereas neither beta-arrestin 1 nor G(alphaq/11) activation alone is sufficient to robustly activate RhoA, the concurrent recruitment of beta-arrestin 1 and activation of G(alphaq/11) leads to full activation of RhoA and to the subsequent formation of stress fibers."] (abstract).

An independent experiment supports GO:0051496 on human AGTR1. The study identifies the cells [source: PMID:37108136 "Our findings suggested that Ang II induced collagen I and α-SMA synthesis and stress fiber formation through the AT1R/Gαq axis in adult human cardiac fibroblasts (HCFs)."] (abstract) and tests the receptor with valsartan [source: PMID:37108136 "Pretreatment with valsartan (AT1R antagonist) completely blocked Ang II-induced overexpression of collagen I and α-SMA as well as stress fiber formation (Figure 1A–C)."] (Figure 1). The proposed replacement uses this human experiment. The imported IDA retains its original citation for a UniProt check of the receptor species.

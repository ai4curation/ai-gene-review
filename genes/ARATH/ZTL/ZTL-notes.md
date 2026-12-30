# ZTL (ZEITLUPE / ADAGIO 1 / ADO1) — Arabidopsis thaliana — research notes

UniProt: F4KAN2 (TrEMBL, AT5G57360). Synonyms: ADAGIO 1 (ADO1), LKP1 (LOV KELCH PROTEIN 1),
FKL2 (FKF1-LIKE PROTEIN 2), ZEITLUPE. 626 aa.

## Domain architecture (from UniProt F4KAN2)
- N-terminal LOV/PAS domain: FT DOMAIN 39..114 "PAS" (LOV is a specialized PAS domain that
  binds an FMN chromophore as a blue-light sensor).
- F-box domain: FT DOMAIN 208..241 "F-box".
- C-terminal Kelch repeats forming a beta-propeller (multiple "FGG" Kelch motifs across
  residues ~280-600; UniProt InterPro Kelch-type beta-propeller; Gene3D 2.120.10.80 Kelch x2).
- UniProt keywords: Flavoprotein, FMN, Chromophore, Photoreceptor protein, Receptor,
  Kelch repeat, Biological rhythms, Flowering, Sensory transduction, Ubl conjugation pathway, Nucleus.
- UniProt PATHWAY: "Protein modification; protein ubiquitination."
- UniProt SIMILARITY: "Belongs to the ADAGIO family."

This is the LOV-domain F-box family (ZTL/FKF1/LKP2): an N-terminal blue-light-absorbing LOV
domain fused to an F-box and C-terminal Kelch repeats — the LOV domain confers blue-light
photoreception, the F-box recruits SKP1/CUL1 to form an SCF E3 ubiquitin ligase, and the Kelch
repeats provide the substrate-binding surface
[WebSearch / Ito et al., Molecular Plant 2012, PMID:22402262 "LOV domain-containing F-box
proteins: light-dependent protein degradation modules in Arabidopsis"].

## Core function (synthesis)
ZTL is a blue-light photoreceptor F-box protein. As the substrate-recognition subunit of an
SCF^ZTL E3 ubiquitin ligase (SKP1–CUL1–F-box) it targets the core clock proteins TOC1
(PRR1) and PRR5 for ubiquitin-dependent proteasomal degradation, setting circadian period.
Its activity is gated by blue light through the LOV/FMN photosensor and by direct interaction
with GIGANTEA (GI), which stabilizes ZTL in a blue-light-enhanced manner.

## Key literature (verified via PubMed search; ZTL-specific)

- [PMID:14654842 Más, Kim, Somers, Kay, Nature 2003 "Targeted degradation of TOC1 by ZTL
  modulates circadian function in Arabidopsis thaliana"] — Genetic + molecular evidence that
  ZTL controls proteasome-dependent degradation of TOC1. "The dark-dependent degradation of
  TOC1 protein requires functional ZTL, and is prevented by inhibiting the proteasome pathway";
  "the physical interaction of TOC1 with ZTL is abolished by the ztl-1 mutation, resulting in
  constitutive levels of TOC1 protein." (Establishes circadian period control via TOC1
  degradation; ubiquitin-dependent protein catabolism; circadian rhythm.)

- [PMID:17704763 Kim et al., Nature 2007 "ZEITLUPE is a circadian photoreceptor stabilized by
  GIGANTEA in blue light"] — Establishes ZTL as a bona fide blue-light photoreceptor.
  "GIGANTEA (GI) is essential to establish and sustain oscillations of ZTL by a direct
  protein-protein interaction"; "The ZTL-GI interaction is strongly and specifically enhanced
  by blue light, through the amino-terminal flavin-binding LIGHT, OXYGEN OR VOLTAGE (LOV)
  domain of ZTL," establishing ZTL as "a blue-light photoreceptor which facilitates its own
  stability through a blue-light-enhanced GI interaction." ZTL is localized mainly in the
  cytoplasm. (Supports response to blue light + photoreceptor activity, LOV/FMN.)

- [source: file:ARATH/ZTL/ZTL-deep-research-falcon.md "Targeted Degradation of PSEUDO-RESPONSE REGULATOR5 by an SCF^ZTL Complex Regulates Clock Function and Photomorphogenesis in Arabidopsis thaliana"] (Kiba, Henriques, Sakakibara, Chua, Plant Cell 2007) (PMID:17693530) — "the Pseudo-Receiver (PR) domain of PRR5
  interacts directly with the F-box protein ZEITLUPE (ZTL) in vitro and in vivo, and ZTL
  targets PRR5 for degradation by 26S proteasomes in the circadian clock and in early
  photomorphogenesis." Explicitly demonstrates an SCF^ZTL E3 ligase complex. (Supports protein
  ubiquitination + ubiquitin-dependent catabolism via SCF complex.)

- [PMID:24004949 Kim et al., Development 2013 "The F-box protein ZEITLUPE controls stability
  and nucleocytoplasmic partitioning of GIGANTEA"] — ZTL and GI heterodimerize in the cytosol;
  ZTL is "localized mainly in the cytoplasm and prevents nuclear localization of GI." (Bears on
  subcellular location: cytoplasm/cytosol is the predominant site of action.)

## Notes on subcellular location
The GOA "nucleus" annotation (GO:0005634) is an IEA from UniProtKB SubCell mapping
(GO_REF:0000044). Experimental literature places ZTL predominantly in the cytoplasm/cytosol,
where it heterodimerizes with GI [PMID:17704763, PMID:24004949; quoted from the paper, not in our copy: localized mainly in the cytoplasm]. Its substrates TOC1 and PRR5 are nucleocytoplasmic; ZTL itself is reported mainly
cytoplasmic. The bare "nucleus"-only IEA is therefore an incomplete/likely-inaccurate location
call. Kept as UNDECIDED rather than asserting a confident REMOVE, since cytoplasmic SCF action
on shuttling clock proteins does not exclude some nuclear pool, and this is an electronic call
mapped from a SubCell statement we cannot fully audit. A cytoplasm term (GO:0005737) would be
better supported by the literature.

## GO term definitions (QuickGO API, verified)
- GO:0005634 nucleus.
- GO:0006511 ubiquitin-dependent protein catabolic process: "breakdown of a protein...
  initiated by the covalent attachment of a ubiquitin group." (Fits SCF^ZTL targeting TOC1/PRR5
  to the proteasome.)
- GO:0007623 circadian rhythm: "Any biological process in an organism that recurs with a
  regularity of approximately 24 hours." (Fits clock-period control.)
- GO:0009637 response to blue light: change in state/activity as a result of blue light
  (440-500 nm). (Fits LOV photoreceptor.)
- GO:0016567 protein ubiquitination: "one or more ubiquitin groups are added to a protein."
  (Fits SCF E3 ligase activity.)
- GO:0009881 photoreceptor activity (UniProt KW-derived, not in GOA TSV): "absorbing and
  responding to incidental electromagnetic radiation... The response may involve a change in
  conformation." (Fits LOV/FMN blue-light sensing.)

## Annotations present in GOA (5)
1. GO:0005634 nucleus — IEA (GO_REF:0000044, SubCell) — UNDECIDED (see location note).
2. GO:0006511 ubiquitin-dependent protein catabolic process — IEA (ARBA) — ACCEPT (core).
3. GO:0007623 circadian rhythm — IEA (ARBA) — ACCEPT (core).
4. GO:0009637 response to blue light — IEA (ARBA) — ACCEPT (core; LOV photoreceptor).
5. GO:0016567 protein ubiquitination — IEA (UniPathway) — ACCEPT (core; SCF E3 substrate adapter).

Note: UniProt DR lines also list GO:0009881 (photoreceptor activity), GO:0009908 (flower
development), GO:0048511 (rhythmic process) as KW-derived, but these are NOT in the GOA TSV /
review stub, so they are not reviewed as existing_annotations. Photoreceptor activity
(GO:0009881) is captured in core_functions as the molecular function.

## 2026-10-06: Accession issue (Q94BT6 vs F4KAN2)

This review, and its uniprot/goa files, is grounded on **F4KAN2** (F4KAN2_ARATH, unreviewed
TrEMBL, 626 aa, "Galactose oxidase/kelch repeat superfamily protein"). F4KAN2 is an alternative
gene model of At5g57360 (TAIR: ZTL). The canonical Swiss-Prot entry for ZEITLUPE is **Q94BT6**
(ADO1_ARATH, reviewed, 609 aa; GN ADO1, synonyms FKL2, LKP1, ZTL; At5g57360). Checked on UniProt
REST, 2026-10-06.

Consequences:
- GOA for F4KAN2 has only 5 electronic rows. GOA for Q94BT6 has about 38 distinct rows
  (QuickGO, 2026-10-06), including the experimental TAIR/UniProt annotations behind the
  photoreceptor, SCF-ZTL and TOC1/PRR5-degradation biology. Those rows are currently not
  reviewed at all; they appear in this file only as reviewer NEW proposals.
- Recommendation: re-ground the review on Q94BT6 (`just fetch-gene ARATH Q94BT6 --alias ZTL`,
  keeping the folder name ZTL), carry the existing reviews and core_functions over, and review
  the experimental Q94BT6 GOA rows. An attempt to do this in the module-curation session was
  blocked by the session's permission policy, because it requires replacing the existing
  uniprot/goa/review files. It is left for a follow-up with explicit approval.
- Until then, modules ground ZTL as F4KAN2 (`plant_circadian_clock_oscillator`, photoperiodic
  flowering) so that they stay consistent with this review.

## 2026-10-06: Nucleus IEA resolved as KEEP_AS_NON_CORE
The Swiss-Prot ZEITLUPE entry Q94BT6 (UniProt REST, checked 2026-10-06) gives SUBCELLULAR
LOCATION "Nucleus. Cytoplasm. Note=Nuclear after 9 hours of illumination (afternoon of long
days). Cytoplasmic when plant have been subsequently grown 16 hours in light and 5 hours in dark
(early morning of long days)", citing PubMed 10998191, 17704763 and 21518052. So ZTL has a
time-of-day-dependent nuclear pool, as well as its predominant cytosolic localization, where it
binds GI [PMID:24004949 "the levels of ZTL, a cytosolic protein, help govern the abundance and
distribution of GI in the cytosol and nucleus"]. Its substrates TOC1 and PRR5 are nuclear clock
proteins. The nucleus row is therefore correct but not the principal site of ZTL activity:
KEEP_AS_NON_CORE. Cytoplasm stays the core location, and is proposed as a NEW row.

## 2026-10-06: Re-grounded on Swiss-Prot Q94BT6 (ADO1_ARATH)

With explicit user approval, the review was moved from the unreviewed TrEMBL entry F4KAN2 to the
canonical Swiss-Prot entry **Q94BT6** (ADO1_ARATH, 609 aa; GN ADO1, synonyms FKL2, LKP1, ZTL;
At5g57360). The ZTL-uniprot.txt, ZTL-goa.tsv and ZTL-ai-review.yaml files were removed and
re-fetched with `just fetch-gene ARATH Q94BT6 --alias ZTL`; the folder name stays ZTL and
`gene_symbol` stays ZTL.

Why: F4KAN2 is an alternative gene model of the same locus (At5g57360), not a different gene.
Q94BT6 is the reviewed entry, matches the cloned 609-aa ZEITLUPE polypeptide
[PMID:10847686 "Map-based cloning of ZTL identified a novel 609 amino acid polypeptide"], and
carries all of the experimental GOA annotations (46 rows from QuickGO on 2026-10-06, against 5
electronic rows for F4KAN2).

Sequence comparison (UniProt flat files; F4KAN2 copy from git HEAD before re-grounding):
- F4KAN2: 626 aa, CRC64 CA1703FF4C0CF96D; RefSeq NP_001154783.1 (NM_001161311.1).
- Q94BT6: 609 aa, CRC64 B25192FCBE019093; RefSeq NP_568855.1 (NM_125119.4), isoform Q94BT6-1.
- Residues 1-596 are identical. The two differ only at the C-terminus: Q94BT6 ends
  ...EEWML**SELHELSLASYLT** (13 more residues), F4KAN2 ends ...EEWML**RYWSFRGERLSGGTLVLLIFFKSFFFFLPH**
  (30 more residues). The LOV, F-box and Kelch domains all lie in the shared region, so no
  domain-level biology changes.

Carried over: the decisions on the 5 F4KAN2 GOA rows (all of which are also Q94BT6 rows with the
same term, evidence and reference: nucleus IEA SubCell KEEP_AS_NON_CORE; ubiquitin-dependent
protein catabolic process, circadian rhythm, response to blue light ARBA IEA ACCEPT; protein
ubiquitination UniPathway IEA ACCEPT), the description, and the reference reviews. The three
former reviewer NEW rows are no longer needed, because Q94BT6 GOA already has them in better form:
- photoreceptor activity (GO:0009881) NEW -> GOA blue light photoreceptor activity (GO:0009882,
  IDA PMID:17704763 and IBA), now the core MF.
- cytoplasm NEW -> GOA cytoplasm IEA and cytosol IDA (PMID:10998191) / IBA; cytosol is the core
  location.
- ubiquitin-like ligase-substrate adaptor activity (GO:1990756) NEW -> proposed instead as the
  MODIFY replacement for the 14 protein-binding rows with ASK1/ASK2/ASK11 (F-box partners) and
  TOC1 (substrate).

New decisions on Q94BT6 rows:
- Protein binding with GIGANTEA (PMID:17704763) and CRY1 (PMID:11260718): REMOVE as
  uninformative; the GI interaction's functional content is captured by the GO:0009882 IDA row
  from the same paper [PMID:17704763 "These data establish ZTL as a blue-light photoreceptor,
  which facilitates its own stability through a blue-light-enhanced GI interaction"].
- SCF ubiquitin ligase complex (IPI, IBA) ACCEPT [PMID:15447654 "demonstrates that ZTL can
  assemble into an SCF complex in vivo"].
- SCF-dependent proteasomal ubiquitin-dependent protein catabolic process (IC PMID:14654842)
  ACCEPT and used in core_functions.
- flower development (IMP), response to red light (IMP), entrainment of circadian clock by
  photoperiod (IMP): KEEP_AS_NON_CORE (indirect, clock-mediated effects)
  [PMID:16428597 "ztl mutations affect both circadian and developmental responses to red light,
  possibly through ZTL interaction with PHYTOCHROME B (PHYB)"].

## 2026-10-06 — Catabolism rows narrowed to GO:0031146

- Three rows that ACCEPTed over-general parent terms are now MODIFY → GO:0031146 (SCF-dependent proteasomal ubiquitin-dependent protein catabolic process):
  - GO:0006511 IEA (ARBA);
  - GO:0006511 TAS (PMID:11019805);
  - GO:0010498 IMP (PMID:14654842).
- ZTL carries GO:0031146 by IC from PMID:14654842 and uses it as its core process. QuickGO confirms GO:0031146 is_a descendant of both GO:0006511 and GO:0010498.
- This matches the TIR1 and COI1 reviews, which MODIFY the identical PMID:11019805 row.
- Correction (later on 2026-10-06): the GO:0010498 IMP row (PMID:14654842) is restored to ACCEPT. That paper shows proteasome-dependent, ZTL-dependent TOC1 degradation but not SCF dependence; TAIR coded GO:0031146 from it as IC. SCF-ZTL assembly comes from PMID:15447654. The two GO:0006511 rows remain MODIFY → GO:0031146.

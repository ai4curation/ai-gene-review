# SLC29A2 (ENT2 / hENT2) — curation notes

UniProt: Q14542. HGNC: SLC29A2. Equilibrative nucleoside transporter 2.
456-residue multi-pass plasma-membrane protein of the SLC29/ENT family
(IPR002259 Eqnu_transpt; IPR034764 ENT1/ENT2).

These are my own working notes for the review; provenance is recorded inline as
`[source: PMID:xxxx "verbatim supporting text"]`. Quotes are taken from the cached
publications used in the review and verified as verbatim substrings by
`just validate-quotes`.

## Core molecular function: equilibrative, Na+-independent nucleoside transport

ENT2 is an "ei"-type (equilibrative, NBMPR-insensitive) transporter. Functional
cloning by complementation of a transport-deficient CEM cell line conferred
Na+-independent nucleoside transport that, unlike ENT1, is insensitive to
nanomolar NBMPR [source: PMID:9478986 "conferred an NBMPR-insensitive, sodium-independent nucleoside transport activity"]. The original placenta cloning paper showed
saturable uridine transport in Xenopus oocytes and that ENT2 "also transports the
purine nucleoside adenosine" [source: PMID:9396714 "mediates saturable transport of the pyrimidine nucleoside uridine"]; [source: PMID:9396714 "also transports the purine nucleoside adenosine"].

Kinetically, ENT2 is a broadly selective, generally low-affinity nucleoside
transporter [source: PMID:10722669 "hENT2 is a generally low affinity nucleoside transporter"] but has comparatively high affinity for inosine [source: PMID:10722669 "the affinity of hENT2 for inosine is 4-fold higher than hENT1"]. It is bidirectional
(equilibrative), which is the basis for its role in both cellular entry and exit of
nucleosides and nucleoside-analog drugs [source: PMID:16214850 "is a bidirectional transporter that is involved in the disposition of naturally occurring nucleosides as well as a variety of anticancer and antiviral nucleoside analogs"]. ENT2 variants
assayed functionally all retained inosine uptake [source: PMID:16214850 "All variants were able to take up inosine"].

The core transporter activity is captured by the IBA/IDA rows to GO:0005337
(nucleoside transmembrane transporter activity), placed at the ENT ancestral node
PTN000035696, and the substrate-specific children (uridine GO:0015213, cytidine
GO:0015212, purine nucleoside GO:0015211). These are all ACCEPT.

## Distinguishing feature vs ENT1: nucleobase transport

The defining distinction of ENT2 from ENT1 is that ENT2 (with its rat ortholog) was
the first identified mammalian nucleobase transporter [source: PMID:21795683 "h/rENT2 representing the first identified mammalian nucleobase transporter proteins"], and
transports purine and pyrimidine nucleobases with kinetic efficiencies comparable to
nucleosides [source: PMID:21795683 "ENT2 transport purine and pyrimidine nucleosides and nucleobases with equivalent kinetic efficiencies"]. This grounds the ACCEPT rows for
nucleobase MF (GO:0015205) and the substrate-specific nucleobase activities adenine
(GO:0015207), guanine (GO:0015208), uracil (GO:0015210). UniProt curates the
corresponding Rhea reactions (e.g. adenine RHEA:71523, guanine RHEA:71531, uracil
RHEA:69404).

## Localization: plasma membrane; cell-type-dependent polarity

ENT2 is a plasma-membrane transporter; functional surface expression is required for
transport [source: PMID:9478986 "required for production of a functional plasma membrane ei transporter"]. Polarity is cell-type-dependent: basolateral in renal epithelia
[source: PMID:12527552 "both transporters are expressed on the basolateral membrane"] and
apical in Sertoli cells at the blood-testis barrier [source: PMID:23639800 "ENT2 was located on the apical membrane of Sertoli cells"]. Both GO:0016323 (basolateral) and
GO:0016324 (apical) are therefore legitimately supported.

## More recently reported substrates

- **Urate.** ENT2 transports urate, the final purine-nucleobase metabolite, most
  efficiently at acidic pH [source: PMID:40367900 "ENT2/SLC29A2 can also transport urate, which is the final metabolite of purine nucleobases"]; [source: PMID:40367900 "urate uptake by human ENT2 was quite efficient at an acidic pH of 5.5"]. KEEP_AS_NON_CORE — a
  genuine but peripheral, pH-dependent extension of the substrate range (the N68K
  variant reduces urate uptake while leaving nucleoside/nucleobase transport intact).
- **Nicotinamide** is a genuine curated ENT2 substrate: UniProt (Q14542) records
  "Also mediates nicotinamide uptake supporting homeostasis and modulating its
  biological activities (PubMed:39885119)" (ECO:0000269|PubMed:39885119) and a
  curated catalytic activity nicotinamide(out) = nicotinamide(in) (Rhea:RHEA:86679,
  ECO:0000269|PubMed:39885119). It is a genuine but peripheral substrate-range
  extension, not a core function. The paralogous ENT1 (SLC29A1) review proposes a
  free-nicotinamide transporter term (`proposed_new_terms`: "nicotinamide
  transmembrane transporter activity") from the identical curated evidence; ENT2
  carries the same RHEA:86679 / PubMed:39885119 support and is a second supporting
  member for that term request, so it is not re-proposed here.

## HNP36 nucleolar splice form (isoform Q14542-2)

HNP36, a truncated delayed-early growth-response gene product corresponding to the
short ENT2 splice form (isoform 2, Q14542-2), was originally described as a nucleolar
protein of then-unknown function [source: PMID:7639753 "localization of HNP36 to the nucleolus"]. UniProt flags the nuclear function as unclear and notes that the
physiological existence of nuclear ENT2 isoforms has not been proven
(PubMed:27271752). The GO:0005730 (nucleolus) row is therefore KEEP_AS_NON_CORE and
isoform-tagged to Q14542-2, not the core plasma-membrane transporter function.

## Neurotransmitter framing is an over-annotation

Several rows (GO:0001504 neurotransmitter uptake; GO:0005326 neurotransmitter
transmembrane transporter activity; GO:0006836 neurotransmitter transport) derive
from ENT2's handling of adenosine, a purine nucleoside that is also a neuromodulator.
By equilibrating extracellular adenosine, ENTs modulate neurotransmission
indirectly [source: PMID:21795683 "By regulating availability of adenosine to purinoreceptors, NTs also modulate a diverse array of physiological processes, including neurotransmission"], but ENT2 is a general equilibrative
nucleoside/nucleobase transporter, not a dedicated neurotransmitter transporter.
These rows are MARK_AS_OVER_ANNOTATED. (Contrast SLC29A4/PMAT, which genuinely
transports monoamine neurotransmitters — serotonin, dopamine — and for which the
neurotransmitter MF/BP terms are ACCEPT.)

## Ontology note (GO:0015395)

GO:0015395 "nucleoside transmembrane transporter activity, down a concentration
gradient" was confirmed via OLS (2026-12-20) to be a live, non-obsolete term with that
exact label. This ENT2 review asserts GO:0015395 as a `NEW` IC row (the inference that
ENT2's defining equilibrative, Na+-independent, down-concentration-gradient mechanism is
the specific refinement of the abundant GO:0005337 nucleoside-transporter-activity
evidence) and uses GO:0015395 as the core molecular function in `core_functions`. The
parallel ENT1 review (SLC29A1) likewise asserts GO:0015395 as a NEW IC core MF.

PMAT (SLC29A4) is the contrasting case: it is a monoamine/organic-cation transporter
whose core MFs are GO:0008504 (monoamine transmembrane transporter activity) and
GO:0015651 (quaternary ammonium group transmembrane transporter activity), with only a
non-core adenosine activity (GO:0015211); GO:0015395 is not asserted for PMAT.

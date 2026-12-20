# SLC29A2 (ENT2 / hENT2) — curation notes

UniProt: Q14542. HGNC: SLC29A2. Equilibrative nucleoside transporter 2.
456-residue multi-pass plasma-membrane protein of the SLC29/ENT family
(IPR002259 Eqnu_transpt; IPR034764 ENT1/ENT2).

These are my own working notes for the review; provenance is recorded inline as
`[PMID:xxxx "verbatim supporting text"]`. Quotes are taken from the cached
publications used in the review and verified as verbatim substrings by
`just validate-quotes`.

## Core molecular function: equilibrative, Na+-independent nucleoside transport

ENT2 is an "ei"-type (equilibrative, NBMPR-insensitive) transporter. Functional
cloning by complementation of a transport-deficient CEM cell line conferred
Na+-independent nucleoside transport that, unlike ENT1, is insensitive to
nanomolar NBMPR [PMID:9478986 "conferred an NBMPR-insensitive, sodium-independent
nucleoside transport activity"]. The original placenta cloning paper showed
saturable uridine transport in Xenopus oocytes and that ENT2 "also transports the
purine nucleoside adenosine" [PMID:9396714 "mediates saturable transport of the
pyrimidine nucleoside uridine"]; [PMID:9396714 "also transports the purine
nucleoside adenosine"].

Kinetically, ENT2 is a broadly selective, generally low-affinity nucleoside
transporter [PMID:10722669 "hENT2 is a generally low affinity nucleoside
transporter"] but has comparatively high affinity for inosine [PMID:10722669 "the
affinity of hENT2 for inosine is 4-fold higher than hENT1"]. It is bidirectional
(equilibrative), which is the basis for its role in both cellular entry and exit of
nucleosides and nucleoside-analog drugs [PMID:16214850 "is a bidirectional
transporter that is involved in the disposition of naturally occurring nucleosides
as well as a variety of anticancer and antiviral nucleoside analogs"]. ENT2 variants
assayed functionally all retained inosine uptake [PMID:16214850 "All variants were
able to take up inosine"].

The core transporter activity is captured by the IBA/IDA rows to GO:0005337
(nucleoside transmembrane transporter activity), placed at the ENT ancestral node
PTN000035696, and the substrate-specific children (uridine GO:0015213, cytidine
GO:0015212, purine nucleoside GO:0015211). These are all ACCEPT.

## Distinguishing feature vs ENT1: nucleobase transport

The defining distinction of ENT2 from ENT1 is that ENT2 (with its rat ortholog) was
the first identified mammalian nucleobase transporter [PMID:21795683 "h/rENT2
representing the first identified mammalian nucleobase transporter proteins"], and
transports purine and pyrimidine nucleobases with kinetic efficiencies comparable to
nucleosides [PMID:21795683 "ENT2 transport purine and pyrimidine nucleosides and
nucleobases with equivalent kinetic efficiencies"]. This grounds the ACCEPT rows for
nucleobase MF (GO:0015205) and the substrate-specific nucleobase activities adenine
(GO:0015207), guanine (GO:0015208), uracil (GO:0015210). UniProt curates the
corresponding Rhea reactions (e.g. adenine RHEA:71523, guanine RHEA:71531, uracil
RHEA:69404).

## Localization: plasma membrane; cell-type-dependent polarity

ENT2 is a plasma-membrane transporter; functional surface expression is required for
transport [PMID:9478986 "required for production of a functional plasma membrane ei
transporter"]. Polarity is cell-type-dependent: basolateral in renal epithelia
[PMID:12527552 "both transporters are expressed on the basolateral membrane"] and
apical in Sertoli cells at the blood-testis barrier [PMID:23639800 "ENT2 was located
on the apical membrane of Sertoli cells"]. Both GO:0016323 (basolateral) and
GO:0016324 (apical) are therefore legitimately supported.

## More recently reported substrates

- **Urate.** ENT2 transports urate, the final purine-nucleobase metabolite, most
  efficiently at acidic pH [PMID:40367900 "ENT2/SLC29A2 can also transport urate,
  which is the final metabolite of purine nucleobases"]; [PMID:40367900 "urate uptake
  by human ENT2 was quite efficient at an acidic pH of 5.5"]. KEEP_AS_NON_CORE — a
  genuine but peripheral, pH-dependent extension of the substrate range (the N68K
  variant reduces urate uptake while leaving nucleoside/nucleobase transport intact).
- **Nicotinamide** is also reported as a transported substrate in recent literature;
  noted here as a substrate extension, not asserted as a core function.

## HNP36 nucleolar splice form (isoform Q14542-2)

HNP36, a truncated delayed-early growth-response gene product corresponding to the
short ENT2 splice form (isoform 2, Q14542-2), was originally described as a nucleolar
protein of then-unknown function [PMID:7639753 "localization of HNP36 to the
nucleolus"]. UniProt flags the nuclear function as unclear and notes that the
physiological existence of nuclear ENT2 isoforms has not been proven
(PubMed:27271752). The GO:0005730 (nucleolus) row is therefore KEEP_AS_NON_CORE and
isoform-tagged to Q14542-2, not the core plasma-membrane transporter function.

## Neurotransmitter framing is an over-annotation

Several rows (GO:0001504 neurotransmitter uptake; GO:0005326 neurotransmitter
transmembrane transporter activity; GO:0006836 neurotransmitter transport) derive
from ENT2's handling of adenosine, a purine nucleoside that is also a neuromodulator.
By equilibrating extracellular adenosine, ENTs modulate neurotransmission
indirectly [PMID:21795683 "By regulating availability of adenosine to
purinoreceptors, NTs also modulate a diverse array of physiological processes,
including neurotransmission"], but ENT2 is a general equilibrative
nucleoside/nucleobase transporter, not a dedicated neurotransmitter transporter.
These rows are MARK_AS_OVER_ANNOTATED. (Contrast SLC29A4/PMAT, which genuinely
transports monoamine neurotransmitters — serotonin, dopamine — and for which the
neurotransmitter MF/BP terms are ACCEPT.)

## Ontology note (GO:0015395)

For the paralog reviews (SLC29A1/ENT1 and SLC29A4/PMAT) the equilibrative core MF is
asserted as GO:0015395 "nucleoside transmembrane transporter activity, down a
concentration gradient". I confirmed via OLS (2026-12-20) that GO:0015395 is a live,
non-obsolete term with that exact label. SLC29A2's equilibrative activity is here
carried at the GO:0005337 rows already present in GOA rather than re-asserted as a
NEW GO:0015395 row, since the GO:0005337 evidence for ENT2 is abundant and direct.

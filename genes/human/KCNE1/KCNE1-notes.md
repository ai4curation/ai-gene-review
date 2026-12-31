# KCNE1 notes

## 2026-12-10 family review

KCNE1/minK is the best-characterized member of the human KCNE family. Its reusable molecular role is ancillary regulation of pore-forming Kv alpha subunits at the plasma membrane: KCNQ1 and KCNE1 form the cardiac IKs channel [source: PMID:17289006 "KCNQ1 alpha-subunits assemble with KCNE1 beta-subunits"], and minK can also form a stable complex with HERG/KCNH2 to regulate IKr [source: PMID:9230439 "HERG and minK form a stable complex"].

I accepted the rows that describe KCNE1 as a `contributes_to` voltage-gated potassium channel activity and as a voltage-gated potassium channel-complex subunit. Generic protein binding rows were removed in favor of `GO:0044325` transmembrane transporter binding and the channel-complex rows.

Cardiac action-potential rows were retained as precise non-core consequences of KCNE1-containing IKs/IKr currents; the core function stays at the molecular channel-regulator level. The sound-perception TAS row cites an abstract-only KCNQ1/KVLQT1 paper that does not expose KCNE1 evidence [source: PMID:9020846 "KVLQT1 is responsible for both JLN and RW syndromes"], so that row was left undecided rather than overruled.

No provider deep-research file was available for this split, so the review was built from the cached UniProt, GOA and PANTHER records plus cached primary papers. KCNE1's inner-ear role was carried into the description rather than converted into a new process row: UniProt records Jervell and Lange-Nielsen syndrome 2 as congenital deafness plus long-QT arrhythmia in KCNE1 patients, and the close mouse Kcne1 PAINT donor supports an endolymph K+ recycling role, but the cached human sound-perception PMID is abstract-only and foregrounds KCNQ1 rather than KCNE1.

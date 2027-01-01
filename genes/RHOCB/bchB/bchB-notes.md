# bchB (P26163) review notes

Provider deep research was not run for this gene: no deep-research key is set in this
checkout. The review was built from the fetched UniProt record (P26163, BCHB_RHOCB),
the QuickGO GOA file, and the cached primary papers below.

## Function and evidence

bchB encodes subunit B of the NB-protein of dark-operative (light-independent)
protochlorophyllide oxidoreductase (DPOR) in *Rhodobacter capsulatus*. DPOR is a
nitrogenase-like enzyme of two components: the L-protein (BchL dimer, the Fe-protein
homologue, which hydrolyses Mg-ATP and transfers electrons from reduced ferredoxin) and
the NB-protein ((BchN-BchB)2 heterotetramer, the MoFe-protein homologue, the catalytic
component). It reduces ring D of protochlorophyllide a to chlorophyllide a during
(bacterio)chlorophyll biosynthesis.

- The NB-protein is the catalytic component carrying the Fe-S clusters, and converts
  bound protochlorophyllide only when L-protein and Mg-ATP are supplied
  [source: PMID:18358835 "NB-protein purified from Rhodobacter capsulatus bound Pchlide that was readily converted to chlorophyllide a upon the addition of L-protein and Mg-ATP"]
  and
  [source: PMID:18358835 "Here, we show that NB-protein is the catalytic component with Fe-S clusters."].
- The crystal structure shows one protochlorophyllide and one [4Fe-4S] cluster per
  BchN-BchB unit, the cluster ligated by three cysteines and one aspartate, with a
  BchB aspartate proposed as a proton donor
  [source: PMID:20400946 "each catalytic BchN-BchB unit contains one Pchlide and one iron-sulphur cluster (NB-cluster) coordinated uniquely by one aspartate and three cysteines"]
  and
  [source: PMID:20400946 "We propose a unique trans-specific reduction mechanism in which the distorted C17-propionate of Pchlide and an aspartate from BchB serve as proton donors for C18 and C17 of Pchlide, respectively."].
  The aspartate ligation is essential for catalysis
  [source: PMID:20400946 "Unique aspartate ligation is not necessarily needed for the cluster assembly but is essential for the catalytic activity."].
- DPOR activity was first reconstituted from purified BchL and BchN-BchB subunits, and
  requires all three subunits, ATP and a reductant
  [source: PMID:10811655 "Dark protochlorophyllide reductase activity was shown to be dependent on the presence of all three subunits, ATP, and the reductant dithionite."].

ATP is bound and hydrolysed by the L-protein, not by BchB; BchB has no nucleotide site
in the structure (only a [4Fe-4S] and substrate), which is why the IEA ATP-binding row
is removed. The InterPro2GO "photosynthesis, dark reaction" (GO:0019685) row is removed
because it confuses *dark-operative* protochlorophyllide reduction with the *dark
reactions of photosynthesis* (Calvin cycle); the light-independent pigment pathway is
GO:0036070.

## Gap check for the proposed term

Searched a local copy of `src/ontology/go-edit.obo` from go-ontology master commit
`1fa35227bdefa7b6f26e67eaf0385128196c864f` (committer date 2026-12-08T10:05:15Z;
sha256 of the fetched file begins `2fd018268ce87a14`), scanning every `[Term]` stanza.

| Query | Result |
|---|---|
| `RHEA:28202` (any field) | **0 hits** |
| `EC:1.3.7.7` (any field) | **0 hits** |
| `protochlorophyllide` in `name:` | 3 hits, none the DPOR reaction: GO:0016630 protochlorophyllide reductase activity; GO:0033728 and GO:0051744 (3,8-divinyl ... 8-vinyl-reductase) |

Positive controls (same script, same file), confirming the search *can* return a hit:

| Control query | Result |
|---|---|
| `RHEA:11132` | GO:0016630 protochlorophyllide reductase activity |
| `EC:1.3.1.33` | GO:0016630 protochlorophyllide reductase activity |

So GO has only the NADPH-dependent, light-requiring enzyme (GO:0016630, EC 1.3.1.33,
RHEA:11132) and no term for the ferredoxin-dependent DPOR reaction (RHEA:28202,
EC 1.3.7.7). Proposed new term: *ferredoxin-dependent protochlorophyllide reductase
activity*, parent GO:0016636.

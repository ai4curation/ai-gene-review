# CnoX review notes

## 2026-08-30

- Refreshed the UniProt and GOA snapshots with `just fetch-gene ECOLI CnoX --force`.
  The live GOA contains 10 rows. The prior review had three stale rows
  (GO:0006950, GO:0036506, and obsolete GO:0051082) and lacked the second
  PMID:15690043 protein-interaction row.
- The current GO:0045454 IBA traces to PTN001625774 with descendant evidence
  AGI_LocusCode:AT2G15570 and UniProtKB:O53161. The fetched PAINT table retains
  this exact node assertion, so the review accepts the IBA rather than treating
  its short donor list as weak evidence.
- CnoX is an HOCl-activated holdase that protects clients from aggregation and
  irreversible oxidation [source: PMID:29754824 "functions as an efficient holdase, protecting the substrates of the major folding systems GroEL/ES and DnaK/J/GrpE"].
- The later structural study establishes a stable GroEL-CnoX complex outside
  GroEL's substrate-binding site and GroES-triggered CnoX release
  [source: PMID:36764293 "Binding of GroES (Hsp10 cofactor) to GroEL induces CnoX release."].
- Removed GO:0140597 from the authored core function. General in-situ holdase
  activity does not by itself establish carrier-like movement to an acceptor or
  location. Added the shared project NTR proposal for `holdase chaperone activity`.
- Kept both PMID:15690043 high-throughput interaction rows `UNDECIDED` because
  the local record is abstract-only and the combined partner sets do not support
  one common informative replacement. For PMID:18657513 and PMID:21498507,
  proposed GO:0051087 only for the explicitly demonstrated DnaK/GroEL interactions;
  the source rows need splitting so non-chaperone partners are not recast.

## 2026-08-31 PR review follow-up

- Reclassified the GO:0045454 IBA as `KEEP_AS_NON_CORE`. CnoX directly protects
  client thiols, but its deletion leaves bulk cellular protein redox state normal
  [source: PMID:18657513 "not to oxidative stress, a normal redox state of its cellular proteins"], so general redox homeostasis is not promoted into the core synthesis.
- Added PMID:21195694 and used its beta-clamp refolding result to adjudicate the
  DnaN row [source: PMID:21195694 "YbbN functions as a bona fide chaperone in the refolding of the urea-unfolded β-clamp"]. The interaction is credible, but the
  current ontology still lacks the appropriate client-directed holdase MF.
- Added pair-specific `NEW` GO:0051087 from the 2023 GroEL-CnoX study and
  `NEW` GO:0009408 from the thermal-sensitivity phenotype.
- Reconciled the mild in-vitro GroEL/GroES inhibition in PMID:21498507 with the
  later GroES-release plugin mechanism. No directional regulatory BP is proposed
  without in-vivo evidence.


## 2026-11-07 UTC — comparative GroEL-system evidence audit

Full PMID42567683 identifies recombinant P0A6F5/P0A6F9/P77395 proteins (BL21(DE3); N-His6 CnoX) and demonstrates same-ring CnoX/GroES coexistence. This refines, rather than erases, the release result under the 2023 biochemical conditions. Substrate-free AMP-PNP structures do not establish temporal ordering or productive folding by each state. Basal GroEL-associated client redox quality control from PMID36764293 is separated from HOCl-activated holdase function from PMID29754824. No universal classical oxidoreductase or obligatory immediate-displacement claim is made. The two inherited NEW rows are retained unchanged in payload/action; no new proposal is added.

All original ordered annotation payloads, historical NEW actions and protected source/provider bytes were retained. No NEW rows were added. Existing provider research was used as a lead, with primary/curated evidence checked independently. PAINT-loss check completed: target was not a leaf in the cached family tree, so loss absence could not be established; no loss was invented.

Current actions: 5 ACCEPT, 1 KEEP_AS_NON_CORE, 3 MODIFY, 2 NEW, 1 REMOVE. Status COMPLETE reflects completed adjudication, including explicit uncertainty, not proof of every tested proposition. Focused validation/render/history results and source preservation are recorded in the existing-member consultation proof.

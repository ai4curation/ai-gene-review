# PANTHER Family PTHR11844 Analysis Notes

Curator research notes supporting `PTHR11844-review.yaml`. Written by hand from the
cached evidence slice and the primary literature; this is **not** the output of a
deep-research provider, and it is deliberately not named `-deep-research-<provider>.md`.

## Family Overview

| Field | Value |
|---|---|
| Family ID | PTHR11844 |
| PANTHER name | METALLOPROTEASE INHIBITOR |
| Preferred name | TIMP and NTR-domain metalloproteinase inhibitor family |
| InterPro parent | IPR001820 |
| Root node | PANTHER:PTN000931945 |
| Subfamilies | 8 (4 in the reviewed slice) |
| Members / taxa | 5,767 proteins across 4,759 taxa |
| Reviewed slice | 42 of 5,767 members |
| Reference protein | UniProtKB:P01033 (human TIMP1) |
| Representative structure | 2E2D, collagenase-3/MMP-13 with TIMP-2 |
| Functional coherence | MOSTLY_COHERENT |

## 1. Family definition and biochemistry

TIMPs are small secreted proteins built on the NTR (netrin) domain fold. Inhibition works
by a wedge mechanism rather than by catalysis: the conserved N-terminal edge of the TIMP
inserts into the metalloproteinase active-site cleft, and the N-terminal cysteine's amino
and carbonyl groups chelate the catalytic zinc, blocking the substrate channel. The
N-terminal domain alone (N-TIMP) carries the inhibitory activity, which is why engineered
N-TIMP constructs are fully active inhibitors.

Crystallography across MMP/TIMP pairs separates the binding interface into two parts: a
small set of highly conserved core contacts that define the shared inhibitory mechanism,
and a diverse periphery of adventitious exosite contacts formed by the TIMP N-terminal AB
loop and the C-terminal domain contact loops. Those exosite contacts vary widely between
pairs and can enhance binding; in the comparatively weakly bound human MMP-10/TIMP-2
complex they are present but not well optimised
([PMID:24073280](https://doi.org/10.1371/journal.pone.0075836), according to PubMed). That
split is the structural reason affinities span orders of magnitude while the mechanism
stays the same, and it is why a single family-wide inhibitor term is defensible here.

Mutating the N-terminal cysteine abolishes function: in *C. elegans*, a `timp-1` deletion
causes gonadal growth defects and sterility that a wild-type TIMP-1::Venus construct
rescues but a TIMP-1(C21S)::Venus inhibition-dead construct does not
([PMID:30992386](https://doi.org/10.1534/genetics.119.301795), according to PubMed). That
is direct experimental evidence that the inhibitory chemistry, not merely the fold, is
what the family is for.

## 2. PAINT propagation appropriateness

The InterPro API returned no InterPro2GO terms for this entry (`go_terms: null`). The
mappings under review are PANTHER's nine PAINT node assessments over five terms.

| Term | Node | Assessment | Scope |
|---|---|---|---|
| GO:0008191 metalloendopeptidase inhibitor activity | PTN000931945 (root) | SOUND | FAMILY_WIDE |
| GO:0031012 extracellular matrix | PTN000931945 (root) | SOUND | FAMILY_WIDE |
| GO:0051045 negative regulation of membrane protein ectodomain proteolysis | PTN000931945 (root) | UNRESOLVED | SUBFAMILY_ONLY |
| GO:0009725 response to hormone | PTN002625923, PTN002625950, PTN002625958 | WRONG_NODE → REMOVE_IBD | NOT_APPLICABLE |
| GO:0034097 response to cytokine | PTN002625923, PTN002625950, PTN002625958 | WRONG_NODE → REMOVE_IBD | NOT_APPLICABLE |

The two root terms hold. GO:0008191 is the specific inhibitor activity rather than a
generic "enzyme inhibitor" or "protein binding", and GO:0031012 follows from these being
secreted matrix-resident proteins; both survive the every-member test, including in the
invertebrates (see section 4).

GO:0051045 is the one genuinely unresolved row and the one scoped SUBFAMILY_ONLY.
Ectodomain-shedding regulation is directly supported for TIMP1 and TIMP3; it remains
unsupported for TIMP2 and TIMP4. The invertebrate SF33 branch adds in-vitro TACE/ADAM17
inhibition by the *Drosophila* TIMP, which is consistent with the role being ancestral but
does not demonstrate shedding regulation in the fly. The row is therefore left UNRESOLVED
rather than forced to SOUND or pruned, which is the honest call.

The two response terms are a textbook category (d) error. GO:0009725 and GO:0034097
describe the physiological contexts in which TIMP genes are *induced* by hormones and
cytokines; they are not conserved activities of the secreted TIMP proteins themselves. A
protein does not "respond to cytokine" because its transcript does. All six rows get
REMOVE_IBD and both terms are NOT_APPLICABLE.

## 3. Functional divergence across the family

Mild, hence MOSTLY_COHERENT. Vertebrate paralogs specialise without losing the core
activity:

| Subfamily | PANTHER label | Specialisation |
|---|---|---|
| PTHR11844:SF20 | METALLOPROTEINASE INHIBITOR 1 | Vertebrate TIMP1; a CD63/ITGB1 erythroid-survival signalling branch beyond inhibition |
| PTHR11844:SF24 | METALLOPROTEINASE INHIBITOR 2 | Vertebrate TIMP2; also part of the MMP14/proMMP2 activation assembly |
| PTHR11844:SF22 | METALLOPROTEINASE INHIBITOR 3 | Vertebrate TIMP3; ECM-associated, also inhibits ADAM10 and ADAM17 |
| PTHR11844:SF26 | METALLOPROTEINASE INHIBITOR 4 | Vertebrate TIMP4; heart-enriched |

TIMP2 is the interesting case: in the MMP14/proMMP2 assembly it acts as a *presenter*
that promotes activation of a protease, the opposite valence to inhibition, while still
inhibiting MMPs through the same N-terminal edge. That is a second activity layered on
the first, not a replacement of it.

There are no pseudo-inhibitor members in the reviewed slice. Across vertebrate evolution,
however, divergence has gone in the direction of losing inhibitory activity toward some
metalloproteinases, specialising on different pro-MMPs, and acquiring new interactions
with integrins and receptors while recapitulating an ECM structural role
([PMID:30125136](https://doi.org/10.1096/fj.201801262R), according to PubMed, a review).
Jawed vertebrates have four TIMPs arising from three successive duplications of an
invertebrate ancestor, and invertebrate TIMPs are not orthologs of any one vertebrate
TIMP. A curator should therefore not expect invertebrate members to inherit paralog-level
statements.

## 4. Taxonomic scope

4,759 taxa. The key finding for scope is that the two root terms are **not** vertebrate
innovations:

- The single *Drosophila* TIMP's N-terminal domain potently inhibits human MMPs including
  MT1-MMP, inhibits both *Drosophila* MMPs (dm1- and dm2-MMP) in vitro, and strongly
  inhibits human TACE/ADAM17, resembling N-TIMP-3; it does this despite lacking a
  disulfide bond conserved in all other known N-TIMPs
  ([PMID:14567681](https://doi.org/10.1021/bi035358x), according to PubMed).
- The two *C. elegans* TIMPs, TIMP-1 and CRI-2, are secreted and localise to the gonadal
  basement membrane and germ-cell plasma membrane, where they inhibit the ADAMTS
  proteases MIG-17 and GON-1
  ([PMID:30992386](https://doi.org/10.1534/genetics.119.301795), according to PubMed).

So metalloproteinase inhibition and extracellular-matrix association reach well outside
the vertebrates, and FAMILY_WIDE scope on GO:0008191 and GO:0031012 is justified across
the whole taxonomic range rather than asserted from the human paralogs alone. The target
protease class shifts (MMPs in vertebrates and flies, ADAMTS in the nematode) but the term
GO:0008191 covers both, which is a further argument for keeping the parent term here
rather than demoting to an MMP-specific child.

By contrast, the hormone and cytokine response rows would leak into every invertebrate
member of a family whose regulatory context is vertebrate-specific, which is the second
reason to remove them.

## 5. Over-annotation verdict

**Partially over-broad.** The core is sound; three nodes carry two terms that should not
be there. Recommended action pattern for genes matching this family:

- GO:0008191 metalloendopeptidase inhibitor activity — **ACCEPT**.
- GO:0031012 extracellular matrix — **ACCEPT**.
- GO:0051045 ectodomain-proteolysis regulation — **KEEP_AS_NON_CORE** for TIMP1 and
  TIMP3; **UNDECIDED** for TIMP2 and TIMP4 until direct evidence appears.
- GO:0009725 response to hormone, GO:0034097 response to cytokine — **REMOVE**.

Recommendation to PANTHER: remove the six response-term IBDs at PTN002625923,
PTN002625950 and PTN002625958. Nothing at the root needs touching, and no whole-protein
term needs demoting to a child entry, because PTHR11844 is a family entry whose members
are whole secreted inhibitors rather than larger proteins carrying an NTR module. A
curator should check the IPR001820 parent separately for that domain-on-larger-protein
case, which this review did not cover.

## Caveats on the evidence base

- The reviewed slice is 42 of 5,767 members. Conclusions about invertebrate TIMPs rest on
  one *Drosophila* and two *C. elegans* proteins; the other four PANTHER subfamilies were
  not examined.
- The TIMP1 CD63/ITGB1 erythroid-survival branch and the TIMP2 MMP14/proMMP2 assembly are
  recorded here from the review's own summary; neither has a cached publication in this
  slice, so they are cited without a quoted `supporting_text`.
- PMIDs 14567681, 30992386 and 30125136 are **not** cached under `publications/`, so rows
  resting on them carry no quote. Caching needs the repository's own fetcher, which cannot
  run in this environment.
- Open follow-ups noted on the merged PR and not done here: `TIMP2-ai-review.yaml:468` and
  `TIMP4-ai-review.yaml:193` should have `source_status` set to
  `SUPPORTS_SOURCE_BUT_NOT_TARGET`.

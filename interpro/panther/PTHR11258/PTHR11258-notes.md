# PANTHER Family PTHR11258 Analysis Notes

Curator research notes supporting `PTHR11258-review.yaml`. Written by hand from the
cached evidence slice and the primary literature; this is **not** the output of a
deep-research provider, and it is deliberately not named `-deep-research-<provider>.md`.

## Family Overview

| Field | Value |
|---|---|
| Family ID | PTHR11258 |
| PANTHER name | 2-5 OLIGOADENYLATE SYNTHETASE |
| Preferred name | 2'-5'-oligoadenylate synthetase and OAS-like family |
| InterPro parent | none (`integrated: null`) |
| Root node | PANTHER:PTN000883503 |
| Subfamilies | 11 (4 in the reviewed slice) |
| Members / taxa | 2,919 proteins across 2,815 taxa |
| Reference protein | UniProtKB:P00973 (human OAS1) |
| Representative structure | 1PX5, the 2'-specific dsRNA-activated OAS |
| Functional coherence | HETEROGENEOUS |

## 1. Family definition and biochemistry

The catalytically active members are dsRNA-activated 2'-5'-oligoadenylate synthetases.
They belong to the nucleotidyltransferase fold shared with cGAS and the bacterial CD-NTase
enzymes, and they polymerise ATP into 2'-5'-linked oligoadenylates (2-5A), the second
messenger that activates latent RNase L to cleave single-stranded RNA. Activation is
allosteric: duplex RNA binding across a positively charged groove reorders the
active-site triad and licenses catalysis, which is why these enzymes are silent until
dsRNA appears.

Domain architecture distinguishes the paralogs. Human OAS1 is a single OAS unit; OAS2 has
two; OAS3 has three, with two N-terminal dsRNA-binding OAS-like domains and a single
C-terminal catalytic domain. Human OASL has one OAS-like domain followed by two
C-terminal ubiquitin-like domains and is catalytically dead; it binds dsRNA and enhances
RIG-I/DDX58 signalling through those UBL domains instead
([PMID:25925578](https://doi.org/10.1093/nar/gkv389), according to PubMed).
Structural work on OAS2 defines how its tandem arrangement is regulated
([PMID:40412389](https://doi.org/10.1016/j.molcel.2025.05.001), according to PubMed).

Localisation is encoded outside the catalytic core. OAS2 is myristoylated and
Golgi-associated; the human OAS1 p46 isoform is prenylated and endomembrane-targeted,
which augments its antiviral activity
([PMID:34342578](https://doi.org/10.7554/eLife.71047), according to PubMed),
while p42 stays cytosolic.

## 2. PAINT propagation appropriateness

The InterPro API returned no InterPro2GO terms (`go_terms: null`), so the mappings under
review are PANTHER's PAINT assertions. Fifteen node assessments cover nine distinct terms,
six of which also carry a family-level scope judgement; the other three are marked with a
dash below.

| Term | Node | Assessment | Scope |
|---|---|---|---|
| GO:0001730 2'-5'-oligoadenylate synthetase activity | PTN000883503 (root) | SOUND | SUBFAMILY_ONLY |
| GO:0003725 double-stranded RNA binding | PTN000883503 (root) | SOUND | SUBFAMILY_ONLY |
| GO:0005829 cytosol | PTN000883503 (root) | SOUND | — |
| GO:0005654 nucleoplasm | PTN000883503 (root) | NEEDS_PRUNING → ADD_IRD | SUBFAMILY_ONLY |
| GO:0016020 membrane | PTN000883503 (root) | NEEDS_PRUNING → ADD_IRD | SUBFAMILY_ONLY |
| GO:0060337 type I interferon-mediated signaling | PTN001344149 | WRONG_NODE → REMOVE_IBD | NOT_APPLICABLE |
| GO:0070106 interleukin-27-mediated signaling | PTN001344149 | WRONG_NODE → REMOVE_IBD | NOT_APPLICABLE |
| GO:0045071 negative regulation of viral genome replication | PTN001344149 | SOUND | — |
| GO:0140374 antiviral innate immune response | PTN001344149 | SOUND | — |

Four classes of defect show up here, and they map neatly onto the template's categories:

- **(a) True only for a subfamily.** GO:0001730 is demonstrated for OAS1, OAS2, OAS3 and
  the rodent Oasl2 pair, but lost in mammalian OASL and in three rodent OAS1 paralogs, so
  its scope is SUBFAMILY_ONLY even though it sits at the root. PAINT already blocks it
  from the mammalian OASL clade with a correct IRD at PTN000135978.
- **(c) Generic compartment terms.** GO:0016020 "membrane" carries almost no information
  and is additionally untrue family-wide: it rests on OAS2 myristoylation and the OAS1 p46
  prenylated isoform, and holds for neither OAS3 nor OASL. GO:0005654 nucleoplasm covers
  OAS1 and OAS3 but not OAS2, and not the OASL p56 isoform, whose only reported nuclear
  pool is nucleolar ([PMID:9826176](https://doi.org/10.1046/j.1432-1327.1998.2570319.x), according
  to PubMed). Both get ADD_IRD rather than removal at the root, because they are true
  somewhere.
- **(d) Process terms leaking out of their pathway.** GO:0070106 interleukin-27-mediated
  signaling describes the cytokine context that *induces* these genes, not an activity the
  OAS proteins carry out; the IL-27 work shows skin cells induced to make innate antiviral
  proteins ([PMID:32270034](https://doi.org/10.1126/sciadv.aay3245), according to PubMed).
  GO:0060337 is the same error one level up. Both are NOT_APPLICABLE and get REMOVE_IBD.
- **Sound at the right node.** GO:0045071 and GO:0140374 at PTN001344149 describe what
  these proteins actually do and are kept.

Where a more specific term would be better: the surviving compartment signal for OAS1 p46
and OAS2 is endomembrane rather than bare GO:0016020, and a curator pruning the membrane
row should reach for the specific compartment on the subfamily rather than keep the
generic parent at the root.

## 3. Functional divergence across the family

This is the reason the family reads HETEROGENEOUS. Three functionally distinct groups sit
inside one PANTHER family:

| Group | Members | Status |
|---|---|---|
| Active 2-5A synthetases | SF13 (OAS1, PTN000135920), SF3 (OAS2, PTN000135956), SF4 (OAS3, PTN000135992), plus the rodent Oasl2 pair in SF7 | catalytically active |
| Pseudo-enzymes | SF16 mammalian OASL (PTN000135978, `diverged_from_family: true`), murine Oasl1, and rodent Oas1b/Oas1c/Oas1d | fold and dsRNA binding retained, catalysis lost |
| Bacterial CD-NTases | three SF11 members in the Swiss-Prot slice | cyclic nucleotide second messengers, not 2-5A |

The pseudo-enzyme group is textbook neo-functionalization: OASL keeps the fold and the
duplex-RNA groove but has swapped catalysis for ubiquitin-like-domain signalling to RIG-I
([PMID:25925578](https://doi.org/10.1093/nar/gkv389);
[PMID:12799444](https://doi.org/10.1093/nar/gkg427), according to PubMed). Murine
Oas1b carries a four-amino-acid P-loop deletion and a premature stop codon
([PMID:12080145](https://doi.org/10.1073/pnas.142287799), according to PubMed), which is
the flavivirus resistance allele.

Two honest limits on this picture. The SF7 catalytic claim generalises from two assayed
leaves (mouse and rat) out of eight, and catalytic loss is common in this OASL-like part
of the tree. And SF11 was not examined: it has 19 leaves in the Eukaryota-rooted 19.0
tree, level with SF13 as the largest subfamily there, under the uninformative PANTHER
name "C2H2-TYPE DOMAIN-CONTAINING PROTEIN". Anyone extending this review should start
there.

## 4. Taxonomic scope

PANTHER roots the family in Eukaryota but the Swiss-Prot slice contains bacterial CBASS
cyclases assigned to SF11, so the signature reaches across domains of life. 2-5A
synthesis and RNase L activation are a vertebrate innate-immune system; the bacterial
members make different cyclic nucleotides through the shared fold. A 2-5A term propagated
family-wide would therefore leak straight into bacteria, and the interferon and IL-27
process terms would leak into every non-vertebrate member, which is the second reason
those rows are NOT_APPLICABLE.

dsRNA binding is the one property that is coherent across the vertebrate subfamilies and
at the PTHR11258 root, catalytically dead members included, so it is the best candidate
for a genuinely family-wide statement within the eukaryotic part of the tree.

## 5. Over-annotation verdict

**Partially over-broad, with two frank over-annotations.** Recommended action pattern for
genes matching this family:

- GO:0003725 dsRNA binding — **ACCEPT** on the five OAS and OASL subfamilies the review
  scopes it to (SF13, SF3, SF4, SF16, SF7); the review records it SUBFAMILY_ONLY, not
  FAMILY_WIDE, so it should not be accepted where the root propagates it into the
  non-vertebrate CD-NTase arm.
- GO:0001730 2-5A synthetase activity — **ACCEPT** for OAS1/OAS2/OAS3 members;
  **MARK_AS_OVER_ANNOTATED** where it reaches OASL-like or rodent-inactive paralogs.
- GO:0016020 membrane, GO:0005654 nucleoplasm — **MODIFY** to the specific compartment on
  the subfamily that supports it, rather than keeping the root-level parent.
- GO:0060337, GO:0070106 — **REMOVE**. These are induction contexts, not functions.

Recommendation to PANTHER: add IRDs for nucleoplasm and membrane below the root, remove
the two signalling IBDs at PTN001344149, and give SF11 an informative name, since
"C2H2-TYPE DOMAIN-CONTAINING PROTEIN" actively misdescribes a CD-NTase clade.

## Caveats on the evidence base

- Of the seven PMIDs in the review's reference list, five are cached under
  `publications/`; PMIDs 12080145 and 34342578 are **not**, so claims resting on those two
  are cited in prose without a quoted `supporting_text`. Caching them needs the
  repository's own fetcher, which cannot run here. Every other PMID cited in these notes
  is cached.
- The SF17 `LOSS_SUPPORTED` receipt in the review still rests on a UniProt `DE` name
  rather than a cached publication, for the same reason.
- A curator verdict is deliberately left open at the root: whether GO:0001730 and
  GO:0003725 at PTN000883503 should stay SOUND or become TOO_DEEP / NEEDS_PRUNING depends
  on whether the fix is to widen the applicable-subfamily list or to add IRD targets. That
  is a judgement for the family curator, not something the evidence settles.

---
title: "Fatty-acyl-CoA Synthase Activity — Proposed Obsoletion of GO:0004321"
maturity: SCOPING
tags: [OBSOLETION]
species: [yeast, SCHPO, rat, mouse, human, PSEPK, METS5, BACSU]
genes: [FAS1, FAS2, fas1, fas2, Acsm4, ACSM4, PP_2213, Msed_0406, ytcI]
autolink_exclude: [FAS]
last_reviewed: 2026-11-14
proposed_ontology_changes:
- change_type: NODE_OBSOLETION_WITH_NO_DIRECT_REPLACEMENT
  ontology: GO
  about_node:
    id: GO:0004321
    label: fatty-acyl-CoA synthase activity
  has_nondirect_replacement:
  - id: GO:0004313
    label: '[acyl-carrier-protein] S-acetyltransferase activity'
  - id: GO:0004314
    label: '[acyl-carrier-protein] S-malonyltransferase activity'
  - id: GO:0004315
    label: 3-oxoacyl-[acyl-carrier-protein] synthase activity
  - id: GO:0004316
    label: 3-oxoacyl-[acyl-carrier-protein] reductase (NADPH) activity
  - id: GO:0019171
    label: (3R)-hydroxyacyl-[acyl-carrier-protein] dehydratase activity
  - id: GO:0141148
    label: enoyl-[acyl-carrier-protein] reductase (NADPH) activity
  - id: GO:0005835
    label: fatty acid synthase complex
  - id: GO:0006633
    label: fatty acid biosynthetic process
  change_dsl: obsolete GO:0004321
  justification: >-
    GO:0004321 turns EC 2.3.1.86, the fungal "fatty-acyl-CoA synthase system" (an
    alpha6beta6 complex of two multifunctional chains), into a single-reaction
    molecular function that no single gene product performs; each component step
    already has its own GO term. Rhea's RHEA:22896 has no EC link and no UniProtKB
    entries, and Swiss-Prot gives the overall reaction only as free text. Of 17,305
    annotations (QuickGO, 2026-11-01) about 21% are on fungal FAS subunits; the rest
    reach acyl-CoA ligases, bacterial polyketide synthases and unrelated proteins by
    four independent routes, mostly synthase/synthetase confusions. SGD and PomBase
    annotate fungal FAS to GO:0004312 instead. No direct replacement: the components,
    the complex and the process are curator choices per annotation. The full case and
    the draft ticket are on this page.
  supported_by:
  - reference_id: PMID:17431175
    supporting_text: The alpha and beta polypeptide chains form the six catalytic domains
      required for fatty acid synthesis
  - reference_id: PMID:12709059
    supporting_text: Recombinant O-MACS protein tagged with c-Myc and His6 demonstrated
      an acyl-CoA synthetase activity for fatty acid activation
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-11-01'
  affected_annotations:
  - genes/yeast/FAS1/FAS1-ai-review.yaml
  - genes/yeast/FAS2/FAS2-ai-review.yaml
  - genes/SCHPO/fas1/fas1-ai-review.yaml
  - genes/SCHPO/fas2/fas2-ai-review.yaml
  - modules/fatty_acid_de_novo_synthesis.yaml
  see_also:
  - https://github.com/geneontology/go-annotation/issues/6642
  - https://github.com/geneontology/go-ontology/issues/8102
- change_type: NODE_OBSOLETION_WITH_NO_DIRECT_REPLACEMENT
  ontology: GO
  about_node:
    id: GO:0005836
    label: fatty-acyl-CoA synthase complex
  has_nondirect_replacement:
  - id: GO:0005835
    label: fatty acid synthase complex
  change_dsl: obsolete GO:0005836
  justification: >-
    GO:0005836 is defined only as "a protein complex that possesses fatty-acyl-CoA
    synthase activity", so it cannot outlive GO:0004321. It has no annotations, and
    GO:0005835 fatty acid synthase complex already covers the fungal type I FAS
    complex (its synonyms include "cytosolic type I FAS complex").
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-11-01'
- change_type: REMOVE_MAPPING
  ontology: GO
  about_node:
    id: GO:0004321
    label: fatty-acyl-CoA synthase activity
  old_value: EC:2.3.1.86
  justification: >-
    The ec2go mapping from EC:2.3.1.86 to GO:0004321 is how UniProt EC assignments
    become GO annotations, including EC 2.3.1.86 that genome submitters typed on
    acyl-CoA ligases and that an earlier version of ARBA00048237 added to bacterial
    polyketide synthases (GO rows from that version are still served).
    It should go with the obsoletion; if GO keeps the term instead, the mapping should
    still be restricted so that it cannot reach non-fungal proteins. The Rhea
    (RHEA:22896) and MetaCyc (FATTY-ACYL-COA-SYNTHASE-RXN) cross-references on the
    term would go with it.
  origin: SELF_PROPOSED
  confidence: PROBABLE
  request_status: NOT_FILED
  ontology_state_verified: '2026-11-01'
index_group: CROSS_CUTTING
---

# Fatty-acyl-CoA Synthase Activity — Proposed Obsoletion of GO:0004321

**Bottom line:** `GO:0004321 fatty-acyl-CoA synthase activity` turns EC
2.3.1.86, the fungal fatty acid synthase *system* (a two-chain α6β6
multienzyme), into a single-reaction molecular function that no single gene
product performs. Only about a fifth of its 17,305 annotations are on fungal FAS
subunits. The rest reach acyl-CoA ligases, bacterial polyketide synthases and
unrelated proteins by several independent routes, most of them a
synthase/synthetase or system/reaction confusion. Rhea and Swiss-Prot do not
use the overall reaction, and expert curators already annotate fungal FAS to
the animal system term instead. We propose obsoleting it, together with the
complex term defined only through it, and pointing curators to the component
activities, the FAS complex and the process.
[Draft go-ontology ticket](FATTY_ACYL_COA_SYNTHASE_OBSOLETION/go-ontology-ticket.md).

## Overview

This project began with one wrong annotation. *Pseudomonas putida* PP_2213, an
AMP-forming acyl-CoA synthetase, carried GO:0004321 by TreeGrafter. The trail
led to a PAINT IBD on the PTHR43605 root (PTN001944787), whose only seed is an
RGD IDA on rat Acsm4 from a paper that measured acyl-CoA *synthetase* (ligase)
activity; UniProt curated the same paper to the ligase reactions
(RHEA:48340 and others, GO:0031956). That case is reported as
[geneontology/go-annotation#6642](https://github.com/geneontology/go-annotation/issues/6642)
and reviewed in the PTHR43605 family review
(`interpro/panther/PTHR43605/PTHR43605-review.yaml`).

Auditing every annotation to the term then showed that the problem is the term,
not one seed.

### What the term represents

GO:0004321 is defined from EC 2.3.1.86. IUBMB's accepted name is
"fatty-acyl-CoA synthase system", with "yeast fatty acid synthase" as an
alternative name, and its comment describes the fungal enzyme as "a
multi-functional protein complex composed of two subunits" whose subunits carry
out EC 2.3.1.38, 2.3.1.39, 2.3.1.41, 1.1.1.100, 4.2.1.59, 1.3.1.10 and
1.1.1.279. In the fungal complex [source: PMID:17431175 "the alpha and beta polypeptide chains form the six catalytic domains required for fatty acid synthesis"]
([PMID:17431175](https://pubmed.ncbi.nlm.nih.gov/17431175/)), and the acyl
carrier domain shuttles intermediates between the active sites
([PMID:17431182](https://pubmed.ncbi.nlm.nih.gov/17431182/)). The EC
equation is the net of that cycle, not a reaction catalysed at one site.

Reaction-level resources treat it that way:

- Rhea has the equation as RHEA:22896, with no EC number linked and no
  UniProtKB entries annotated to it; a Rhea query for ec:2.3.1.86 returns
  nothing. Its stoichiometry also differs from the EC equation: "2n NADPH +
  2n H(+) = a long-chain fatty acyl-CoA + n CO2 + 2n NADP(+) + n CoA + H2O",
  where EC 2.3.1.86 has 4n H(+) and no water.
- Swiss-Prot's S. cerevisiae FAS1 (P07149) and FAS2 (P19097) give the
  2.3.1.86 reaction as free text without a Rhea cross-reference, while every
  partial reaction they list carries one.
- All 30 Swiss-Prot entries with EC 2.3.1.86 are fungal FAS subunits: yeast
  FAS1/FAS2 and the dedicated FAS pairs of fungal secondary metabolism
  (aflatoxin hexA/hexB, sterigmatocystin stcJ/stcK, HC-toxin TOXC/TOXH and
  others).

GO's own definition has also drifted from its source: it has "2n NADH + 2n
NADPH" where the current EC equation uses NADPH only.

### How the two FAS system terms differ

| | GO:0004312 fatty acid synthase activity | GO:0004321 fatty-acyl-CoA synthase activity |
|---|---|---|
| EC | 2.3.1.85 (animal FAS system) | 2.3.1.86 (fungal FAS system) |
| Reductant in GO definition | 2n NADPH | 2n NADH + 2n NADPH (EC now: NADPH only) |
| Product | long-chain fatty acid + (n+1) CoA | long-chain acyl-CoA + n CoA |
| Chain release | thioesterase hydrolyses acyl-ACP | MPT domain transfers acyl chain to CoA |

The product is the only real difference, and it comes from the release step,
which has no MF term of its own.

## Usage audit

All annotations to GO:0004321 from QuickGO, joined to their UniProtKB entries
(release 2026_03), retrieved 2026-11-01. Reproduce with
[`audit_go0004321.py`](FATTY_ACYL_COA_SYNTHASE_OBSOLETION/audit_go0004321.py);
the output is [`usage_summary.yaml`](FATTY_ACYL_COA_SYNTHASE_OBSOLETION/usage_summary.yaml).

| Annotations | Proteins | Route | Verdict |
|---:|---|---|---|
| 12,690 | PTHR43605 acyl-CoA ligases | PAINT root IBD seeded by RGD Acsm4; IBA, TreeGrafter, ISO, Ensembl | wrong |
| 3,674 | Fungal FAS subunits | EC2GO from UniProt EC 2.3.1.86; UniProt ISS | correct use |
| 10 | Fungal FAS, curated | SGD RCA, PomBase NAS, ComplexPortal IDA | correct use |
| 520 | Bacterial modular PKS and PUFA synthases (*Streptomyces*, Bacteroidetes) | EC2GO; EC 2.3.1.86 added by an earlier version of ARBA00048237 (stale since UniProt 2026_04) | wrong |
| 163 | Other bacterial acyl-CoA ligases | EC2GO; EC 2.3.1.86 typed by submitters | wrong |
| 39 | Other acyl-CoA ligases | IDA, IMP, ISO; EnsemblPlants projections | probably wrong |
| 83 | Oomycete and other non-fungal FAS-like proteins | EC2GO | uncertain |
| 7 | Unrelated proteins | EC2GO from submitter EC | wrong |
| 119 | Entries not returned by the UniProt query | EC2GO | not resolved |

Three independent routes put the term on proteins that are not fungal FAS:

1. **PAINT.** One IDA confusing synthetase with synthase, placed at the family
   root (go-annotation#6642).
2. **Genome submitters.** EC 2.3.1.86 typed on acyl-CoA ligase records, e.g.
   "Long-chain-fatty-acid--CoA ligase, EC=2.3.1.86" (ECO:0000313).
3. **An ARBA rule, since fixed.** ARBA00048237 gave the 2.3.1.86 reaction to
   bacterial polyketide synthases in the June and September 2026 UniProt
   releases (19 of 20 entries sampled from the 529 stale rows show the
   rule's evidence tag in both releases; the twentieth carried the EC from
   another source). The rule served in release 2026_04 (eight condition sets) matches
   no bacterial or archaeal entry, and those entries have lost the EC, but
   QuickGO still serves 529 GO:0004321 rows on them from the earlier release.
   (The table above counts 520 for this class: it was classified on
   2026-11-01 against UniProtKB 2026_03 by PANTHER family, while 529 is every
   bacterial EC2GO row whose entry no longer carries the EC, counted on
   2026-11-17 against 2026_04.)
   An earlier version of this page blamed condition set 1 of the current rule;
   queried as a conjunction, that set matches only eukaryotes. See the rule
   review, [ARBA00048237](../rules/arba/ARBA00048237/ARBA00048237-review.yaml).

### Expert curation already uses the other system term

SGD (FAS1, FAS2; IMP) and PomBase (fas1, fas2; IDA) annotate fungal FAS to
`GO:0004312 fatty acid synthase activity`, the animal system (EC 2.3.1.85),
and InterPro2GO maps the fungal FAS families IPR003965 and IPR026025 to
GO:0004312 as well. Strictly, that asserts a free fatty acid product, which
fungal FAS does not make. The one distinction the EC split encodes is not
being used.

## Proposal

Obsolete GO:0004321 with no `replaced_by`, and `consider` the component
activities (GO:0004313, GO:0004314, GO:0004315, GO:0004316, GO:0019171,
GO:0141148), the complex (GO:0005835 fatty acid synthase complex) and the
process (GO:0006633 fatty acid biosynthetic process). Obsolete GO:0005836
fatty-acyl-CoA synthase complex, which has no annotations and is defined only
as "a protein complex that possesses fatty-acyl-CoA synthase activity",
`consider` GO:0005835. Retire the EC2GO, Rhea and MetaCyc mappings to the term.

A taxon constraint (only in Fungi) was considered and rejected: a molecular
function term should name a reaction, and the problem is that this one names a
system. Restricting it by taxon would keep the system/reaction conflation and
need its own justification that the net reaction never occurs outside fungi.

One gap: the fungal MPT domain's final transfer of the acyl chain from ACP to
CoA, which makes the product an acyl-CoA, has no specific MF term (SGD uses
the generic GO:0016409 palmitoyltransferase activity).

`GO:0004312 fatty acid synthase activity` (EC 2.3.1.85, "fatty-acid synthase
system") has the same character but is not part of this proposal; in animals
one multifunctional polypeptide performs the whole cycle.

## Upstream tickets

- Annotation ticket: [geneontology/go-annotation#6642](https://github.com/geneontology/go-annotation/issues/6642)
  (PTHR43605 root IBD and the RGD seed)
- Ontology ticket: not yet filed; draft at
  [go-ontology-ticket.md](FATTY_ACYL_COA_SYNTHASE_OBSOLETION/go-ontology-ticket.md)
- Prior discussion: [geneontology/go-ontology#8102](https://github.com/geneontology/go-ontology/issues/8102)
  (2010–2015, closed as out of date: whether the term is a process),
  [geneontology/go-ontology#7662](https://github.com/geneontology/go-ontology/issues/7662)
- To report to UniProt: submitter EC 2.3.1.86 on acyl-CoA ligases.
  ARBA00048237 needs no report: the rule review (2026-11-17, release 2026_04)
  found it matches only fungal and other eukaryote FAS. The 529 stale bacterial
  GO rows should clear at the next GOA load; check then.

## Impact on this repo

| Review | GO:0004321 rows | Current action | After obsoletion |
|---|---|---|---|
| yeast FAS1 | IEA, RCA ×5 | ACCEPT | migrate to component terms / complex |
| yeast FAS2 | IEA, RCA | ACCEPT | migrate |
| SCHPO fas1 | IEA, NAS | ACCEPT | migrate |
| SCHPO fas2 | IEA | ACCEPT | migrate |
| rat Acsm4, mouse Acsm4, human ACSM4 | IDA, IBA, ISO, IEA | REMOVE | none |
| PSEPK PP_2213, METS5 Msed_0406, BACSU ytcI | IEA, IBA | REMOVE | none |

The four fungal reviews also MODIFY their GO:0004312 rows *to* GO:0004321.
Those replacements would need revisiting. All four already state their core
functions as component activities (for example FAS1: GO:0004314, GO:0004313,
GO:0019171, GO:0141148), so no core function changes.

The module `modules/fatty_acid_de_novo_synthesis.yaml` uses GO:0004321 as the
function of its fungal FAS node, with the component activities as sub-parts,
and its chaining note relies on the term's acyl-CoA product. The S. pombe
GO-CAM (gomodel:678073a900002931) uses it the same way, as the activity of the
FAS complex. That complex-level use is the strongest argument for keeping a
term. The alternative to obsoletion is to redefine it explicitly as the
activity of the fungal type I FAS complex, annotated only with `contributes_to`
on subunits and never to single ligase-like proteins. If GO obsoletes the term
instead, the module node would describe the complex through its parts.

## Status

- 2026-11-02: usage audit and draft ontology ticket written; annotation ticket
  go-annotation#6642 filed.
- 2026-11-17: ARBA00048237 reviewed (ACCEPT); the bacterial PKS route is from an
  earlier version of the rule and is fixed upstream.
- Next: file the ontology ticket; check that the stale bacterial EC2GO rows are
  gone after the next GOA load; revisit the fungal FAS reviews once GO decides.

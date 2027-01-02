# ligK (G2IQQ8, Sphingobium sp. SYK-6) - curator notes

Deep research could not be run for this session; these notes were written by hand from the
cached publications and the UniProt record. No `-deep-research-*.md` file exists.

## Identity
- LigK = 4-carboxy-4-hydroxy-2-oxoadipate (CHA) aldolase / oxaloacetate decarboxylase,
  228 aa, LigK/PcmE family (TIGR02798; RraA-like fold, PF03737). PANTHER PTHR33254:SF16,
  the same subfamily as P. putida GalC (genes/PSEPK/galC).
- Strain name history: SYK-6 was originally *Sphingomonas paucimobilis* SYK-6, now
  *Sphingobium* sp. SYK-6.

## Function (experimental)
- CHA aldolase: [source: PMID:12486039 "This result indicated that LigK catalyzes the conversion of CHA to pyruvate and oxaloacetate."]
- Oxaloacetate decarboxylase (secondary): [source: PMID:12486039 "It is concluded that LigK is able to decarboxylate oxaloacetate to generate pyruvate."]
  The CHA reaction is much faster: [source: PMID:12486039 "The V max for CHA aldol cleavage (265 U/mg) is 20 times higher than that for oxaloacetate decarboxylation (13.2 U/mg)."]
- Metal dependence / class II aldolase: [source: PMID:12486039 "LigK was suggested to be one of the class II aldolases, which require the metal ion."]
- Oligomer: [source: PMID:12486039 "This result suggested that LigK is a homohexamer."]
- Product inhibition: [source: PMID:12486039 "CHA aldolase activity was inhibited by oxaloacetate with a K i value of 23 μM."]
- HMG formation from 2 pyruvate is attributed by UniProt to PMID:29658701 (abstract-only in cache; abstract does not mention LigK)
  [source: file:SPHSK/ligK/ligK-uniprot.txt "Is also able to catalyze the formation of 4-hydroxy-4-methyl-2-oxoglutarate (HMG) from two molecules of pyruvate"].

## Pathway role
- Terminal step of the PCA 4,5-cleavage pathway: [source: PMID:12486039 "Finally, CHA is cleaved by CHA aldolase to produce pyruvate and oxaloacetate."]
- Essential in vivo: [source: PMID:12486039 "The obtained mutant strain DLK completely lost the ability to grow on both vanillate and syringate."]
- Syringate-derived carbon (3-O-methylgallate, gallate) converges on OMA:
  [source: PMID:12486039 "In this alternative pathway, 3MGA was finally converted to OMA and then entered the PCA 4,5-cleavage pathway."]
  and DesB converts gallate to OMA [source: PMID:16030198 "DesB specifically attacked gallate to generate 4-oxalomesaconate as the reaction product."]
  Hence LigK also performs the last step of gallate catabolism in this organism (NEW GO:0019396),
  matching GalC's GO:0019396 in P. putida.
- Upstream sphingomonad route OMA -> KCH (LigU) -> CHA (LigJ):
  [source: PMID:29658701 "LigJ catalyzes the hydration of KCH to 4-carboxy-4-hydroxy-2-oxoadipate."]

## Curation decisions
- GO:0047443 (HMG aldolase; definition includes the CHA reaction) = core MF, ACCEPT all three rows.
- GO:0008948 oxaloacetate decarboxylase = real but secondary -> KEEP_AS_NON_CORE (both rows).
- GO:0019617 PCA meta-cleavage IDA = ACCEPT (core BP).
- GO:0046274 lignin catabolic process (UniPathway IEA) = KEEP_AS_NON_CORE (acts on lignin-monomer-derived
  intermediates, not the polymer).
- Proposed CHA-specific aldolase term (same proposed_name as galC review).


## 2026-11-06 comparative source and annotation audit

PMID:12486039 full text directly identifies CHA→pyruvate+oxaloacetate by ESI-MS, secondary oxaloacetate decarboxylation, magnesium dependence, and a homohexamer. Current GO:0047443 includes CHA cleavage explicitly; the short HMG name is not evidence of a different target reaction. Retain directly demonstrated secondary OAA decarboxylase as non-core. HMG formation is curated from PMID:29658701, whose protected cache is abstract-only; do not invent its assay conditions. Retain historical gallate NEW and the PCA pathway assertion. Replace polymer-level lignin scope with the chemically defined lower PCA pathway.

Research: the normal default Falcon attempt failed with HTTP403 authentication; manual evidence assessment is recorded here, without a fabricated provider report. All original non-review annotation payloads, order and inherited NEW actions are retained; no new annotation row was added. Sources were not refreshed. Current ontology responses and pre-edit proofs are in the ignored gallate-20261106/gene-review audit cache.


## 2026-11-07 PR6158 follow-up

Retired only the redundant top-level CHA aldolase proposal because current GO0047443 already includes that exact reaction. Its exact prior structured content is archived under ligK-source-analysis/retired-cha-term-proposal.yaml. All original rows and historical NEW actions remain intact.

No annotation payload, row order, inherited NEW action, raw/provider artifact or existing publication cache was altered. No additional NEW rows were added. Focused validation, render and helper-history results are recorded in the round1-gene-review handoff.

## 2026-11-07 — PR6158 boundary and provenance follow-up

Replace the obsolete GO0047443 split-term question with a synonym/label clarification: the official definition already includes CHA cleavage, and the redundant proposal remains retired. All original annotations and NEW lifecycle remain unchanged.

# CASC125 (Q9FXY7) — (E)-beta-farnesene synthase

*Artemisia annua* (ARTAN). UniProt **Q9FXY7** (folder alias `CASC125`; UniProt gene symbol from the
record), EC 4.2.3.47. This review was created to **back the staged RHEA→GO "NoTermFound" reaction
RHEA:27425** ((E)-beta-farnesene synthase, EC 4.2.3.47) with a term request.

## Function

A soluble plant **sesquiterpene synthase** (class I terpene synthase) that converts the C15 precursor
(2E,6E)-farnesyl diphosphate (FPP) to the single acyclic sesquiterpene **(E)-beta-farnesene** plus
diphosphate.

- UniProt FUNCTION
  [source: file:ARTAN/CASC125/CASC125-uniprot.txt "Sesquiterpene cyclase catalyzing the production of beta-farnesene from farnesyl diphosphate. Unable to use geranyl diphosphate as substrate."]
- Curated catalytic activity (ECO:0000269, PMID:15896363)
  [source: file:ARTAN/CASC125/CASC125-uniprot.txt "Reaction=(2E,6E)-farnesyl diphosphate = (E)-beta-farnesene + diphosphate; Xref=Rhea:RHEA:27425"], EC 4.2.3.47.
- Single-product enzyme, no GPP (monoterpene) activity
  [source: PMID:15896363 "The recombinant enzyme, produced in Escherichia coli, catalyzed the formation of a single product, beta-farnesene, from farnesyl diphosphate."] and
  [source: PMID:15896363 "Geranyl diphosphate is not a substrate for the recombinant enzyme."].
- Requires Mg(2+); the DDXXD motif binds the catalytic divalent-cation cluster
  [source: file:ARTAN/CASC125/CASC125-uniprot.txt "The Asp-Asp-Xaa-Xaa-Asp/Glu (DDXXD/E) motif is important for the catalytic activity, presumably through binding to Mg(2+)."].
- Cytosolic: plant sesquiterpene synthases are soluble enzymes acting on the cytosolic (mevalonate-derived)
  FPP pool; UniProt locates it to the cytoplasm (ECO:0000305).

## Proposed new term (backing RHEA:27425)

**(E)-beta-farnesene synthase activity** — exactMatch **RHEA:27425**
((2E,6E)-farnesyl diphosphate = (E)-beta-farnesene + diphosphate), parent **GO:0010334 sesquiterpene
synthase activity**. It is the direct structural sibling of the existing **GO:0052578 alpha-farnesene
synthase activity** (RHEA:27421), whose snapshot definition has exactly the same genus-differentia shape
("(2E,6E)-farnesyl diphosphate = (3E,6E)-alpha-farnesene + diphosphate"). The definition is written in
the FPP→product direction, matching RHEA:27425 and the alpha-farnesene sibling.

Staged SSSOM note ("Problem:"): RHEA:27425 was staged as a sibling of GO:0052578 under GO:0010334, with
no existing term. This review follows that placement.

The core function uses `proposed_molecular_function: (E)-beta-farnesene synthase activity`;
`molecular_function` is left unset because no GO term exists yet.

## Gap check

- **Snapshot**: `/tmp/.../scratchpad/go-edit.obo`, GO edit file, origin/master **1fa35227b** (2026-12-08),
  read-only.

| Query | Hits | Interpretation |
|---|---|---|
| `RHEA:27425` | 0 | no GO term for the (E)-beta-farnesene synthase reaction |
| `4.2.3.47` (EC) | 0 | EC number maps to no GO term |
| name "beta-farnesene" | 0 | no term named for beta-farnesene |
| name "farnesene synthase" | 3 | all are **GO:0052578 alpha-farnesene synthase activity** and its synonyms (the sibling), none for beta |
| **Positive control** GO:0052578 | exists | sibling alpha-farnesene synthase (RHEA:27421) resolves, confirming the method finds farnesene-synthase terms |
| **Positive control** GO:0010334 | exists | proposed parent (sesquiterpene synthase activity); def covers acyclic sesquiterpenes |
| GO:0051762 (sesquiterpene biosynthetic process) | exists | MODIFY target for the BP rows |

Conclusion: (E)-beta-farnesene synthase activity has **no GO term**; only its sibling (alpha-farnesene)
and parent (sesquiterpene synthase) exist. The positive control confirms the search would have found a
beta-specific term had one existed.

## Review decisions (7 GOA rows + 1 NEW)

- `GO:0000287 magnesium ion binding` (IEA InterPro) — **ACCEPT**. Class I terpene synthase Mg2+
  chemistry; DDXXD motif recorded in UniProt.
- `GO:0005737 cytoplasm` (IEA SubCell) — **TOO_GENERAL**. UniProt Cytoplasm (ECO:0000305); entailed
  by the NEW cytosol row asserted below (cytosol is part of cytoplasm).
- `GO:0005829 cytosol` — **NEW** (IC). Inferred refinement: soluble cytosolic plant sesquiterpene
  synthase acting on cytosolic FPP; the compartment where the core activity occurs.
- `GO:0010333 terpene synthase activity` (IEA InterPro) — **MODIFY** → [GO:0010334 sesquiterpene synthase
  activity, NTR (E)-beta-farnesene synthase activity]. The curated reaction identifies the specific
  single-product activity; refine to the existing deeper GO:0010334 and the requested NTR.
- `GO:0016102 diterpenoid biosynthetic process` (IEA InterPro:IPR044814) — **MODIFY** → GO:0051762
  sesquiterpene biosynthetic process, with an INTERPRO `source_defects` entry. beta-farnesene is an
  acyclic **sesquiterpene** (C15), not a diterpenoid (C20); IPR044814 ("Terpene cyclases, class 1,
  plant") spans mono-/sesqui-/diterpene synthases, so mapping the whole family to diterpenoid over-reaches.
- `GO:0016114 terpenoid biosynthetic process` (IEA InterPro+UniPathway) — **MODIFY** → GO:0051762
  (is_a descendant, the specific process).
- `GO:0016829 lyase activity` (IEA InterPro) — **TOO_GENERAL**; entailed by GO:0010334 (asserted as the
  GO:0010333 refinement).
- `GO:0016838 carbon-oxygen lyase activity, acting on phosphates` (IEA ARBA) — **TOO_GENERAL**; the
  direct EC-4.2.3.- parent of terpene synthase activity, entailed by GO:0010334. Row rests only on an
  ARBA rule, so it is not used to support the NTR.

### IPR044814 source defect, checked across members

IPR044814 is also carried by *A. thaliana* GA1/GA2, which are genuine **diterpene** (gibberellin)
synthases — so `GO:0016102 diterpenoid biosynthetic process` is correct **for them**. The defect is
therefore member-specific (SCOPE_OVER_REACH): the mapping is right for the diterpene members and wrong
for the sesquiterpene members such as this one. Recorded with `requested_change: CHECK` (verified in
`rules/arba/_interpro2go.txt`).

## GO:0010333 definition question

`GO:0010333 terpene synthase activity` is defined (snapshot) as formation of **cyclic** terpenes by
cyclization, yet acyclic-product synthases (alpha- and beta-farnesene synthases) are classified beneath
it via GO:0010334. Raised as a `suggested_questions` entry (should the definition be broadened to cover
acyclic products?). Not acted on here — out of scope for a gene review.

## Backer choice (why Q9FXY7)

Queried UniProt `rhea:27425 AND reviewed:true` (31 entries). **Q9FXY7 (FARS_ARTAN)** chosen: a dedicated
(E)-beta-farnesene synthase producing a **single** product from FPP, no GPP (monoterpene) use, with
ECO:0000269|PubMed:15896363. Rejected: **O48935** (Mentha) also makes gamma-cadinene and monoterpenes;
**Q2NM15** (maize TPS10) makes bergamotene in roughly equal amounts and already carries several EXP GO
terms. Q9FXY7 is the cleanest single-activity backer.

## Provenance caveat on deep-research files

`just deep-research ARTAN Q9FXY7 --provider perplexity` failed ("All providers failed"). The asta
provider produced `CASC125-deep-research-asta.md`, but its content is **unrelated** (off-target papers);
none of it is cited here. All provenance comes from the UniProt record and the cached PMID:15896363
abstract. The validator's "No annotations reference available deep research files" warning follows from
the asta file being irrelevant, not from a lack of research.

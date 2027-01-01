# Q4ZFU2 (SMase D / PLD toxin, Loxosceles arizonica) review notes

Provider deep research was not run (no deep-research key in this checkout). The review
was built from the UniProt record (Q4ZFU2, A1LB1_LOXAR), the GOA file, and the cached
primary papers.

This is LarSicTox-alphaIB2bi, a SicTox-family secreted phospholipase D toxin of the
Arizona brown spider. The folder is named by accession because the protein has no clean
HGNC-style symbol.

## Function and evidence

Long called sphingomyelinase D, the enzyme cleaves the head-group phosphodiester of
sphingomyelin (high activity) and of lysophosphatidylcholine and ceramide
phosphoethanolamine (low activity). Crucially, the reaction is **not hydrolysis**: it is
intramolecular transphosphatidylation, giving cyclic phosphate products.

- This exact protein converts LPC exclusively to cyclic phosphatidic acid and choline,
  with no detectable hydrolysis product
  [source: PMID:24009677 "recombinant L. arizonica αIB2bi enzyme catalyzes intramolecular cyclization of LPC to form CPA and choline exclusively. There is no detectable hydrolysis of substrate to form LPA."].
- Across sicariid toxins the mechanism is the same: substrates are converted to cyclic
  phosphates by activating a substrate hydroxyl nucleophile
  [source: PMID:25752604 "These enzymes convert sphingolipid and lysolipid substrates to cyclic phosphates by activating a hydroxyl nucleophile present in both classes of lipid."].
- The recombinant enzyme is a potent insecticidal toxin, matching whole venom
  [source: PMID:22561243 "These data indicate that SMase D is a potent insecticidal toxin, the role for which it presumably evolved."].

The native hydrolase annotation (GO:0008081, and the hydrolytic GO:0050290 sphingomyelin
phosphodiesterase D, EC 3.1.4.41) is therefore chemically wrong; UniProt classifies this
entry as EC 4.6.1.- (a phosphorus-oxygen lyase). The lipid-metabolism process term is an
over-annotation (the substrate is prey/victim membrane lipid, not the spider's own
metabolism), and a `NEW` toxin-activity row (GO:0090729) is added.

Note on residue numbering: the catalytic-histidine mutant is **H47N** in the mature-chain
numbering used by PMID:24009677; the UniProt precursor `ACT_SITE` is at 74 (the `CHAIN`
feature is 28..309, so precursor 74 = mature 47). The suggested experiment states both.

## Gap check for the proposed term

Searched a local copy of `src/ontology/go-edit.obo` from go-ontology master commit
`1fa35227bdefa7b6f26e67eaf0385128196c864f` (2026-12-08T10:05:15Z; sha256 begins
`2fd018268ce87a14`), scanning every `[Term]` stanza.

| Query | Result |
|---|---|
| `RHEA:60700` (any field) | **0 hits** |
| `RHEA:60604` / `60612` / `60656` / `60652` (the LPC and SM siblings) | **0 hits** |
| `lysophospholipase D` in `name:` | **0 hits** |

Positive controls (same script, same file):

| Control query | Result |
|---|---|
| `EC:3.1.4.41` | GO:0050290 sphingomyelin phosphodiesterase D activity |
| `EC:4.6.1.13` | GO:0004436 phosphatidylinositol diacylglycerol-lyase activity (an analogous cyclic-phosphate-forming phospholipase C, confirming the chosen parent class has populated children) |

GO has only hydrolytic phosphodiesterase/lysophospholipase terms and no
cyclic-phosphate-forming lysophospholipase D. Proposed new term: *lysophospholipase D
(cyclic phosphate-forming) activity*, parent GO:0016849 phosphorus-oxygen lyase activity
(EC 4.6.1.-).

Scope note: this batch backs RHEA:60700 (the lysophosphatidylcholine reaction). The
sphingomyelin reaction RHEA:60652 is the *higher*-activity substrate and is a separate
staged SSSOM row; a sibling term for it would complete the pair. It is left out of scope
here and flagged in the review's justification and a `suggested_questions` entry rather
than proposed, to keep this PR to one proposed term per reaction in the assigned batch.

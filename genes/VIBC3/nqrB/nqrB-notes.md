# nqrB (A5F5X0) review notes

Provider deep research was not run (no deep-research key in this checkout). The review
was built from the UniProt record (A5F5X0, NQRB_VIBC3), the GOA file, cached primary
and review papers, and PubMed abstracts.

## Subunit choice

The batch allowed either NqrF (NADH oxidation, FAD/2Fe-2S) or NqrB (quinone-side Na+
translocation). I chose NqrB because A5F5X0 carries experimentally demonstrated
catalytic cofactors and performs the terminal, quinone-reducing steps of the complex:
a covalently attached FMN on Thr-236 and a non-covalent riboflavin, the latter
delivering electrons to ubiquinone. NqrB is also the subunit proposed to form the Na+
channel.

## Function and evidence

Na+-NQR is the six-subunit (NqrABCDEF) inner-membrane complex that couples NADH:quinone
oxidoreduction to electrogenic Na+ export, generating the sodium motive force.

- The recombinant complex is a sodium-stimulated primary Na+ pump and generates a Na+
  gradient and membrane potential in proteoliposomes
  [source: PMID:11888296 "In steady state turnover, the isolated, recombinant enzyme exhibits up to 5-fold stimulation by sodium and functions as a primary sodium pump"]
  and
  [source: PMID:11888296 "When reconstituted into liposomes, the recombinant Na(+)-NQR generates a sodium gradient and a Delta Psi across the membrane."].
- NqrB carries a covalent FMN on a threonine
  [source: PMID:22366169 "Proteolytic digestion followed by mass determination of peptide fragments reveals exclusive modification of threonine residues, which carry FMN in the native enzyme."]
  and, additionally, one riboflavin, assigned to NqrB by subcomplex analysis
  [source: PMID:20558724 "It is concluded that the hydrophobic NqrB harbors one riboflavin in addition to its covalently attached FMN."].
- The riboflavin mediates the final electron transfer to ubiquinone
  [source: PMID:35882843 "mediates the final electron transfer from FMNNqrB to UQ"], and in the
  structure-based review it sits at the cytoplasmic entry of the NqrB Na+ channel
  [source: PMID:38955304 "This riboflavin is located at the cytoplasmic entry site of the sodium channel in NqrB, and it donates electrons to ubiquinone-8 positioned at the cytoplasmic side of NqrB."].
- Na+ is proposed to cross through a channel in NqrB
  [source: PMID:26146127 "we propose a mechanism where redox induced conformational changes critically couple electron transfer to Na⁺ translocation from the cytoplasm to the periplasm through a channel in subunit NqrB."].

The catalytic activity (EC 7.2.1.1, RHEA:47748) belongs to the whole complex; on NqrB the
reaction is a `contributes_to` relation. I added a `NEW` complex-membership row
(GO:0160292, which exists).

## Gap check for the proposed term

Searched a local copy of `src/ontology/go-edit.obo` from go-ontology master commit
`1fa35227bdefa7b6f26e67eaf0385128196c864f` (2026-12-08T10:05:15Z; sha256 begins
`2fd018268ce87a14`), scanning every `[Term]` stanza.

| Query | Result |
|---|---|
| `RHEA:47748` (any field) | **0 hits** |
| `EC:7.2.1.1` (any field) | **0 hits** |

Positive controls (same script, same file):

| Control query | Result |
|---|---|
| `RHEA:29091` | GO:0008137 NADH dehydrogenase (ubiquinone) activity |
| `EC:7.1.1.2` | GO:0008137 NADH dehydrogenase (ubiquinone) activity |

GO:0008137 is the H+-pumping complex I reaction (RHEA:29091, EC 7.1.1.2) and GO:0120555
is the non-electrogenic NDH-2 reaction; neither is the Na+-translocating reaction.
GO has the complex (GO:0160292) and its assembly (GO:0160293) but no activity term.
Proposed new term: *NADH:ubiquinone reductase (Na+-transporting) activity*, parent
GO:0016655.

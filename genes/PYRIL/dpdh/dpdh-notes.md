# dpdh (A1RVM8, dye-linked D-proline dehydrogenase, Pyrobaculum islandicum) notes

## Session 2026-12-19: new review, RHEA:27306 backing

### Backer choice

A1RVM8 is the entry named in the staged SSSOM comment for RHEA:27306 and is the
right backer. The reaction is in CC CATALYTIC ACTIVITY with experimental
evidence from two papers (`Evidence={ECO:0000269|PubMed:11823469,
ECO:0000269|PubMed:18558115}`), the EC number is on the DE line, and the entry
is PE1 with N-terminal protein sequencing.

The brief asked whether the enzyme is a multi-subunit complex and whether this
entry carries the activity alone. It does: [source: PMID:11823469 "The enzyme has a molecular mass of about 145 kDa and consisted of homotetrameric subunits with a molecular mass of about 42 kDa."] and UniProt records SUBUNIT "Homotetramer."
(ECO:0000269 PubMed:11823469). A homotetramer of this gene product is one gene
product, so no "contributes to" wording and no subunit-level split are needed
here (contrast genes/GLUOX/adhA in batch K, where the quinone site belongs to a
different gene). The gene was cloned, expressed in E. coli, and the sequence
encodes the 363-residue subunit that was purified, so the activity is this
entry's.

### Deep research

`just deep-research PYRIL dpdh --provider perplexity` is unavailable in this
environment (the provider is not registered), so no deep-research file exists.
The review is built from the UniProt record (fetched 2026-12-19) and the two
cited papers, both cached abstract-only. No deep-research content was
fabricated.

### Biology

- Reaction: [source: file:PYRIL/dpdh/dpdh-uniprot.txt "Reaction=D-proline + A = 1-pyrroline-2-carboxylate + AH2;"] (RHEA:27306, EC 1.5.99.13). The acceptor is
  generic because only artificial dyes have been used:
  [source: PMID:11823469 "The enzyme-catalyzed dehydrogenation of several d-amino acids was carried out using 2,6-dichloroindophenol as an electron acceptor"].
- Product: [source: PMID:11823469 "Delta(1)-Pyrroline-2-carboxylate was identified as the reaction product from d-proline by thin layer chromatography."] Rhea and
  EC 1.5.99.13 spell the same compound "1-pyrroline-2-carboxylate"
  (ChEBI:39785); the proposal follows the Rhea spelling and the notes record the
  difference.
- Substrate preference: [source: PMID:11823469 "electron acceptor, and d-proline was the most preferred substrate among the d-amino acids."] and
  [source: file:PYRIL/dpdh/dpdh-uniprot.txt "Catalyzes the dehydrogenation of D-proline. Can also use other D-amino acids, but with lower efficiency."] The side
  activities (KM 9.5 mM for allo-4-hydroxy-D-proline versus 4.2 mM for
  D-proline) are treated as substrate promiscuity of one activity, not separate
  functions, and raised as a question.
- Cofactor: [source: PMID:11823469 "identified to be FAD by high-performance liquid chromatography."], with a dinucleotide-binding region at residues 3-17.
- Location: [source: PMID:11823469 "dye-linked d-proline dehydrogenase was a membrane associated enzyme and was solubilized from the membrane fractions by treatment with Tween 20."]; UniProt: Cell membrane, Peripheral membrane protein, both
  ECO:0000269. No side of the membrane is reported.
- Second, independent assay: [source: PMID:18558115 "An electrocatalytic oxidation current of 2,6-dichloroindophenol (DCIP) was observed at -100mV vs. Ag/AgCl with the addition of 5 and 20mmolL(-1)d-proline."]
- Family: SIMILARITY "Belongs to the DadA oxidoreductase family." (ECO:0000305),
  with NCBIfam NF040813 pro_dh_Thprot and PANTHER PTHR13847:SF286; the paper
  notes low similarity to the mesophilic D-alanine dehydrogenases.
- No biological process is asserted anywhere for this gene, in GOA or here. The
  in vivo role is unknown: neither paper shows D-proline catabolism in
  P. islandicum, and the fate of 1-pyrroline-2-carboxylate there is unreported.
  This is recorded as a BIOLOGY knowledge gap on the core function, and as a
  question, rather than as a speculative GO:0019478 D-amino acid catabolic
  process row. In consequence the core function carries no
  `directly_involved_in`: there is no ACCEPTed BP row to point at, and inventing
  one would be the over-annotation the NEW guidance warns about.

### Related reviews checked

- genes/PSEAE/dadA1 and genes/PSEAE/dadA2 (Pseudomonas D-amino acid
  dehydrogenases of the same DadA family). Those enzymes carry GO:0008718
  D-amino-acid dehydrogenase activity, the hydrolytic D-alpha-amino acid
  reaction. That term is deliberately not reused here: for a cyclic imino acid
  the product is the cyclic imine 1-pyrroline-2-carboxylate, not a
  2-oxocarboxylate plus ammonium, so GO:0008718's definition does not describe
  this reaction. The difference is stated in the GO:0016645 row's reason and in
  the proposal justification.
- genes/human/DAO (D-amino-acid oxidase) was checked for the oxidase/
  dehydrogenase distinction: DAO uses O2 and is annotated GO:0003884; this
  enzyme reduces an external acceptor instead, so no oxidase term is used.

### GOA rows (5) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0005737 cytoplasm | IEA TreeGrafter | MARK_AS_OVER_ANNOTATED (experimental location is the membrane) |
| GO:0005886 plasma membrane | IEA SubCell | ACCEPT (underlying CC line is ECO:0000269) |
| GO:0016020 membrane | IDA | TOO_GENERAL (entailed by the accepted plasma membrane row) |
| GO:0016645 oxidoreductase activity, acting on the CH-NH group of donors | IDA | MODIFY to NTR |
| GO:0050660 FAD binding | IDA | KEEP_AS_NON_CORE (cofactor binding) |

No NEW rows and no source defects: the one electronic mapping in the set
(SubCell SL-0039 to GO:0005886) is correct, and the cytoplasm row is a
TreeGrafter propagation whose ground is given in its reason rather than as a
defect against a mapping file. The cellular-component judgement required of
every review is the accepted GO:0005886 row.

### Gap check: is there a GO term for RHEA:27306?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy. Case-insensitive regexes over every
`[Term]` stanza (stanza-aware Python grep; obo-grep.pl not installed here).

| query | hits |
|---|---|
| `RHEA:2730[6-9]\b` (RHEA:27306 and its directional children) | 0 |
| `EC:1\.5\.99\.13\b` | 0 |
| `D-proline` | 4 (GO:0018112, GO:0047580, GO:0047820, GO:0050002 D-proline reductase activity) |
| `pyrroline-2-carboxylate` | 3 (GO:0047425, GO:0050241 pyrroline-2-carboxylate reductase activity, GO:0050346) |
| `name: .*proline (dehydrogenase\|oxidase)` | 2 (GO:0004657 proline dehydrogenase activity; GO:0051699 obsolete proline oxidase activity) |
| `name: D-amino.acid (dehydrogenase\|oxidase)` | 3 (GO:0003884, GO:0008718, GO:0009324 complex) |
| `EC:1\.5\.99\.` (any term mapped to the acceptor-unspecified subclass) | 9, none of them this reaction |
| POSITIVE CONTROL `RHEA:13881\b` | 1 (GO:0047113 aldehyde dehydrogenase (quinone) activity) |

Conclusion: no GO term exists for RHEA:27306. The three candidates that come
closest each describe a different reaction, as set out in the proposal
justification: GO:0004657 (L-proline + quinone, product
(S)-1-pyrroline-5-carboxylate, EC 1.5.5.2), GO:0050002 (reductive ring opening
of D-proline to 5-aminopentanoate, EC 1.21.4.1) and GO:0008718 (hydrolytic
D-alpha-amino acid dehydrogenase, RHEA:18125).

### Proposal

`D-proline dehydrogenase activity`, parent GO:0016645 oxidoreductase activity,
acting on the CH-NH group of donors (the EC 1.5.-.- class term), exactMatch
RHEA:27306 and EC:1.5.99.13. Parent checked in the snapshot: GO:0016645's only
is_a ancestors are GO:0016491 oxidoreductase activity and GO:0003824 catalytic
activity, so nothing would be wrongly inherited. The acceptor-specific children
of GO:0016645 are deliberately not used as the parent, because EC 1.5.99 is the
acceptor-unspecified subclass and this enzyme's physiological acceptor is
unknown; the new term sits beside those groupings, directly under the class
term. Definition written in the RHEA left-to-right direction, the direction
assayed; the entry has no PhysiologicalDirection line.

## Revision 2026-12-20 (CI family cross-check)

The family/gene cross-check flagged the accepted GO:0005886 plasma membrane row as a SCOPE_VIOLATION: the PTHR13847 family review had scoped plasma membrane to SF280 only, a scope derived mechanically from the PAINT IBD at the Pseudomonadota node. dpdh is in SF286 and its membrane location is experimental (ECO:0000269, PubMed:11823469), so the row stays ACCEPT and the family term assessment was changed to UNRESOLVED with this evidence cited (history/other/PTHR13847).

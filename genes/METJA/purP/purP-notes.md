# purP (Q57600, MJ0136, Methanocaldococcus jannaschii) notes

## Session 2026-12-14: new review, RHEA:24836 backing

### Backer choice

UniProt query `rhea:24836 AND reviewed:true` (2026-12-14) returned 37 Swiss-Prot
PurP entries. None carries ECO:0000269 on the CATALYTIC ACTIVITY line (all are
HAMAP MF_01163 only). Q57600 (M. jannaschii MJ0136) is the only one whose
FUNCTION statement carries ECO:0000269 (PMID:15623504), and it has crystal
structures (PDB 2R7K-2R7N, PMID:18069798). The suggested A0B5K9 (Methanothrix
thermoacetophila) has no experimental evidence, so Q57600 replaces it.

### Deep research

Perplexity deep research is unavailable in this environment (failed on
2026-12-14: "Provider 'perplexity' not available. Available: asta,
openscientist, claude_code"); no other provider was run. Built from the UniProt
record and the two primary papers (both abstract-only in cache).

### Biology

- [source: PMID:15623504 "We have identified and characterized a new member of the ATP-grasp enzyme family that catalyzes the ATP- and formate-dependent formylation of 5-aminoimidazole-4-carboxamide-1-beta-D-ribofuranosyl 5'-monophosphate (AICAR) to 5-formaminoimidazole-4-carboxamide-1-beta-D-ribofuranosyl 5'-monophosphate (FAICAR) in the absence of folates."]
- Stoichiometry: [source: PMID:15623504 "the other products of the reaction, ADP and P(i), were produced stoichiometrically with the amount of ATP, formate, and AICAR used"]; [source: PMID:15623504 "Formyl phosphate was found to substitute for ATP and formate in the reaction"].
- Pathway: [source: PMID:15623504 "The enzyme, along with PurO, which catalyzes the cyclization of FAICAR to inosine 5'-monophosphate, catalyzes the same overall transformation in purine biosynthesis as is accomplished by PurH in bacteria and eukaryotes."] Formate source: [source: PMID:15623504 "This formate arises by the reduction of CO2 with hydrogen"].
- Structure: [source: PMID:18069798 "The enzyme belongs to the ATP grasp superfamily and is predicted to use a formyl phosphate intermediate formed by an ATP-dependent phosphorylation."]
- UniProt: Mg2+ or Mn2+ cofactor, ADP inhibition (ECO:0000269 PMID:15623504);
  homohexamer (ECO:0000269 PMID:18069798); no PhysiologicalDirection.

### GOA rows (7) and decisions

| Term | Evidence | Action |
|---|---|---|
| GO:0000287 magnesium ion binding | IEA InterPro | KEEP_AS_NON_CORE |
| GO:0005524 ATP binding | IEA InterPro | KEEP_AS_NON_CORE |
| GO:0006188 IMP biosynthetic process | IEA InterPro | MODIFY -> GO:0006189 (already carried) |
| GO:0006189 'de novo' IMP biosynthetic process | IEA UniRule | ACCEPT (core process) |
| GO:0016874 ligase activity | IEA ARBA | MODIFY -> NTR |
| GO:0016879 ligase activity, forming C-N bonds | IEA InterPro/UniRule | MODIFY -> NTR |
| GO:0046872 metal ion binding | IEA InterPro | MODIFY -> GO:0000287 + GO:0030145 |

Added NEW GO:0005737 cytoplasm (IC) to anchor the core function location.

### Gap check: is there a GO term for RHEA:24836?

Source: go-ontology `src/ontology/go-edit.obo`, origin/master commit 1fa35227b
(2026-12-08), local read-only copy; case-insensitive regexes over `[Term]`
stanzas.

| query | hits |
|---|---|
| `RHEA:24836\b` | 0 |
| `RHEA:2483[789]\b` (directional children) | 0 |
| `EC:6\.3\.4\.23\b` | 0 |
| `formate--phosphoribosylaminoimidazolecarboxamide` | 0 |
| `carboxamide \+ formate` | 0 |
| `formaminoimidazole\|formamidoimidazole\|formamido-1-` | 1 (GO:0003937 IMP cyclohydrolase, the next step) |
| `formyl phosphate\|FAICAR synth` | 1 (GO:0047900 formate kinase activity; unrelated) |
| `phosphoribosylaminoimidazolecarboxamide` | 1 (GO:0004643, folate-dependent PurH) |
| POSITIVE CONTROL `RHEA:22192\b` | 1 (GO:0004643 phosphoribosylaminoimidazolecarboxamide formyltransferase activity) |
| control `EC:2\.1\.2\.3\b` | 1 (GO:0004643) |

Placement: GO:0016879 children include GO:0034028 5-(carboxyamino)imidazole
ribonucleotide synthase activity (PurK, EC 6.3.4.18). The formate-dependent PurT
reaction GO:0043815 is under GO:0016880; PurP follows its EC class (6.3.4).

### Proposal

`formate--phosphoribosylaminoimidazolecarboxamide ligase activity`, parent
GO:0016879, exactMatch RHEA:24836 and EC:6.3.4.23 (ENZYME name identical).
Matches the SSSOM staging comment.

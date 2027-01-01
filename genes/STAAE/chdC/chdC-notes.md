# chdC (ChdC / HemQ, A6QEP0) — curation notes

## Identity

- *Staphylococcus aureus* (strain Newman) `chdC` (synonym `hemQ`, NWMN_0550). UniProt
  A6QEP0, CHDC_STAAE, 250 aa, PE1. HAMAP MF_01442 (Coproheme_decarbox_1); Pfam PF06778
  (Chlor_dismutase); InterPro IPR031332 (CHDC), IPR010644 (ChdC/CLD), IPR011008
  (dimeric a/b-barrel); PANTHER PTHR36843:SF1 COPROHEME DECARBOXYLASE. Homohexamer.
- Member of the chlorite dismutase (Cld) structural family, but functions as a coproheme
  decarboxylase, not a chlorite dismutase.

## Function

ChdC/HemQ catalyses the terminal step of the coproporphyrin-dependent (gram-positive)
heme b biosynthesis pathway: the H2O2-dependent oxidative decarboxylation of two of the
four propionate side chains of Fe-coproporphyrin III (coproheme) to vinyl groups, yielding
heme b (protoheme IX). Coproheme serves as both substrate and redox cofactor; the reaction
proceeds via a three-propionate harderoheme III intermediate.

- [source: PMID:27936663 "Coproheme decarboxylase catalyzes two sequential oxidative decarboxylations with"]
  ... with [source: PMID:27936663 "H2O2 as the oxidant, coproheme III as substrate and cofactor, and heme b as the"] product.
- [source: PMID:26083961 "H2O2-dependent manner by the enzyme HemQ. Using the HemQ from Staphylococcus"]
  aureus; the initial decarboxylation yields the harderoheme III isomer as intermediate.
- Genetic role: [source: PMID:23737523 "pathway. The ΔhemQ mutant accumulates coproporphyrin specifically under aerobic"]
  conditions; the mutant is a slow-growing small-colony variant rescued by exogenous heme.
  The same paper reports the protein has "very modest reactivity with H2O2 or peracetic
  acid" and no chlorite-dismutase activity.

So the core molecular function is coproheme decarboxylase activity (EC 1.3.98.5,
RHEA:56516); the core biological process is heme b biosynthesis.

## RHEA reaction under review and term-structure decision

RHEA:56516 — Fe-coproporphyrin III + 2 H2O2 + 2 H(+) = heme b + 2 CO2 + 4 H2O (EC 1.3.98.5),
with experimental evidence on the enzyme (PMID:26083961, PMID:27936663, PMID:27982566) plus
HAMAP MF_01442. The two partial reactions (RHEA:57940 coproheme->harderoheme III;
RHEA:57944 harderoheme III->heme b) are mechanistic intermediates and are not the subject of
a term request here (they map broadMatch to GO:0016627 in the SSSOM).

No GO molecular-function term exists for coproheme decarboxylase. Nearest terms do not fit:

- GO:0051989 coproporphyrinogen dehydrogenase activity (HemN, EC 1.3.98.3) and GO:0004109
  coproporphyrinogen oxidase activity (HemF, EC 1.3.3.3) act on coproporphyrinOGEN (the
  metal-free, reduced macrocycle), not on Fe-coproporphyrin, and perform a different step.
- GO:0016634 oxidoreductase activity, acting on the CH-CH group of donors, oxygen as
  acceptor (EC 1.3.3.-) names the WRONG acceptor: ChdC uses H2O2, not O2 (PMID:26083961,
  PMID:27936663). This is a defective UniRule-derived annotation (see source_defects).
- GO:0004601 peroxidase activity: ChdC has only weak in-vitro peroxidase/catalase activity
  (PMID:23737523); this annotation comes from the InterPro2GO mapping of IPR031332 and is an
  over-annotation of the family's defining decarboxylase function (see source_defects).

Decision: one new term, **coproheme decarboxylase activity**, with a reaction-specific
exactMatch to RHEA:56516 (single overall reaction = one EC number), under GO:0016627
(oxidoreductase activity, acting on the CH-CH group of donors), matching the placement of
the sibling coproporphyrinogen-dehydrogenase term GO:0051989 (also EC 1.3.98.x, under
GO:0016627). Because no GO term exists, the core function uses proposed_molecular_function.

## Gap check (go-ontology master go-edit.obo, origin/master 1fa35227b, 2026-12-08)

Read-only copy at /tmp/claude-0/s/324487373401/scratchpad/go-edit.obo, stanza-aware matcher.

- POSITIVE CONTROLS: `RHEA:27754` → GO:0019172 (1 hit); `RHEA:49548` → GO:0036524 (1 hit);
  `name: .*coproporphyrin|coproheme|heme b|protoheme` → 13 hits incl. GO:0051989
  coproporphyrinogen dehydrogenase, GO:0004109 coproporphyrinogen oxidase, GO:0006785 heme B
  biosynthetic process. Queries work.
- GAP: `RHEA:56516|RHEA:5794[04]|EC:1.3.98.5` → 0 hits; `coprohem` → 0 hits (245 "copro"
  hits are all proteoglycan/glycoprotein, none coproheme/coproporphyrin-decarboxylase);
  `harderoheme` → 0 hits; `decarboxylase.*heme|heme.*decarboxylase|EC:1.3.98` → only
  GO:0051989 (HemN, EC 1.3.98.3) and GO:1990663. No GO MF term for coproheme decarboxylase.

## Annotation decisions (summary)

- GO:0016491 oxidoreductase activity (IEA, InterPro IPR010644) → MODIFY to the proposed
  coproheme decarboxylase activity (the IPR010644 ChdC/CLD signature identifies the family;
  the generic oxidoreductase term is refined to the specific curated reaction).
- GO:0016634 oxidoreductase, CH-CH donors, O2 as acceptor (IEA, UniRule UR000034414) →
  MODIFY to coproheme decarboxylase activity (lateral correction: the acceptor is H2O2, not
  O2) + source_defect on the UniRule term.
- GO:0004601 peroxidase activity (IEA, InterPro IPR031332) → MARK_AS_OVER_ANNOTATED: only
  weak in-vitro peroxidase/catalase (PMID:23737523); the family's function is decarboxylase.
  source_defect on the InterPro2GO IPR031332->peroxidase mapping (CHECK).
- GO:0006785 heme B biosynthetic process (IEA, UniRule) → ACCEPT; core BP.
- GO:0020037 heme binding (IEA, InterPro) → KEEP_AS_NON_CORE: binds coproheme (substrate +
  redox cofactor) and heme b (product); part of the catalytic activity.
- GO:0098869 cellular oxidant detoxification (IEA, from GO:0004601) → MARK_AS_OVER_ANNOTATED:
  derived from the questionable peroxidase annotation; the peroxide-sensitivity phenotype of
  the mutant is indirect (loss of heme b impairs heme-dependent catalases).

## Revision 2026-12-09 (PR 8021 review)

- The two half-reactions RHEA:57940 and RHEA:57944 are now mapped `skos:narrowMatch` to the
  proposed coproheme decarboxylase term, beside the exactMatch to RHEA:56516. Each is one step
  of the overall activity. They are staged as broadMatch to GO:0016627 with comments asking
  for this term, so mapping them lets both be repointed when it is created. This replaces the
  earlier decision above to leave them out. GO:0016684 (peroxide as acceptor) is noted as an
  alternative or additional parent.
- `core_functions.directly_involved_in` now carries GO:0006785 heme B biosynthetic process
  (the ACCEPTed core BP), and that row also quotes the terminal-step statement in
  PMID:26083961.

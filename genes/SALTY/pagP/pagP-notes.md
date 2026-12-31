# pagP (PagP, Q8ZR06) — curation notes

## Identity

- *Salmonella* Typhimurium (LT2) `pagP` (STM0628). UniProt Q8ZR06, PAGP_SALTY, 190 aa,
  cleaved signal peptide (1-29), mature chain 30-190; outer-membrane 8-stranded β-barrel.
  HAMAP rule MF_00837 (PagP_transferase); Pfam PF07017 (PagP); NCBIfam NF008271 (pagP).
- PhoP/PhoQ-regulated lipid A palmitoyltransferase of the outer membrane; homodimer.

## Function

PagP transfers a fatty acyl chain (biologically palmitate, C16:0) from the sn-1 position
of an outer-membrane glycerophospholipid to the N-linked hydroxyacyl chain on the proximal
glucosamine of lipid A (or its precursors), producing hepta-acylated lipid A. This
palmitoylation modifies LPS so the bacterium resists cationic antimicrobial peptides
(CAMPs) and dampens TLR4 signalling.

- [source: PMID:11013210 "pagP and its Escherichia coli homolog (crcA) encode an unusual enzyme of lipid A biosynthesis localized in the outer membrane. PagP transfers a palmitate residue from the sn-1 position of a phospholipid to the N-linked hydroxymyristate on the proximal unit of lipid A (or its precursors)"].
  The protein is the first outer-membrane enzyme of lipid A biosynthesis, purified with
  full activity, and behaves as a homodimer by cross-linking.
- [source: PMID:9790526 "The PhoP-PhoQ activated gene, pagP, was identified as important to inducible CAMP resistance and increased acylation of lipid A"];
  pagP mutants show increased outer-membrane permeability in response to CAMP.

So the core molecular function is lipid A palmitoyltransferase activity in the outer
membrane; the core biological role is lipid A modification / CAMP resistance.

## RHEA reactions under review and term-structure decision

UniProt Q8ZR06 carries three PagP catalytic-activity reactions (EC 2.3.1.251), all written
with a generic sn-1 acyl donor (a 1,2-diacyl-sn-glycero-3-phosphocholine):

- RHEA:74275 — a lipid A + PC = a hepta-acyl lipid A + a 2-acyl-PC (ECO:0000269 PMID:9790526
  + HAMAP MF_00837). Assigned.
- RHEA:74279 — a lipid IVA + PC = a lipid IVB + a 2-acyl-PC (ECO:0000269 PMID:11013210 +
  HAMAP MF_00837). Assigned.
- RHEA:74283 — a lipid IIA + PC = a lipid IIB + a 2-acyl-PC. **Carried by Q8ZR06, but only
  via HAMAP-Rule MF_00837 (no experimental evidence on this entry).** The task flagged
  RHEA:74283 as primarily the *Yersinia* PagP reaction; the *Salmonella* entry does list it
  as a rule-based reaction, so it is included in the proposed term's mappings and noted as
  rule-based.

The existing MF annotation is GO:0016409 palmitoyltransferase activity, which names the
acyl group (palmitoyl) but not the lipid A acceptor, and the broader generic-acyl RHEA
reactions have no GO term. Existing GO terms do not fit:

- GO:0016409 palmitoyltransferase activity — the biologically correct, IDA-supported term
  (PagP transfers palmitate); kept as the core MF. It does not name the lipid A acceptor
  and is palmitoyl-specific, so it does not carry the generic-acyl RHEA reactions.
- GO:0008913 Kdo2-lipid IVA acyltransferase activity (LpxL/LpxM, inner-membrane Kdo2-lipid
  IVA secondary acylation) — a different enzyme and a different acceptor.
- GO:0008374 O-acyltransferase activity — obsolete.

Decision: one parsimonious class term, **lipid A acyltransferase (phospholipid as acyl
donor) activity**, covering all three PagP reactions by narrowMatch (no reaction-specific
exactMatch, since the term is a class). Parent GO:0016747 (acyltransferase activity,
transferring groups other than amino-acyl groups), per the SSSOM broadMatch. EC 2.3.1.251.
GO:0016409 is kept as the existing core MF; the new term adds the lipid A / phospholipid-
donor specificity of the curated RHEA reactions.

## Gap check (go-ontology master go-edit.obo, origin/master 1fa35227b, 2026-12-08)

Read-only copy at /tmp/claude-0/s/324487373401/scratchpad/go-edit.obo, stanza-aware matcher.

- POSITIVE CONTROLS: `name: .*palmitoyltransferase activity` → 16 hits incl. GO:0016409
  palmitoyltransferase activity; `lipid IVA` → GO:0008913 Kdo2-lipid IVA acyltransferase
  activity (4 hits). Queries work.
- GAP: `RHEA:74275|RHEA:74279|RHEA:74283|EC:2.3.1.251` → 0 hits. `lipid A.*(acyltransferase|
  palmitoyl)|palmitoyl.*lipid` → only desaturase/serine-palmitoyltransferase terms, none
  for lipid A palmitoylation. No GO MF term carries the PagP lipid A palmitoylation
  reaction.

## Annotation decisions (summary)

- GO:0016409 palmitoyltransferase activity (IDA PMID:11013210; IEA) → ACCEPT; core MF.
- GO:0016746 acyltransferase activity (IEA) → TOO_GENERAL (the more specific GO:0016409 is
  asserted on another row and entails it).
- GO:0009279 cell outer membrane (IDA PMID:11013210; IEA) → ACCEPT; core location (β-barrel
  OM enzyme).
- GO:0009245 lipid A biosynthetic process (IDA PMID:11013210; IEA) → ACCEPT; core BP (PagP
  catalyses the lipid A palmitoylation step).

## Revision 2026-12-09 (PR 8021 review)

- Proposed term renamed to **lipid A acyltransferase (phospholipid acyl donor) activity**, the
  name staged in the RHEA-GO SSSOM comments on RHEA:74275. The comments on RHEA:74283
  ("phosphatidylcholine-dependent") and RHEA:74279 ("lipid IVA palmitoyltransferase") name
  the same proposal differently. The phospholipid-donor name is preferred because PC is Rhea's
  representative donor, not a requirement, and the acyl group is generic in all three
  reactions. The rename is recorded in the justification.
- `core_functions.directly_involved_in` now carries GO:0009245 lipid A biosynthetic process
  (the ACCEPTed core BP).
- Added a suggested question: should a "lipid A palmitoyltransferase activity" child of
  GO:0016409 also exist, so that one term says PagP moves palmitate onto lipid A?

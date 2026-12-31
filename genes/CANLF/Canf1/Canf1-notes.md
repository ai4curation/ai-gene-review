# Can f 1 (major dog allergen, UniProt O18873) — curation notes
ALLERGENS backlog (alias Canf1). Secreted lipocalin (calycin/lipocalin family),
homolog of von Ebner gland protein / tear lipocalin (LCN1). MAJOR dog allergen.
IEDB: 83 epitopes, IgE+ (high intervention pressure). No curated UniProt FUNCTION;
GOA only has extracellular region + generic small molecule binding.
Curation: ACCEPT extracellular region (secreted) + small molecule binding (lipocalin,
generic, kept as the only MF clue); core function = lipocalin small-molecule carrier;
**knowledge gap**: specific ligand/role unknown -> function-gap gene (high priority:
high IEDB load x unknown function).

## 2026-12-22 — re-review (second look, no prior history record)

- **Second independent fatty-acid study added.** Janssen-Weets et al. measured recombinant
  Can f 1 (O18873 in their methods) by 1,8-ANS fluorescence quenching: Ki 1.3 microM for
  arachidonic acid, 7.4 microM for tetradecanoic acid
  [source: PMID:35991307 "Although Can f 1 binds to similar structures as LCN1, it specifically binds arachidonic acid with high affinity, followed by tetradecanoic acid."].
  So `GO:0005504` now rests on two laboratories, two probes and two ligand panels, not one.
- Replaced the previous truncated quote from PMID:36960093 (which matched the source but
  stated no finding) with the 75-ligand screen and the 2:1 oleate stoichiometry.
- **`GO:0036094` → TOO_GENERAL** (was MARK_AS_OVER_ANNOTATED): `GO:0005504` *is* a GO
  descendant of `GO:0036094` and is asserted in this review, which is exactly what the
  action means.
- Lineage context: Can f 1 is PTHR11430:SF124 (von Ebner gland branch), nearest tree
  relative human LCN1 at 53% identity. It has **no** odorant-binding GOA row, and that is
  correct — its calyx is open and positively charged and selects carboxylates, unlike the
  small closed calyxes of the MUP-like allergens. Recorded in the family review.
- Caveat kept in the row rather than only in the gap: fatty acids were a *surrogate* panel
  and binding within the class is promiscuous.

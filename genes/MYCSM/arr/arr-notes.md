# arr notes

## 2026-06-13 AMR GO-gap review

Selected because Arr is a classic rifampin-inactivation enzyme with essentially no useful GOA coverage in the fetched file. UniProt O67972 names it "Rifampin ADP-ribosyl transferase" and cross-references CARD `arr-1` as antibiotic inactivation [file:genes/MYCSM/arr/arr-uniprot.txt]. The original M. smegmatis paper states that the organism inactivates rifampin by ribosylating it, that the cloned gene confers low-level resistance, and that targeted disruption increases rifampin susceptibility and removes antibiotic-inactivating ability [PMID:9371349].

The AMR mapping file records `ARO:3000390` as a GO gap because `GO:0003950` is a poly-ADP-ribosyltransferase term and protein-focused mono-ADP-ribosyltransferase terms do not fit a rifampin substrate [file:projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml]. The review proposes a new `rifampin mono-ADP-ribosyltransferase activity` term and adds only a broad interim `GO:0016740` transferase candidate.

## Deep research (2026-12-27)

`just deep-research-claude-code MYCSM arr` was run for this gene and its report is committed verbatim as
`arr-deep-research-claude-code.md`. It is cited as a `references` entry with quoted findings and a
`reference_review`, and from `core_functions.supported_by`. It is recorded as **corroboration**, not as
a primary source: it adds the regiochemistry and the structure, neither of which the earlier draft had.

**What it adds:** Arr is an NAD⁺-dependent **mono**-ADP-ribosyltransferase that modifies the **C23
hydroxyl** of rifampicin, and the enzyme has been crystallised with rifampicin bound (PDB 2HW2).

**What it is candid about, and what this review therefore does not assert.** The report states that
several article pages refused automated access, that two lookups were stopped by an automated safeguard
and were not retried, that it therefore reports **no kinetic constants** for the *M. smegmatis* enzyme,
and that it **did not confirm** that O67972 (EMBL AAC05822.1) and MSMEG_1221 have identical sequences.
It also says plainly: *"I found no direct localisation study. A cytosolic site is a well-supported
inference."* Accordingly this review asserts **no cellular-component row at all**, and no kinetics.

The report also notes a second, stress-induced role affecting ribosomal gene expression, ppGpp and ROS,
with no endogenous ADP-ribosylation target known as of 2011. That is not annotated: the mechanism is
unresolved and the entity doing the work is not established, which is precisely the bar `NEW` has to
clear.

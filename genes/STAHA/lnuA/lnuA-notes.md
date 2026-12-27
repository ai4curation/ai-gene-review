# lnuA notes

## 2026-06-13 AMR GO-gap review

Selected because this is a high-value zero-GOA case where UniProt/CARD and old biochemical literature point to a missing GO molecular function. The UniProt entry is historically named `linA`, while CARD labels the ARO determinant `lnuA`; the review uses `lnuA` as the project symbol and records `linA` as an alias [file:genes/STAHA/lnuA/lnuA-uniprot.txt]. The original linA sequence paper supports the phenotype: linA confers resistance to lincomycin by inactivating it in S. haemolyticus [PMID:3091456]. The follow-up biochemical paper identifies lincosaminide O-nucleotidyltransferases and reports lincomycin 3-(5'-adenylate) and clindamycin 4-(5'-adenylate) products [PMID:2846528].

The AMR mapping file records `ARO:3000221` as a GO gap because GO lacks a lincosamide O-nucleotidyltransferase molecular-function term [file:projects/ANTIMICROBIAL_RESISTANCE/aro2go.sssom.yaml]. The review proposes that term and uses only broad `GO:0016740` transferase activity as an interim MF.

## Deep research (2026-12-27)

`just deep-research-claude-code STAHA lnuA` was run for this gene and its report is committed verbatim as
`lnuA-deep-research-claude-code.md`. It is cited as a `references` entry with quoted findings and a
`reference_review`, and from `core_functions.supported_by`. It is recorded as **corroboration**, not as
a primary source: its account agrees with the primary literature — and it surfaced a paper the earlier draft had missed.

**The paper it found: PMID:25900373** (Morar/Stogios et al., *Chem Biol* 2015), now cited directly with
full text cached. It is the structural and biochemical characterisation of **Lnu(A) itself**, not of a
relative, which makes it the strongest evidence available for this gene:

- Lnu(A) was crystallised **in complex with a lincosamide**.
- In a coupled nucleotidylylation–phosphatase assay it is active against **clindamycin with ATP** as the
  donor.
- The architecture explains the specificity: the **N-terminal nucleotidyltransferase domain is shared**
  with the aminoglycoside nucleotidyltransferases, while the **C-terminal domain that accommodates the
  antibiotic is structurally distinct** between the lincosamide and aminoglycoside groups. That is the
  substantive reason this activity cannot be folded into the ANT terms, and it is now the argument the
  proposed term rests on rather than mere substrate difference.
- The enzyme is a soluble cytoplasmic **homodimer whose active site is completed in trans**.

No cellular-component row is asserted on that last point alone, and no `GO:0042803` row either: the
trans-completed active site is a structural fact about the dimer rather than a separately evidenced
binding activity on this accession, and the review raises it rather than annotating it.

# IFITM1 notes

Manual curation for the PTHR13999 IFITM family used the cached GOA rows, UniProt records and primary PMID caches available in this worktree; no provider deep-research file was available.

IFITM1 is the plasma-membrane-skewed human IFITM antiviral effector. Its core entries should emphasize inhibition of enveloped-virus entry and fusion at plasma and lysosomal membranes rather than treating interferon induction itself as participation in type-I-interferon signaling [source: PMID:21253575 "IFITM proteins restricted infection mediated by the entry glycoproteins"] [source: PMID:26354436 "IFITM1 has been identified as a potent antiviral effector against hepatitis C virus (HCV)"].

The CD225/Leu-13 history supports a non-core B-cell surface-signaling role. PMID:1383329 is abstract-only here, so rows using that paper quote only the abstract and lean on UniProt for the plasma-membrane subcellular-location statement.

The glioma proliferation row from PMID:20838853 goes the opposite way from the older Leu-13/CD225 negative-proliferation row: IFITM1 knockdown inhibited glioma-cell proliferation, migration and invasion, so that row is reviewed as a `MODIFY` to positive regulation of proliferation rather than kept as a duplicate negative-regulation claim.

PAINT node `PTN000360680` propagates `GO:0060337` type I interferon-mediated signaling pathway to IFITM1/2/3. The branch-level antiviral placement is sensible, but IFITM proteins are interferon-stimulated downstream antiviral effectors, not receptor-to-STAT signal transducers, so those rows are removed as `SOURCE_BAD` PAINT propagation with GO_CENTRAL `DELETE_ROW` source defects.

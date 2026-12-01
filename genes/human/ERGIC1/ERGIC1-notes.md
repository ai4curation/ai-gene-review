# ERGIC1 notes

ERGIC1 is the human ERGIC-32 protein described by PMID:15308636. The cached abstract supports the
early-secretory localization: "ERGIC-32 localizes to the ERGIC and partially colocalizes with the human homologs
of Erv41p and Erv46p, which mainly localize to the cis-Golgi." UniProt also curates ER, ERGIC and Golgi membrane
locations from the same paper, so the three specific membrane rows are kept and the root `membrane`,
`cytoplasm` and `endomembrane system` rows are too general.

ERGIC1 is less directly tied to retrograde cargo-receptor activity than ERGIC2 and ERGIC3. UniProt curates that
it may form a heteromeric ERGIC1/ERGIC2/ERGIC3 complex and that the ERGIC1-ERGIC3 interaction is direct based on
PMID:31142615; ERGIC1 also interacts with ERGIC3/ERV46 in PMID:15308636. The GO:0006890 IBA is therefore
plausible but non-core, while the direct ERGIC2 WLS recycling evidence and ERGIC3 cargo evidence remain the
stronger core for the family.

The HPA nucleoplasm row is not reinforced by the ERGIC1 literature or by UniProt, which place ERGIC1 in
ER/ERGIC/Golgi membranes. I marked the HPA row over-annotated rather than asserting a wrong-gene defect.

All ERGIC1 GO:0005515 rows are bare IPI protein-binding rows. The ERGIC3 interactions from PMID:15308636 and
PMID:31142615 are biologically relevant and are discussed in the summary/core text, but the GO root protein
binding term itself remains uninformative and is removed under the project policy.

Deep-research receipt, 2026-12-01: `just deep-research human ERGIC3 --provider perplexity` was retried after
adding `templates/` to this sparse checkout, but the deep-research client reported that the requested provider
was unavailable and only the external `claude_code` provider was configured. I therefore recorded the manual
literature receipts for this three-gene family in the per-gene notes rather than creating provider-named
deep-research files.

# glnK (P0AC55) notes

Provider deep research was NOT run for this gene (not available in this session); the review is
based on the cached publications (`publications/PMID_*.md`; PMID:11847102 full text, others abstract-only)
and the curated UniProt record.

## Summary
- PII paralog of GlnB in the glnK-amtB operon; activates GS adenylylation and is uridylylated by GlnD
  [source: PMID:8843440 "Like PII, purified GlnK can activate the adenylylation of glutamine synthetase in vitro, and, in vivo, the GlnK protein is uridylylated in a glnD-dependent fashion."]
- Inhibits AmtB: [source: PMID:14668330 "We have now shown that Escherichia coli AmtB is inactivated by formation of a membrane-bound complex with GlnK."];
  structure [source: PMID:17220269 "the tip of which inserts deeply into the cytoplasmic pore exit, blocking ammonia conduction"];
  [source: PMID:17190799 "the trimeric channel is blocked directly by GlnK"].
- Membrane sequestration depends on AmtB and deuridylylation [source: PMID:11847102 "the unmodified form of the protein then associates tightly with AmtB in the inner membrane"].
- ATP-dependent, 2-OG-sensitive complex [source: PMID:16864585 "The interaction of GlnK with AmtB is dependent on ATP and is also sensitive to 2-oxoglutarate."]
- ADP orients GlnK for blockade [source: PMID:17190799 "The hydrolyzed product, adenosine 5'-diphosphate orients the surface of GlnK for AmtB blockade."]
- Role in starvation [source: PMID:12366843 "Thus, one specific role of GlnK is to regulate the expression of Ntr genes during nitrogen starvation."]

## Curation decisions
- AmtB protein-binding rows (structures) MODIFY to GO:0016248 channel inhibitor activity; Y2H rows REMOVE.
- cytoplasm -> cytosol (MODIFY); plasma membrane -> cytoplasmic side of plasma membrane GO:0009898 (MODIFY).
- enzyme regulator activity -> enzyme activator activity (GlnE) MODIFY.
- positive regulation of nitrogen utilization (IMP, PMID:12366843) MODIFY to GO:0006808 since the reported effect is mixed in sign (limits Ntr expression, enables recovery).
- NEW: ADP binding (GO:0043531), PMID:17190799.

## 2026-12-10

PMID:10231487 explicitly establishes activation of NtrB phosphatase by purified E. coli GlnK. Added the demonstrated activity to core_functions and the primary reference, preserving every existing machine annotation payload. The suggested question now concerns relative physiological contributions, and the experiment extends rather than repeats the established purified assay. Read the cached abstract; the in vitro result does not by itself establish all in vivo states.


## 2026-12-12 — PR #7956 review follow-up

Reconciled both general enzyme-regulator MODIFY rows with the two demonstrated enzyme targets: GlnE activation (PMID:8843440) and NtrB phosphatase activation (PMID:10231487). Both replacements are retained because they describe different targets; the generic activator term is not an extra ancestor assertion for the NtrB mechanism. Added cytosol to the NtrB-regulatory core function. No new annotation row or original GOA payload change.

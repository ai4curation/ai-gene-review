# PlsX curation notes

## 2026-12-24 — phosphatidic-acid module audit

The six original GOA records were seeded by `just fetch-gene BACSU plsX
--uniprot-id P71018`. Their identifiers, evidence, references and machine-supplied
payloads were retained. This review concerns the Bacillus subtilis strain 168
protein, not an unqualified transfer from the E. coli enzyme.

PlsX reversibly transfers an existing fatty acyl group between ACP and phosphate.
The forward product feeds PlsY in phosphatidic-acid synthesis. The broad catalytic
and acyltransferase terms therefore refine to the already present specific
phosphate acyltransferase activity. The general phospholipid process refines to
phosphatidic-acid biosynthesis. These replacements do not require duplicate NEW
annotations. [PMID:17645809; PMID:31919098; UniProtKB:P71018, curated FUNCTION]

Wild-type PlsX is a peripheral membrane protein. Direct bilayer binding and
membrane-detached variants distinguish this location from a diffuse soluble
pool. The cytoplasm mapping is corrected laterally to plasma membrane, not
described as a parent-to-child refinement. The GO plasma-membrane definition
includes associated proteins. A soluble transient population is not ruled out.
Membrane association supports productive transfer into lipid synthesis, although
the isolated enzyme remains catalytically competent without a membrane.
[PMID:31919098, full text; PMID:26816052, abstract]

The fatty-acid biosynthesis mapping overstates the established pathway role.
PlsX consumes or transfers an already made acyl chain. Its depletion can inhibit
fatty-acid synthesis through accumulation of inhibitory acyl-ACP; the thioesterase
bypass discussed in the 2025 review separates feedback from chain formation.
Reverse acyl-ACP synthesis in vitro is real, but does not by itself establish a
physiological fatty-acid synthesis/elongation role in this organism. The action is
MARK_AS_OVER_ANNOTATED, with the supported phosphatidic-acid process retained.
[PMID:17557823; PMID:31919098; PMID:40434073]

Do not assign cell-division participation or a septal core location. The later
localization study reports a generally uniform membrane distribution and no
required division association when an alternative enzyme maintains phospholipid
synthesis. Two-hybrid evidence suggests PlsX–PlsY association, but does not specify
an obligatory complex, its stoichiometry or an atomic transfer mechanism.
[PMID:26816052, abstract; PMID:19282621, abstract and publisher PDF text]

QuickGO definitions were checked for the specific activity, PA synthesis,
fatty-acid synthesis, cytoplasm and plasma membrane. The current GO-CAM index
has no P71018 match. No NEW process assertion was added: the process is the
replacement of an existing broader assertion. The module audit must separately
distinguish de novo acyl-ACP input from FakAB-derived acyl-phosphate salvage.

Research provenance: Falcon was attempted through the repository wrapper. After
materializing its missing tracked template, the provider returned HTTP 403
authentication failure. No successful Falcon report is claimed and no file was
written under a provider research name. This note records manual literature
research instead. PMID:31919098 and PMID:17645809 were available in cached full
text; PMID:17557823 was also read on the publisher site. The 26816052 cache remains
abstract-only. An attempted refetch of PMID:40434073 downgraded its available
text; that generated change was discarded in favor of the unchanged committed
full-text cache. No fetched source was manually edited.

An annotation-reviewer consultation independently assessed all six rows and
recommended the same actions. Validation results are recorded in the matching
history entry and campaign validation receipt.
